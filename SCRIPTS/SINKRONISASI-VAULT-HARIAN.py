#!/usr/bin/env python3
"""
SINKRONISASI-VAULT-HARIAN.py
Skrip otomasi pemeliharaan harian vault MUALNURDARZA.

Fungsi:
  1. Auto-Quarantine: Pindahkan berkas liar di root vault ke SECOND-BRAIN/INBOX/
  2. Broken Wikilink Scanner: Identifikasi [[wikilinks]] tanpa target fisik
  3. Auto-Stub Generator: Buat berkas canonical stub untuk wikilink yang rusak
  4. Git Status Report: Ringkasan kondisi repositori git
  5. Log Writer: Tulis laporan ke SECOND-BRAIN/LOGS/DAILY-SYNC-YYYY-MM-DD.md

Aturan:
  - Zero Emoji: Tidak ada karakter emoji dalam output apapun
  - Obsidian Zero-Quote Policy: [[wikilinks]] tidak dibungkus tanda petik
  - UPPERCASE naming: Semua berkas yang dibuat mengikuti konvensi kapital 1-4 kata
  - Zero Root File: Hanya CLAUDE.md, .gitignore, .mcp.json, skills-lock.json di root
"""

import os
import re
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

# ─── Konfigurasi ──────────────────────────────────────────────────────────────

VAULT = Path(r"E:\WORKSPACE\MUALNURDARZA")

# Deteksi otomatis jalur Linux VM jika berjalan di Linux
# Gunakan try/except karena path Windows menghasilkan PermissionError di Linux
try:
    _vault_exists = VAULT.exists()
except (PermissionError, OSError):
    _vault_exists = False

if not _vault_exists:
    import glob
    _session_candidates = glob.glob("/sessions/*/mnt/MUALNURDARZA")
    if _session_candidates and Path(_session_candidates[0]).exists():
        VAULT = Path(_session_candidates[0])
    else:
        VAULT = Path("/sessions/vibrant-dazzling-tesla/mnt/MUALNURDARZA")

SCAN_DIRS = ["SECOND-BRAIN", "WORKFLOWS", "TEMPLATES", "ARCHITECTURE"]
WIKI_DIR  = VAULT / "SECOND-BRAIN" / "WIKI"
INBOX_DIR = VAULT / "SECOND-BRAIN" / "INBOX"
LOGS_DIR  = VAULT / "SECOND-BRAIN" / "LOGS"

# Berkas konfigurasi resmi yang diizinkan di root vault
ROOT_ALLOWED = {
    "CLAUDE.md", ".gitignore", ".mcp.json", "skills-lock.json",
    ".gitmodules", ".claudian", ".obsidian", ".claude", ".git",
    "WORKFLOWS", "TEMPLATES", "SCRIPTS", "SECOND-BRAIN", "DELIVERABLES",
    "EXCALIDRAW", "RESOURCE", "TOOLS", "ARCHITECTURE",
}

# Placeholder wikilink yang sengaja dalam dokumen template/sintaks — dikecualikan dari scan
TEMPLATE_PLACEHOLDERS = {
    "DOKUMEN-TERKAIT-1", "DOKUMEN-TERKAIT-2", "KODE-ERR-001",
    "JUDUL-MANUAL-MUTU", "NAMA-PENULIS", "NILAI-MIN",
    # Placeholder ilustratif dari template dan sintaks
    "KODE-REGULASI/MM-INDUK",
    "NAMA-PERALATAN-/-INSTRUMEN-/-ALUR-TEKNIS-OPERASIONAL",
    "WIKILINKS", "WIKILINK", "NAMA-CATATAN", "NAMA-KONSEP-KAPITAL",
    "CUSTOMER-PERCEIVED-VALUE", "THEMATIC-ANALYSIS",
}

# Berkas kanonikal di root vault yang dirujuk via wikilink (bukan di WIKI/)
ROOT_CANONICAL = {
    "CLAUDE.MD", "CLAUDE", "CLAUDE.MD",
}

# ─── Utilitas ─────────────────────────────────────────────────────────────────

def now_iso() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S WIB")

def today_str() -> str:
    return date.today().strftime("%Y-%m-%d")

def extract_wikilinks(content: str) -> set[str]:
    """Ekstrak target [[wikilinks]] dari konten Markdown."""
    raw = re.findall(r"\[\[([^\]|#\n]+?)(?:\|[^\]]*?)?\]\]", content)
    result = set()
    for link in raw:
        link = link.strip()
        # Abaikan placeholder ellipsis atau link kosong
        if not link or re.match(r"^[.\s]+$", link):
            continue
        # Normalisasi: ganti spasi dengan tanda hubung, uppercase
        normalized = re.sub(r"\s+", "-", link).upper()
        result.add(normalized)
    return result

def build_vault_index(scan_dirs: list[str]) -> dict[str, Path]:
    """Bangun indeks nama berkas (tanpa ekstensi) -> Path untuk seluruh vault."""
    index: dict[str, Path] = {}
    for folder_name in scan_dirs:
        folder = VAULT / folder_name
        if not folder.exists():
            continue
        for md_file in folder.rglob("*.md"):
            stem = md_file.stem.upper()
            index[stem] = md_file
    # Tambah WIKI ke indeks
    if WIKI_DIR.exists():
        for md_file in WIKI_DIR.rglob("*.md"):
            index[md_file.stem.upper()] = md_file
    return index

# ─── Modul 1: Auto-Quarantine Root ────────────────────────────────────────────

def audit_root() -> tuple[list[str], list[str]]:
    """
    Periksa root vault.
    Returns: (violations, quarantined)
    """
    violations = []
    quarantined = []

    if not VAULT.exists():
        return violations, quarantined

    for item in VAULT.iterdir():
        name = item.name
        # Abaikan berkas tersembunyi konfigurasi sistem
        if name.startswith(".") and name in ROOT_ALLOWED:
            continue
        if name in ROOT_ALLOWED:
            continue

        # Berkas Markdown liar di root
        if item.is_file() and item.suffix.lower() == ".md":
            dest = INBOX_DIR / item.name
            try:
                INBOX_DIR.mkdir(parents=True, exist_ok=True)
                # Hindari overwrite jika target sudah ada
                if dest.exists():
                    dest = INBOX_DIR / f"QUARANTINE-{today_str()}-{item.name}"
                item.rename(dest)
                quarantined.append(f"{name} -> SECOND-BRAIN/INBOX/{dest.name}")
            except Exception as exc:
                violations.append(f"{name} [GAGAL pindah: {exc}]")
        elif item.is_file():
            violations.append(f"{name} [berkas non-standar, perlu tinjauan manual]")

    return violations, quarantined

# ─── Modul 2: Broken Wikilink Scanner ─────────────────────────────────────────

def scan_broken_wikilinks() -> dict[str, list[str]]:
    """
    Pindai seluruh Markdown di SCAN_DIRS dan WIKI_DIR.
    Returns: dict {target_wikilink: [berkas_sumber, ...]}
    """
    vault_index = build_vault_index(SCAN_DIRS)
    broken: dict[str, list[str]] = {}

    all_scan_paths: list[Path] = []
    for folder_name in SCAN_DIRS:
        folder = VAULT / folder_name
        if folder.exists():
            for p in folder.rglob("*.md"):
                # Kecualikan folder LOGS agar laporan masa lalu tidak memicu scan rekursif
                if "SECOND-BRAIN/LOGS" in str(p).replace("\\", "/"):
                    continue
                all_scan_paths.append(p)
    if WIKI_DIR.exists():
        for p in WIKI_DIR.rglob("*.md"):
            if p not in all_scan_paths:
                all_scan_paths.append(p)

    for md_file in all_scan_paths:
        try:
            content = md_file.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        links = extract_wikilinks(content)
        for link in links:
            if link in TEMPLATE_PLACEHOLDERS:
                continue
            if link in ROOT_CANONICAL:
                continue
            if link not in vault_index:
                rel = str(md_file.relative_to(VAULT)).replace("\\", "/")
                broken.setdefault(link, [])
                if rel not in broken[link]:
                    broken[link].append(rel)

    return broken

# ─── Modul 3: Auto-Stub Generator ─────────────────────────────────────────────

def generate_stubs(broken: dict[str, list[str]]) -> list[str]:
    """
    Buat berkas canonical stub di SECOND-BRAIN/WIKI/ untuk setiap wikilink rusak.
    Returns: daftar stub yang berhasil dibuat.
    """
    WIKI_DIR.mkdir(parents=True, exist_ok=True)
    created: list[str] = []

    for link_name, sources in broken.items():
        stub_path = WIKI_DIR / f"{link_name}.md"
        if stub_path.exists():
            continue  # Sudah ada, tidak perlu buat ulang
        content = f"""---
id: {link_name}
title: "{link_name.replace('-', ' ').title()}"
type: concept
tags:
  - auto-generated
  - rintisan
aliases: []
created: {today_str()}
updated: {today_str()}
status: seed
summary: Berkas rintisan otomatis untuk konsep {link_name.replace('-', ' ').title()} dari pemindaian wikilink vault.
---

# {link_name.replace('-', ' ').title()}

## 1. Definisi Operasional
Berkas rintisan ini dibuat secara otomatis oleh `SINKRONISASI-VAULT-HARIAN.py` karena tautan [[{link_name}]] dirujuk dalam dokumen vault berikut tetapi belum memiliki catatan kanonikal permanen:

{chr(10).join(f"- `{s}`" for s in sources)}

## 2. Konteks Penggunaan & Relevansi
[Belum diisi. Lengkapi catatan konsep ini menggunakan template RAG baku di `TEMPLATES/TEMPLATE-CATATAN-WIKI-RAG.md`.]

## 3. Catatan Terkait / Rujukan Silang
- [[VAULT-GOVERNANCE]]
"""
        try:
            stub_path.write_text(content, encoding="utf-8")
            created.append(link_name)
        except Exception as exc:
            created.append(f"{link_name} [GAGAL: {exc}]")

    return created

# ─── Modul 4: Git Status ──────────────────────────────────────────────────────

def git_status() -> dict:
    """Ambil ringkasan status git vault."""
    result = {"branch": "unknown", "last_commit": "unknown", "modified": 0,
              "untracked": 0, "deleted": 0, "error": None}

    git_dir = VAULT / ".git"
    if not git_dir.exists():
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
    log = run_git(["log", "-1", "--format=%h -- %s (%ai)"])
    result["last_commit"] = log or "Tidak ada commit"

    status_lines = run_git(["status", "--short", "--untracked-files=all"]).splitlines()
    for line in status_lines:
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

# ─── Modul 5: Sweep INBOX ─────────────────────────────────────────────────────

def sweep_inbox() -> list[str]:
    """Inventaris berkas di INBOX yang belum dikristalisasi."""
    if not INBOX_DIR.exists():
        return []
    items = [
        str(f.name) for f in INBOX_DIR.iterdir()
        if f.is_file() and f.name not in (".gitkeep",)
    ]
    return items

# ─── Modul 6: Log Writer ──────────────────────────────────────────────────────

def write_log(
    violations: list[str],
    quarantined: list[str],
    broken: dict[str, list[str]],
    stubs_created: list[str],
    git: dict,
    inbox_items: list[str],
) -> Path:
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    log_path = LOGS_DIR / f"DAILY-SYNC-{today_str()}.md"

    total_broken = len(broken)
    root_ok = len(violations) == 0 and len(quarantined) == 0

    lines = [
        f"# LOG SINKRONISASI HARIAN -- {today_str()}",
        "",
        f"**Dieksekusi oleh**: Skrip `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` (otomatis)",
        f"**Waktu Eksekusi**: {now_iso()}",
        f"**Vault**: `E:\\WORKSPACE\\MUALNURDARZA`",
        "",
        "---",
        "",
        "## 1. AUDIT BROKEN WIKILINKS",
        "",
        f"Pindaian pada: {', '.join(f'`{d}/`' for d in SCAN_DIRS)}, `SECOND-BRAIN/WIKI/`",
        "",
    ]

    if broken:
        lines += [
            f"**Total tautan rusak: {total_broken}**",
            "",
            "| Wikilink Target | Berkas Sumber |",
            "| :--- | :--- |",
        ]
        for link, sources in sorted(broken.items()):
            src_str = "<br>".join(f"`{s}`" for s in sources)
            lines.append(f"| [[{link}]] | {src_str} |")
        lines += [""]
        if stubs_created:
            lines += [
                f"**Stub otomatis dibuat: {len(stubs_created)}**",
                "",
                "| Stub Baru |",
                "| :--- |",
            ]
            for s in stubs_created:
                lines.append(f"| `SECOND-BRAIN/WIKI/{s}.md` |")
            lines.append("")
    else:
        lines += ["**Tidak ada tautan rusak terdeteksi.**", ""]

    lines += [
        "---",
        "",
        "## 2. SWEEP INBOX SECOND BRAIN",
        "",
        f"Lokasi: `SECOND-BRAIN/INBOX/`",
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
            f"**{len(quarantined)} berkas liar dikarantina secara otomatis:**",
            "",
            "| Berkas | Tujuan |",
            "| :--- | :--- |",
        ]
        for q in quarantined:
            parts = q.split(" -> ", 1)
            lines.append(f"| `{parts[0]}` | `{parts[1] if len(parts)>1 else '-'}` |")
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

    # Ringkasan eksekutif
    lines += [
        "---",
        "",
        "## 5. RINGKASAN EKSEKUTIF",
        "",
        "```text",
        f"STATUS VAULT MUALNURDARZA -- {today_str()}",
        "=" * 50,
        "",
        f"[WIKILINKS]  {total_broken} tautan rusak | {len(stubs_created)} stub otomatis dibuat",
        f"[INBOX]      {len(inbox_items)} item pending kristalisasi",
        f"[ROOT]       {'BERSIH' if root_ok else str(len(quarantined)) + ' dikarantina, ' + str(len(violations)) + ' perlu tinjauan'}",
        f"[GIT]        Cabang: {git['branch']} | Modified: {git['modified']} | Untracked: {git['untracked']}",
        "```",
        "",
        "---",
        "",
        "**Squad Execution Log:**",
        "- **Direktorat**: `Direktorat I: Bisnis & Pengetahuan`",
        "- **Agent Pelaksana**: `KURATOR` (Riset, Second Brain, & RAG)",
        f"- **Tugas**: Sinkronisasi harian otomatis vault MUALNURDARZA tanggal {today_str()}",
        "- **Skill Terkait**: `SINKRONISASI-VAULT-HARIAN`",
        f"- **Lokasi Berkas**: `SECOND-BRAIN/LOGS/DAILY-SYNC-{today_str()}.md`",
    ]

    log_path.write_text("\n".join(lines), encoding="utf-8")
    return log_path

# ─── Main ─────────────────────────────────────────────────────────────────────

def main() -> None:
    print(f"[SINKRONISASI-VAULT-HARIAN] Mulai -- {now_iso()}")
    print(f"Vault: {VAULT}")

    if not VAULT.exists():
        print(f"[ERROR] Vault tidak ditemukan: {VAULT}")
        sys.exit(1)

    print("[1/5] Auto-quarantine root vault...")
    violations, quarantined = audit_root()
    print(f"      Dikarantina: {len(quarantined)} | Pelanggaran manual: {len(violations)}")

    print("[2/5] Pemindaian broken wikilinks...")
    broken = scan_broken_wikilinks()
    print(f"      Ditemukan: {len(broken)} wikilink rusak")

    print("[3/5] Pembuatan auto-stub...")
    stubs_created = generate_stubs(broken)
    print(f"      Stub dibuat: {len(stubs_created)}")

    print("[4/5] Pemeriksaan status git...")
    git = git_status()
    print(f"      Cabang: {git['branch']} | Modified: {git['modified']} | Untracked: {git['untracked']}")

    print("[5/5] Sweep INBOX...")
    inbox_items = sweep_inbox()
    print(f"      INBOX: {len(inbox_items)} item pending")

    print("[6/6] Menulis log...")
    log_path = write_log(violations, quarantined, broken, stubs_created, git, inbox_items)
    print(f"      Log: {log_path}")

    print(f"\n[SELESAI] Sinkronisasi vault selesai -- {now_iso()}")
    # Ringkasan ke stdout untuk scheduled task notification
    print(f"\nRingkasan:")
    print(f"  Wikilink rusak  : {len(broken)}")
    print(f"  Stub dibuat     : {len(stubs_created)}")
    print(f"  INBOX pending   : {len(inbox_items)}")
    print(f"  Root quarantine : {len(quarantined)}")

if __name__ == "__main__":
    main()
