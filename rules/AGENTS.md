---
description: Regras inegociáveis de autonomia gratuita, estética editorial, câmera multi-ângulo, Foley real, tipografia limpa, governança e auditoria do plugin Produção Vídeos Editorial.
---

# Regras Editoriais Obrigatórias (`producao-videos-editorial`)

Estas diretrizes aplicam-se sempre que o plugin `producao-videos-editorial` estiver ativo em projetos de vídeo vertical (`1080×1920`).

## 1. Autonomia e Ferramentas Gratuitas (Zero Dependência Paga)
- **Nunca** exigir chaves de API pessoais pagas (`GEMINI_API_KEY`, Kling pago, HyperFrames Pro pago) nem travar scripts em serviços pagos de terceiros.
- Priorizar ferramentas gratuitas, abertas ou nativas do ambiente: **Wikimedia Commons** (`commons.wikimedia.org`), **Internet Archive** (`archive.org`), **`edge-tts`** (narração neural pt-BR com `WordBoundary`), gerador nativo de imagens, Python/Canvas/SVG/HyperFrames + FFmpeg locais e, quando disponível na conta do usuário, Google Flow via webview interno.

## 2. Identidade Visual, Câmera Multi-Ângulo e Performance
- **Estilo assinatura (`@motion_graphic_editorial`):** grafite `#33373B`, creme `#F5F1E6`, branco `#FFFFFF`, verde-menta `#58B897`, sombra em bloco `#C8D3DC` (*stagger* de 2 frames) + **1 cor semântica de alerta** (`#D95D48` coral ou `#E09F3E` âmbar) restrita ao clímax/tensão. *(Estilos alternativos só quando solicitados via skill `video-style-specs`.)*
- **Limpeza editorial anti-genérica:** máximo de **3 elementos visuais por cena**. Proibido slideshow estático (só zoom/pan), fundo escuro vazio, degradês pesados, 3D com primitivas toscas, texto dentro de imagem de IA e PNG estático pulando.
- **Modo Temático Sem Mascote:** quando o briefing pedir *sem mascote*, proibir estritamente o personagem de jaleco e usar apenas ilustrações vetoriais 2D limpas do tema.
- **Câmera multi-ângulo:** evitar plano frontal fixo o vídeo inteiro — alternar ângulos conforme a ação (órbita 3/4 com paralaxe, *punch-in* macro, perfil lateral macro, *overhead* 100% e cone óptico com `blur` sincronizado em ampliações).
- **Performance no Chromium/HyperFrames:** nunca aplicar `ctx.filter = "blur()"` em centenas de primitivas por frame; pré-renderizar texturas orgânicas/microscópicas uma única vez em `<canvas>` offscreen e desenhar com `ctx.drawImage()` em 1 passo.
- **Símbolos sempre em vetor puro:** desenhar `=`, `✓`, `!`, `X` e setas por geometria em código (nunca depender de glifos especiais na fonte que possam virar `[]`).

## 3. Narração, Foley Real, Remux Ágil e Rigor Factual
- **Narração externa em 3ª pessoa** (sem lip-sync e sem 1ª pessoa); energia alta (`edge-tts` `+12%` a `+26%`, `+2Hz` a `+3Hz`, `pt-BR-AntonioNeural` ou `pt-BR-FranciscaNeural`).
- **PROIBIDO** usar o nome `"Lucas"` no perfil/vídeo ou citar `@conhecimento.agora` no final do vídeo.
- **Foley acústico real para líquidos e ações físicas:** nunca sintetizar água enchendo recipiente com ruído branco filtrado (soa artificial/"liquidificador"). Baixar gravação real CC0 (Wikimedia Commons / `archive.org`), ouvir antes de mixar e somar trilha com ducking (`sidechaincompress` + `alimiter` / `loudnorm`) + UI Chimes (*whooshes*, cliques de foco, sinos/*"plims"*).
- **Iteração ágil só de áudio:** com o vídeo aprovado, ajustar apenas o som usando remux sem perda (`ffmpeg -c:v copy` via `scripts/remux_audio.py`) salvando nova versão `vN` em segundos.
- **Rigor factual:** explicitar sempre nuances científicas/factuais (*"ainda não aprovado em humanos"*, *"não substitui diagnóstico/microscópio de laboratório"*).

## 4. Tipografia Limpa, Legendas Sincronizadas e Capas Opacas
- **Bug do Chromium:** nunca usar `-webkit-text-stroke` em fontes variáveis (gera traços internos cruzados em `4`, `A`, `R`, `M`, `H`). Usar SVG `paint-order: stroke fill` + fonte estática (`Archivo Black`) ou `text-shadow` multi-direcional limpo, com contraste **WCAG AA/AAA**.
- **Sincronia exata:** usar timestamps `WordBoundary` (nunca no chute), estritamente 1 palavra ativa por vez com folga mínima `nextWord.start - 0.008s` e linha de base fixa (`anchor="ls"`).
- **Capas 3:4 limpas:** inspecionar visualmente toda capa; ao aplicar banner sobre frame do vídeo, usar fundo **100% opaco (`alpha = 255`)** dentro da grade `1080×1440`, sem vazamento de legenda por trás.

## 5. Governança, Navegador Interno e Aprovação
- **1 conversa = 1 projeto = 1 pasta dedicada (`projeto-<tema>/`).** Na máquina local Windows (`C:\Users\samsung\producao-lucas\`), ler `instrucoes/`, `STATUS.md` e `REGISTRO.md` antes de iniciar.
- **Nunca sobrescrever entregas em `final/`** (`v1`, `v2`, `v3` preservadas lado a lado) e **nunca limpar intermediários nem publicar** sem aprovação humana explícita no arquivo exato.
- **Auditoria obrigatória antes de entregar:** guias visuais (`preview_frames_guides/`), `DECODE_EXIT=0` e `volumedetect` (`max_volume ≤ -1.0 dB`), além de atualizar `RESUMO.md`, `STATUS.md` e `REGISTRO.md`.
- **Navegador interno e progresso:** ao receber `/browser`, usar o webview integrado do subagente `browser` (sem redirecionar para Chrome DevTools MCP local); em renders longos, reportar o percentual/frame real exato.
