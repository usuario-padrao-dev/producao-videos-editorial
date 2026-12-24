---
name: auditoria-e-entrega-editorial
description: Executa os 3 portões obrigatórios de auditoria (guias de margem segura Reels/Stories/Enquete, decodificação integral FFmpeg DECODE_EXIT=0 e níveis de áudio volumedetect sem clipping) e atualiza RESUMO.md, STATUS.md, REGISTRO.md e METRICAS.md. Use antes de entregar qualquer versão v1/v2/v3 de vídeo ou ao registrar métricas pós-publicação.
---

# Auditoria Obrigatória e Governança de Entrega Editorial

Nunca considere um vídeo pronto para o usuário sem concluir os 3 portões abaixo e atualizar a documentação do projeto.

## 1. Portão Visual — Guias de Margem Segura (`preview_frames_guides/`)
Inspecione visualmente cada quadro-chave com sobreposição de UI antes de renderizar o MP4 final:
- **Reels (`1080×1920`):** topo livre `≥ 269 px`, laterais `≥ 110 px`, coluna direita (`y ≥ 1150`) livre (`x ≤ 890`), base da legenda `y_bottom ≤ 1508 px`.
- **Stories (`1080×1920`):** topo livre `≥ 269 px`, laterais `≥ 110 px`, barra inferior de resposta (`y ≥ 1680`) livre e, na cena final, **zona exclusiva do sticker nativo de Enquete (`y = 1280..1680 px`)** 100% limpa.
- **Checklist visual fino:**
  - Zero caixas de glifo ausente (`[]`) — símbolos devem ser vetores puros.
  - Estritamente **1 palavra ativa por vez** no karaokê (linha de base fixa, zero salto vertical em acentos).
  - Zero sobreposição de cartões sobre setas vetoriais; ondas sonoras e traços radiais fora das silhuetas.
  - Quando houver loop visual, conferir se o quadro final de ponte coincide com o frame `0:00.0`.

Você pode gerar os quadros com guias (e o recorte 3:4 de capa `1080×1440` no Reels) diretamente com o script empacotado:

```bash
python3 ../../scripts/render_guides.py final/video-v1.mp4 --out-dir preview_frames_guides --format stories --timestamps "1.0,15.0,42.0" --poll-last
```

## 2. Portões Técnicos Automatizados (`audit_video.py`)
Execute o auditor empacotado neste plugin sobre o arquivo final versionado (`final/<tema>-<formato>-vN.mp4`):

```bash
python3 ../../scripts/audit_video.py /caminho/para/final/video-v1.mp4
```

Critérios de aprovação obrigatórios:
- Resolução `1080×1920`, `pix_fmt = yuv420p`, áudio estéreo `48 kHz`.
- `DECODE_EXIT = 0` e zero erros de decodificação.
- `volumedetect`: `max_volume ≤ -1.0 dB` (zero clipping; `loudnorm -14 LUFS` em 2 passos).

## 3. Documentação e Preservação
1. Criar/atualizar `projeto-<tema>/RESUMO.md` com cenas, especificações e números da auditoria.
2. Atualizar `STATUS.md` na raiz apontando a versão atual sem remover referências às versões anteriores.
3. Registrar em `REGISTRO.md` todos os arquivos criados, pacotes, nuvens envolvidas, downloads e créditos gastos.
4. **Não apagar arquivos intermediários** nem sobrescrever entregas em `final/`.
5. **Não publicar** sem aprovação humana explícita no arquivo exato.

> Referência completa de margens, governança e template `METRICAS.md`: [auditoria-metricas-governanca.md](../producao-videos-editorial/references/auditoria-metricas-governanca.md).
