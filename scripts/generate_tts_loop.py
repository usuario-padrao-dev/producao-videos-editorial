#!/usr/bin/env python3
"""
Reusable energetic pt-BR TTS + exact WordBoundary timeline.json generator with optional
triple-loop support:
  - Synthesizes each scene with edge-tts (default: pt-BR-AntonioNeural, +14%, +2Hz)
  - Supports rising-intonation loop slicing via `synth_text` + `cut_after_word` on the final scene
  - Optionally snaps total duration to an exact integer multiple of 4-bar chord cycles at --bpm
"""
import argparse
import asyncio
import json
import os
import subprocess
import edge_tts


def get_duration(path: str) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        path,
    ], text=True)
    return float(out.strip())


def detect_leading_silence(mp3_path: str) -> float:
    res = subprocess.run(
        ["ffmpeg", "-i", mp3_path, "-af", "silencedetect=noise=-45dB:d=0.04", "-f", "null", "-"],
        stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
    )
    for line in res.stderr.splitlines():
        if "silence_end:" in line:
            end_val = float(line.split("silence_end:")[1].strip().split()[0])
            if end_val < 0.40:
                return max(0.0, end_val - 0.025)
            break
    return 0.0


async def synth_scene(scene: dict, audio_dir: str, voice: str, rate: str, pitch: str):
    sid = int(scene["id"])
    mp3_path = os.path.join(audio_dir, f"scene_{sid:02d}.mp3")
    wav_path = os.path.join(audio_dir, f"scene_{sid:02d}.wav")

    synth_text = scene.get("synth_text", scene["text"])
    comm = edge_tts.Communicate(synth_text, voice=voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    words = []
    with open(mp3_path, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                s = chunk["offset"] / 10_000_000.0
                d = chunk["duration"] / 10_000_000.0
                words.append({"word": chunk["text"], "start": s, "end": s + d})

    leading_trim = detect_leading_silence(mp3_path)
    cut_word = scene.get("cut_after_word")

    if cut_word:
        cut_idx = -1
        for i, w in enumerate(words):
            if w["word"].lower().strip(".,!?—-") == cut_word.lower():
                cut_idx = i
        if cut_idx == -1:
            raise ValueError(f"Palavra de corte '{cut_word}' não encontrada na cena {sid}")
        words = words[:cut_idx + 1]
        clip_dur = max(0.2, (words[-1]["end"] + 0.035) - leading_trim)
        subprocess.check_call([
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{leading_trim:.4f}", "-i", mp3_path, "-t", f"{clip_dur:.4f}",
            "-af", f"highpass=f=85,afade=t=out:st={max(0, clip_dur - 0.035):.4f}:d=0.035",
            "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", wav_path,
        ])
    else:
        subprocess.check_call([
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{leading_trim:.4f}", "-i", mp3_path,
            "-af", "areverse,silenceremove=start_periods=1:start_duration=0.02:start_threshold=-45dB,areverse,highpass=f=85",
            "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", wav_path,
        ])

    wav_dur = get_duration(wav_path)
    shifted = []
    for w in words:
        s = max(0.0, w["start"] - leading_trim)
        e = min(wav_dur, max(s + 0.05, w["end"] - leading_trim))
        shifted.append({"word": w["word"], "start": round(s, 4), "end": round(e, 4)})
    return wav_path, wav_dur, shifted


def make_silence(path: str, dur: float):
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono",
        "-t", f"{max(0.001, dur):.6f}", "-c:a", "pcm_s16le", path,
    ])


async def build(args):
    with open(args.scenes_json, "r", encoding="utf-8") as f:
        scenes = json.load(f)

    os.makedirs(args.audio_dir, exist_ok=True)
    outputs = []
    for sc in scenes:
        outputs.append((sc, *(await synth_scene(sc, args.audio_dir, args.voice, args.rate, args.pitch))))

    lead_in = 0.06 if args.loop else 0.20
    end_gap = 0.08 if args.loop else float(scenes[-1].get("pad_after", 2.4))
    pads = [float(sc.get("pad_after", 0.28)) for sc, _, _, _ in outputs[:-1]]
    last_pre_pad = 0.0

    raw_dur = lead_in + sum(d for _, _, d, _ in outputs) + sum(pads) + end_gap
    bar_sec = 4.0 * 60.0 / args.bpm
    chord_cycle = 4.0 * bar_sec  # 4 bars

    if args.loop:
        n_cycles = int((raw_dur + 0.6) // chord_cycle) + 1
        target_total = n_cycles * chord_cycle
        extra = target_total - raw_dur
        if extra > 4.5 and (extra - chord_cycle) >= 0.3:
            target_total -= chord_cycle
            extra = target_total - raw_dur
        take = min(extra, 0.45)
        last_pre_pad += take
        rem = extra - take
        if rem > 0 and len(pads) > 0:
            per = rem / (len(pads) + 1)
            pads = [p + per for p in pads]
            last_pre_pad += per
    else:
        target_total = raw_dur

    concat_parts = []
    lead_wav = os.path.join(args.audio_dir, "sil_lead.wav")
    make_silence(lead_wav, lead_in)
    concat_parts.append(lead_wav)

    cursor = lead_in
    timeline_scenes = []
    all_words = []

    for idx, (sc, wav_path, dur, words) in enumerate(outputs):
        sid = int(sc["id"])
        is_last = (idx == len(outputs) - 1)
        if is_last and last_pre_pad > 0.005:
            pre_wav = os.path.join(args.audio_dir, "sil_pre_last.wav")
            make_silence(pre_wav, last_pre_pad)
            concat_parts.append(pre_wav)
            scene_start = cursor
            speech_start = cursor + last_pre_pad
            cursor = speech_start
        else:
            scene_start = 0.0 if idx == 0 else cursor
            speech_start = cursor

        speech_end = speech_start + dur
        pad_after = end_gap if is_last else pads[idx]
        scene_end = speech_end + pad_after

        for w in words:
            all_words.append({
                "scene": sid,
                "word": w["word"],
                "start": round(speech_start + w["start"], 4),
                "end": round(speech_start + w["end"], 4),
            })

        timeline_scenes.append({
            "id": sid,
            "name": sc.get("name", f"scene_{sid}"),
            "text": sc["text"],
            "start": round(scene_start, 4),
            "speech_start": round(speech_start, 4),
            "speech_end": round(speech_end, 4),
            "end": round(scene_end, 4),
            "word_count": len(words),
        })

        concat_parts.append(wav_path)
        pad_wav = os.path.join(args.audio_dir, f"sil_pad_{sid:02d}.wav")
        make_silence(pad_wav, pad_after)
        concat_parts.append(pad_wav)
        cursor = scene_end

    list_txt = os.path.join(args.audio_dir, "concat_voice.txt")
    with open(list_txt, "w", encoding="utf-8") as f:
        for p in concat_parts:
            f.write(f"file '{p}'\n")

    voice_full = os.path.join(args.audio_dir, "voice_full.wav")
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error",
        "-f", "concat", "-safe", "0", "-i", list_txt,
        "-af", f"apad=whole_dur={target_total:.6f}",
        "-t", f"{target_total:.6f}",
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", voice_full,
    ])
    total_dur = get_duration(voice_full)
    timeline_scenes[-1]["end"] = round(total_dur, 4)

    timeline = {
        "voice": args.voice,
        "rate": args.rate,
        "pitch": args.pitch,
        "bpm": args.bpm,
        "bar_sec": bar_sec,
        "seamless_loop": args.loop,
        "fps": 30,
        "width": 1080,
        "height": 1920,
        "total_duration": round(total_dur, 4),
        "scenes": timeline_scenes,
        "words": all_words,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.timeline_out)), exist_ok=True)
    with open(args.timeline_out, "w", encoding="utf-8") as f:
        json.dump(timeline, f, ensure_ascii=False, indent=2)

    print(f"OK: {voice_full} ({total_dur:.3f}s) | {len(all_words)} palavras -> {args.timeline_out}")


def main():
    ap = argparse.ArgumentParser(description="Gera narração pt-BR (edge-tts) e timeline.json com suporte a loop 4/4.")
    ap.add_argument("scenes_json", help="JSON com lista de cenas ({id, name, text, pad_after?, synth_text?, cut_after_word?}).")
    ap.add_argument("--audio-dir", default="audio", help="Diretório de saída dos áudios (padrão: audio).")
    ap.add_argument("--timeline-out", default="timeline.json", help="Arquivo timeline.json de saída.")
    ap.add_argument("--voice", default="pt-BR-AntonioNeural", help="Voz edge-tts.")
    ap.add_argument("--rate", default="+14%", help="Velocidade da voz (padrão: +14%%).")
    ap.add_argument("--pitch", default="+2Hz", help="Ajuste de pitch da voz (padrão: +2Hz).")
    ap.add_argument("--bpm", type=float, default=128.0, help="BPM alvo para alinhamento de 4 compassos (padrão: 128).")
    ap.add_argument("--loop", action="store_true", help="Ativa snapping em ciclo de 4 compassos para loop contínuo.")
    args = ap.parse_args()
    asyncio.run(build(args))


if __name__ == "__main__":
    main()
