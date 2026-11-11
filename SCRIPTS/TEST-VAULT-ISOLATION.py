#!/usr/bin/env python3
"""Unit tests for VAULT-ISOLATION-HOOK.py (UserPromptSubmit & PreToolUse)."""

from __future__ import annotations

import importlib.util
import io
import json
import sys
import tempfile
import uuid
from contextlib import redirect_stdout
from pathlib import Path

HOOK_PATH = Path(__file__).resolve().parent / "VAULT-ISOLATION-HOOK.py"
SPEC = importlib.util.spec_from_file_location("vault_isolation_hook", HOOK_PATH)
assert SPEC and SPEC.loader
HOOK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(HOOK)


def _run_hook(mode: str, payload: dict) -> dict | None:
    buf = io.StringIO()
    old_stdin = sys.stdin
    try:
        sys.stdin = io.StringIO(json.dumps(payload))
        with redirect_stdout(buf):
            rc = HOOK.main([mode])
        assert rc == 0
    finally:
        sys.stdin = old_stdin
    out = buf.getvalue().strip()
    return json.loads(out) if out else None


def run_tests() -> None:
    sid = f"test-{uuid.uuid4().hex[:10]}"
    orig_state_dir = HOOK._state_dir

    with tempfile.TemporaryDirectory() as tmpdir:
        HOOK._state_dir = lambda: Path(tmpdir)
        state_file = HOOK._state_file(sid)

        try:
            # 1. Vault paths always allowed
            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Read",
                "tool_input": {"file_path": r"E:\WORKSPACE\MUALNURDARZA\CLAUDE.md"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res is None, f"Expected allow for vault file, got {res}"

            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Read",
                "tool_input": {"file_path": "/sessions/abc-123/mnt/MUALNURDARZA/WORKFLOWS/TATA-KELOLA-SISTEM.md"},
                "cwd": "/sessions/abc-123/mnt/MUALNURDARZA",
            })
            assert res is None, f"Expected allow for VM vault path, got {res}"

            # 2. Boundary sibling directory attack (MUALNURDARZA2 must be denied)
            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Read",
                "tool_input": {"file_path": r"E:\WORKSPACE\MUALNURDARZA2\secret.txt"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            # 3. Parent CLAUDE.md and unmentioned external WebApp denied before mention
            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Read",
                "tool_input": {"file_path": r"E:\WORKSPACE\CLAUDE.md"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Read",
                "tool_input": {"file_path": r"E:\WORKSPACE\PROJECT\WEB-APPS\DANARA\package.json"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            # 4. Glob/Grep without path when cwd is outside vault denied; traversal denied
            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Grep",
                "tool_input": {"pattern": "TODO"},
                "cwd": r"E:\WORKSPACE",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Glob",
                "tool_input": {"pattern": "../CLAUDE.md"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            # 5. Bash external paths denied; normal vault & /usr/bin commands allowed
            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "mcp__workspace__bash",
                "tool_input": {"command": "cat /sessions/abc-123/mnt/WORKSPACE/CLAUDE.md"},
                "cwd": "/sessions/abc-123/mnt/MUALNURDARZA",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Bash",
                "tool_input": {"command": "cat ../CLAUDE.md"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Bash",
                "tool_input": {"command": "/usr/bin/python3 SCRIPTS/SINKRONISASI-VAULT-HARIAN.py --dry-run >/dev/null"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res is None

            # 6. UserPromptSubmit mention authorizes mentioned path ONLY for that session
            _run_hook("prompt", {
                "session_id": sid,
                "prompt": r'Tolong periksa proyek "E:\WORKSPACE\PROJECT\WEB-APPS\DANARA" sekarang.',
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert state_file.exists(), "Session state file should be created"

            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Read",
                "tool_input": {"file_path": r"E:\WORKSPACE\PROJECT\WEB-APPS\DANARA\package.json"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res is None, f"Mentioned DANARA should be allowed, got {res}"

            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Bash",
                "tool_input": {"command": "ls /sessions/abc-123/mnt/WORKSPACE/PROJECT/WEB-APPS/DANARA"},
                "cwd": "/sessions/abc-123/mnt/MUALNURDARZA",
            })
            assert res is None, f"VM equivalent of mentioned DANARA should be allowed, got {res}"

            res = _run_hook("guard", {
                "session_id": sid,
                "tool_name": "Read",
                "tool_input": {"file_path": r"E:\WORKSPACE\PROJECT\WEB-APPS\TERNAKSI\README.md"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            res = _run_hook("guard", {
                "session_id": sid + "-other",
                "tool_name": "Read",
                "tool_input": {"file_path": r"E:\WORKSPACE\PROJECT\WEB-APPS\DANARA\package.json"},
                "cwd": r"E:\WORKSPACE\MUALNURDARZA",
            })
            assert res and res["hookSpecificOutput"]["permissionDecision"] == "deny"

            print("ALL VAULT ISOLATION HOOK TESTS PASSED (14/14 assertions).")
        finally:
            HOOK._state_dir = orig_state_dir
            if state_file.exists():
                state_file.unlink()


if __name__ == "__main__":
    run_tests()
