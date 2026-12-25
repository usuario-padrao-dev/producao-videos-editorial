# Estética, Personagens, Motion Craft e IA Híbrida

## 1. Paleta Oficial (`@motion_graphic_editorial`)

| Papel | Hex | Uso |
| :--- | :--- | :--- |
| Grafite escuro | `#33373B` | Contornos uniformes, tipografia principal e títulos |
| Creme editorial | `#F5F1E6` | Fundo claro limpo (identidade de marca contra o fundo escuro genérico) |
| Branco puro | `#FFFFFF` | Cartões, selos internos e áreas de realce |
| Verde-menta | `#58B897` | Assinatura de marca, palavra falada na legenda karaokê, foco e solução |
| Cinza-azulado | `#C8D3DC` | Sombras sutis em bloco e profundidade 2.5D |
| **Acento de clímax (upgrade)** | `#D95D48` (terracota) ou `#E09F3E` (âmbar) | **Uso exclusivo na Virada / alerta / erro crítico** para gerar contraste emocional com o verde-menta |

## 2. Regras de Composição

- **Máximo de 3 elementos visuais por cena.** Clareza editorial vence poluição.
- Usar **selo colorido** de etapa/data/empresa e cartão **"Na prática"** quando couber.
- **Evitar sempre:** fundo escuro vazio, degradês pesados, estética infantil/robô fofo, texto gerado dentro de imagem de IA, expressões de espanto exagerado e boca aberta repetitiva.

## 3. Personagens, Mascote e Assets de IA

- **Modo Temático Sem Mascote (Editorial Puro):** quando o briefing especificar *sem mascote*, **não usar** o personagem de jaleco em nenhuma cena. Construir todas as cenas com ilustrações vetoriais 2D limpas do tema (mãos, patas/anatomia, silhuetas/recortes minimalistas, setas vetoriais, tracinhos animados e selos).
- **Uso seletivo do mascote:** nem todo vídeo precisa do mascote de jaleco — temas específicos funcionam melhor com elementos visuais próprios do assunto.
- **Zero PNG estático pulando:** mesmo uma imagem 3D de alta qualidade vira artificial se apenas quicar na tela (lição da v1/v2 de *A Falha em Cadeia*).
- **Articulação real obrigatória quando houver personagem:**
  - Rig vetorial articulado 2D (pernas, braços, piscada, rabo) com interação real na cena (apontar, puxar/clicar elementos, piscar + joinha no encerramento); **ou**
  - Vídeo 3D nativo curto (Flow/Veo).
- **Narração sempre externa em 3ª pessoa:** nunca colocar personagem falando em 1ª pessoa nem tentar lip-sync.
- **Folha de Referência (*Style/Character Sheet*):** antes de gerar múltiplas cenas de um personagem ou objeto (ex.: gato minimalista, mão humana aberta/fechada, pata com garras), travar 1 folha de referência fixa e reutilizá-la em todas as gerações. Rejeitar imediatamente inconsistências anatômicas (pata/dedo extra, manchas sumindo, dentes mudando, texto embutido).
- **Não improvisar formas orgânicas em código:** mãos, animais e objetos complexos devem vir de assets limpos gerados por referência visual, nunca de primitivas geométricas toscas.
- **Biblioteca reutilizável (`assets-base/`):** manter ícones, mãos, selos, gráficos e expressões aprovados em pasta compartilhada para acelerar novos vídeos e reforçar consistência do canal.

## 4. Estratégia Híbrida de IA ("Hero Shot")

- **Economia de créditos:** priorizar gerador de imagens local/integrado (0 créditos Flow) para ilustrações e keyframes.
- **Uso cirúrgico de vídeo IA (Flow/Veo):** reservar para **1 único micro-clipe "Hero Shot" de 2–3 segundos** posicionado no **Gancho** ou na **Virada**, gerado por *image-to-video* a partir do seu próprio keyframe na paleta editorial. O restante (85–90% do vídeo) permanece em motion editorial 2D limpo.

## 5. Acabamento de Estúdio e Gramática Editorial

Para tirar a sensação de "slide animado em código" no Python (`Pillow + numpy + FFmpeg`):

1. **Curvas com física (*Easing & Overshoot*):**
   - Evitar interpolação linear. Usar *ease-out* exponencial ou mola (*spring*) com **overshoot de 4% a 8%** na entrada de cartões, contadores e selos.
   - Aplicar leve antecipação (*anticipation*) antes de saídas rápidas.
2. **Movimento secundário (*Stagger*):**
   - Atrasar a sombra em bloco (`#C8D3DC`) em **2 frames** em relação ao cartão (`#FFFFFF`) e o conteúdo interno (ícone/texto) em **3–4 frames**.
3. **Textura Editorial Orgânica:**
   - Sobrepor uma camada de **grão/textura de papel sutil (3%–5% de opacidade)** alternando entre 3–4 frames pré-cacheados em **8–12 fps** (*boil* editorial sutil).
4. **Transições Motivadas (*Match-Cuts*):**
   - Manter o ritmo base de cortes secos a cada 2–4s, mas inserir **1 ou 2 transições contínuas (*match-cut*, zoom-through ou morph de forma)** nos pontos de mudança de bloco para evitar fadiga visual.
5. **Receitas Coreográficas Editoriais (Reutilizáveis):**
   - **Fidelidade ao Gesto Real em Camadas Separadas:** quando o tema depender de uma pose ou interação espacial específica (ex.: mão em garra meio aberta pairando acima da cabeça fazendo "pantim" + sujeito olhando para cima), nunca usar uma pose genérica; gerar os elementos em camadas separadas (RGBA por *flood-fill* preservando detalhes brancos internos) e animar oscilação, inclinação e arcos de movimento reais, cortando em seguida para o close do gesto-chave.
   - **Contraste em Recortes Lado a Lado:** dois cartões brancos (`#FFFFFF`) com contorno grafite (`#33373B`), sombra em bloco (`#C8D3DC`) e selo semântico (`#58B897` positivo vs. `#D95D48` alerta) para analogias imediatas.
   - **Tracinhos/Conectores Vetoriais Animados:** curvas ou linhas tracejadas com *dash-offset* animado fluindo dos recortes até o sujeito principal para explicar causa → reação sem precisar de blocos longos de texto.
   - **Borda de Alerta Piscante:** moldura ou contorno coral-vermelho discreto pulsando em frequência controlada (3–5 Hz, opacidade modulada) apenas no momento de perigo/gatilho.
   - **Setas Vetoriais e Ondas Sonoras sem Sobreposição:** setas surgindo com *spring* apontando sinais corporais (com cartões separados para nunca obstruir as setas) e ondas sonoras/traços radiais sempre posicionados com folga externa limpa da silhueta.
   - **Símbolos sempre em Vetor Puro:** desenhar símbolos (`=`, ✓, `!`, setas) por geometria vetorial em código em vez de depender de glifos especiais na fonte (como `≈`, que pode renderizar como caixa ausente `[]`).
   - **Camera Shake Curto:** deslocamento rápido amortecido exponencialmente (duração `120–220ms`, amplitude `8–18 px`) sincronizado ao SFX de impacto/bote + zoom leve.
   - **Ponte Visual de Loop (Cena Final → Frame 0):** no último `~1,0 s` (após a leitura da CTA/Enquete), fazer *morph* suave da geometria do cartão e dos elementos diretamente para o estado exato do frame `0:00.0` (que já começa assentado e em movimento, sem *pop* de entrada no replay).
   - **Câmera Multi-Ângulo e Cone Óptico:** evitar câmera frontal fixa o vídeo inteiro; alternar órbita 3/4 com paralaxe real entre planos, *punch-in* macro na área de ação, perfil lateral macro e corte superior 100% *overhead*. Quando houver lupa/ampliação, projetar cone óptico translúcido ligando a lente ao visor com *focus rack* (`blur`) sincronizado 1:1 ao movimento.
6. **Otimização de Render (Python / Canvas2D / HyperFrames / Chromium):**
   - **Pré-render Offscreen (ganho de até 60× no Chromium):** nunca aplicar `ctx.filter = "blur()"` em centenas de primitivas por frame; pré-renderizar texturas orgânicas/microscópicas determinísticas uma única vez em `<canvas>` offscreen no boot e desenhar com `ctx.drawImage()` em 1 chamada.
   - **Bug de Tipografia no Chromium (`-webkit-text-stroke`):** nunca usar `-webkit-text-stroke` em fontes variáveis (gera traços internos cruzados em letras como `4`, `A`, `R`, `M`, `H`); usar SVG com `paint-order: stroke fill` + fonte estática (`Archivo Black`) ou `text-shadow` multi-direcional limpo.
   - **Capas/Thumbnails 100% Opacas:** ao colocar banner sobre um frame do vídeo na grade 3:4 (`1080×1440`), usar fundo **100% opaco (`alpha = 255`)** para evitar vazamento de legenda por trás.
   - **Validação rápida em HyperFrames e FPS:** preferir `hyperframes lint` (~2 s) + `snapshot` em 6–8 frames-chave (`contact-sheet.jpg`) em iterações intermediárias; em Reels com estética cinematográfica ou cel-shaded, **`24 fps`** economiza 20% dos frames mantendo fluidez.
   - **Estilos alternativos sob demanda:** quando o usuário pedir estéticas fora do padrão creme 2D (`Cartoon Cel-Shaded`, `3D Dramático`, `3D Produto Minimalista` ou `Bancada Maker Cel-Shaded`), carregar a skill `video-style-specs`.
