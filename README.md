# Plugin Produção Vídeos Editorial (`producao-videos-editorial`)

Plugin Antigravity completo para planejamento, roteirização, geração de áudio/legendas, renderização em paralelo, auditoria técnica e governança de vídeos verticais (`1080×1920`, 30 fps) no estilo **Motion Graphic Editorial** (`@motion_graphic_editorial`).

---

## Instalação Rápida em Qualquer Máquina

### Windows (PowerShell — Pasta Global de Plugins)
Instala automaticamente em `%USERPROFILE%\.gemini\config\plugins\producao-videos-editorial` e ajusta o `hooks.json` para o executável Python disponível no Windows:

```powershell
git clone https://github.com/usuario-padrao-dev/producao-videos-editorial.git "$env:TEMP\producao-videos-editorial"
powershell -ExecutionPolicy Bypass -File "$env:TEMP\producao-videos-editorial\install-windows.ps1"
```

*(Ou clone diretamente na pasta global: `git clone https://github.com/usuario-padrao-dev/producao-videos-editorial.git "$env:USERPROFILE\.gemini\config\plugins\producao-videos-editorial"`)*

### Linux / macOS (Pasta Global de Plugins)
```bash
git clone https://github.com/usuario-padrao-dev/producao-videos-editorial.git /tmp/producao-videos-editorial
bash /tmp/producao-videos-editorial/install.sh
```

### Por Projeto / Workspace
Coloque a pasta do plugin em `<raiz-do-projeto>/.agents/plugins/producao-videos-editorial/`. O Antigravity descobre e ativa o plugin automaticamente ao abrir o projeto.

---

## Estrutura do Plugin (`v1.1.0`)

```text
producao-videos-editorial/
├── plugin.json                         # Manifesto oficial do plugin (v1.1.0)
├── hooks.json                          # Hook PreToolUse (protege final/*-vN.mp4 e intermediários — Unix + Windows)
├── install-windows.ps1                 # Instalador global 1-clique para Windows
├── install.sh                          # Instalador global para Linux/macOS
├── assets/
│   └── logo.svg                        # Ícone vetorial na paleta oficial
├── rules/
│   └── AGENTS.md                       # Regras editoriais e de governança sempre ativas
├── templates/
│   └── BRIEFING.md                     # Template pronto de briefing (Reels 6 blocos / Stories 5 cenas + Loop)
├── scripts/
│   ├── init_project.py                 # Inicializa projeto-<tema>/ e templates RESUMO/METRICAS
│   ├── generate_tts_loop.py            # Narração pt-BR (edge-tts) + timeline.json com loop 4/4 e entonação conectiva
│   ├── build_audio_bed.py              # Trilha 124–128 BPM circular + ducking + loudnorm (-14 / -12.5 LUFS)
│   ├── extract_rgba.py                 # Recorte RGBA limpo via flood-fill de fundo branco
│   ├── render_guides.py                # Guias de margem segura (Reels/Stories/Enquete) + recorte capa 3:4 (1080×1440)
│   ├── audit_video.py                  # Auditoria obrigatória (ffprobe + DECODE_EXIT + volumedetect)
│   └── guard_final_overwrite.py        # Script do hook PreToolUse (Unix rm + Windows PowerShell/CMD + ffmpeg -y)
└── skills/
    ├── producao-videos-editorial/      # Runbook completo (Reels 30–36s, Stories ~45–52s + 3 referências)
    ├── roteiro-e-loop-viral/           # Roteiro mute-first + loop triplo (TTS/4/4/visual)
    └── auditoria-e-entrega-editorial/  # Guias de margem segura, auditoria FFmpeg e governança
```

## O que o Plugin Ativa Automaticamente

1. **Regras (`rules/AGENTS.md`):** mantém sempre ativas a paleta oficial (`#33373B`, `#F5F1E6`, `#FFFFFF`, `#58B897`, `#C8D3DC` + coral `#D95D48` só em alertas), limite de 3 elementos/cena, modo sem mascote, proibição de nomes/menções indevidas, versionamento em `final/` e aprovação humana obrigatória.
2. **3 Skills Modulares (`skills/`):** carregamento sob demanda cobrindo produção ponta a ponta, roteiro + loop triplo (TTS sem queda de entonação + trilha 4/4 circular + ponte visual) e auditoria/governança.
3. **Hook de Segurança Cross-Platform (`hooks.json`):** dispara em `PreToolUse` (`run_command`) no Linux, macOS e Windows (PowerShell `Remove-Item`/`ri`, CMD `del`/`rd /s`, Unix `rm -rf` e `ffmpeg -y`) para impedir sobrescrita silenciosa de `final/*-vN.mp4` ou limpeza de intermediários antes da aprovação.
4. **7 Scripts Reutilizáveis (`scripts/`) + `templates/BRIEFING.md`:**
   - `python3 scripts/init_project.py <tema> --formato stories`
   - `python3 scripts/generate_tts_loop.py scenes.json --loop --bpm 128`
   - `python3 scripts/build_audio_bed.py audio/voice_full.wav audio/master.wav --loop --preset standard`
   - `python3 scripts/extract_rgba.py entrada.jpg saida.png`
   - `python3 scripts/render_guides.py final/video-v1.mp4 --out-dir preview_frames_guides --format stories --timestamps "1.0,42.0" --poll-last`
   - `python3 scripts/audit_video.py final/<arquivo>-v1.mp4`
