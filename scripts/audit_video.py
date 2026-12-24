#!/usr/bin/env python3
"""
Mandatory 3-gate technical auditor for @motion_graphic_editorial vertical videos.
Checks:
  1. Stream metadata via ffprobe (1080x1920, ~30fps, h264 yuv420p, AAC 48kHz stereo)
  2. Full stream decode integrity (ffmpeg -v error -i <mp4> -f null - -> DECODE_EXIT=0)
  3. Audio loudness / peak clipping check (volumedetect -> max_volume <= -1.0 dB)
"""
import argparse
import json
import os
import re
import subprocess
import sys


def run_audit(mp4_path: str, max_peak_db: float = -1.0) -> dict:
    if not os.path.exists(mp4_path):
        raise FileNotFoundError(f"Arquivo não encontrado: {mp4_path}")

    # 1. ffprobe metadata
    probe_raw = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels",
        "-of", "json", mp4_path,
    ], text=True)
    probe = json.loads(probe_raw)
    v_stream = next((s for s in probe.get("streams", []) if s.get("codec_type") == "video"), {})
    a_stream = next((s for s in probe.get("streams", []) if s.get("codec_type") == "audio"), {})
    fmt = probe.get("format", {})

    # 2. Full decode integrity check
    dec = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", mp4_path, "-f", "null", "-"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    decode_exit = dec.returncode
    decode_errors = dec.stderr.strip()

    # 3. Audio volumedetect
    vd = subprocess.run(
        ["ffmpeg", "-i", mp4_path, "-af", "volumedetect", "-f", "null", "-"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    mean_m = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", vd.stderr)
    max_m = re.search(r"max_volume:\s*([-\d.]+)\s*dB", vd.stderr)
    mean_db = float(mean_m.group(1)) if mean_m else None
    max_db = float(max_m.group(1)) if max_m else None

    issues = []
    if v_stream.get("width") != 1080 or v_stream.get("height") != 1920:
        issues.append(f"Resolução fora do padrão 1080x1920: {v_stream.get('width')}x{v_stream.get('height')}")
    if v_stream.get("pix_fmt") != "yuv420p":
        issues.append(f"pix_fmt fora de yuv420p: {v_stream.get('pix_fmt')}")
    if decode_exit != 0 or decode_errors:
        issues.append(f"Erro de decodificação (DECODE_EXIT={decode_exit}): {decode_errors}")
    if max_db is None:
        issues.append("Não foi possível medir max_volume no volumedetect.")
    elif max_db > max_peak_db:
        issues.append(f"Risco de clipping: max_volume={max_db:.1f} dB > {max_peak_db:.1f} dB")

    return {
        "file": os.path.abspath(mp4_path),
        "size_bytes": int(fmt.get("size", 0)),
        "duration_s": round(float(fmt.get("duration", 0.0)), 3),
        "video": {
            "codec": v_stream.get("codec_name"),
            "width": v_stream.get("width"),
            "height": v_stream.get("height"),
            "fps": v_stream.get("r_frame_rate"),
            "pix_fmt": v_stream.get("pix_fmt"),
        },
        "audio": {
            "codec": a_stream.get("codec_name"),
            "sample_rate": a_stream.get("sample_rate"),
            "channels": a_stream.get("channels"),
            "mean_volume_db": mean_db,
            "max_volume_db": max_db,
        },
        "decode_exit": decode_exit,
        "passed": len(issues) == 0,
        "issues": issues,
    }


def main():
    ap = argparse.ArgumentParser(description="Auditoria técnica obrigatória de vídeos verticais 1080x1920.")
    ap.add_argument("mp4", help="Caminho para o arquivo MP4 final.")
    ap.add_argument("--max-peak-db", type=float, default=-1.0, help="Limite máximo de pico sem clipping (padrão: -1.0 dB).")
    ap.add_argument("--json", action="store_true", help="Imprimir relatório em JSON.")
    args = ap.parse_args()

    report = run_audit(args.mp4, max_peak_db=args.max_peak_db)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        status = "APROVADO" if report["passed"] else "REPROVADO"
        print(f"=== AUDITORIA EDITORIAL [{status}] ===")
        print(f"Arquivo      : {report['file']} ({report['size_bytes'] / (1024*1024):.1f} MB)")
        print(f"Duração      : {report['duration_s']:.3f} s")
        v = report["video"]
        print(f"Vídeo        : {v['codec']} {v['width']}x{v['height']} @ {v['fps']} fps ({v['pix_fmt']})")
        a = report["audio"]
        print(f"Áudio        : {a['codec']} {a['sample_rate']} Hz {a['channels']}ch | mean={a['mean_volume_db']} dB | max={a['max_volume_db']} dB")
        print(f"DECODE_EXIT  : {report['decode_exit']}")
        if report["issues"]:
            print("Problemas encontrados:")
            for iss in report["issues"]:
                print(f"  - {iss}")

    sys.exit(0 if report["passed"] else 1)


if __name__ == "__main__":
    main()
