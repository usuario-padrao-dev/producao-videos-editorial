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

## Estrutura do Plugin (`v1.2.0`)

```text
producao-videos-editorial/
├── plugin.json                         # Manifesto oficial do plugin (v1.2.0)
├── hooks.json                          # Hook PreToolUse (protege final/*-vN.mp4 e intermediários — Unix + Windows)
├── install-windows.ps1                 # Instalador global 1-clique para Windows
├── install.sh                          # Instalador global para Linux/macOS
├── assets/
│   └── logo.svg                        # Ícone vetorial na paleta oficial
├── rules/
│   └── AGENTS.md                       # Regras de autonomia gratuita, câmera multi-ângulo, Foley real, tipografia e governança
├── templates/
│   └── BRIEFING.md                     # Template pronto de briefing (Reels 6 blocos / Stories 5 cenas + Loop)
├── scripts/
│   ├── init_project.py                 # Inicializa projeto-<tema>/ e templates RESUMO/METRICAS
│   ├── generate_tts_loop.py            # Narração pt-BR (edge-tts) + timeline.json com loop 4/4 e entonação conectiva
│   ├── build_audio_bed.py              # Trilha 124–128 BPM circular + ducking + loudnorm (-14 / -12.5 LUFS)
│   ├── remux_audio.py                  # Remux ultrarrápido só de áudio (-c:v copy sem perda + auditoria automática)
│   ├── extract_rgba.py                 # Recorte RGBA limpo via flood-fill de fundo branco
│   ├── render_guides.py                # Guias de margem segura (Reels/Stories/Enquete) + recorte capa 3:4 (1080×1440)
│   ├── audit_video.py                  # Auditoria obrigatória (ffprobe + DECODE_EXIT + volumedetect)
│   └── guard_final_overwrite.py        # Script do hook PreToolUse (Unix rm + Windows PowerShell/CMD + ffmpeg -y)
└── skills/
    ├── producao-videos-editorial/      # Runbook completo (Reels 30–36s, Stories ~45–52s + 3 referências)
    ├── roteiro-e-loop-viral/           # Roteiro mute-first + loop triplo (TTS/4/4/visual)
    ├── auditoria-e-entrega-editorial/  # Guias de margem segura, capas opacas 3:4, auditoria FFmpeg e governança
    └── video-style-specs/              # 4 estilos alternativos opcionais (Cartoon, 3D Dramático, 3D Produto, Bancada Maker)
```

## O que o Plugin Ativa Automaticamente

1. **Regras (`rules/AGENTS.md`):** autonomia 100% gratuita (zero API paga; Wikimedia Commons + `archive.org` + `edge-tts` + FFmpeg/Python/HyperFrames), paleta oficial `@motion_graphic_editorial`, câmera multi-ângulo, otimização offscreen no Chromium (60×), proteção contra bug `-webkit-text-stroke`, Foley acústico real para líquidos, capas 3:4 100% opacas e governança de entregas.
2. **4 Skills Modulares (`skills/`):** produção ponta a ponta, roteiro + loop triplo, auditoria/governança e catálogo opcional de 4 estilos alternativos (`video-style-specs`).
3. **Hook de Segurança Cross-Platform (`hooks.json`):** dispara em `PreToolUse` (`run_command`) no Linux, macOS e Windows (PowerShell `Remove-Item`/`ri`, CMD `del`/`rd /s`, Unix `rm -rf` e `ffmpeg -y`) para impedir sobrescrita silenciosa de `final/*-vN.mp4` ou limpeza de intermediários antes da aprovação.
4. **8 Scripts Reutilizáveis (`scripts/`) + `templates/BRIEFING.md`:**
   - `python3 scripts/init_project.py <tema> --formato stories`
   - `python3 scripts/generate_tts_loop.py scenes.json --loop --bpm 128`
   - `python3 scripts/build_audio_bed.py audio/voice_full.wav audio/master.wav --loop --preset standard`
   - `python3 scripts/remux_audio.py final/video-v1.mp4 audio/master_v2.wav final/video-v2.mp4`
   - `python3 scripts/extract_rgba.py entrada.jpg saida.png`
   - `python3 scripts/render_guides.py final/video-v1.mp4 --out-dir preview_frames_guides --format stories --timestamps "1.0,42.0" --poll-last`
   - `python3 scripts/audit_video.py final/<arquivo>-v1.mp4`
