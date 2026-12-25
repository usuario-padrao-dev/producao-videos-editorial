---
name: producao-videos-editorial
description: Diretrizes completas de produção de vídeos curtos (Reels e Stories) no estilo motion graphic editorial para o perfil @conhecimento.agora. Use sempre que o usuário pedir para planejar, roteirizar, gerar áudio/legendas, renderizar, auditar ou otimizar vídeos verticais (1080x1920), capas 3:4, assets de IA ou métricas de retenção para o canal.
---
# Produção de Vídeos — Motion Graphic Editorial (`@conhecimento.agora`)

Runbook consolidado com todas as regras validadas em produção mais os upgrades profissionais de retenção, motion design, sound design, IA híbrida e telemetria.

> **Referências detalhadas (carregue sob demanda quando precisar de receitas, templates ou specs completos):**
> - Estética, rigging, curvas de motion e IA híbrida: [references/estetica-e-motion.md](./references/estetica-e-motion.md)
> - Roteiro, algoritmo, TTS via API/fallback, sound design e legendas: [references/roteiro-audio-algoritmo.md](./references/roteiro-audio-algoritmo.md)
> - Margens seguras, auditoria FFmpeg, governança e métricas pós-publicação: [references/auditoria-metricas-governanca.md](./references/auditoria-metricas-governanca.md)
>
> **Scripts e templates empacotados neste plugin (`v1.2.0`):**
> - Template de briefing: [templates/BRIEFING.md](../../templates/BRIEFING.md)
> - Inicializar projeto: [init_project.py](../../scripts/init_project.py)
> - Narração pt-BR + `timeline.json` em loop 4/4: [generate_tts_loop.py](../../scripts/generate_tts_loop.py)
> - Trilha 124–128 BPM circular + ducking + `loudnorm`: [build_audio_bed.py](../../scripts/build_audio_bed.py)
> - Remux ágil só de áudio (`-c:v copy` + auditoria): [remux_audio.py](../../scripts/remux_audio.py)
> - Recorte RGBA limpo via *flood-fill*: [extract_rgba.py](../../scripts/extract_rgba.py)
> - Guias de margem segura (Reels/Stories + capa 3:4): [render_guides.py](../../scripts/render_guides.py)
> - Auditoria obrigatória (ffprobe + `DECODE_EXIT` + `volumedetect`): [audit_video.py](../../scripts/audit_video.py)
> - Estilos visuais alternativos sob demanda: [video-style-specs](../video-style-specs/SKILL.md)

---

## Regras Inegociáveis (Zero Exceções)

1. **Identidade e Marca:**
   - Estilo oficial `@motion_graphic_editorial`: paleta `#33373B` (grafite), `#F5F1E6` (creme editorial), `#FFFFFF` (cartões/realces), `#58B897` (verde-menta/selo positivo/palavra falada no karaokê), `#C8D3DC` (sombra sutis em bloco) + **1 cor semântica de alerta/virada** (coral/vermelho discreto `#D95D48` ou âmbar `#E09F3E`) reservada **somente** a momentos de alerta, clímax ou tensão.
   - **Máximo de 3 elementos por cena.** Nunca usar fundo escuro vazio, degradês pesados, 3D realista, texturas fotográficas, texto gerado dentro de imagem de IA ou PNG estático pulando na tela.
   - **Modo Temático Sem Mascote (Editorial Puro):** quando o briefing indicar *sem mascote*, **proibir estritamente** o personagem de jaleco; todas as cenas devem usar apenas ilustrações vetoriais 2D limpas do próprio tema (mãos, anatomia/animais, silhuetas/recortes minimalistas, setas vetoriais, tracinhos animados e selos).
   - **Narração sempre externa em 3ª pessoa** (sem lip-sync e sem personagem falando em 1ª pessoa).
   - **PROIBIDO** usar o nome "Lucas" no perfil/vídeo ou falar `@conhecimento.agora` no final do vídeo.
   - **Rigor factual:** sempre explicitar nuances (ex.: *"ainda não aprovado em humanos"*, *"é projeção, não certeza"*).
2. **Governança e Segurança:**
   - **1 conversa = 1 projeto = 1 pasta dedicada (`projeto-<tema>/`).** Quando estiver na máquina local (`C:\Users\samsung\producao-lucas\`), ler obrigatoriamente `instrucoes/` (`IDENTIDADE.md`, `INSTRUCOES-ANTIGRAVITY.md`, `ESTILO-MOTION-GRAPHIC-EDITORIAL.md`), `STATUS.md` e `REGISTRO.md` antes de começar. Em ambientes remotos sem a pasta Windows montada, espelhar a mesma estrutura na raiz do workspace e informar o caminho equivalente.
   - **Nunca sobrescrever entregas em `final/`** — manter `v1`, `v2`, `v3`, `v4` lado a lado (`final/<tema>-<formato>-v1.mp4`).
   - **Registrar tudo em `projeto-<tema>/RESUMO.md`, `STATUS.md` e `REGISTRO.md`** (arquivos lidos/criados, pacotes, sites, downloads, créditos gastos e serviços de nuvem envolvidos).
   - **Não limpar intermediários antes da aprovação humana** e **nunca publicar sem aprovação explícita no arquivo exato**.

---

## Fluxo Padrão de Produção (Passo a Passo)

### 1. Inicialização do Projeto
- Criar pasta dedicada `projeto-<tema>/` com subpastas `assets/`, `audio/`, `preview_frames_guides/`, além de `final/` na raiz do projeto, `projeto-<tema>/RESUMO.md` e atualização contínua de `STATUS.md` e `REGISTRO.md`.
- Para vídeo gravado bruto, exigir corte-base humano/visual antes de automatizar motion, SFX e legendas (nunca rodar corte automático cego em takes longos com cenários mistos).

### 2. Roteiro por Formato (Reels 30–36s ou Stories ~45–55s)

**A. Reels Orientado a Retenção e Envios por DM (30–36s — 6 blocos):**
1. **`0–3s` Gancho (*Mute-First*):** tensão visual/contraste imediato já em movimento no frame 0 + manchete curta (3–5 palavras) entendível em <1s sem som. Evitar perguntas genéricas cansadas.
2. **`3–10s` Problema:** o que está em jogo, frases curtas, zero pausa morta.
3. **`10–21s` Mecanismo + "Momento DM":** contadores visuais, analogia doméstica, escala real e ao menos 1 cena altamente compartilhável/printável.
4. **`21–25s` Virada:** quebra de expectativa + nuance factual obrigatória + **micro-pausa vocal (180–250ms) e corte seco da trilha (300–500ms)** + cor semântica de alerta.
5. **`25–30s` Solução ("Na prática"):** payoff acionável para salvar ou encaminhar por DM.
6. **`30–36s` CTA + Loop Semântico/Sonoro:** pergunta direta SIM/NÃO + última frase e batida musical emendando sem pausa no frame 1.

**B. Stories Interativo 9:16 (~45–52s — 5 cenas + Enquete + Loop Fluido):**
1. **Cena 1 — Gancho Visual Direto (`~0–4s`):** evitar perguntas genéricas (*"Você sabe..."*, *"Já parou pra pensar..."*); abrir já no frame 0 em movimento com ação/gesto específico real (ex.: mão em garra pairando acima da cabeça) + corte seco para o detalhe-chave + manchete *mute-first* com palavra de ação em destaque.
2. **Cena 2 — Contraste Direto (`~4–15s`):** estado calmo/positivo (selo verde-menta `#58B897`) contrastado com o gatilho real em ação (selo/acento coral-vermelho).
3. **Cena 3 — Explicação Visual Comparativa (`~15–28s`):** 2 recortes lado a lado (analogia direta com símbolo vetorial puro `=`), **tracinhos/conectores vetoriais animados** ligando os recortes ao sujeito, zoom leve + **borda de alerta vermelha piscando**, alternando causa natural e gatilho cotidiano.
4. **Cena 4 — Ação e Reação (`~28–38s`):** corte de cena calma para o gatilho súbito (cartões separados sem sobrepor anotações), **setas vetoriais de anotação** desobstruídas destacando sinais corporais/técnicos e pico de ação com **zoom leve + *camera shake* curto (120–220ms)**.
5. **Cena 5 — Fechamento Calmo + Enquete + Ponte de Loop (`~38–45s`):** retorno ao clima calmo, CTA curto apontando para a **área inferior limpa reservada ao sticker nativo de Enquete** e, no último `~1,0 s`, **ponte de loop tripla** (frase conectiva com entonação ascendente + compasso musical 4/4 + *morph* visual direto para o estado exato do frame 0).

*(Opcional de alto retorno para Reels: gerar 2 variações dos primeiros 3 segundos para testar em **Trial Reels** do Instagram.)*

### 3. Produção *Audio-First* (`timeline.json` comanda tudo)
- **Locução:**
  - *Flagship:* **Gemini 3.8 Flash TTS (Orus)** (preferir via API + alinhamento forçado local com `faster-whisper`/`stable-ts` para timestamps exatos sem depender da webview).
  - *Fallback campeão:* **`edge-tts` (`pt-BR-AntonioNeural`, `+12%` a `+14%`, `+2Hz` para maior energia)** com `WordBoundary` palavra a palavra e custo zero (registrar envio do texto à Microsoft em `REGISTRO.md`). Para **loop semântico perfeito**, sintetizar a frase final com as primeiras palavras da Cena 1 como continuação e cortar no `WordBoundary` da palavra-ponte (+ micro-fade `35ms`) para preservar a entonação conectiva ascendente.
- **Trilha & Sound Design:**
  - Trilha pulsante `124–128 BPM` (nunca lenta/corporativa) com **ducking automático de 11–15 dB** guiado pela voz e **corte total de 300–500ms na virada**. Para **loop musical sem emenda**, quantizar a duração total para múltiplo exato de 4 compassos (ex.: `45,000 s` = 24 compassos em `128 BPM`) usando *wrap-around* circular sem fade-in/fade-out nas extremidades + *riser* leve nos 2 últimos tempos.
  - SFX de UI sincronizados ao `timeline.json` (com variação de pitch `±4–6%`) + **camada de sons diegéticos/temáticos** do próprio assunto (ex.: ronronado, miado curto, sibilo defensivo, rosnado de bote) em momentos-chave, sem mascarar a voz.
- **Normalização:**
  - Padrão auditado: `loudnorm=I=-14:TP=-1.5:LRA=11` (zero clipping).
  - Preset mobile competitivo (testar para maior presença em smartphone): `I=-12` a `-13`, `LRA=6–7`, `TP=-1.0` a `-1.5` + HPF ~85 Hz na voz.

### 4. Visual, Assets e Motion Craft
- **Economia de créditos e fidelidade ao gesto:** gerar assets/keyframes com gerador de imagens integrado/local a partir de **folha de referência travada (*Style/Character Sheet*)** (0 créditos Flow) e usar navegador em modelo leve (`flash_lite`). Rejeitar imediatamente inconsistências anatômicas, texto dentro da imagem ou poses genéricas que não representem o gesto real do roteiro — separar camadas independentes (ex.: mão superior + sujeito olhando pra cima) para animar ações com movimento real.
- **Personagens:** usar mascote só quando o briefing pedir; quando usar, exigir rig articulado real ou 1 micro-clipe IA "Hero Shot" (2–3s). No **Modo Sem Mascote**, manter 100% do foco em ilustrações vetoriais 2D limpas do tema.
- **Acabamento de estúdio, vetores puros e gramática editorial:** aplicar curvas de *spring/overshoot* (4–8%), *stagger* de 2–4 frames nas sombras/elementos, textura sutil de papel/grão (3–5% opacidade em 8–12 fps), padrões editoriais validados (recortes comparativos, tracinhos animados, borda de alerta piscante, setas vetoriais, ondas sonoras sutis e *camera shake* curto) e **desenhar símbolos (`=`, ✓, `!`, setas) como vetores puros** (nunca depender de glifos especiais na fonte que possam virar `[]`).

### 5. Margens Seguras (`1080×1920`), Legenda Karaokê Ritmada e Render Paralelo
- **Reels (`1080×1920`):** topo livre `≥ 269 px` (`y ≥ 286–288 px`); base da legenda acima de `y = 1520 px` (`y_bottom ≤ 1508 px`); laterais `≥ 110 px` (`x = 110..970 px`); coluna direita de botões (`y ≥ 1150`) livre (`x ≤ 890 px`).
- **Capa Reels 3:4:** entregar `1080×1920` com conteúdo centralizado em `y = 240..1680` + recorte conferido `1080×1440`.
- **Stories (`1080×1920`):** topo livre `≥ 269 px`, laterais `≥ 110 px`, legenda karaokê acima da área de resposta/UI do Stories (`y_bottom ≤ 1660 px` nas cenas 1–4), e na **cena final** deixar faixa inferior limpa (`y = 1280..1680 px`) dedicada exclusivamente ao sticker nativo de Enquete (posicionando a legenda acima da zona do sticker durante a leitura da CTA).
- **Legenda karaokê ritmada:** inferior centralizada, sem caixa preta, blocos curtos (2–3 palavras, máx. 4 / 2 linhas), **estritamente 1 palavra ativa por vez** (sem sobreposição de janelas), **alinhamento por linha de base fixa (`anchor="ls"`)** com **micro-bounce elástico (`~110 ms`)** no ataque de cada palavra falada, verde-menta (`#58B897`) como padrão e coral de impacto (`#D95D48`) em palavras de poder durante alertas.
- **Performance:** render Python paralelo (`ProcessPoolExecutor`, 4 workers) + cache de sombras/grid/tamanhos de fonte.

### 6. Auditoria Obrigatória Antes da Entrega
Nunca entregar um vídeo final sem validar os **3 portões**:
1. **Inspeção visual de guias:** gerar `preview_frames_guides/` simulando a UI do Reels/Stories (incluindo caixa simulada do sticker de Enquete e, quando houver loop, o quadro final de ponte visual) e conferir cada cena visualmente (checando ausência de glifos `[]`, sobreposição de setas/cartões e folga de traços/ondas sobre silhuetas).
2. **Decodificação integral (`DECODE_EXIT=0`):**
   ```bash
   ffmpeg -v error -i final/video_vX.mp4 -f null -
   ```
3. **Auditoria de áudio (`volumedetect`):**
   ```bash
   ffmpeg -i final/video_vX.mp4 -af volumedetect -f null -
   ```
   Confirmar zero clipping (`max_volume ≤ -1.0 dB`) e separação limpa voz × trilha.

### 7. Entrega, Documentação e Ciclo Contínuo de Métricas
- Gerar `projeto-<tema>/RESUMO.md` e atualizar `STATUS.md` e `REGISTRO.md`.
- Manter todos os intermediários intactos até a aprovação explícita do usuário.
- Após publicação (48h–7d), registrar em `METRICAS.md` (Retenção 3s, segundo de maior queda, % médio assistido e Envios/Alcance ou votos na Enquete) e atualizar as instruções com o aprendizado validado.