#!/usr/bin/env python3
"""
Ultra-fast lossless audio-only remux (-c:v copy) for approved vertical videos.
Preserves video frames untouched (~2 seconds), refuses to overwrite an existing
versioned output file unless --force is given, and automatically runs audit_video.py.
"""
import argparse
import os
import subprocess
import sys


def main():
    ap = argparse.ArgumentParser(description="Troca apenas a faixa de áudio de um MP4 aprovado sem re-renderizar o vídeo (-c:v copy).")
    ap.add_argument("video_in", help="MP4 de entrada com o vídeo já aprovado (ex.: final/video-v1.mp4).")
    ap.add_argument("audio_in", help="Nova trilha masterizada (.wav, .m4a ou .aac).")
    ap.add_argument("video_out", help="Novo arquivo versionado de saída (ex.: final/video-v2.mp4).")
    ap.add_argument("--bitrate", default="192k", help="Bitrate AAC quando audio_in não for .m4a/.aac (padrão: 192k).")
    ap.add_argument("--no-audit", action="store_true", help="Pular auditoria automática pós-remux.")
    ap.add_argument("--force", action="store_true", help="Permite sobrescrever video_out se já existir (evitar em final/).")
    args = ap.parse_args()

    if not os.path.exists(args.video_in):
        sys.exit(f"Erro: vídeo de entrada não encontrado: {args.video_in}")
    if not os.path.exists(args.audio_in):
        sys.exit(f"Erro: áudio de entrada não encontrado: {args.audio_in}")
    if os.path.exists(args.video_out) and not args.force:
        sys.exit(
            f"Bloqueado: '{args.video_out}' já existe. "
            "Incremente a versão (ex.: v2, v3) ou passe --force explicitamente."
        )

    os.makedirs(os.path.dirname(os.path.abspath(args.video_out)), exist_ok=True)
    ext = os.path.splitext(args.audio_in)[1].lower()
    audio_codec_args = ["-c:a", "copy"] if ext in (".m4a", ".aac") else ["-c:a", "aac", "-b:a", args.bitrate, "-ar", "48000", "-ac", "2"]

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-i", args.video_in,
        "-i", args.audio_in,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy",
        *audio_codec_args,
        "-movflags", "+faststart",
        "-shortest",
        args.video_out,
    ]
    subprocess.check_call(cmd)
    print(f"Remux concluído sem perda de vídeo: {args.video_out}")

    if not args.no_audit:
        audit_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_video.py")
        if os.path.exists(audit_script):
            subprocess.check_call([sys.executable, audit_script, args.video_out])


if __name__ == "__main__":
    main()
