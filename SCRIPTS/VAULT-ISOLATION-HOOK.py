#!/usr/bin/env python3
"""Vault-only read/write isolation hooks for MUALNURDARZA (UserPromptSubmit & PreToolUse)."""

from __future__ import annotations

import json
import os
import posixpath
import re
import sys
import time
from pathlib import Path

VAULT_WIN_CANONICAL = "e:/workspace/mualnurdarza"
WORKSPACE_WIN_CANONICAL = "e:/workspace"
STATE_TTL_SECONDS = 7 * 24 * 3600

SAFE_POSIX_SYSTEM_PREFIXES = (
    "/tmp",
    "/var/tmp",
    "/dev",
    "/usr",
    "/bin",
    "/sbin",
    "/lib",
    "/lib64",
)

GUARDED_POSIX_RE = re.compile(
    r"""(?<![:\w])(/(?:sessions|mnt|home|Users|etc|var|opt|root|proc|srv|media|Volumes)(?:/[^\s"'`<>|;()&]*)?)"""
)
QUOTED_GUARDED_POSIX_RE = re.compile(
    r"""["'](/(?:sessions|mnt|home|Users|etc|var|opt|root|proc|srv|media|Volumes)(?:/[^"']*)?)["']"""
)
QUOTED_DRIVE_RE = re.compile(r"""["']([A-Za-z]:[/\\][^"']+)["']""")
UNQUOTED_DRIVE_RE = re.compile(r"""(?<![A-Za-z0-9_])([A-Za-z]:[/\\][^\s"'`<>|;()&*?]+)""")
TILDE_PATH_RE = re.compile(r"""(?<![\w])(~(?:/[^\s"'`<>|;()&]*)?)""")
ENV_ESCAPE_RE = re.compile(
    r"""(%USERPROFILE%|%APPDATA%|%LOCALAPPDATA%|\$HOME|\$\{HOME\}|\$env:USERPROFILE|\$env:APPDATA)""",
    re.IGNORECASE,
)
PARENT_TRAVERSAL_RE = re.compile(r"""(?:^|[\s"'=/\\])\.\.(?:$|[/\\\s"'])""")
BARE_SCAN_CMD_RE = re.compile(
    r"""^\s*(?:ls|dir|find|rg|grep|ag|fd|cat|head|tail|Get-ChildItem|Get-Content|gci|gc)\b""",
    re.IGNORECASE,
)


def _vault_root() -> Path:
    env_dir = os.environ.get("CLAUDE_PROJECT_DIR")
    if env_dir and (Path(env_dir) / "CLAUDE.md").is_file():
        return Path(env_dir).resolve()
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "CLAUDE.md").is_file() and (parent / ".claude").is_dir():
            return parent
    return here.parents[1]


def _strip_trailing_punct(token: str) -> str:
    return token.rstrip(".,;:!?)]}'\"")


def _state_dir() -> Path:
    return _vault_root() / ".claude" / "hooks" / ".state"


def _safe_session_id(session_id: str | None) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", (session_id or "default").strip())
    return cleaned or "default"


def _state_file(session_id: str | None) -> Path:
    return _state_dir() / f"{_safe_session_id(session_id)}.json"


def _canonicalize_path(raw: str, cwd: str | None = None) -> str:
    """Normalize Windows/POSIX paths into comparable forward-slash canonical form."""
    if not raw:
        return ""
    p = raw.strip().strip("\"'`")
    if not p:
        return ""

    if p == "~" or p.startswith("~/") or p.startswith("~\\"):
        home = os.environ.get("USERPROFILE") or os.environ.get("HOME") or "/home/user"
        rest = p[1:].lstrip("/\\")
        p = f"{home}/{rest}" if rest else home

    p = p.replace("\\", "/")

    is_win_drive = bool(re.match(r"^[A-Za-z]:", p))
    if not is_win_drive and not p.startswith("/") and cwd:
        base = cwd.strip().replace("\\", "/")
        if re.match(r"^[A-Za-z]:", base):
            drive = base[:2].lower()
            rest = posixpath.normpath(posixpath.join("/" + base[2:].lstrip("/"), p))
            p = f"{drive}{rest}"
            is_win_drive = True
        else:
            p = posixpath.normpath(posixpath.join(base, p))

    if re.match(r"^[A-Za-z]:", p):
        drive = p[:2].lower()
        rest = p[2:]
        if not rest.startswith("/"):
            rest = "/" + rest
        norm = posixpath.normpath(rest)
        if norm != "/" and norm.endswith("/"):
            norm = norm[:-1]
        return f"{drive}{norm.lower()}"

    norm = posixpath.normpath(p)
    if norm != "/" and norm.endswith("/"):
        norm = norm[:-1]

    m_vault = re.match(r"^/sessions/[^/]+/mnt/mualnurdarza(?:/(.*))?$", norm, re.IGNORECASE)
    if m_vault:
        sub = m_vault.group(1)
        return f"{VAULT_WIN_CANONICAL}/{sub.lower()}" if sub else VAULT_WIN_CANONICAL

    m_ws = re.match(r"^/sessions/[^/]+/mnt/workspace(?:/(.*))?$", norm, re.IGNORECASE)
    if m_ws:
        sub = m_ws.group(1)
        return f"{WORKSPACE_WIN_CANONICAL}/{sub.lower()}" if sub else WORKSPACE_WIN_CANONICAL

    return norm


def _is_within(target: str, base: str) -> bool:
    if not target or not base:
        return False
    t = target.rstrip("/")
    b = base.rstrip("/")
    if not b:
        return False
    return t == b or t.startswith(b + "/")


def _is_always_allowed(norm: str) -> bool:
    if not norm:
        return True

    vault_local = _canonicalize_path(str(_vault_root()))
    if _is_within(norm, VAULT_WIN_CANONICAL) or _is_within(norm, vault_local):
        return True

    if re.match(r"^/sessions/[^/]+/mnt/(?:outputs|uploads|\.claude/skills)(?:/.*)?$", norm):
        return True

    if re.match(
        r"^[a-z]:/users/[^/]+/appdata/local/claude[^/]*/local-agent-mode-sessions/.+/(?:outputs|uploads|skills)(?:/.*)?$",
        norm,
    ):
        return True

    for prefix in SAFE_POSIX_SYSTEM_PREFIXES:
        if _is_within(norm, prefix):
            return True

    return False


def _load_extra_paths(session_id: str | None) -> list[str]:
    sf = _state_file(session_id)
    if not sf.exists():
        return []
    try:
        data = json.loads(sf.read_text(encoding="utf-8"))
        paths = data.get("allowed_paths", [])
        return [p for p in paths if isinstance(p, str) and p]
    except Exception:
        return []


def _save_extra_paths(session_id: str | None, new_paths: list[str]) -> list[str]:
    sd = _state_dir()
    sd.mkdir(parents=True, exist_ok=True)
    now = time.time()

    try:
        for item in sd.glob("*.json"):
            if now - item.stat().st_mtime > STATE_TTL_SECONDS:
                item.unlink(missing_ok=True)
    except Exception:
        pass

    existing = _load_extra_paths(session_id)
    merged = list(dict.fromkeys([*existing, *new_paths]))
    sf = _state_file(session_id)
    tmp = sf.with_suffix(".tmp")
    payload = {
        "session_id": session_id or "default",
        "updated_at": int(now),
        "allowed_paths": merged,
    }
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp.replace(sf)
    return merged


def extract_prompt_paths(prompt: str, cwd: str | None = None) -> list[str]:
    """Extract explicit non-vault paths mentioned by the user in prompt text."""
    if not prompt:
        return []
    raw_matches: list[str] = []
    for regex in (QUOTED_DRIVE_RE, UNQUOTED_DRIVE_RE, QUOTED_GUARDED_POSIX_RE, GUARDED_POSIX_RE, TILDE_PATH_RE):
        for match in regex.finditer(prompt):
            candidate = _strip_trailing_punct(match.group(1))
            if candidate:
                raw_matches.append(candidate)

    result: list[str] = []
    for raw in raw_matches:
        norm = _canonicalize_path(raw, cwd=None)
        if not norm:
            continue
        if re.match(r"^[a-z]:/?$", norm) or norm == "/":
            continue
        if _is_always_allowed(norm):
            continue
        if norm not in result:
            result.append(norm)
    return result


def is_path_allowed(raw_path: str, cwd: str | None, extra_paths: list[str]) -> bool:
    norm = _canonicalize_path(raw_path, cwd=cwd)
    if _is_always_allowed(norm):
        return True
    for allowed in extra_paths:
        if _is_within(norm, allowed):
            return True
    return False


def _deny(reason: str) -> int:
    output = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }
    print(json.dumps(output, ensure_ascii=True))
    return 0


def _handle_prompt(payload: dict) -> int:
    session_id = payload.get("session_id")
    prompt = payload.get("prompt") or ""
    cwd = payload.get("cwd")
    new_paths = extract_prompt_paths(prompt, cwd=cwd)
    if new_paths:
        _save_extra_paths(session_id, new_paths)
    return 0


def _check_bash_command(command: str, cwd: str | None, extra_paths: list[str]) -> str | None:
    if not command or not command.strip():
        return None

    env_match = ENV_ESCAPE_RE.search(command)
    if env_match:
        return (
            f"Vault-only isolation: environment path expansion '{env_match.group(1)}' "
            "is blocked unless the target path was explicitly mentioned by the user."
        )

    candidates: list[str] = []
    for regex in (QUOTED_DRIVE_RE, UNQUOTED_DRIVE_RE, QUOTED_GUARDED_POSIX_RE, GUARDED_POSIX_RE, TILDE_PATH_RE):
        for match in regex.finditer(command):
            tok = _strip_trailing_punct(match.group(1))
            if tok:
                candidates.append(tok)

    for tok in candidates:
        if not is_path_allowed(tok, cwd=cwd, extra_paths=extra_paths):
            return (
                f"Vault-only isolation: command references '{tok}' which is outside "
                "E:\\WORKSPACE\\MUALNURDARZA and not explicitly mentioned by the user in this session."
            )

    if PARENT_TRAVERSAL_RE.search(command):
        if not cwd or not is_path_allowed(cwd, cwd=None, extra_paths=extra_paths):
            return (
                "Vault-only isolation: parent directory traversal '..' is blocked when "
                "working directory is not confirmed inside E:\\WORKSPACE\\MUALNURDARZA."
            )
        up_one = _canonicalize_path("..", cwd=cwd)
        if not is_path_allowed(up_one, cwd=None, extra_paths=extra_paths):
            return (
                "Vault-only isolation: parent directory traversal '..' escapes "
                "E:\\WORKSPACE\\MUALNURDARZA."
            )

    if cwd:
        norm_cwd = _canonicalize_path(cwd)
        is_host_cwd = bool(
            re.match(r"^[a-z]:/users/[^/]+/appdata/local/claude[^/]*/local-agent-mode-sessions/.+/host-cwd$", norm_cwd)
        )
        if not is_host_cwd and not is_path_allowed(cwd, cwd=None, extra_paths=extra_paths):
            if BARE_SCAN_CMD_RE.search(command) and not candidates:
                return (
                    f"Vault-only isolation: command runs in '{cwd}' outside E:\\WORKSPACE\\MUALNURDARZA "
                    "without an explicit path inside the vault."
                )

    return None


def _handle_guard(payload: dict) -> int:
    session_id = payload.get("session_id")
    tool_name = payload.get("tool_name") or ""
    tool_input = payload.get("tool_input") or {}
    cwd = payload.get("cwd")
    extra_paths = _load_extra_paths(session_id)

    if tool_name in ("Read", "Edit", "Write", "NotebookEdit"):
        target = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
        if target and not is_path_allowed(target, cwd=cwd, extra_paths=extra_paths):
            return _deny(
                f"Vault-only isolation: {tool_name} target '{target}' is outside "
                "E:\\WORKSPACE\\MUALNURDARZA and was not explicitly mentioned by the user in this session."
            )
        return 0

    if tool_name in ("Grep", "Glob"):
        pattern = str(tool_input.get("pattern") or "")
        if PARENT_TRAVERSAL_RE.search(pattern):
            return _deny(
                f"Vault-only isolation: {tool_name} pattern '{pattern}' contains parent traversal '..'."
            )
        target = tool_input.get("path") or ""
        if target:
            if not is_path_allowed(target, cwd=cwd, extra_paths=extra_paths):
                return _deny(
                    f"Vault-only isolation: {tool_name} path '{target}' is outside "
                    "E:\\WORKSPACE\\MUALNURDARZA and was not explicitly mentioned by the user in this session."
                )
        else:
            if not cwd or not is_path_allowed(cwd, cwd=None, extra_paths=extra_paths):
                return _deny(
                    f"Vault-only isolation: {tool_name} without explicit 'path' cannot run when cwd "
                    f"('{cwd}') is outside E:\\WORKSPACE\\MUALNURDARZA. Pass path inside the vault."
                )
        return 0

    if tool_name in ("Bash", "mcp__workspace__bash"):
        command = str(tool_input.get("command") or "")
        err = _check_bash_command(command, cwd=cwd, extra_paths=extra_paths)
        if err:
            return _deny(err)
        return 0

    return 0


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    mode = args[0] if args else "guard"
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except Exception:
        return 0

    if mode == "prompt":
        return _handle_prompt(payload)
    if mode == "guard":
        return _handle_guard(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
