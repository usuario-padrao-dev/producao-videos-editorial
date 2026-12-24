#!/usr/bin/env python3
"""
Scaffolds a new editorial video project following @conhecimento.agora governance:
  <root>/projeto-<slug>/{assets,audio,preview_frames_guides,scripts}
  <root>/projeto-<slug>/{RESUMO.md,METRICAS.md}
  <root>/final/
"""
import argparse
import datetime
import os
import re


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "novo-tema"


def main():
    ap = argparse.ArgumentParser(description="Inicializa pasta padrão de projeto editorial de vídeo.")
    ap.add_argument("tema", help="Slug ou título do projeto (ex.: gato-mao-aberta).")
    ap.add_argument("--root", default=".", help="Pasta raiz de produção (padrão: diretório atual).")
    ap.add_argument("--formato", choices=["reels", "stories"], default="stories", help="Formato alvo (reels ou stories).")
    args = ap.parse_args()

    slug = slugify(args.tema)
    root = os.path.abspath(args.root)
    proj_dir = os.path.join(root, f"projeto-{slug}")
    final_dir = os.path.join(root, "final")

    for sub in ["assets", "audio", "preview_frames_guides", "scripts"]:
        os.makedirs(os.path.join(proj_dir, sub), exist_ok=True)
    os.makedirs(final_dir, exist_ok=True)

    today = datetime.date.today().isoformat()
    resumo_path = os.path.join(proj_dir, "RESUMO.md")
    if not os.path.exists(resumo_path):
        with open(resumo_path, "w", encoding="utf-8") as f:
            f.write(
                f"# Resumo do Projeto — {args.tema}\n\n"
                f"- **Criado em:** {today}\n"
                f"- **Formato:** Instagram {args.formato.capitalize()} 9:16 (`1080×1920`, `30 fps`)\n"
                f"- **Entrega alvo:** `final/{slug}-{args.formato}-v1.mp4`\n"
                f"- **Status:** Em planejamento\n"
            )

    metricas_path = os.path.join(proj_dir, "METRICAS.md")
    if not os.path.exists(metricas_path):
        with open(metricas_path, "w", encoding="utf-8") as f:
            f.write(
                f"# Métricas — {args.tema}\n\n"
                f"- **Arquivo publicado:** `final/{slug}-{args.formato}-v1.mp4`\n"
                f"- **Formato:** {args.formato.capitalize()}\n"
                f"- **Data da publicação:** YYYY-MM-DD\n\n"
                f"## Resultados (48h / 7d)\n"
                f"- **Alcance total:**\n"
                f"- **Retenção aos 3s (Hook Rate %):**\n"
                f"- **Segundo da maior queda:**\n"
                f"- **Tempo médio assistido (%):**\n"
                f"- **Envios por DM / Respostas na Enquete:**\n"
            )

    print(f"Projeto inicializado em: {proj_dir}")
    print(f"Pasta de entregas em  : {final_dir}")


if __name__ == "__main__":
    main()
