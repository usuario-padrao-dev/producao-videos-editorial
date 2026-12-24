#!/usr/bin/env python3
"""
PreToolUse safety hook for the producao-videos-editorial plugin (Linux/macOS + Windows PowerShell/CMD).
Guards against:
  1. Deleting intermediate project folders (assets, audio, preview_frames_guides, projeto-*, final)
     via Unix rm, PowerShell Remove-Item/ri, or CMD del/erase/rd/rmdir before explicit approval.
  2. Overwriting an already-existing versioned MP4 in final/*-vN.mp4 with ffmpeg -y.
Emits strict camelCase JSON on stdout per Antigravity hooks contract.
"""
import json
import os
import re
import sys

PROTECTED_TARGETS = r"(projeto-[\w-]+|assets|audio(?:_v\d+)?|preview_frames_guides(?:_v\d+)?|final)"

DELETE_PATTERNS = [
    # Unix / Git Bash rm -r / rm -rf
    re.compile(rf"\brm\s+-[^\n]*[rf][^\n]*\s+[^\n]*{PROTECTED_TARGETS}\b", re.IGNORECASE),
    # PowerShell Remove-Item / ri / del / erase
    re.compile(rf"\b(remove-item|ri|del|erase)\b[^\n]*{PROTECTED_TARGETS}\b", re.IGNORECASE),
    # Windows CMD rd /s or rmdir /s
    re.compile(rf"\b(rd|rmdir)\s+[^\n]*/s[^\n]*{PROTECTED_TARGETS}\b", re.IGNORECASE),
]


def emit(payload):
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main():
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        emit({"decision": "allow"})
        return

    tool_call = data.get("toolCall", {})
    args = tool_call.get("args", {})
    cmd = str(args.get("CommandLine", "") or "")
    cwd = str(args.get("Cwd", "") or data.get("cwd", "") or ".")

    if not cmd:
        emit({"decision": "allow"})
        return

    # 1. Detect destructive deletion of intermediate project folders (Unix + Windows PowerShell/CMD)
    for pat in DELETE_PATTERNS:
        if pat.search(cmd):
            emit({
                "decision": "ask",
                "reason": (
                    "Regra editorial: não limpar arquivos intermediários nem entregas em final/ "
                    "sem aprovação explícita do usuário. Confirma a remoção?"
                ),
            })
            return

    # 2. Detect direct ffmpeg overwrite (-y) targeting an already-existing final/*-vN.mp4
    if "ffmpeg" in cmd.lower() and re.search(r"(^|\s)-y(\s|$)", cmd):
        matches = re.findall(r"([^\s'\"]*final[/\\][^\s'\"]+-v\d+\.mp4)", cmd, re.IGNORECASE)
        for rel_or_abs in matches:
            norm = rel_or_abs.replace("\\", os.sep)
            candidate = norm if os.path.isabs(norm) else os.path.join(cwd, norm)
            if os.path.exists(candidate):
                emit({
                    "decision": "ask",
                    "reason": (
                        f"O arquivo versionado '{rel_or_abs}' já existe em final/. "
                        "A diretriz do canal exige preservar v1/v2/v3 lado a lado sem sobrescrever. "
                        "Deseja realmente sobrescrever em vez de incrementar a versão?"
                    ),
                })
                return

    emit({"decision": "allow"})


if __name__ == "__main__":
    main()
