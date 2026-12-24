#!/usr/bin/env python3
"""
Reusable rhythmic editorial audio bed + voice-guided ducking + Virada dropout +
2-pass FFmpeg loudnorm mastering script.
Supports:
  - Circular wrap-around 4-bar musical loop (--loop) at 124-128 BPM (zero click/fade seam)
  - Optional dramatic silence cutouts (--cut-ranges "23.90:24.26,35.02:35.28")
  - Optional pre-rendered stereo SFX/cat-sound stem (--sfx-wav)
  - Standard (-14 LUFS, TP -1.5, LRA 11) or Mobile Competitive (-12.5 LUFS, TP -1.2, LRA 6.5) presets
"""
import argparse
import json
import os
import subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000


def bandpass(sig, low, high, order=2):
    lo = max(20.0, min(low, SR * 0.45))
    hi = max(lo + 30.0, min(high, SR * 0.48))
    return sosfilt(butter(order, [lo / (0.5 * SR), hi / (0.5 * SR)], btype="band", output="sos"), sig)


def add_at_wrap(buf, sound, t_sec, gain=1.0, pan=0.0, wrap=True):
    N = buf.shape[0]
    idx = int(round(t_sec * SR))
    if wrap:
        idx %= N
    elif idx >= N or idx + len(sound) <= 0:
        return
    seg = sound * gain
    l_g, r_g = np.sqrt(0.5 * (1.0 - pan)), np.sqrt(0.5 * (1.0 + pan))
    n = len(seg)
    if not wrap:
        s0, d0 = max(0, -idx), max(0, idx)
        cnt = min(n - s0, N - d0)
        if cnt > 0:
            buf[d0:d0 + cnt, 0] += seg[s0:s0 + cnt] * l_g
            buf[d0:d0 + cnt, 1] += seg[s0:s0 + cnt] * r_g
        return
    if idx + n <= N:
        buf[idx:idx + n, 0] += seg * l_g
        buf[idx:idx + n, 1] += seg * r_g
    else:
        first = N - idx
        buf[idx:N, 0] += seg[:first] * l_g
        buf[idx:N, 1] += seg[:first] * r_g
        rem = min(n - first, N)
        buf[0:rem, 0] += seg[first:first + rem] * l_g
        buf[0:rem, 1] += seg[first:first + rem] * r_g


def synth_kick(dur=0.20):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    freq = 50.0 + 115.0 * np.exp(-t * 42.0)
    return (np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 15.0) + np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 210.0) * 0.30) * np.minimum(1.0, t / 0.0025)


def synth_hat(open_hat=False):
    dur = 0.13 if open_hat else 0.05
    rng = np.random.default_rng(99 if open_hat else 42)
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    return bandpass(rng.standard_normal(len(t)), 6800, 14000) * np.exp(-t * (24.0 if open_hat else 72.0)) * np.minimum(1.0, t / 0.002)


def synth_clap_rim(dur=0.085):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    rng = np.random.default_rng(13)
    clap = bandpass(rng.standard_normal(len(t)), 1400, 5200) * np.exp(-t * 46.0) * 0.55
    rim = (np.sin(2 * np.pi * 430 * t) * 0.55 + np.sin(2 * np.pi * 1320 * t) * 0.35) * np.exp(-t * 60.0)
    return (clap + rim) * np.minimum(1.0, t / 0.0015)


def synth_pluck(freq, dur=0.34):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    return (np.sin(2 * np.pi * freq * t) * np.exp(-t * 7.2) + 0.36 * np.sin(4 * np.pi * freq * t) * np.exp(-t * 15.0) + 0.15 * np.sin(6 * np.pi * freq * t) * np.exp(-t * 26.0)) * np.minimum(1.0, t / 0.003)


def synth_bass(freq, dur=0.34):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    return (np.sin(2 * np.pi * freq * t) + 0.40 * np.sin(4 * np.pi * freq * t)) * np.minimum(1.0, t / 0.008) * np.exp(-t * 4.2)


def synth_pad(freqs, dur):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    sig = sum(np.sin(2 * np.pi * f * t) * 0.6 + np.sin(4 * np.pi * f * t) * 0.14 for f in freqs) / max(1, len(freqs))
    return sig * np.minimum(1.0, t / 0.08) * np.minimum(1.0, (dur - t) / 0.16)


def main():
    ap = argparse.ArgumentParser(description="Sintetiza trilha 124-128 BPM em loop circular, aplica ducking e masteriza via FFmpeg loudnorm.")
    ap.add_argument("voice_wav", help="Arquivo voice_full.wav (48 kHz mono/estéreo).")
    ap.add_argument("output_wav", help="Arquivo WAV masterizado final.")
    ap.add_argument("--bpm", type=float, default=128.0, help="BPM da trilha (padrão: 128).")
    ap.add_argument("--loop", action="store_true", help="Ativa loop musical circular 4/4 sem fade nas pontas.")
    ap.add_argument("--cut-ranges", default="", help="Cortes dramáticos de trilha 't0:t1,t2:t3' em segundos.")
    ap.add_argument("--sfx-wav", default="", help="Stem opcional de SFX/sons temáticos estéreo 48 kHz.")
    ap.add_argument("--preset", choices=["standard", "mobile"], default="standard", help="standard (-14 LUFS) ou mobile (-12.5 LUFS).")
    args = ap.parse_args()

    sr_v, v_raw = wavfile.read(args.voice_wav)
    if sr_v != SR:
        raise ValueError(f"Esperado 48000 Hz, recebido {sr_v} Hz")
    voice = v_raw.astype(np.float32) / 32768.0
    if voice.ndim > 1:
        voice = voice.mean(axis=1)

    n_samples = len(voice)
    total_dur = n_samples / SR
    beat = 60.0 / args.bpm
    step16 = beat / 4.0
    music = np.zeros((n_samples, 2), dtype=np.float32)

    kick, hat_c, hat_o, clap = synth_kick(), synth_hat(False), synth_hat(True), synth_clap_rim()
    chords = [
        (146.83, [293.66, 349.23, 440.00, 523.25]),
        (116.54, [233.08, 293.66, 349.23, 440.00]),
        (98.00,  [293.66, 349.23, 392.00, 466.16]),
        (110.00, [261.63, 329.63, 392.00, 440.00]),
    ]
    arp = [0, 2, 1, 3, 2, 1, 3, 2]
    total_steps = int(round(total_dur / step16))

    for step in range(total_steps):
        t = step * step16
        bar_idx = (step // 16) % 4
        s_bar = step % 16
        root_f, chord_fs = chords[bar_idx]
        if s_bar == 0:
            add_at_wrap(music, synth_pad(chord_fs, 4 * beat), t, gain=0.14, wrap=args.loop)
        if s_bar in (0, 8):
            add_at_wrap(music, kick, t, gain=0.46, wrap=args.loop)
        elif s_bar in (6, 14):
            add_at_wrap(music, kick, t, gain=0.22, wrap=args.loop)
        if s_bar in (4, 12):
            add_at_wrap(music, clap, t, gain=0.24, pan=0.12, wrap=args.loop)
        if s_bar % 2 == 0:
            add_at_wrap(music, hat_c, t, gain=0.09 if s_bar % 4 == 2 else 0.058, pan=-0.18 if step % 4 == 0 else 0.18, wrap=args.loop)
        elif s_bar in (11, 15):
            add_at_wrap(music, hat_o, t, gain=0.06, pan=0.20, wrap=args.loop)
        if s_bar % 2 == 0:
            nf = chord_fs[arp[(s_bar // 2) % len(arp)]]
            add_at_wrap(music, synth_pluck(nf * (2.0 if s_bar == 10 else 1.0)), t, gain=0.18 if s_bar in (0, 6, 10) else 0.11, pan=-0.22 if s_bar % 4 == 0 else 0.22, wrap=args.loop)
        if s_bar in (0, 3, 6, 10):
            add_at_wrap(music, synth_bass(root_f), t, gain=0.30 if s_bar in (0, 10) else 0.20, wrap=args.loop)

    if args.loop:
        riser_dur = min(2 * beat, total_dur * 0.25)
        n_r = int(SR * riser_dur)
        tr = np.linspace(0, riser_dur, n_r, endpoint=False)
        riser = bandpass(np.random.default_rng(333).standard_normal(n_r), 900, 4800) * ((tr / riser_dur) ** 2.2) * 0.12
        add_at_wrap(music, riser, total_dur - riser_dur, gain=1.0, wrap=False)
    else:
        fi, fo = int(0.15 * SR), int(0.80 * SR)
        music[:fi] *= np.linspace(0, 1, fi)[:, None]
        music[-fo:] *= np.linspace(1, 0, fo)[:, None]

    # Apply dramatic Virada dropouts
    if args.cut_ranges.strip():
        for chunk in args.cut_ranges.split(","):
            t0_s, t1_s = map(float, chunk.strip().split(":"))
            i0, i1, fn = int(t0_s * SR), int(t1_s * SR), int(0.022 * SR)
            music[i0:min(i0 + fn, n_samples)] *= np.linspace(1.0, 0.04, min(fn, n_samples - i0))[:, None]
            music[min(i0 + fn, n_samples):min(i1 - fn, n_samples)] *= 0.04
            if i1 - fn < n_samples:
                rem = min(fn, n_samples - (i1 - fn))
                music[i1 - fn:i1 - fn + rem] *= np.linspace(0.04, 1.0, rem)[:, None]

    # Voice-guided ducking
    win = int(0.042 * SR)
    env = np.convolve(np.abs(voice), np.ones(win, dtype=np.float32) / win, mode="same")
    sk = np.hanning(int(0.16 * SR)).astype(np.float32)
    sk /= sk.sum()
    speech_smooth = np.clip(np.convolve((env > 0.012).astype(np.float32), sk, mode="same") * 1.35, 0.0, 1.0)
    duck_gain = 0.48 * (1.0 - speech_smooth) + 0.16 * speech_smooth
    music_ducked = music * duck_gain[:, None]

    mix = np.zeros((n_samples, 2), dtype=np.float32)
    v_norm = voice / (np.max(np.abs(voice)) + 1e-6) * 0.86
    mix[:, 0] = v_norm + music_ducked[:, 0]
    mix[:, 1] = v_norm + music_ducked[:, 1]

    if args.sfx_wav and os.path.exists(args.sfx_wav):
        sr_s, s_raw = wavfile.read(args.sfx_wav)
        if sr_s == SR:
            sfx = s_raw.astype(np.float32) / 32768.0
            if sfx.ndim == 1:
                sfx = np.stack([sfx, sfx], axis=1)
            cnt = min(n_samples, len(sfx))
            mix[:cnt] += sfx[:cnt]

    peak = np.max(np.abs(mix))
    if peak > 0.92:
        mix = mix / peak * 0.92

    os.makedirs(os.path.dirname(os.path.abspath(args.output_wav)), exist_ok=True)
    raw_tmp = args.output_wav + ".raw.wav"
    wavfile.write(raw_tmp, SR, (mix * 32767.0).astype(np.int16))

    ln_cfg = "I=-14:TP=-1.5:LRA=11" if args.preset == "standard" else "I=-12.5:TP=-1.2:LRA=6.5"
    p1 = subprocess.run(
        ["ffmpeg", "-y", "-i", raw_tmp, "-af", f"loudnorm={ln_cfg}:print_format=json", "-f", "null", "-"],
        stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True, check=True,
    )
    stats = json.loads(p1.stderr[p1.stderr.rfind("{"):p1.stderr.rfind("}") + 1])
    af_p2 = (
        f"loudnorm={ln_cfg}:measured_I={stats['input_i']}:measured_LRA={stats['input_lra']}:"
        f"measured_TP={stats['input_tp']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true"
    )
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error", "-i", raw_tmp, "-af", af_p2,
        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", args.output_wav,
    ])
    os.remove(raw_tmp)
    print(f"OK ({args.preset}): {args.output_wav}")


if __name__ == "__main__":
    main()
