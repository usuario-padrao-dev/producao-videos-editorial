# Briefing de Produção — Vídeo Vertical Editorial (`1080×1920`, 30 fps)

Preencha os campos abaixo para iniciar um novo vídeo seguindo todas as diretrizes do plugin `producao-videos-editorial`.

## 1. Identificação do Projeto
- **Título / Tema:** `<ex.: Por que seu gato ataca a mão em garra?>`
- **Slug da pasta (`projeto-<slug>/`):** `<ex.: gato-mao-garra>`
- **Formato:** `Reels (30–36s, 6 blocos)` | `Stories (45–52s, 5 cenas + Enquete)`
- **Entrega alvo:** `final/<slug>-<formato>-v1.mp4`
- **Modo visual:** `Sem Mascote (Editorial 2D Puro)` | `Com Mascote Articulado / Hero Shot`

## 2. Gancho (*Mute-First*) e Loop
- **Manchete topo (`3–6 palavras`, palavra de impacto destacada):** `<ex.: Por que seu gato ATACA a MÃO EM GARRA?>`
- **Ação já em movimento no Frame 0:** `<descrever o gesto real em camadas separadas>`
- **Loop triplo ativo?** `Sim (TTS entonação ascendente + trilha circular 4/4 + morph visual)` | `Não`
- **Ponte semântica do loop:** `"...<frase final sem ponto final>" → "<início da Cena 1>"`
- **Trial Reels A/B (opcional para Reels):** `<Gancho A vs. Gancho B nos 3s iniciais>`

## 3. Roteiro por Cenas (Narração externa em 3ª pessoa, sem citar `@` ou nomes proibidos)
- **Cena 1 — Gancho:**
  - *Visual (máx. 3 elementos):*
  - *Narração:*
- **Cena 2 — Problema / Contraste:**
  - *Visual:*
  - *Narração:*
- **Cena 3 — Explicação / Mecanismo (+ Momento DM):**
  - *Visual:*
  - *Narração:*
- **Cena 4 — Virada / Ação e Reação (Nuance factual obrigatória):**
  - *Visual (alerta coral `#D95D48`, setas / camera shake):*
  - *Narração:*
- **Cena 5 — Solução / Fechamento + CTA / Enquete:**
  - *Visual (zona limpa `y = 1280..1680` se Stories):*
  - *Opções do Sticker de Enquete (Stories):* `"<Opção A>"` / `"<Opção B>"`
  - *Narração:*

## 4. Áudio, Sons Temáticos e Legendas
- **Motor de voz:** `Gemini 3.8 Flash TTS (Orus)` | `edge-tts (pt-BR-AntonioNeural, +14%, +2Hz)`
- **BPM da trilha:** `128 BPM` (ciclo 4 compassos = `7,50 s`) | `124 BPM`
- **Preset de loudness:** `Padrão auditado (-14 LUFS, TP -1.5, LRA 11)` | `Mobile competitivo (-12.5 LUFS, TP -1.2, LRA 6.5)`
- **Sons diegéticos do tema (ex.: ronronado, sibilo, clique, alarme):** `<listar cenas e momentos>`
- **Palavras de poder (coral `#D95D48` no karaokê):** `<listar palavras>`

## 5. Checklist de Auditoria Obrigatória
- [ ] Assets vetoriais 2D sem texto embutido e sem falhas anatômicas (recorte RGBA limpo via `extract_rgba.py`)
- [ ] Guias de margem segura gerados e inspecionados (`render_guides.py` + capa 3:4 `1080×1440` se Reels)
- [ ] `audit_video.py` aprovado (`DECODE_EXIT=0`, `max_volume ≤ -1.0 dB`)
- [ ] `RESUMO.md`, `STATUS.md` e `REGISTRO.md` atualizados; intermediários preservados até aprovação humana
