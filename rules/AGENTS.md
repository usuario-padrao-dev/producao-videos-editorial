---
description: Regras inegociáveis de identidade visual, narração, governança e auditoria do plugin Produção Vídeos Editorial (@conhecimento.agora).
---

# Regras Editoriais Obrigatórias (`@motion_graphic_editorial`)

Estas diretrizes aplicam-se sempre que o plugin `producao-videos-editorial` estiver ativo em projetos de vídeo vertical (`1080×1920`).

## 1. Identidade Visual e Estética
- **Paleta oficial:** grafite escuro `#33373B` (contornos uniformes e tipografia), creme editorial `#F5F1E6` (fundo claro), branco puro `#FFFFFF` (cartões/realces), verde-menta `#58B897` (selo positivo e palavra falada no karaokê), cinza-azulado `#C8D3DC` (sombras sutis em bloco com *stagger* de 2 frames) e **1 cor semântica de alerta** (`#D95D48` coral/terracota ou `#E09F3E` âmbar) restrita a momentos de clímax/alerta.
- **Limpeza editorial:** máximo de **3 elementos visuais por cena**. Proibido fundo escuro vazio, degradês pesados, 3D realista, texturas fotográficas, texto gerado dentro de imagem de IA e PNG estático pulando na tela.
- **Modo Temático Sem Mascote:** quando o briefing pedir *sem mascote*, proibir estritamente o personagem de jaleco e usar apenas ilustrações vetoriais 2D limpas do tema (mãos, anatomia/animais, recortes, setas, tracinhos animados e selos).
- **Símbolos sempre em vetor puro:** desenhar `=`, `✓`, `!` e setas por geometria em código (nunca depender de glifos especiais na fonte que possam renderizar como `[]`).

## 2. Narração, Marca e Rigor Factual
- **Narração sempre externa em 3ª pessoa** (sem lip-sync e sem personagem falando em 1ª pessoa).
- **PROIBIDO** usar o nome `"Lucas"` no perfil/vídeo ou citar `@conhecimento.agora` no final do vídeo.
- **Rigor factual:** explicitar sempre nuances científicas/factuais (*"ainda não aprovado em humanos"*, *"é projeção, não certeza"*).

## 3. Governança, Versionamento e Aprovação
- **1 conversa = 1 projeto = 1 pasta dedicada (`projeto-<tema>/`).** Na máquina local Windows (`C:\Users\samsung\producao-lucas\`), ler `instrucoes/`, `STATUS.md` e `REGISTRO.md` antes de iniciar.
- **Nunca sobrescrever entregas em `final/`:** manter versões `v1`, `v2`, `v3` lado a lado (`final/<tema>-<formato>-vN.mp4`).
- **Auditoria obrigatória antes de entregar:** validar (1) frames em `preview_frames_guides/` com guias de UI do Reels/Stories, (2) decodificação integral `DECODE_EXIT=0` e (3) níveis de áudio `volumedetect` (`max_volume ≤ -1.0 dB`, zero clipping).
- **Documentação contínua:** gerar `projeto-<tema>/RESUMO.md` e atualizar `STATUS.md` e `REGISTRO.md` (arquivos, pacotes, nuvens, downloads e créditos gastos).
- **Preservação e aprovação humana:** nunca apagar arquivos intermediários nem publicar qualquer vídeo sem aprovação explícita no arquivo exato.
