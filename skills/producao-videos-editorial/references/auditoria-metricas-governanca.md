# Margens Seguras, Auditoria, Performance, Governança e Métricas

## 1. Medidas Oficiais Auditadas (`1080×1920`)

### Reels (`1080×1920`)
- **Topo livre:** `≥ 269 px` (selos e textos sempre em `y ≥ 286–288 px`).
- **Área segura principal (cenas, selos, cartões):** `x = 110..970 px` (margens laterais `≥ 110 px`).
- **Coluna direita de botões (`y ≥ 1150 px`):** manter livre de texto (`x ≤ 890 px`).
- **Legenda karaokê:** base estritamente acima da UI inferior (`y < 1520 px`, isto é, `y_bottom ≤ 1508 px`, e `x ≤ 890 px`).
- **Base UI (`y ≥ 1520 px`):** reservada para descrição, áudio e botões do Instagram.

### Capa de Reels para Grade 3:4
- Entregar **sempre** o arquivo completo `1080×1920` com toda a informação crítica centralizada em `y = 240..1680 px`.
- Gerar e inspecionar também o **recorte conferido `1080×1440`** (grade 3:4 do perfil).
- **Banner 100% opaco obrigatório:** ao aplicar faixa/banner de título sobre um frame do vídeo, usar fundo **100% opaco (`alpha = 255`)** com folga interna dentro da grade 3:4 para evitar qualquer vazamento de legenda por trás.

### Stories (`1080×1920`)
- **Topo livre:** `≥ 269 px` (barra de progresso, avatar e nome do perfil).
- **Laterais livres:** `≥ 110 px` (`x = 110..970 px`).
- **Base UI / área de resposta:** manter legenda karaokê e elementos fora da barra inferior de resposta/envio (`y_bottom ≤ 1660 px` nas cenas narrativas; elementos críticos preferencialmente acima da linha conservadora Meta `y = 1248 px`, isto é, `672 px` da base).
- **Zona exclusiva do Sticker de Enquete (Cena Final):** deixar faixa inferior limpa (`y = 1280..1680 px`, `x = 140..940 px`) sem ilustrações, cartões nem legenda sobreposta — mover a legenda da cena final para cima da zona do sticker (ex.: `y = 1120..1240 px`) para que o sticker nativo de Enquete encaixe perfeitamente no Instagram.

---

## 2. Portões de Auditoria Obrigatória (Antes de Entregar)

1. **Frames com guias de UI (`preview_frames_guides/`):**
   - Renderizar snapshots das principais cenas com sobreposição semitransparente das zonas de UI do Reels ou Stories (incluindo o retângulo simulado do **sticker de Enquete** na cena final de Stories) e inspecionar visualmente cada quadro.
2. **Decodificação integral (`DECODE_EXIT=0`):**
   ```bash
   ffmpeg -v error -i final/video_vX.mp4 -f null -
   echo "DECODE_EXIT=$?"
   ```
   *(Esta verificação detecta MP4 corrompido por processos residuais de FFmpeg — nunca pular.)*
3. **Auditoria de volume (`volumedetect`):**
   ```bash
   ffmpeg -i final/video_vX.mp4 -af volumedetect -f null -
   ```
   - Confirmar `max_volume ≤ -1.0 dB` (zero clipping) e equilíbrio limpo voz × trilha.

---

## 3. Performance, Remux Rápido e Economia de Recursos

- **Render paralelo em Python:** usar `ProcessPoolExecutor` (4 workers) + cache de sombras, texturas de grão e grid (referência validada: queda de `17m47s` para `2m29s`).
- **Iteração ágil só de áudio (`-c:v copy`):** quando a imagem já estiver aprovada, usar `scripts/remux_audio.py` para trocar apenas o áudio sem re-renderizar o vídeo (~2 s sem perda).
- **Chromium / HyperFrames:** pré-renderizar texturas orgânicas em `<canvas>` offscreen uma única vez (ganho de até 60×); validar rascunhos com `hyperframes lint` + `snapshot` de 6–8 quadros (`contact-sheet.jpg`) em vez de `check` completo; considerar `24 fps` em Reels cinematográficos/cel-shaded.
- **Subagentes/navegador:** usar modelo leve (`flash_lite`) em automações de browser para evitar erro `429`; quando o usuário pedir `/browser`, acionar sempre o webview integrado do subagente `browser` (sem desviar para Chrome DevTools MCP local).
- **Transparência de progresso:** em renders longos, reportar o percentual/frame real exato.
- **Gravações brutas:** não automatizar corte cego sobre takes longos gravados sem curadoria humana/visual (evita misturar cenários/iluminação e manter ensaios lendo papel).

---

## 4. Governança, Registro e Transparência

- **Zero dependência paga:** priorizar sempre ferramentas gratuitas/abertas (`Wikimedia Commons`, `archive.org`, `edge-tts`, FFmpeg/Python/HyperFrames locais) sem exigir chaves de API pagas.
- **Estrutura por projeto:** `projeto-<tema>/` com `assets/`, `audio/`, `preview_frames_guides/`, `RESUMO.md` e entregas versionadas em `final/` (nunca sobrescrever `v1`, `v2`, `v3`, `v4`), além de `STATUS.md`, `REGISTRO.md` e `METRICAS.md` na raiz.
- **Preservação de intermediários:** **NÃO apagar** arquivos intermediários (`assets/`, `audio/`, scripts, `timeline.json`, `preview_frames_guides/`) antes da aprovação explícita do usuário.
- **Documentar explicitamente em `REGISTRO.md`:**
  - Arquivos lidos e criados;
  - Pacotes/dependências instalados e downloads realizados (incluindo áudios CC0 do Wikimedia Commons / `archive.org`);
  - Sites acessados e créditos gastos (ex.: Flow);
  - Quais nuvens processaram conteúdo (Google/Antigravity, Meta/Muse, Microsoft/edge-tts, etc.).
- **Aprovação humana:** nada é publicado sem aprovação explícita no arquivo exato.
- **Regra de Ouro da Evolução Contínua:** todo aprendizado novo validado vai direto para `instrucoes/` (e para este plugin), nunca ficando preso apenas ao histórico de uma conversa.

---

## 5. Template de Telemetria Pós-Publicação (`METRICAS.md`)

Preencher **48h e 7 dias** após publicar cada vídeo para guiar as evoluções do pipeline com dados reais:

```markdown
# Métricas — <Nome do Projeto>

- **Arquivo publicado:** `final/<arquivo>.mp4`
- **Formato:** Reels | Stories | Trial Reel (Variante A / B)
- **Data da publicação:** YYYY-MM-DD
- **Motor de voz:** Gemini 3.8 Flash TTS (Orus) | edge-tts AntonioNeural
- **Preset de áudio:** -14 LUFS (LRA 11) | -12.5 LUFS (LRA 6.5)

## Resultados (48h / 7d)
- **Alcance total:**
- **Retenção aos 3s (Hook Rate %):** *(meta: ≥ 65–70%)*
- **Segundo exato da maior queda (drop-off):** `0:XX` — *O que estava na tela?*
- **Tempo médio assistido / Duração total (%):** *(meta viral: ≥ 85–100%)*
- **Envios por DM (Sends) e taxa Sends/Alcance:**
- **Salvamentos (Saves) e taxa Saves/Alcance:**
- **Curtidas / Comentários / Respostas na Enquete:**

## Aprendizado Validado (para incorporar em `instrucoes/`)
- **O que funcionou:**
- **O que corrigir no próximo:**
```

---

## 6. Referência Histórica dos 5 Projetos-Base

| Projeto | Principal Lição Consolidada |
| :--- | :--- |
| **Takes gravados** (`video_finalizado_v2`) | Corte automático cego mistura cenários e mantém ensaios; automação brilha sobre roteiro estruturado ou corte limpo. |
| **Antibiótico / Halicina** | Validou pipeline Python+FFmpeg, baseline fixa do karaokê, troca de SAPI por `edge-tts`, margens seguras com guias e render paralelo (`17m47s → 2m29s`). |
| **Tay 16 horas** | Mapeou gargalos de nuvem (login isolado no browser interno, download falhando no player AI Studio e cota `429` em subagentes pesados). |
| **Ataque IA 2027** | Validou Gemini 3.8 Flash TTS (Orus) + Flow Nano Banana 3 com browser `flash_lite`, pesquisa de algoritmo do Reels e capa própria 3:4. |
| **A Falha em Cadeia** | Provou que mascote estático (2D ou 3D) não serve; gerou `DIRETRIZ-MASCOTE-3D.md` (interação visual + piscada/joinha) e 1º rig vetorial 2D articulado. |
| **Gato Mão Aberta (`v1 → v3`)** | Iteração rápida por feedback: assets por referência no lugar de vetor improvisado, HUD estilo jogo de luta e versão 3D estilizada com 0 créditos Flow; na série editorial `v1 → v3`, validou Modo Temático Sem Mascote, fidelidade ao gesto real em camadas separadas (mão em garra fazendo "pantim" acima da cabeça + corte close), símbolos vetoriais puros no lugar de glifos ausentes, sons diegéticos do tema (ronronado/miado/sibilo/bote), karaokê ritmado (1 palavra/vez + micro-bounce em baseline fixa) e **loop triplo perfeito** (corte TTS com entonação ascendente + trilha 128 BPM circular 4/4 + *morph* visual para o frame 0). |
