#!/usr/bin/env python3
"""
SINKRONISASI-VAULT-HARIAN.py
Skrip otomasi pemeliharaan harian vault MUALNURDARZA (Mode Report-Only 3-Tingkat).

Fungsi:
  1. Auto-Quarantine: Pindahkan berkas .md liar di root vault ke SECOND-BRAIN/INBOX/
  2. Broken Wikilink Scanner (Report-Only): Strip fenced code blocks, indeks seluruh
     direktori termasuk DELIVERABLES/, dan klasifikasikan tautan rusak ke 3 tingkat
     (Tingkat 1: Remap, Tingkat 2: Delink/Skill/Noise, Tingkat 3: Kandidat Wiki Baru)
     TANPA membuat stub otomatis di SECOND-BRAIN/WIKI/
  3. Zero-Quote Audit: Deteksi tautan internal yang terbungkus kutip atau backtick
  4. Git Status Report: Ringkasan kondisi repositori git vault
  5. Sweep INBOX: Inventaris berkas pending kristalisasi di SECOND-BRAIN/INBOX/
  6. Log Writer: Tulis laporan ke SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md

Aturan:
  - Zero Emoji: Tidak ada karakter emoji dalam output maupun berkas log
  - Obsidian Zero-Quote Policy: Tautan internal tidak dibungkus tanda petik/backtick
  - UPPERCASE naming: Nama berkas log SYNC-YYYYMMDD.md (2 kata kapital)
  - Zero Root File: Hanya berkas/direktori resmi pada ROOT_ALLOWED di root vault
"""

import argparse
import glob
import json
import os
import re
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

# ─── Konfigurasi Dinamis ──────────────────────────────────────────────────────

def resolve_vault_root() -> Path:
    """Deteksi akar vault secara dinamis dari lokasi skrip tanpa hardcoded session ID."""
    script_vault = Path(__file__).resolve().parent.parent
    if (script_vault / "CLAUDE.md").exists():
        return script_vault

    for candidate_str in glob.glob("/sessions/*/mnt/MUALNURDARZA"):
        candidate = Path(candidate_str)
        try:
            if candidate.exists() and (candidate / "CLAUDE.md").exists():
                return candidate
        except OSError:
            continue

    win_default = Path(r"E:\WORKSPACE\MUALNURDARZA")
    try:
        if win_default.exists() and (win_default / "CLAUDE.md").exists():
            return win_default
    except OSError:
        pass

    print("[ERROR] Vault MUALNURDARZA tidak ditemukan secara dinamis.", file=sys.stderr)
    sys.exit(1)


VAULT = resolve_vault_root()
SCAN_DIRS = ["SECOND-BRAIN", "WORKFLOWS", "TEMPLATES", "ARCHITECTURE", "DELIVERABLES"]
SKIP_DIR_NAMES = {"STAGING-CLAUDE", ".git", ".obsidian", ".claude", "TOOLS", "node_modules", "MEMORY"}

WIKI_DIR = VAULT / "SECOND-BRAIN" / "WIKI"
INBOX_DIR = VAULT / "SECOND-BRAIN" / "INBOX"
LOGS_DIR = VAULT / "SECOND-BRAIN" / "LOGS"
MEMORY_DIR = VAULT / "SECOND-BRAIN" / "MEMORY"
SKILLS_DIR = VAULT / ".claude" / "skills"
AGENTS_DIR = VAULT / ".claude" / "agents"

ROOT_ALLOWED = {
    "CLAUDE.md", ".gitignore", ".mcp.json", "skills-lock.json",
    ".gitmodules", ".claudian", ".obsidian", ".claude", ".git",
    "WORKFLOWS", "TEMPLATES", "SCRIPTS", "SECOND-BRAIN", "DELIVERABLES",
    "EXCALIDRAW", "RESOURCE", "TOOLS", "ARCHITECTURE",
}

TEMPLATE_PLACEHOLDERS = {
    "DOKUMEN-TERKAIT-1", "DOKUMEN-TERKAIT-2", "KODE-ERR-001",
    "JUDUL-MANUAL-MUTU", "NAMA-PENULIS", "NILAI-MIN",
    "KODE-REGULASI/MM-INDUK",
    "NAMA-PERALATAN-/-INSTRUMEN-/-ALUR-TEKNIS-OPERASIONAL",
    "WIKILINKS", "WIKILINK", "NAMA-CATATAN", "NAMA-KONSEP-KAPITAL",
    "NAMA-CATATAN-WIKI", "NAMA-SOP-WORKFLOW", "NAMA-SIMPUL",
}

ROOT_CANONICAL = {"CLAUDE.MD", "CLAUDE"}

WIB_TZ = timezone(timedelta(hours=7))


# ─── Utilitas ─────────────────────────────────────────────────────────────────

def now_wib() -> str:
    return datetime.now(WIB_TZ).strftime("%Y-%m-%d %H:%M:%S WIB")


def today_iso() -> str:
    return datetime.now(WIB_TZ).strftime("%Y-%m-%d")


def today_compact() -> str:
    return datetime.now(WIB_TZ).strftime("%Y%m%d")


def strip_fenced_code_blocks(content: str) -> str:
    """Hapus blok kode berpagar (``` dan ~~~) sebelum ekstraksi wikilink."""
    cleaned = re.sub(r"```[\s\S]*?```", "", content)
    cleaned = re.sub(r"~~~[\s\S]*?~~~", "", cleaned)
    return cleaned


def extract_wikilinks(content: str) -> set[str]:
    """Ekstrak target tautan kurung siku ganda dari konten Markdown non-kode."""
    cleaned = strip_fenced_code_blocks(content)
    raw = re.findall(r"(!?)\[\[([^\]|#\n]+?)(?:#[^\]|\n]+)?(?:\|[^\]\n]+)?\]\]", cleaned)
    result: set[str] = set()
    for prefix, link in raw:
        if prefix == "!":
            continue
        link = link.strip()
        if not link or re.match(r"^[.\s]+$", link):
            continue
        normalized = re.sub(r"\s+", "-", link).upper()
        result.add(normalized)
    return result


def iter_markdown_files(base_dirs: list[str], include_logs: bool = False) -> list[Path]:
    """Kumpulkan seluruh berkas .md di direktori target dengan mengecualikan area staging."""
    files: list[Path] = []
    for folder_name in base_dirs:
        folder = VAULT / folder_name
        if not folder.exists():
            continue
        for root, dirs, filenames in os.walk(folder):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIR_NAMES)
            rel_root = Path(root).relative_to(VAULT).as_posix()
            if not include_logs and (rel_root == "SECOND-BRAIN/LOGS" or rel_root.startswith("SECOND-BRAIN/LOGS/")):
                continue
            if rel_root == "SECOND-BRAIN/MEMORY" or rel_root.startswith("SECOND-BRAIN/MEMORY/"):
                continue
            for fn in sorted(filenames):
                if fn.endswith(".md"):
                    files.append(Path(root) / fn)
    return files


def build_vault_index(scan_dirs: list[str]) -> tuple[dict[str, list[Path]], set[str], set[str]]:
    """Bangun indeks nama berkas (stem & relative path) -> daftar Path."""
    index: dict[str, list[Path]] = {}
    compact_map: dict[str, str] = {}

    def register(md_file: Path) -> None:
        stem = md_file.stem.upper()
        index.setdefault(stem, [])
        if md_file not in index[stem]:
            index[stem].append(md_file)
        rel_no_ext = md_file.relative_to(VAULT).with_suffix("").as_posix().upper()
        index.setdefault(rel_no_ext, [])
        if md_file not in index[rel_no_ext]:
            index[rel_no_ext].append(md_file)
        compact_map[re.sub(r"[-_\s]", "", stem)] = stem

    root_claude = VAULT / "CLAUDE.md"
    if root_claude.exists():
        register(root_claude)

    for md_file in iter_markdown_files(scan_dirs, include_logs=False):
        register(md_file)

    known_agents = {
        "ORKESTRATOR", "ANALIS", "KURATOR", "PEREKAYASA", "PERANCANG",
        "AUDITOR", "PENGUJI", "PENYUSUN", "VISUALISATOR", "SUTRADARA",
    }

    skill_names: set[str] = set()
    try:
        if SKILLS_DIR.exists():
            for entry in SKILLS_DIR.iterdir():
                if entry.is_dir():
                    skill_names.add(entry.name.upper())
    except OSError:
        registry_path = VAULT / "ARCHITECTURE" / "SKILL-REGISTRY.md"
        if registry_path.exists():
            reg_text = registry_path.read_text(encoding="utf-8", errors="ignore")
            for match in re.findall(r"\.claude/skills/([A-Za-z0-9_-]+)/", reg_text):
                skill_names.add(match.upper())

    agent_names: set[str] = set(known_agents)
    try:
        if AGENTS_DIR.exists():
            for entry in AGENTS_DIR.iterdir():
                if entry.is_file() and entry.suffix == ".md":
                    agent_names.add(entry.stem.upper())
    except OSError:
        pass

    return index, skill_names, agent_names


# ─── Modul 1: Auto-Quarantine Root ────────────────────────────────────────────

def audit_root(dry_run: bool = False) -> tuple[list[str], list[str]]:
    """Periksa kebersihan root vault terhadap aturan Zero Root File Policy."""
    violations: list[str] = []
    quarantined: list[str] = []

    if not VAULT.exists():
        return violations, quarantined

    for item in sorted(VAULT.iterdir(), key=lambda p: p.name.lower()):
        name = item.name
        if name in ROOT_ALLOWED:
            continue

        if item.is_file() and item.suffix.lower() == ".md":
            dest = INBOX_DIR / item.name
            if dest.exists():
                dest = INBOX_DIR / f"QUARANTINE-{today_compact()}-{item.name}"
            if dry_run:
                quarantined.append(f"{name} -> SECOND-BRAIN/INBOX/{dest.name} [DRY-RUN]")
            else:
                try:
                    INBOX_DIR.mkdir(parents=True, exist_ok=True)
                    item.rename(dest)
                    quarantined.append(f"{name} -> SECOND-BRAIN/INBOX/{dest.name}")
                except Exception as exc:
                    violations.append(f"{name} [GAGAL pindah: {exc}]")
        elif item.is_file():
            violations.append(f"{name} [berkas non-standar, perlu tinjauan manual]")
        elif item.is_dir():
            violations.append(f"{name}/ [direktori non-standar di root, perlu tinjauan manual]")

    return violations, quarantined


# ─── Modul 2: Broken Wikilink Scanner & 3-Tier Triage (Report-Only) ───────────

def scan_wikilinks_and_quotes() -> tuple[dict[str, dict], list[tuple[str, int, str]]]:
    """
    Pindai seluruh berkas Markdown di SCAN_DIRS + CLAUDE.md.
    Mengembalikan:
      - triaged_broken: dict {target: {"tier": 1|2|3, "recommendation": str, "sources": [str]}}
      - quoted_violations: list [(rel_path, line_no, snippet)]
    """
    vault_index, skill_names, agent_names = build_vault_index(SCAN_DIRS)
    compact_lookup = {re.sub(r"[-_\s]", "", k): k for k in vault_index if "/" not in k}

    scan_paths: list[Path] = []
    root_claude = VAULT / "CLAUDE.md"
    if root_claude.exists():
        scan_paths.append(root_claude)
    scan_paths.extend(iter_markdown_files(SCAN_DIRS, include_logs=False))

    raw_broken: dict[str, list[str]] = {}
    quoted_violations: list[tuple[str, int, str]] = []
    quote_pattern = re.compile(r'(["\'\`])\[\[([^\]]+)\]\]\1')

    for md_file in scan_paths:
        try:
            content = md_file.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        rel = md_file.relative_to(VAULT).as_posix()

        # Cek pelanggaran Zero-Quote Policy pada konten non-pagar
        cleaned = strip_fenced_code_blocks(content)
        for idx, line in enumerate(cleaned.splitlines(), 1):
            for match in quote_pattern.finditer(line):
                quoted_violations.append((rel, idx, match.group(0)))

        links = extract_wikilinks(content)
        for link in links:
            if link in TEMPLATE_PLACEHOLDERS or link in ROOT_CANONICAL:
                continue
            target_stem = Path(link).stem.upper() if "/" in link else link
            if link not in vault_index and target_stem not in vault_index:
                raw_broken.setdefault(link, [])
                if rel not in raw_broken[link]:
                    raw_broken[link].append(rel)

    triaged_broken: dict[str, dict] = {}
    for link, sources in sorted(raw_broken.items()):
        compact = re.sub(r"[-_\s]", "", link)
        if compact in compact_lookup:
            tier = 1
            rec = f"Tingkat 1 (Remap): petakan ke `{compact_lookup[compact]}`"
        elif link in skill_names or link in agent_names or " " in link:
            tier = 2
            rec = "Tingkat 2 (Delink): hapus kurung siku ganda (modul skill/agen/frasa kasual)"
        else:
            tier = 3
            rec = f"Tingkat 3 (Kandidat Wiki): kurasi manual ke `SECOND-BRAIN/WIKI/{link}.md`"

        triaged_broken[link] = {
            "tier": tier,
            "recommendation": rec,
            "sources": sources,
        }

    return triaged_broken, quoted_violations


# ─── Modul 3: Git Status ──────────────────────────────────────────────────────

def git_status() -> dict:
    """Ambil ringkasan status repositori git vault."""
    result = {
        "branch": "unknown",
        "last_commit": "unknown",
        "modified": 0,
        "untracked": 0,
        "deleted": 0,
        "error": None,
    }

    if not (VAULT / ".git").exists():
        result["error"] = "Repositori git tidak ditemukan."
        return result

    def run_git(args: list[str]) -> str:
        try:
            out = subprocess.check_output(
                ["git", "-C", str(VAULT)] + args,
                stderr=subprocess.DEVNULL,
                text=True,
            )
            return out.strip()
        except Exception:
            return ""

    result["branch"] = run_git(["rev-parse", "--abbrev-ref", "HEAD"]) or "unknown"
    result["last_commit"] = run_git(["log", "-1", "--format=%h -- %s (%ai)"]) or "Tidak ada commit"

    for line in run_git(["status", "--short", "--untracked-files=all"]).splitlines():
        if not line.strip():
            continue
        code = line[:2].strip()
        if "D" in code:
            result["deleted"] += 1
        elif code == "??":
            result["untracked"] += 1
        else:
            result["modified"] += 1

    return result


# ─── Modul 4: Sweep INBOX ─────────────────────────────────────────────────────

def sweep_inbox() -> list[str]:
    """Inventaris berkas di INBOX yang belum dikristalisasi."""
    if not INBOX_DIR.exists():
        return []
    return sorted(
        f.name for f in INBOX_DIR.iterdir()
        if f.is_file() and f.name != ".gitkeep"
    )


# ─── Modul 4B: Context Anti-Regression Guardrails ────────────────────────────

CLAUDE_MD_MAX_BYTES = 10240
SKILL_FM_WARN_CHARS = 12000


def check_context_guardrails() -> list[dict[str, str]]:
    """Periksa indikator regresi pembengkakan konteks sesi secara non-destruktif."""
    checks: list[dict[str, str]] = []

    # 1. Ukuran CLAUDE.md
    claude_md = VAULT / "CLAUDE.md"
    try:
        size_b = claude_md.stat().st_size
        status = "OK" if size_b <= CLAUDE_MD_MAX_BYTES else "WARN"
        detail = f"{size_b} B (batas {CLAUDE_MD_MAX_BYTES} B)"
        checks.append({"name": "CLAUDE.md Size", "status": status, "detail": detail})
    except OSError as exc:
        checks.append({"name": "CLAUDE.md Size", "status": "SKIP", "detail": f"Tidak terbaca: {exc}"})

    # 2. Kebersihan .mcp.json (tanpa UTF-8 BOM dan tanpa server rea)
    mcp_json = VAULT / ".mcp.json"
    try:
        raw = mcp_json.read_bytes()
        has_bom = raw.startswith(b"\xef\xbb\xbf")
        data = json.loads(raw.decode("utf-8-sig"))
        servers = list(data.get("mcpServers", {}).keys())
        has_rea = "rea" in servers
        if has_bom or has_rea:
            issues = []
            if has_bom:
                issues.append("UTF-8 BOM aktif")
            if has_rea:
                issues.append("server rea masih terdaftar")
            checks.append({
                "name": ".mcp.json Hygiene",
                "status": "WARN",
                "detail": f"{', '.join(issues)} (servers: {', '.join(servers)})",
            })
        else:
            checks.append({
                "name": ".mcp.json Hygiene",
                "status": "OK",
                "detail": f"Tanpa BOM, bebas rea ({len(servers)} server: {', '.join(servers)})",
            })
    except PermissionError:
        checks.append({
            "name": ".mcp.json Hygiene",
            "status": "SKIP",
            "detail": "Terproteksi sandbox Cowork; verifikasi via MONITOR-SISTEM.ps1 di host",
        })
    except (OSError, ValueError) as exc:
        checks.append({"name": ".mcp.json Hygiene", "status": "WARN", "detail": f"Gagal baca: {exc}"})

    # 3. ENABLE_TOOL_SEARCH di .claude/settings.json
    settings_path = VAULT / ".claude" / "settings.json"
    try:
        s_data = json.loads(settings_path.read_text(encoding="utf-8"))
        ets = str(s_data.get("env", {}).get("ENABLE_TOOL_SEARCH", "")).lower()
        if ets == "true":
            checks.append({
                "name": "ENABLE_TOOL_SEARCH",
                "status": "OK",
                "detail": "Aktif (true) untuk deferred loading MCP",
            })
        else:
            checks.append({
                "name": "ENABLE_TOOL_SEARCH",
                "status": "WARN",
                "detail": f"Nilai saat ini '{ets or 'tidak diset'}' (seharusnya 'true')",
            })
    except PermissionError:
        checks.append({
            "name": "ENABLE_TOOL_SEARCH",
            "status": "SKIP",
            "detail": "Terproteksi sandbox Cowork; verifikasi di host",
        })
    except (OSError, ValueError) as exc:
        checks.append({"name": "ENABLE_TOOL_SEARCH", "status": "WARN", "detail": f"Gagal baca: {exc}"})

    # 4. Anggaran frontmatter skill aktif (.claude/skills/*/SKILL.md)
    try:
        active_count = 0
        disabled_count = 0
        active_fm_chars = 0
        for entry in sorted(SKILLS_DIR.iterdir(), key=lambda p: p.name.lower()):
            if not entry.is_dir():
                continue
            sm = entry / "SKILL.md"
            if not sm.exists():
                continue
            txt = sm.read_text(encoding="utf-8", errors="ignore")
            m = re.match(r"^---\r?\n(.*?)\r?\n---", txt, re.S)
            if not m:
                continue
            fm_block = m.group(1)
            if re.search(r"(?mi)^disable-model-invocation\s*:\s*true\b", fm_block):
                disabled_count += 1
            else:
                active_count += 1
                active_fm_chars += len(fm_block)
        status = "OK" if active_fm_chars <= SKILL_FM_WARN_CHARS else "WARN"
        checks.append({
            "name": "Skill Frontmatter Budget",
            "status": status,
            "detail": f"{active_count} aktif ({active_fm_chars} char, batas {SKILL_FM_WARN_CHARS}), {disabled_count} manual-only",
        })
    except OSError as exc:
        checks.append({"name": "Skill Frontmatter Budget", "status": "SKIP", "detail": f"Tidak terbaca: {exc}"})

    # 5. Isolasi direktori skill induk (E:\WORKSPACE\.claude\skills)
    # Di Cowork Linux VM, VAULT.parent adalah /sessions/<id>/mnt (berisi .claude/skills bawaan Cowork),
    # sedangkan E:\WORKSPACE ter-mount di VAULT.parent / "WORKSPACE".
    if (VAULT.parent / "WORKSPACE" / "MUALNURDARZA").exists():
        parent_workspace = VAULT.parent / "WORKSPACE"
    else:
        parent_workspace = VAULT.parent
    parent_skills = parent_workspace / ".claude" / "skills"
    try:
        if parent_skills.exists():
            dirs = sorted(p.name for p in parent_skills.iterdir() if p.is_dir())
            if dirs:
                checks.append({
                    "name": "Parent Skills Isolation",
                    "status": "WARN",
                    "detail": f"{len(dirs)} modul liar di induk workspace: {', '.join(dirs[:5])}",
                })
            else:
                checks.append({
                    "name": "Parent Skills Isolation",
                    "status": "OK",
                    "detail": "0 modul liar di induk workspace",
                })
        else:
            checks.append({
                "name": "Parent Skills Isolation",
                "status": "OK",
                "detail": "Direktori skill induk tidak ada (bersih)",
            })
    except OSError:
        checks.append({
            "name": "Parent Skills Isolation",
            "status": "SKIP",
            "detail": "Di luar batas isolasi sandbox; verifikasi via MONITOR-SISTEM.ps1 di host",
        })

    return checks


# ─── Modul 5: Log Writer ──────────────────────────────────────────────────────

def build_log_markdown(
    violations: list[str],
    quarantined: list[str],
    broken: dict[str, dict],
    quoted_violations: list[tuple[str, int, str]],
    git: dict,
    inbox_items: list[str],
    context_checks: list[dict[str, str]],
) -> tuple[Path, str]:
    log_filename = f"SYNC-{today_compact()}.md"
    log_path = LOGS_DIR / log_filename

    total_broken = len(broken)
    total_quoted = len(quoted_violations)
    root_ok = len(violations) == 0 and len(quarantined) == 0

    tier_counts = {
        1: sum(1 for v in broken.values() if v["tier"] == 1),
        2: sum(1 for v in broken.values() if v["tier"] == 2),
        3: sum(1 for v in broken.values() if v["tier"] == 3),
    }

    lines = [
        f"# LOG SINKRONISASI HARIAN -- {today_iso()}",
        "",
        "**Dieksekusi oleh**: Skrip `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` (mode report-only 3-tingkat)",
        f"**Waktu Eksekusi**: {now_wib()}",
        "**Lokasi Vault**: `E:\\WORKSPACE\\MUALNURDARZA`",
        "",
        "---",
        "",
        "## 1. AUDIT BROKEN WIKILINKS & ZERO-QUOTE (REPORT-ONLY)",
        "",
        f"Pindaian pada: `CLAUDE.md`, {', '.join(f'`{d}/`' for d in SCAN_DIRS)} (blok kode berpagar dikecualikan).",
        "",
    ]

    if broken:
        lines += [
            f"**Total tautan rusak: {total_broken}** (Tingkat 1 Remap: {tier_counts[1]} | Tingkat 2 Delink: {tier_counts[2]} | Tingkat 3 Kandidat Wiki: {tier_counts[3]})",
            "",
            "| Target Tautan | Tingkat & Rekomendasi | Berkas Sumber |",
            "| :--- | :--- | :--- |",
        ]
        for link, info in sorted(broken.items()):
            src_str = "<br>".join(f"`{s}`" for s in info["sources"])
            lines.append(f"| `{link}` | {info['recommendation']} | {src_str} |")
        lines.append("")
    else:
        lines += ["**Tidak ada tautan rusak terdeteksi.**", ""]

    if quoted_violations:
        lines += [
            f"**Pelanggaran Zero-Quote Policy: {total_quoted}**",
            "",
            "| Berkas Sumber | Baris | Pola Terdeteksi |",
            "| :--- | ---: | :--- |",
        ]
        for rel, line_no, snippet in quoted_violations:
            lines.append(f"| `{rel}` | {line_no} | `{snippet}` |")
        lines.append("")
    else:
        lines += ["**Zero-Quote Policy: BERSIH (0 pelanggaran).**", ""]

    lines += [
        "---",
        "",
        "## 2. SWEEP INBOX SECOND BRAIN",
        "",
        "Lokasi: `SECOND-BRAIN/INBOX/`",
        "",
    ]
    if inbox_items:
        lines += [
            f"**{len(inbox_items)} item belum dikristalisasi:**",
            "",
            "| Berkas |",
            "| :--- |",
        ]
        for item in inbox_items:
            lines.append(f"| `{item}` |")
        lines.append("")
    else:
        lines += ["**BERSIH -- tidak ada item pending kristalisasi.**", ""]

    lines += [
        "---",
        "",
        "## 3. AUDIT KEBERSIHAN ROOT VAULT",
        "",
    ]
    if quarantined:
        lines += [
            f"**{len(quarantined)} berkas liar dikarantina:**",
            "",
            "| Berkas | Tujuan |",
            "| :--- | :--- |",
        ]
        for q in quarantined:
            parts = q.split(" -> ", 1)
            lines.append(f"| `{parts[0]}` | `{parts[1] if len(parts) > 1 else '-'}` |")
        lines.append("")
    if violations:
        lines += [
            f"**{len(violations)} item perlu tinjauan manual:**",
            "",
            "| Item | Keterangan |",
            "| :--- | :--- |",
        ]
        for v in violations:
            parts = v.split(" [", 1)
            keterangan = parts[1].rstrip("]") if len(parts) > 1 else "-"
            lines.append(f"| `{parts[0]}` | {keterangan} |")
        lines.append("")
    if root_ok:
        lines += ["**Root vault BERSIH -- tidak ada pelanggaran Zero Root File.**", ""]

    lines += [
        "---",
        "",
        "## 4. STATUS REPOSITORI GIT",
        "",
        f"**Cabang aktif**: `{git['branch']}`",
        f"**Commit terakhir**: `{git['last_commit']}`",
        "",
        "| Kategori | Jumlah |",
        "| :--- | ---: |",
        f"| Berkas dimodifikasi | {git['modified']} |",
        f"| Berkas dihapus | {git['deleted']} |",
        f"| Berkas untracked | {git['untracked']} |",
        "",
    ]
    if git.get("error"):
        lines += [f"**Catatan**: {git['error']}", ""]

    lines += [
        "---",
        "",
        "## 5. GUARDRAIL ANTI-REGRESI KONTEKS",
        "",
        "| Pemeriksaan | Status | Keterangan |",
        "| :--- | :--- | :--- |",
    ]
    for chk in context_checks:
        lines.append(f"| {chk['name']} | `{chk['status']}` | {chk['detail']} |")
    lines.append("")

    warn_count = sum(1 for c in context_checks if c["status"] == "WARN")
    ok_count = sum(1 for c in context_checks if c["status"] == "OK")
    skip_count = sum(1 for c in context_checks if c["status"] == "SKIP")

    lines += [
        "---",
        "",
        "## 6. RINGKASAN EKSEKUTIF",
        "",
        "```text",
        f"STATUS VAULT MUALNURDARZA -- {today_iso()}",
        "=" * 50,
        "",
        f"[WIKILINKS]  {total_broken} tautan rusak (T1:{tier_counts[1]} T2:{tier_counts[2]} T3:{tier_counts[3]}) | 0 stub otomatis | {total_quoted} zero-quote",
        f"[INBOX]      {len(inbox_items)} item pending kristalisasi",
        f"[ROOT]       {'BERSIH' if root_ok else str(len(quarantined)) + ' dikarantina, ' + str(len(violations)) + ' perlu tinjauan'}",
        f"[CONTEXT]    OK: {ok_count} | WARN: {warn_count} | SKIP: {skip_count}",
        f"[GIT]        Cabang: {git['branch']} | Modified: {git['modified']} | Untracked: {git['untracked']}",
        "```",
        "",
        "---",
        "",
        "**Squad Execution Log:**",
        "- **Direktorat**: `Direktorat I: Bisnis & Pengetahuan`",
        "- **Agent Pelaksana**: `KURATOR` (Riset, Second Brain, & RAG)",
        f"- **Tugas**: Sinkronisasi dan audit harian vault MUALNURDARZA tanggal {today_iso()}",
        "- **Skill Terkait**: `FILE-ORGANIZER`, `WIKI-LINK-RESOLVER`",
        f"- **Lokasi Berkas**: `SECOND-BRAIN/LOGS/{log_filename}`",
    ]

    return log_path, "\n".join(lines) + "\n"


# ─── Main ─────────────────────────────────────────────────────────────────────

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Pemeliharaan harian vault MUALNURDARZA (report-only 3-tingkat)."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulasi pemindaian tanpa memindahkan berkas root atau menulis berkas log.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    mode_label = "DRY-RUN" if args.dry_run else "AKTIF"
    print(f"[SINKRONISASI-VAULT-HARIAN] Mulai ({mode_label}) -- {now_wib()}")
    print(f"Vault: {VAULT}")

    print("[1/6] Audit kebersihan root vault...")
    violations, quarantined = audit_root(dry_run=args.dry_run)
    print(f"      Dikarantina: {len(quarantined)} | Pelanggaran manual: {len(violations)}")

    print("[2/6] Pemindaian broken wikilinks & zero-quote (report-only)...")
    broken, quoted_violations = scan_wikilinks_and_quotes()
    print(f"      Tautan rusak: {len(broken)} | Pelanggaran Zero-Quote: {len(quoted_violations)}")

    print("[3/6] Pemeriksaan status git...")
    git = git_status()
    print(f"      Cabang: {git['branch']} | Modified: {git['modified']} | Untracked: {git['untracked']}")

    print("[4/6] Sweep INBOX...")
    inbox_items = sweep_inbox()
    print(f"      INBOX: {len(inbox_items)} item pending")

    print("[5/6] Pemeriksaan guardrail anti-regresi konteks...")
    context_checks = check_context_guardrails()
    for chk in context_checks:
        print(f"      [{chk['status']}] {chk['name']}: {chk['detail']}")

    log_path, log_content = build_log_markdown(
        violations, quarantined, broken, quoted_violations, git, inbox_items, context_checks
    )

    if args.dry_run:
        print(f"[6/6] [DRY-RUN] Log tidak ditulis ke disk (target: {log_path})")
    else:
        print("[6/6] Menulis log harian...")
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        log_path.write_text(log_content, encoding="utf-8")
        print(f"      Log: {log_path}")

    print(f"\n[SELESAI] Sinkronisasi vault selesai -- {now_wib()}")
    print("\nRingkasan:")
    print(f"  Wikilink rusak  : {len(broken)} (mode report-only, 0 stub otomatis)")
    print(f"  Zero-Quote      : {len(quoted_violations)} pelanggaran")
    print(f"  INBOX pending   : {len(inbox_items)}")
    print(f"  Root quarantine : {len(quarantined)}")
    print(f"  Root manual     : {len(violations)}")
    print(f"  Context guard   : {sum(1 for c in context_checks if c['status'] == 'OK')} OK, {sum(1 for c in context_checks if c['status'] == 'WARN')} WARN, {sum(1 for c in context_checks if c['status'] == 'SKIP')} SKIP")


if __name__ == "__main__":
    main()
