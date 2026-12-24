#!/usr/bin/env python3
"""
Clean RGBA asset extractor for 2D flat editorial illustrations on solid white backgrounds.
Uses border-connected flood-fill so interior white/cream features (eyes, claws, fur, cards)
stay 100% opaque while outer background becomes smoothly anti-aliased transparent.
"""
import argparse
import os
import numpy as np
from PIL import Image
from scipy import ndimage


def extract_clean_rgba(src_path: str, dst_path: str, threshold: int = 236, pad: int = 10):
    img = Image.open(src_path).convert("RGB")
    arr = np.array(img, dtype=np.float32)
    h, w, _ = arr.shape

    min_c = arr.min(axis=2)
    max_c = arr.max(axis=2)
    near_white = (min_c > threshold) & ((max_c - min_c) < 18)

    border_seed = np.zeros((h, w), dtype=bool)
    border_seed[0, :] = near_white[0, :]
    border_seed[-1, :] = near_white[-1, :]
    border_seed[:, 0] = near_white[:, 0]
    border_seed[:, -1] = near_white[:, -1]

    labeled, _ = ndimage.label(near_white)
    border_labels = np.unique(labeled[border_seed])
    border_labels = border_labels[border_labels > 0]
    bg_mask = np.isin(labeled, border_labels)

    dilated = ndimage.binary_dilation(bg_mask, iterations=2)
    edge_band = dilated & (~bg_mask)

    alpha = np.where(bg_mask, 0.0, 255.0)
    lum = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    edge_alpha = np.clip((252.0 - lum) / 40.0, 0.0, 1.0) * 255.0
    alpha = np.where(edge_band & (lum > 212), np.minimum(alpha, edge_alpha), alpha)

    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[:, :, :3] = np.clip(arr, 0, 255).astype(np.uint8)
    rgba[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)

    ys, xs = np.where(rgba[:, :, 3] > 15)
    if len(ys) == 0:
        raise ValueError(f"Nenhum pixel opaco encontrado em {src_path}")

    y0, y1 = max(0, int(ys.min()) - pad), min(h, int(ys.max()) + pad + 1)
    x0, x1 = max(0, int(xs.min()) - pad), min(w, int(xs.max()) + pad + 1)
    cropped = Image.fromarray(rgba[y0:y1, x0:x1], mode="RGBA")
    os.makedirs(os.path.dirname(os.path.abspath(dst_path)), exist_ok=True)
    cropped.save(dst_path, optimize=True)
    return cropped.size


def main():
    ap = argparse.ArgumentParser(description="Extrai recorte RGBA limpo via flood-fill de fundo branco.")
    ap.add_argument("input", help="Imagem de entrada (.jpg/.png) sobre fundo branco sólido.")
    ap.add_argument("output", help="Arquivo PNG RGBA de saída.")
    ap.add_argument("--threshold", type=int, default=236, help="Limiar de branco do fundo (padrão: 236).")
    ap.add_argument("--pad", type=int, default=10, help="Margem de recorte em pixels (padrão: 10).")
    args = ap.parse_args()

    sz = extract_clean_rgba(args.input, args.output, threshold=args.threshold, pad=args.pad)
    print(f"OK: {args.output} ({sz[0]}x{sz[1]})")


if __name__ == "__main__":
    main()
