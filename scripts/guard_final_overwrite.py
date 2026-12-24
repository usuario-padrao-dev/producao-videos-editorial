#!/usr/bin/env python3
"""
PreToolUse safety hook for the producao-videos-editorial plugin.
Guards against accidentally overwriting an already-existing versioned MP4 in final/
or deleting intermediate project folders before human approval.
Emits strict camelCase JSON on stdout per Antigravity hooks contract.
"""
import json
import os
import re
import sys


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

    # 1. Detect destructive deletion of intermediate project folders
    if re.search(r"\brm\s+-[^\n]*r[^\n]*\s+[^\n]*(projeto-[\w-]+|assets|audio|preview_frames_guides|final)\b", cmd):
        emit({
            "decision": "ask",
            "reason": (
                "Regra editorial: não limpar arquivos intermediários nem entregas em final/ "
                "sem aprovação explícita do usuário. Confirma a remoção?"
            ),
        })
        return

    # 2. Detect direct ffmpeg overwrite (-y) targeting an already-existing final/*-vN.mp4
    if "ffmpeg" in cmd and "-y" in cmd:
        matches = re.findall(r"([^\s'\"]*final[/\\][^\s'\"]+-v\d+\.mp4)", cmd)
        for rel_or_abs in matches:
            candidate = rel_or_abs if os.path.isabs(rel_or_abs) else os.path.join(cwd, rel_or_abs)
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
