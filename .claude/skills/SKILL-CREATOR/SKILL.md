---
disable-model-invocation: true
name: "SKILL-CREATOR"
description: Panduan kanonikal pembuatan, pembaruan, dan audit mutu modul skill AI di MUALNURDARZA. Gunakan saat merancang skill baru, memutakhirkan skill eksis, atau mengimpor skill eksternal ke .claude/skills/.
---

# SKILL-CREATOR: Standar Rekayasa & Pemeliharaan Skill Vault MUALNURDARZA

Modul ini memandu **PEREKAYASA**, **KURATOR**, dan **ORKESTRATOR** dalam merancang, mengimpor, memvalidasi, serta menyinkronkan modul skill pada `.claude/skills/<NAMA-SKILL>/` agar mematuhi arsitektur 10 Agen, prinsip YAGNI, tata kelola Obsidian, dan isolasi keamanan vault.

---

## 1. Aturan Baku Penamaan & Struktur Direktori

Setiap modul skill WAJIB memenuhi syarat berikut:

1. **Nama Direktori & Identifier Kapital**:
   - Gunakan huruf kapital penuh (`UPPERCASE`), panjang 1 hingga 4 kata, dipisahkan tanda hubung tunggal (`-`).
   - Contoh valid: `SKILL-CREATOR`, `STOP-SLOP`, `PONYTAIL-REVIEW`.
   - Contoh terlarang: `skill-creator`, `myNewSkill`, `skill_pencatat_data_harian_panjang`.
2. **YAML Frontmatter Wajib pada `SKILL.md`**:
   - `name`: sama persis dengan nama direktori (`UPPERCASE-KEBAB`).
   - `description`: kalimat pemicu eksplisit (*what it does* + *when to use*) padat (target <= 200 karakter agar anggaran total frontmatter aktif <= 12.000 karakter).
   - `disable-model-invocation: true`: wajib untuk skill utilitas/manual slash-command agar bernilai 0 token konteks saat startup.
3. **Hierarki Progressive Disclosure (Anti-Bloat / YAGNI)**:
   - Pertahankan `SKILL.md` fokus pada alur eksekusi dan aturan wajib (target di bawah 250 baris).
   - Pisahkan ke subdirektori hanya jika dibutuhkan nyata:
     - `references/` untuk skema, tabel referensi besar, atau daftar frasa.
     - `scripts/` untuk skrip deterministik yang lebih aman daripada instruksi ulang AI.
     - `assets/` untuk template atau berkas contoh statis.
   - Dilarang menduplikasi folder `plugins/` atau menyalin pohon skill bertingkat di dalam skill yang sudah terpasang.

---

## 2. Alur Pembuatan & Pembaruan Skill (6 Tahap)

### Tahap 1: Evaluasi YAGNI & Cek Duplikasi
- Periksa `ARCHITECTURE/SKILL-REGISTRY.md` sebelum membuat skill baru.
- Pastikan kebutuhan belum tertangani oleh skill eksis, alat bawaan platform, atau 1-2 baris instruksi pada berkas agen terkait.

### Tahap 2: Pemetaan Direktorat, Agen Pemilik, & Spektrum Karpathy
- Tetapkan penanggung jawab dari katalog 10 Agen (`ARCHITECTURE/AGENT-CATALOG.md`):
  - **Direktorat I / IV** (`ANALIS`, `KURATOR`, `PENYUSUN`, `VISUALISATOR`, `SUTRADARA`): terapkan spektrum *Karpathy Business Analyst* (lingkup bisnis jelas, ringkas, kriteria terima terukur).
  - **Direktorat II / III** (`PEREKAYASA`, `PERANCANG`, `AUDITOR`, `PENGUJI`): terapkan spektrum *Karpathy Engineering* (spesifikasi terkunci, YAGNI, perubahan bedah, verifikasi berbasis uji).

### Tahap 3: Penulisan `SKILL.md` Berkualitas
- Gunakan kata kerja imperatif yang tegas dan langsung pada langkah kerja.
- Sertakan batasan (*Boundaries* / *When NOT to use*) agar pemicu tidak membajak permintaan lain.
- Berikan contoh input/output konkret yang ringkas dan dapat diverifikasi.

### Tahap 4: Kebersihan Vault & Isolasi Jalur
Seluruh berkas skill (`SKILL.md`, `references/`, `scripts/`, `assets/`) WAJIB lolos aturan ketat berikut:
- **Zero Emoji Policy**: Dilarang mutlak menyematkan karakter emoji atau emoticon dalam nama, metadata JSON, judul, kode contoh, skrip bash/python, maupun teks dokumentasi.
- **Obsidian Zero-Quote Policy**: Tautan internal berformat kurung siku ganda dilarang dibungkus tanda petik tunggal, petik ganda, atau backtick.
- **Dilarang Tautan Hantu & Skill Wikilinks**: Jangan menautkan nama skill lain atau frasa placeholder memakai sintaks kurung siku ganda. Gunakan jalur berkas `.claude/skills/<NAMA-SKILL>/SKILL.md` atau teks berformat kode biasa.
- **Vault-Only Guardrail**: Dilarang melakukan hardcode ID sesi (`/sessions/<id>/...`), folder profil host eksternal, atau jalur di luar `E:\WORKSPACE\MUALNURDARZA`. Deteksi lokasi dinamis wajib memanfaatkan variabel lingkungan `${CLAUDE_SKILL_DIR}` atau `Path(__file__).resolve()`.

### Tahap 5: Gerbang Keamanan Wajib (`SKILL-INSPECTOR`)
Sebelum mengimpor skill pihak ketiga atau kode skrip dari luar vault:
1. Jalankan pemindaian statis melalui `TOOLS/SKILL-SPECTOR` (rujuk `.claude/skills/SKILL-INSPECTOR/SKILL.md`) atau lakukan tinjauan semantik penuh atas seluruh berkas sumber.
2. Pastikan verdict berstatus `APPROVE` (tanpa eksekusi terobfuskasi, eksfiltrasi data, prompt injection, atau izin berlebihan).

### Tahap 6: Staging Cowork & Sinkronisasi Registri
- **Penulisan di Mode Cowork**: Jika direktori `.claude/skills/` berstatus baca-saja (*permission denied*), simpan paket skill baru/perbaikan ke `DELIVERABLES/TEMPORARY/STAGING-CLAUDE/skills/<NAMA-SKILL>/` lalu tambahkan penyalinannya di `SCRIPTS/PASANG-ISOLASI-VAULT.ps1` agar dapat diterapkan utuh di host Windows.
- **Sinkronisasi Dokumen Wajib**: Setiap penambahan, penghapusan, atau perubahan status skill WAJIB diikuti pembaruan pada:
  1. `ARCHITECTURE/SKILL-REGISTRY.md` (tabel katalog aktif/lokal dan jumlah total)
  2. `CLAUDE.md` (jumlah skill pada pohon struktur direktori vault)
  3. `skills-lock.json` (hash dan sumber jika berasal dari repositori eksternal)

---

## 3. Verifikasi Otomatis Sebelum Rilis (Self-Check)

Jalankan perintah verifikasi ini pada direktori skill target sebelum menandai tugas selesai:

```bash
python3 - <<'PY'
import re
from pathlib import Path

target = Path(".claude/skills/NAMA-SKILL")
emoji_re = re.compile(r"[\u2600-\u27BF\u2B00-\u2BFF\U0001F000-\U0001FAFF\uFE0F]")
quote_wl = re.compile(r'(["\'\`])\[\[([^\]]+)\]\]\1')
bad_path = re.compile(r"/sessions/[a-z0-9-]+/|[A-Z]:\\\\Users\\\\")

assert re.match(r"^[A-Z0-9]+(-[A-Z0-9]+){0,3}$", target.name), f"Nama tidak baku: {target.name}"
skill_md = target / "SKILL.md"
assert skill_md.exists(), "SKILL.md wajib ada"

for p in sorted(target.rglob("*")):
    if p.is_file() and p.suffix in {".md", ".py", ".sh", ".ps1", ".json", ".txt"}:
        txt = p.read_text(encoding="utf-8", errors="ignore")
        assert not emoji_re.findall(txt), f"Emoji ditemukan di {p}"
        assert not quote_wl.findall(txt), f"Zero-Quote dilanggar di {p}"
        assert not bad_path.findall(txt), f"Hardcoded path ditemukan di {p}"

print(f"PASS: {target.name} lolos audit SKILL-CREATOR")
PY
```

---

## 4. Rujukan Sistem Terkait

- Katalog Agen: [[AGENT-CATALOG]]
- Registri Skill: [[SKILL-REGISTRY]]
- Tata Kelola Vault: [[VAULT-GOVERNANCE]]
- Aturan Tautan Internal: [[ATURAN-WIKILINKS]]
- Gerbang Keamanan: `.claude/skills/SKILL-INSPECTOR/SKILL.md`
