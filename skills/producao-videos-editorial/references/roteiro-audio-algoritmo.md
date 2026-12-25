# Roteiro, Algoritmo, Áudio-First e Legenda Cinética

## 1. Arquitetura Narrativa

### A. Reels (30–36 segundos — 6 blocos)

| Tempo | Bloco | Objetivo Prático |
| :--- | :--- | :--- |
| `0–3s` | **1. Gancho** | Tensão imediata + movimento já no **frame 0** + manchete curta (3–5 palavras) legível em <1s **no mudo (*mute-first*)**. Evitar perguntas genéricas (*"Você sabia...?"*). |
| `3–10s` | **2. Problema** | Deixar claro o que está em jogo com frases curtas e zero pausa morta. |
| `10–21s` | **3. Mecanismo + Momento DM** | Contadores visuais, analogia doméstica, escala real e **1 cena altamente compartilhável/printável** (identificação, utilidade condensada ou contraste chocante). |
| `21–25s` | **4. Virada** | Quebra de expectativa + **nuance factual obrigatória** + micro-pausa vocal (180–250ms) + corte seco da trilha (300–500ms) + cor semântica de alerta. |
| `25–30s` | **5. Solução** | Payoff acionável (cartão *"Na prática"*) que justifique salvar ou mandar no DM. |
| `30–36s` | **6. CTA + Loop** | Pergunta direta SIM/NÃO + **loop semântico e musical**: última frase emenda gramaticalmente na primeira sem pausa nem queda de entonação, com a trilha fechando em compasso 4/4. |

### B. Stories Interativo 9:16 (~45–55 segundos — 5 cenas + Enquete)

| Tempo | Cena | Objetivo Prático & Coreografia |
| :--- | :--- | :--- |
| `0–6s` | **1. Gancho Visual** | Elemento-chave entra em destaque com zoom leve + manchete forte no topo seguro destacando a palavra-gatilho. |
| `6–15s` | **2. Contraste Direto** | Cena calma/positiva (recorte + selo verde-menta `#58B897`) contrastada imediatamente com o gatilho (recorte + selo/acento de alerta coral-vermelho). |
| `15–30s` | **3. Explicação Visual** | Dois recortes comparativos lado a lado + tracinhos animados voltando para o sujeito + zoom leve e borda de alerta vermelha piscando; alternância entre analogia natural e gatilho humano. |
| `30–42s` | **4. Ação e Reação** | Cena calma cortando para o gatilho súbito; sinais corporais destacados por setas vetoriais + pico de ação com zoom leve e *camera shake* curto sincronizado a SFX. |
| `42–52s` | **5. Fechamento + Enquete** | Retorno ao clima calmo + pergunta direta de identificação + zona inferior totalmente limpa para o **sticker nativo de Enquete** do Instagram (2 opções curtas). |

## 2. Sinais do Algoritmo & Testes A/B

- **Prioridade de sinais:** (1) Watch Time / Retenção + Replay/Loop → (2) **Sends por DM** (principal motor para não-seguidores) → (3) Likes por alcance.
- **Regras de Marca:** fatos verificados com nuances explícitas; **nunca** citar "Lucas" nem falar `@conhecimento.agora` no final.
- **Testes A/B de Gancho via *Trial Reels*:** como o render é programático, gerar **2 variações dos primeiros 3 segundos** (ex.: Hook A = afirmação de contraste vs. Hook B = número/consequência chocante) e validar em Reels de Teste antes de publicar para a base principal.

## 3. Motores de Voz (TTS) e Sincronia

| Motor | Papel | Prós | Cuidados / Solução |
| :--- | :--- | :--- | :--- |
| **Gemini 3.8 Flash TTS (Orus)** | Flagship (prioritário) | Naturalidade e energia superiores em pt-BR | Evitar player/webview do AI Studio (login isolado, falha de download, 429). **Preferir chamada via API** + alinhamento forçado local (`faster-whisper` ou `stable-ts`) para extrair timestamps palavra-a-palavra exatos para o `timeline.json`. |
| **`edge-tts` (`pt-BR-AntonioNeural` / `pt-BR-FranciscaNeural`)** | Fallback campeão (100% gratuito) | Rápido, `+12%` a `+26%` (`+2Hz` a `+3Hz`), `WordBoundary` exato, custo 0 | Registrar envio de texto ao endpoint Microsoft em `REGISTRO.md`. Evitar velocidade monótona — preservar micro-pausa antes da virada e usar `+18%` a `+26%` em Reels/Shorts ultradinâmicos. |
| **Windows SAPI (`Microsoft Maria`)** | Guia offline apenas | 100% offline | Voz robótica; não usar em entregas finais (`SpeakProgress` em `Rate=2` exigiu escala proporcional). |

## 4. Sound Design em 3 Camadas, Foley Real, Loop Musical e Remux Ágil

1. **Voz limpa, enérgica e com entonação de loop:**
   - Aplicar filtro passa-alta (*high-pass*) em ~85 Hz; no `edge-tts` (`pt-BR-AntonioNeural` ou `pt-BR-FranciscaNeural`), usar `+12%` a `+14%` (editorial/Stories) ou **`+18%` a `+26%`** (Reels/Shorts de ritmo acelerado) com **`+2Hz` a `+3Hz`**.
   - Preservar micro-pausa dramática (180–250ms) exatamente antes da palavra-chave da Virada.
   - **Truque de Loop Semântico Sem Queda de Entonação:** ao sintetizar a última frase (ex.: *"...porque agora você já sabe"*), incluir no texto enviado ao TTS as primeiras palavras da Cena 1 (*"...porque agora você já sabe por que o seu gato"*) e recortar o WAV exatamente no `WordBoundary` final da palavra-ponte (`"sabe"`) com micro-fade de `35 ms`. A voz mantém entonação conectiva ascendente e emenda como uma única frase ao reiniciar no `0:00.0`.
2. **Trilha enérgica + Ducking Real + Silêncio Dramático + Loop Circular 4/4:**
   - **124–128 BPM**, pulsante e ritmada (nunca lenta, baixa demais ou corporativa/sonolenta) — ou trilha instrumental gratuita de domínio público (`archive.org`).
   - **Ducking automático:** envelope guiado pela voz ou FFmpeg `sidechaincompress` + `alimiter=limit=0.84:level=false` mantendo separação limpa de **11 a 15 dB** a favor da locução (`max_volume ≤ -1.0 dB`).
   - **Silêncio de Ouro na Virada:** cortar a trilha por **300–500ms** na quebra de expectativa e retornar no *beat* no payoff.
   - **Loop Musical Amostra-Exato (*Wrap-Around* Circular):** ajustar a duração total do vídeo a um múltiplo exato do ciclo de 4 compassos (ex.: `128 BPM` → `7,50 s` por ciclo → `45,000 s` = 24 compassos), envolver caudas de notas/pads no buffer circular (`idx % N`), omitir fade-in/fade-out nas extremidades e usar um *riser* leve nos 2 últimos tempos puxando o tempo 1.
3. **Foley Acústico Real + SFX de Transição + UI Chimes:**
   - **Regra de Ouro de Foley (líquidos e ações físicas):** nunca sintetizar água enchendo copo/recipiente com ruído branco filtrado (soa como liquidificador). Baixar **gravações acústicas reais CC0/domínio público** no **Wikimedia Commons** (`commons.wikimedia.org`) ou **Internet Archive** (`archive.org`), ouvir o trecho antes de mixar e recortar a curva sonora natural (água subindo de tom, vidro, papel, marcador riscando, gota `bloop`).
   - **Sons diegéticos temáticos:** somar sons orgânicos do próprio assunto (ex.: ronronado a `26 Hz`, chirp/miado curto, sibilo defensivo *hiss*, rosnado de bote) calibrados abaixo da locução.
   - **UI Chimes e transições:** *whooshes* de câmera/órbita (variação de pitch `±4–6%`), cliques de foco/obturador e **sinos/*"plims"* nas viradas e na pergunta final `SIM/NÃO`**.
4. **Iteração Ultrarrápida Só de Áudio (`-c:v copy`):**
   - Quando a imagem já estiver aprovada e o ajuste for apenas de voz, trilha ou SFX, **nunca re-renderizar os quadros de vídeo** — usar `scripts/remux_audio.py` (`ffmpeg -c:v copy`) para gerar a nova versão `vN` em ~2 segundos sem perda de qualidade.
5. **Normalização Final:**
   - **Padrão auditado:** `loudnorm=I=-14:TP=-1.5:LRA=11` (2 passos, média ~`-16.5` a `-17.4 dB`, pico `≤ -1.0 dB`, zero clipping).
   - **Preset Mobile Competitivo (recomendado para teste em Reels):** `loudnorm=I=-12.5:TP=-1.2:LRA=6.5` para manter voz mais consistente e presente em alto-falantes de celular.

## 5. Legenda Karaokê Ritmada, WCAG e Sincronia Exata

- **Sincronia rigorosa (estritamente 1 palavra ativa por vez):** derivada diretamente do `WordBoundary` do `timeline.json`, selecionando sempre **um único índice ativo** e travando o fim de cada clipe/palavra rápida em **`nextWord.start - 0.008s`** (zero sobreposição).
- **Layout limpo e contraste WCAG AA/AAA:** inferior centralizada, **sem caixa preta** (usar halo sutil `#F5F1E6` ou contorno limpo via SVG `paint-order: stroke fill`, nunca `-webkit-text-stroke` em fontes variáveis no Chromium), blocos curtos de **2–3 palavras** (máx. 4 palavras / 2 linhas) e contraste WCAG AA/AAA nos destaques (ex.: `#1D7A5A` com texto `#FFFFFF`, `#58B897` no creme ou `#D95D48` em alertas).
- **Baseline fixa (`anchor="ls"`) + Micro-Bounce Elástico:** posicionar todas as palavras pela linha de base fixa da fonte (acentos `á, é, ç, ã` nunca pulam) e aplicar pulso elástico rápido (`~110 ms`, pré-cacheado em degraus de 2 px) no ataque de cada palavra falada para dar ritmo real acompanhando a cadência vocal.
- **Ênfase semântica e variação cinética:** manter verde-menta (`#58B897`) como destaque padrão, usar coral de alerta (`#D95D48`) exclusivamente em palavras de poder durante cenas de tensão (`ataca`, `garra`, `briga`, `alerta`, `bote`, `fera`), alternar blocos de 2–3 palavras com **1–2 palavras grandes** nos picos de impacto e **ocultar a legenda inferior durante os 1–2 segundos em que a frase principal já estiver desenhada como tipografia cinética dentro da cena** (evita texto duplicado em Reels).
