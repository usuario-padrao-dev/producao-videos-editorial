---
name: roteiro-e-loop-viral
description: Cria roteiros orientados a retenção e envios por DM (Reels 30–36s em 6 blocos ou Stories ~45–52s em 5 cenas com Enquete) e planeja o loop triplo perfeito (corte TTS com entonação ascendente, trilha circular 4/4 em 124–128 BPM e ponte visual para o frame 0). Use quando o usuário pedir para roteirizar, melhorar o gancho inicial, criar variações de Trial Reels ou fechar um loop fluido.
---

# Roteiro Editorial, Gancho *Mute-First* e Loop Triplo

Use esta skill focada sempre que a tarefa for planejar ou otimizar o roteiro, o gancho inicial ou a emenda de loop de um vídeo vertical do canal.

## 1. Regras de Ouro do Gancho (`0–3s`)
- **Zero aberturas genéricas:** nunca começar com *"Você sabia...?"* ou *"Já parou para pensar...?"*.
- **Ação no frame 0:** a cena já nasce em movimento representando o gesto real do tema (ex.: mão em garra fazendo "pantim" acima da cabeça do gato).
- **Manchete *Mute-First*:** 3–6 palavras no topo seguro (`y ≥ 288 px`) com verbo/palavra-chave destacada em pílula coral ou verde-menta, legível em `< 1 s` sem som.
- **Narração externa em 3ª pessoa:** energia alta (`pt-BR-AntonioNeural` em `+12%` a `+14%`, `+2Hz`), sem citar `"Lucas"` nem falar `@conhecimento.agora` no final.

## 2. Escolha da Arquitetura
- **Reels (`30–36 s`, 6 blocos):** Gancho (`0–3s`) → Problema (`3–10s`) → Mecanismo + Momento DM (`10–21s`) → Virada com nuance factual + corte seco da trilha (`21–25s`) → Solução *"Na prática"* (`25–30s`) → CTA SIM/NÃO + Loop (`30–36s`).
- **Stories (`45–52 s`, 5 cenas + Enquete):** Gancho visual direto → Contraste (positivo `#58B897` vs. gatilho `#D95D48`) → Explicação comparativa (2 recortes + tracinhos animados + borda de alerta) → Ação e reação (setas vetoriais + *camera shake* curto) → Fechamento calmo + zona limpa de Enquete + ponte de loop.

## 3. Receita do Loop Triplo Perfeito
1. **Loop Semântico (TTS sem queda de entonação):**
   - Escrever a última frase conectando gramaticalmente direto na primeira (ex.: *"...porque agora você já sabe"* → *"por que o seu gato ataca na hora..."*).
   - Na síntese TTS, passar a frase final seguida das 4 primeiras palavras da Cena 1 e fatiar o áudio exatamente no `WordBoundary` final da palavra-ponte (`"sabe"`) + micro-fade de `35 ms`.
2. **Loop Musical (Compasso 4/4 Circular):**
   - Ajustar a duração total exata do vídeo para um múltiplo inteiro de 4 compassos (ex.: `128 BPM` → `7,50 s` por ciclo → `45,000 s` = 24 compassos).
   - Aplicar *wrap-around* circular no buffer musical (caudas no fim voltam para `0:00.0`), remover fade-in/fade-out nas extremidades e usar um *riser* leve nos últimos 2 tempos puxando o tempo 1.
3. **Loop Visual (`~1,0 s` finais → Frame 0):**
   - Garantir a janela limpa da Enquete/CTA primeiro e usar o último `~1,0 s` para fazer *morph* suave da geometria da cena final até o enquadramento exato do frame `0:00.0`.

> Para a tabela completa de ritmo, áudio e karaokê ritmado, consulte [roteiro-audio-algoritmo.md](../producao-videos-editorial/references/roteiro-audio-algoritmo.md).
