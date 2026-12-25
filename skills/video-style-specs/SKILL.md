---
name: video-style-specs
description: Catálogo opcional de 4 estilos visuais alternativos para vídeos verticais (9:16) — Cartoon Cel-Shaded Storytelling, 3D Dramático Cinematográfico, 3D Produto Minimalista e Bancada Maker Cel-Shaded — com câmeras multi-ângulo, paletas hex, texturas offscreen, legendas e Foley acústico real. Use quando o usuário pedir um vídeo fora do padrão creme 2D (@motion_graphic_editorial) inspirado em um desses 4 estilos.
---

# Video Style Specs — 4 Estilos Visuais Alternativos (9:16)

> **Padrão do canal vs. Estilos Alternativos:** o estilo oficial padrão continua sendo `@motion_graphic_editorial` (creme `#F5F1E6`, vetorial 2D limpo). Ative um dos 4 moldes abaixo apenas quando o briefing pedir explicitamente uma dessas linguagens visuais.

---

## Estilo 01 — Cartoon Cel-Shaded Storytelling (Narrativa de Humor)

- **Referência:** 1080×1920 (9:16), 60 fps (ou 24/30 fps otimizado), cortes rápidos a cada 2–4 s.
- **Movimentos e Câmera:** expressividade (*squash & stretch*), mãos na cabeça, planos médios alternando com contra-plongée, plongée leve e *push-in* suave no fechamento; cortes secos rítmicos e virada dia → noite.
- **Paleta:** Terracota `#C85A32`/`#A84422`, Amarelo Ouro `#F5C52C`/`#FFD84D`, Roxo `#6A4B9E`/`#8B6BB8`, Azul `#4B86B4`/`#6D9CD6`/`#1F2B44`, Verde `#4E9A51`/`#5BB59E`, Neutros `#E5D2B5`/`#F5F5F5`/`#1A1A1A`.
- **Detalhes:** 3D estilizado com *cel-shading* + *outline* preto uniforme + FX 2D sobrepostos (gotas, *sparkles*, confetes, chuva) e personificação de objetos.
- **Legenda:** terço inferior (~70–75%), bold geométrica, 2–4 palavras, base branca (`#FFFFFF`) com contorno preto limpo e destaque amarelo-ouro (`#F5C52C`) sem caixa de fundo.

---

## Estilo 02 — 3D Dramático / Parábola Cinematográfica

- **Referência:** 1080×1920 (9:16), **24 fps** cinematográfico.
- **Movimentos e Câmera:** *dollies* suaves, *close-ups* extremos, plano zenital (*top-down*), *low-angle* heroico/opressivo, profundidade de campo (DoF) forte, *whip/blur*, raio-X translúcido e *match-cut* com *bokeh*.
- **Paleta em 3 Atos:**
  - *Ato 1 (Frio):* `#0A192F`, aurora `#15D496`/`#0D7A61`, neve `#A8B5C4` + acento dramático vermelho `#B31217`/`#E01E24`.
  - *Ato 2 (Alvorada/Fogo):* `#E8B7A6`, `#9D8CA1`, dourado `#D4A438`, fogo `#FFCA6A`.
  - *Ato 3 (Alegoria):* mármore `#DFCBB8`, azul-marinho `#182A52`, ouro `#F2C94C`.
- **Legenda:** **1 palavra por vez**, branca (`#FFFFFF`) com contorno preto sólido (sem caixa) + títulos 3D metálicos dourados integrados ao espaço.

---

## Estilo 03 — 3D Produto / Motion Graphics Minimalista

- **Referência:** 9:16, 30 fps, ciclos simétricos exatos de **4 segundos**:
  - `0.0–1.5 s`: entrada do produto + rotação 3D + encaixe magnético.
  - `1.5–2.0 s`: *morph/burst* radial para nuvem de objetos.
  - `2.0–3.5 s`: flutuação *zero-gravity* com *parallax*.
  - `3.5–4.0 s`: convergência suave para o próximo ciclo.
- **Paletas Monocromáticas:** Fitness (`#F27D26`, `#EFE4D6`, `#4A3528`), Viagem/Tech (`#1E2B6C`, `#7B8CDE`, `#D9DDF2`), Lifestyle/Pet (`#F2A2C0`, `#E0E4E8`, `#F5EAF0`).
- **Acabamento:** PBR *hyper-clean* com iluminação *softbox* (sem contornos pretos), elemento linear contínuo conectando objetos e *bokeh* de estúdio. Sem legendas de fala (apenas tipografia diegética na UI).

---

## Estilo 04 — Bancada Maker Cel-Shaded (Invenção / Experimento Passo a Passo)

- **Referência de molde:** 1080×1920 (9:16), **24 fps**, 35–40 s em loop. *(Importar apenas o molde visual/narrativo; nunca copiar tema, cena ou áudio.)*
- **Câmera Multi-Ângulo Obrigatória:**
  1. **Gancho visual em movimento (`0–2 s`):** contradição visual imediata + virada até os `5 s`.
  2. **Órbita 3/4 com paralaxe:** revela espessura/facetas e separação real entre planos.
  3. **Macro *punch-in* e perfil lateral macro:** gota na lente, menisco subindo, tensão superficial de lado.
  4. **Corte superior 100% *overhead*:** vista de cima sobre a base de corte verde-petróleo quadriculada para diagramas/desenhos.
  5. **Cone óptico + *focus rack* real:** feixe translúcido conectando a lente ao visor com `blur` sincronizado 1:1 até travar o foco.
- **Paleta:** parede azul-céu `#B8DCE6`/`#9EC8D6`, mesa de madeira ocre `#E3AF70` (veios `#C89152`), base de corte verde-petróleo `#2E8A82`, tinta `#1C2024`, vidro/água `#7BD4F2`, destaques `#FFE885` / `#7BF2C6` / `#D95D48`.
- **Performance Offscreen (Chromium/HyperFrames):** pré-renderizar texturas microscópicas/orgânicas uma única vez em `<canvas>` offscreen no boot e desenhar em 1 chamada `ctx.drawImage()` (evita `ctx.filter = "blur()"` por path; ganho de até 60×).
- **Legenda e Capa:** legenda mínima sem caixa (branco `#FFFFFF` com contorno escuro limpo, destaque `#FFE885`, nunca `-webkit-text-stroke` em fontes variáveis), capa 3:4 com banner **100% opaco (`alpha = 255`)**.

---

## Síntese Comparativa Rápida

| Aspecto | 01 Cartoon Storytelling | 02 3D Dramático | 03 3D Produto Minimal | 04 Bancada Maker |
| :--- | :--- | :--- | :--- | :--- |
| **Ritmo / FPS** | Rápido (30–60 fps, cortes 2–4 s) | Cinematográfico (24 fps) | Simétrico (30 fps, ciclos 4 s) | Dinâmico (24 fps, 35–40 s, loop) |
| **Acabamento** | Cel-shading + outline + FX 2D | 3D dramático + DoF + partículas | PBR *softbox* + *zero-gravity* | Bancada 2.5D/3D + multi-ângulo |
| **Legendas** | 2–4 palavras, branca + amarelo | 1 palavra/vez + títulos 3D ouro | Nenhuma (só UI diegética) | Mínima sem caixa + destaque `#FFE885` |
| **Transições** | Cortes secos + dia/noite | Raio-X, fogo, *match-cut* | *Morph/burst* radial | Órbita 3/4, macro, *overhead*, cone óptico |
