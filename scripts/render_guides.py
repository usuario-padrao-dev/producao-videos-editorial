#!/usr/bin/env python3
"""
Standalone safe-margin guide overlay & Reels 3:4 cover crop verifier for 1080x1920 vertical videos.
Supports:
  - Input: PNG/JPG frame OR MP4 video (+ --timestamps "1.0,15.0,42.0")
  - Formats:
      * stories: top 269px, sides 110px, bottom reply bar 1680..1920, Meta base line 1248, optional Poll box
      * reels  : top 269px, sides 110px, right UI buttons column x>890 (y>=1150), bottom caption UI y>=1520,
                 plus optional 3:4 profile grid cover crop (1080x1440 from y=240..1680)
"""
import argparse
import os
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920


def load_font(size: int):
    for p in [
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def apply_guides(img: Image.Image, fmt: str, label: str, show_poll: bool = False, poll_opt_a: str = "Sim!", poll_opt_b: str = "Não") -> Image.Image:
    base = img.convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    f_lbl = load_font(26)
    f_poll = load_font(30)

    # Top UI zone (0..269 px)
    d.rectangle((0, 0, W, 269), fill=(220, 60, 60, 75))
    d.line([(0, 269), (W, 269)], fill=(220, 40, 40, 230), width=4)
    d.text((W // 2, 135), f"ZONA UI TOPO {fmt.upper()} (0-269 px)", font=f_lbl, fill=(255, 255, 255, 240), anchor="mm")

    # Side safe margins (110 px)
    bottom_ui_y = 1680 if fmt == "stories" else 1520
    d.rectangle((0, 269, 110, bottom_ui_y), fill=(60, 120, 220, 55))
    d.rectangle((W - 110, 269, W, bottom_ui_y), fill=(60, 120, 220, 55))
    d.line([(110, 269), (110, bottom_ui_y)], fill=(50, 110, 220, 210), width=3)
    d.line([(W - 110, 269), (W - 110, bottom_ui_y)], fill=(50, 110, 220, 210), width=3)

    if fmt == "reels":
        # Right buttons column (x > 890, y >= 1150)
        d.rectangle((890, 1150, W, bottom_ui_y), fill=(230, 130, 40, 75))
        d.line([(890, 1150), (890, bottom_ui_y)], fill=(220, 110, 20, 230), width=3)
        d.text((985, 1335), "UI", font=f_lbl, fill=(255, 255, 255, 235), anchor="mm")

        # Bottom Reels UI (1520..1920 px)
        d.rectangle((0, 1520, W, H), fill=(220, 60, 60, 82))
        d.line([(0, 1520), (W, 1520)], fill=(220, 40, 40, 230), width=4)
        d.text((W // 2, 1720), "ZONA UI BASE REELS (1520-1920 px)", font=f_lbl, fill=(255, 255, 255, 240), anchor="mm")

        # 3:4 profile grid crop lines (y = 240 and y = 1680)
        for x in range(40, W - 40, 32):
            d.line([(x, 240), (min(x + 18, W - 40), 240)], fill=(40, 170, 120, 210), width=3)
            d.line([(x, 1680), (min(x + 18, W - 40), 1680)], fill=(40, 170, 120, 210), width=3)
    else:
        # Bottom Stories reply UI (1680..1920 px)
        d.rectangle((0, 1680, W, H), fill=(220, 60, 60, 82))
        d.line([(0, 1680), (W, 1680)], fill=(220, 40, 40, 230), width=4)
        d.text((W // 2, 1800), "ZONA UI RESPOSTA STORIES (1680-1920 px)", font=f_lbl, fill=(255, 255, 255, 240), anchor="mm")

        # Meta conservative base line (y = 1248 px)
        for x in range(110, W - 110, 32):
            d.line([(x, 1248), (min(x + 18, W - 110), 1248)], fill=(40, 140, 100, 180), width=3)

        if show_poll:
            d.rounded_rectangle((150, 1295, 930, 1625), radius=34, fill=(88, 184, 151, 55), outline=(45, 140, 105, 230), width=5)
            d.text((W // 2, 1360), "AREA LIMPA: STICKER ENQUETE NATIVO", font=f_lbl, fill=(30, 95, 72, 245), anchor="mm")
            d.rounded_rectangle((195, 1410, 885, 1485), radius=20, fill=(255, 255, 255, 185), outline=(51, 55, 59, 190), width=3)
            d.text((W // 2, 1447), poll_opt_a, font=f_poll, fill=(51, 55, 59, 230), anchor="mm")
            d.rounded_rectangle((195, 1505, 885, 1580), radius=20, fill=(255, 255, 255, 185), outline=(51, 55, 59, 190), width=3)
            d.text((W // 2, 1542), poll_opt_b, font=f_poll, fill=(51, 55, 59, 230), anchor="mm")

    if label:
        tw = int(d.textlength(label, font=f_lbl))
        d.rounded_rectangle((125, 200, 125 + tw + 36, 252), radius=12, fill=(30, 34, 38, 205))
        d.text((143, 226), label, font=f_lbl, fill=(255, 255, 255, 245), anchor="lm")

    return Image.alpha_composite(base, ov).convert("RGB")


def main():
    ap = argparse.ArgumentParser(description="Gera quadros de auditoria com guias de margem segura (Reels/Stories) e recorte 3:4.")
    ap.add_argument("source", help="Arquivo MP4 ou imagem PNG/JPG (1080x1920).")
    ap.add_argument("--out-dir", required=True, help="Diretório de saída dos quadros com guias.")
    ap.add_argument("--format", choices=["stories", "reels"], default="stories", help="Formato alvo (stories ou reels).")
    ap.add_argument("--timestamps", default="1.0", help="Para MP4: segundos separados por vírgula (ex.: 1.0,15.0,42.0).")
    ap.add_argument("--poll-last", action="store_true", help="Desenhar caixa simulada de Enquete no último quadro (Stories).")
    ap.add_argument("--poll-options", default="Sim, vira fera!|Nem liga", help="Opções da enquete separadas por '|'.")
    ap.add_argument("--export-cover-3x4", action="store_true", help="Exporta também o recorte conferido 1080x1440 (grade 3:4 do Reels).")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    opt_a, opt_b = (args.poll_options.split("|", 1) + ["Não"])[:2]
    ext = os.path.splitext(args.source)[1].lower()

    if ext in (".png", ".jpg", ".jpeg", ".webp"):
        im = Image.open(args.source)
        out_path = os.path.join(args.out_dir, f"guide_{args.format}.png")
        apply_guides(im, args.format, f"{args.format.upper()} | Guia", show_poll=args.poll_last, poll_opt_a=opt_a, poll_opt_b=opt_b).save(out_path, optimize=True)
        print(f"OK: {out_path}")
        if args.export_cover_3x4:
            crop = im.convert("RGB").resize((W, H), Image.Resampling.LANCZOS).crop((0, 240, W, 1680))
            cp = os.path.join(args.out_dir, "cover_3x4_1080x1440.png")
            crop.save(cp, optimize=True)
            print(f"OK: {cp} (1080x1440)")
    else:
        ts_list = [float(x.strip()) for x in args.timestamps.split(",") if x.strip()]
        with tempfile.TemporaryDirectory() as td:
            for idx, ts in enumerate(ts_list, start=1):
                raw_png = os.path.join(td, f"f_{idx:02d}.png")
                subprocess.check_call([
                    "ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.3f}", "-i", args.source,
                    "-frames:v", "1", raw_png,
                ])
                im = Image.open(raw_png)
                is_last = (idx == len(ts_list))
                out_path = os.path.join(args.out_dir, f"{idx:02d}_{args.format}_{ts:.1f}s.png")
                apply_guides(im, args.format, f"{args.format.upper()} | t={ts:.1f}s", show_poll=(args.poll_last and is_last), poll_opt_a=opt_a, poll_opt_b=opt_b).save(out_path, optimize=True)
                print(f"OK: {out_path}")
                if args.export_cover_3x4 and idx == 1:
                    crop = im.convert("RGB").resize((W, H), Image.Resampling.LANCZOS).crop((0, 240, W, 1680))
                    cp = os.path.join(args.out_dir, "cover_3x4_1080x1440.png")
                    crop.save(cp, optimize=True)
                    print(f"OK: {cp} (1080x1440)")


if __name__ == "__main__":
    main()
