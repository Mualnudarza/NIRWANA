---
name: "DOKUMEN-FORMAL-DASARIA"
description: "Otomatis membuat atau mengonversi catatan markdown menjadi dokumen formal Dasaria (.docx) menggunakan template resmi Dasaria, background watermark autentik, cover page, margin khusus, dan hierarki font 14pt/12pt justify."
---

# Panduan Skill: Dokumen Formal Dasaria (.docx)

Gunakan skill ini setiap kali pengguna meminta pembuatan atau konversi teks/catatan Markdown menjadi **Dokumen Formal Dasaria**.

---

## 1. Pemicu (Triggers)
Skill ini aktif ketika pengguna:
- Meminta "jadikan dokumen formal dasaria", "buat dokumen formal dasaria", atau "format ke doc formal dasaria".
- Mengirimkan naskah/catatan Markdown dan meminta output berupa dokumen Word (.docx) formal Dasaria.

---

## 2. Aturan Format & Tipografi Wajib

1. **Background Otentik Dasaria (Full-Page Watermark)**:
   - Gambar kop dan footer otentik Dasaria (`image1.png` dari template) harus diterapkan sebagai **Full Page Background (Watermark)** di belakang teks (`behindDoc="1"`, `wrapNone`, `posOffset="0"`, `relativeFrom="page"`, ukuran penuh A4 `7560000 x 10692000` EMUs).
   - Tampil konsisten di setiap halaman di belakang teks tanpa mengganggu wrapping paragraf.
2. **Heading 1 (H1)**: 14pt, Bold, Times New Roman, format penomoran `(X)` atau `X.` (contoh: `1. Pendahuluan` atau `Bab I Pendahuluan`), warna `#1B365D`.
3. **Heading 2 (H2)**: 12pt, Bold, Times New Roman, format penomoran `(X.X)` (contoh: `1.1 Latar Belakang`), warna `#222222`.
4. **Heading 3 (H3)**: 12pt, Bold/Italic, Times New Roman, format penomoran `(X.X.X)` (contoh: `1.1.1 Ruang Lingkup`), warna `#333333`.
5. **Body Text / Paragraf**: 12pt, Times New Roman, Rata Kanan-Kiri (**Justify**), spasi baris 1.15, spasi setelah paragraf 6pt.
6. **Margin Halaman**:
   - Atas (Top): **2.54 cm** (1.0 inci)
   - Bawah (Bottom): **2.54 cm** (1.0 inci)
   - Kiri (Left): **2.54 cm** (1.0 inci)
   - Kanan (Right): **2.06 cm** (0.81 inci)
7. **Halaman Sampul (Cover Page)**:
   - Judul Dokumen di posisi `[NAMA LAPORAN]` menggunakan font Times New Roman 22-24pt, Bold, Center.
   - Tabel metadata identitas di halaman sampul:
     - **Versi**: (default: `1.0` atau sesuai instruksi)
     - **Tanggal**: (tanggal pembuatan dokumen)
     - **Dibuat**: `Muhammad Alif Nur Darwanza`
     - **Jenis**: (contoh: `Pedoman`, `SOP`, `Laporan Operasional`, `Memo Kebijakan`)
     - **Project Director**: (diisi jika ada, atau `-`)
     - **Audiens**: (contoh: `Internal Dasaria`, `Manajemen`, `Tim L&D`)
   - Page break disisipkan setelah tabel metadata agar isi dokumen mulai di halaman 2 (tanpa halaman kosong ekstra).
8. **Struktur Konten**:
   - Wajib mengikuti urutan dan struktur yang terdapat pada catatan Markdown yang dikirimkan oleh pengguna dalam sesi chat.

---

## 3. Implementasi Generator Python

Gunakan script engine berikut untuk menghasilkan file `.docx` secara otomatis:

```python
import docx
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import zipfile, io, os, re

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for margin_name, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{margin_name}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def generate_dasaria_formal_doc(
    template_path,
    title,
    md_content,
    output_path,
    versi="1.0",
    tanggal="01 Oktober 2026",
    dibuat="Muhammad Alif Nur Darwanza",
    jenis="Dokumen Formal",
    project_director="-",
    audiens="Internal Dasaria"
):
    # 1. Konfigurasi background otentik sebagai Full Page Background (Watermark)
    with zipfile.ZipFile(template_path, 'r') as zin:
        zip_buf = io.BytesIO()
        with zipfile.ZipFile(zip_buf, 'w') as zout:
            for item in zin.infolist():
                content = zin.read(item.filename)
                if item.filename == 'word/header1.xml':
                    xml_str = content.decode('utf-8')
                    xml_str = xml_str.replace('behindDoc="0"', 'behindDoc="1"')
                    xml_str = xml_str.replace('wrapSquare wrapText="bothSides"', 'wrapNone')
                    xml_str = xml_str.replace('relativeFrom="column"><wp:posOffset>-914398</wp:posOffset>', 'relativeFrom="page"><wp:posOffset>0</wp:posOffset>')
                    xml_str = xml_str.replace('relativeFrom="paragraph"><wp:posOffset>-457197</wp:posOffset>', 'relativeFrom="page"><wp:posOffset>0</wp:posOffset>')
                    xml_str = re.sub(r'<a:srcRect[^>]*/>', '', xml_str)
                    xml_str = xml_str.replace('cx="7772400" cy="1208723"', 'cx="7560000" cy="10692000"')
                    content = xml_str.encode('utf-8')
                elif item.filename == 'word/footer1.xml':
                    content = b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:p/></w:ftr>'
                elif item.filename == 'word/document.xml':
                    xml_str = content.decode('utf-8')
                    xml_str = re.sub(r'<w:pgSz[^>]*/>', '<w:pgSz w:w="11906" w:h="16838" w:orient="portrait"/>', xml_str)
                    content = xml_str.encode('utf-8')
                zout.writestr(item, content)

    zip_buf.seek(0)
    doc = docx.Document(zip_buf)

    # 2. Atur Margin A4: Top 2.54, Bottom 2.54, Left 2.54, Right 2.06
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.06)

    # 3. Update Judul Cover
    title_p = None
    for p in doc.paragraphs:
        if "[NAMA LAPORAN]" in p.text:
            title_p = p
            break

    if title_p:
        title_p.text = ""
        title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        title_p.paragraph_format.space_before = Pt(0)
        title_p.paragraph_format.space_after = Pt(12)
        r = title_p.add_run(title.upper())
        r.font.name = "Times New Roman"
        r.font.size = Pt(22)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

    # Rapikan paragraf kosong sebelum tabel metadata
    body = doc._body._element
    found_title_idx = -1
    tbl_idx = -1
    for i, child in enumerate(body):
        tag = child.tag.split('}')[-1]
        if tag == 'p' and title_p is not None and child == title_p._element:
            found_title_idx = i
        elif tag == 'tbl' and found_title_idx != -1 and tbl_idx == -1:
            tbl_idx = i

    if found_title_idx != -1 and tbl_idx != -1:
        blank_p_elements = [body[k] for k in range(found_title_idx + 1, tbl_idx) if body[k].tag.endswith('p')]
        for p_elem in blank_p_elements[3:]:
            body.remove(p_elem)

    # Update Tabel Metadata Cover
    if doc.tables:
        table = doc.tables[0]
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        meta_data = [
            ("Versi", versi),
            ("Tanggal", tanggal),
            ("Dibuat", dibuat),
            ("Jenis", jenis),
            ("Project Director", project_director),
            ("Audiens", audiens)
        ]
        for idx, (label, val) in enumerate(meta_data):
            if idx < len(table.rows):
                row = table.rows[idx]
                c0 = row.cells[0]
                c0.width = Cm(4.0)
                p0 = c0.paragraphs[0]
                p0.text = ""
                p0.paragraph_format.space_before = Pt(2)
                p0.paragraph_format.space_after = Pt(2)
                r0 = p0.add_run(label)
                r0.font.name = "Times New Roman"
                r0.font.size = Pt(11)
                r0.font.bold = True

                c1 = row.cells[1]
                c1.width = Cm(11.5)
                p1 = c1.paragraphs[0]
                p1.text = ""
                p1.paragraph_format.space_before = Pt(2)
                p1.paragraph_format.space_after = Pt(2)
                r_col = p1.add_run(":  ")
                r_col.font.name = "Times New Roman"
                r_col.font.size = Pt(11)
                r_col.font.bold = True
                r_val = p1.add_run(val)
                r_val.font.name = "Times New Roman"
                r_val.font.size = Pt(11)

    # 4. Tambahkan Konten Markdown
    lines = md_content.strip().split("\n")
    in_table = False
    table_lines = []

    def flush_table(lines_tbl):
        if not lines_tbl:
            return
        rows_data = []
        for line in lines_tbl:
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if all(re.match(r"^:?-+:?$", c) for c in cells):
                continue
            rows_data.append(cells)
        if not rows_data:
            return
        tbl = doc.add_table(rows=len(rows_data), cols=len(rows_data[0]))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        for r_idx, row in enumerate(rows_data):
            for c_idx, val in enumerate(row):
                if c_idx < len(tbl.columns):
                    cell = tbl.cell(r_idx, c_idx)
                    set_cell_margins(cell, 120, 120, 150, 150)
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.15
                    run = p.add_run(val)
                    run.font.name = "Times New Roman"
                    run.font.size = Pt(10.5)
                    if r_idx == 0:
                        run.font.bold = True
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        shading_elm = parse_xml(r'<w:shd {} w:fill="EBF1F5"/>'.format(nsdecls('w')))
                        cell._tc.get_or_add_tcPr().append(shading_elm)
                    else:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    for line in lines:
        line_str = line.strip()
        if not line_str:
            if in_table:
                flush_table(table_lines)
                in_table = False
                table_lines = []
            continue

        if line_str.startswith("|"):
            in_table = True
            table_lines.append(line_str)
            continue
        elif in_table:
            flush_table(table_lines)
            in_table = False
            table_lines = []

        # H1: 14pt Bold
        if line_str.startswith("# "):
            h_text = line_str[2:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(16)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(h_text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(14)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x1B, 0x36, 0x5D)

        # H2: 12pt Bold
        elif line_str.startswith("## "):
            h_text = line_str[3:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(h_text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

        # H3: 12pt Bold Italic
        elif line_str.startswith("### "):
            h_text = line_str[4:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(h_text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
            r.font.bold = True
            r.font.italic = True
            r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

        # Bullet List
        elif line_str.startswith("- ") or line_str.startswith("* "):
            bullet_text = line_str[2:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            
            r_bullet = p.add_run("•  ")
            r_bullet.font.name = "Times New Roman"
            r_bullet.font.size = Pt(12)
            
            parts = re.split(r'(\*\*.*?\*\*)', bullet_text)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    r = p.add_run(part[2:-2])
                    r.font.bold = True
                else:
                    r = p.add_run(part)
                r.font.name = "Times New Roman"
                r.font.size = Pt(12)

        # Numbered List
        elif re.match(r"^\d+\.\s+", line_str):
            m = re.match(r"^(\d+\.)\s+(.*)", line_str)
            num_label, rest_text = m.groups()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

            r_num = p.add_run(f"{num_label} ")
            r_num.font.name = "Times New Roman"
            r_num.font.size = Pt(12)
            r_num.font.bold = True

            parts = re.split(r'(\*\*.*?\*\*)', rest_text)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    r = p.add_run(part[2:-2])
                    r.font.bold = True
                else:
                    r = p.add_run(part)
                r.font.name = "Times New Roman"
                r.font.size = Pt(12)

        # Regular Body Paragraph: 12pt Justify
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

            parts = re.split(r'(\*\*.*?\*\*)', line_str)
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    r = p.add_run(part[2:-2])
                    r.font.bold = True
                else:
                    r = p.add_run(part)
                r.font.name = "Times New Roman"
                r.font.size = Pt(12)

    if in_table:
        flush_table(table_lines)

    doc.save(output_path)
```

