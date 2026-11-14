import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_margins(cell, top=80, bottom=80, left=100, right=100):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex="F2F4F8"):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tcPr.append(shd)

def set_table_borders(table):
    tblPr = table._tbl.tblPr
    tblBorders = OxmlElement('w:tblBorders')
    for border_name in ['top', 'bottom', 'insideH']:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '4')
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), '888888')
        tblBorders.append(border)
    for border_name in ['left', 'right', 'insideV']:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'none')
        tblBorders.append(border)
    tblPr.append(tblBorders)

def generate_turnitin_statement():
    out_path = r'E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\POM-JURNAL\PERNYATAAN_TURNITIN_ELANG.docx'
    doc = docx.Document()

    # Setup A4
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Header Title
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.space_before = Pt(0)
    p_header.paragraph_format.space_after = Pt(2)
    r_h1 = p_header.add_run("SURAT PERNYATAAN KEASLIAN KARYA DAN PEMENUHAN UJI SIMILARITAS\n")
    r_h1.bold = True
    r_h1.font.size = Pt(13)
    r_h1.font.name = "Times New Roman"

    r_h2 = p_header.add_run("ELANG: Journal of Interdisciplinary Research (E-ISSN: 3025-2482)\n")
    r_h2.bold = True
    r_h2.font.size = Pt(11)
    r_h2.font.name = "Times New Roman"

    r_h3 = p_header.add_run("Nomor Pengajuan OJS: Submission #2625 | Batas Waktu Revisi: 22 November 2026")
    r_h3.italic = True
    r_h3.font.size = Pt(9.5)
    r_h3.font.name = "Times New Roman"

    p_div = doc.add_paragraph()
    p_div.paragraph_format.space_before = Pt(4)
    p_div.paragraph_format.space_after = Pt(10)
    r_div = p_div.add_run("―" * 58)
    r_div.font.size = Pt(10)
    r_div.font.color.rgb = RGBColor(120, 120, 120)
    p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Intro
    p_intro = doc.add_paragraph()
    p_intro.paragraph_format.line_spacing = 1.15
    p_intro.paragraph_format.space_after = Pt(6)
    r_intro = p_intro.add_run("Yang bertanda tangan di bawah ini, kami para penulis naskah artikel ilmiah:")
    r_intro.font.size = Pt(11)
    r_intro.font.name = "Times New Roman"

    # Author Table
    table_authors = doc.add_table(rows=4, cols=4)
    table_authors.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table_authors)

    auth_headers = ["No", "Nama Penulis", "Afiliasi Resmi", "Peran / Tanggung Jawab"]
    for idx, h in enumerate(auth_headers):
        cell = table_authors.cell(0, idx)
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        set_cell_shading(cell, "EAECEF")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(9.5)
        run.font.name = "Times New Roman"

    auth_rows = [
        ["1*", "Muhammad Alif Nur Darwanza", "Universitas Bhinneka Nusantara", "Penulis Pertama & Korespondensi (First & Corresponding Author)"],
        ["2", "Menik Ambar Ayuning Tiyas", "Program Studi Magister Manajemen, STIE IEU Surabaya", "Penulis Anggota (Co-Author)"],
        ["3", "Aditya Irawan", "Program Studi Magister Manajemen, STIE IEU Surabaya", "Penulis Anggota (Co-Author)"]
    ]

    for r_idx, row in enumerate(auth_rows):
        for c_idx, val in enumerate(row):
            cell = table_authors.cell(r_idx + 1, c_idx)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            if r_idx % 2 == 1:
                set_cell_shading(cell, "F9FAFB")
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(val)
            run.font.size = Pt(9.5)
            run.font.name = "Times New Roman"

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_after = Pt(6)

    # Article Details
    p_art = doc.add_paragraph()
    p_art.paragraph_format.line_spacing = 1.15
    p_art.paragraph_format.space_after = Pt(4)
    r_art = p_art.add_run("Menyatakan dengan sesungguhnya bahwa naskah artikel yang kami ajukan dengan rincian:")
    r_art.font.size = Pt(11)
    r_art.font.name = "Times New Roman"

    t_detail = doc.add_table(rows=4, cols=2)
    t_detail.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_detail)

    details = [
        ("Judul Naskah", "Analisis Desain Layanan Pendidikan Tinggi terhadap Kepuasan dan Penurunan Penerimaan Mahasiswa"),
        ("Jenis Artikel", "Research Article (Artikel Riset Orisinal)"),
        ("Bidang Ilmu", "Management and Business / Manajemen Operasi Jasa"),
        ("URL Naskah OJS", "https://jurnal.ubhinus.ac.id/elang/en/dashboard/mySubmissions?workflowSubmissionId=2625")
    ]

    for r_idx, (k, v) in enumerate(details):
        c0 = t_detail.cell(r_idx, 0)
        c1 = t_detail.cell(r_idx, 1)
        set_cell_margins(c0, top=60, bottom=60, left=80, right=80)
        set_cell_margins(c1, top=60, bottom=60, left=80, right=80)
        set_cell_shading(c0, "F2F4F8")

        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(k)
        r0.bold = True
        r0.font.size = Pt(9.5)
        r0.font.name = "Times New Roman"

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(v)
        r1.font.size = Pt(9.5)
        r1.font.name = "Times New Roman"

    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_after = Pt(6)

    # Statements
    points = [
        "1. Keaslian dan Orisinalitas Naskah: Naskah ini merupakan hasil karya penelitian ilmiah orisinal tim penulis, bebas dari tindakan plagiasi, autoplagiasi, duplikasi, fabrikasi, maupun falsifikasi data dalam bentuk apapun.",
        "2. Status Publikasi: Naskah ini belum pernah dipublikasikan di jurnal ilmiah, prosiding, maupun media publikasi lainnya, dan saat ini tidak sedang dalam proses pertimbangan atau penelaahan di jurnal lain.",
        "3. Pemenuhan Batas Indeks Similaritas (Turnitin): Naskah revisi ini telah melalui pengujian tingkat kesamaan (similarity check) menggunakan perangkat lunak Turnitin resmi institusi dan diperoleh Indeks Similaritas di bawah ambang batas maksimum yang disyaratkan oleh dewan redaksi jurnal ELANG (yaitu ≤ 20%).",
        "4. Ketersediaan Laporan Lengkap: Bersama surat pernyataan ini, kami melampirkan berkas laporan orisinalitas Turnitin lengkap dalam format PDF (Turnitin Originality Report full PDF, bukan tangkapan layar angka saja) sebagai bukti autentik pemenuhan persyaratan desk review.",
        "5. Tanggung Jawab Hukum dan Etis: Apabila di kemudian hari terbukti adanya pelanggaran etika publikasi ilmiah atau ketidaksesuaian atas pernyataan ini, kami bersedia menerima sanksi akademis sesuai peraturan perundang-undangan yang berlaku dan kebijakan redaksi ELANG: Journal of Interdisciplinary Research."
    ]

    for pt in points:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run = p.add_run(pt)
        run.font.size = Pt(10)
        run.font.name = "Times New Roman"

    # Signature section
    p_sig_date = doc.add_paragraph()
    p_sig_date.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig_date.paragraph_format.space_before = Pt(14)
    p_sig_date.paragraph_format.space_after = Pt(10)
    r_date = p_sig_date.add_run("Surabaya, 16 November 2026\nAtas nama seluruh tim penulis,\nPenulis Korespondensi (Corresponding Author),")
    r_date.font.size = Pt(10.5)
    r_date.font.name = "Times New Roman"

    p_sig_space = doc.add_paragraph()
    p_sig_space.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig_space.paragraph_format.space_before = Pt(24)
    p_sig_space.paragraph_format.space_after = Pt(2)
    r_meterai = p_sig_space.add_run("[Meterai Elektronik Rp10.000 / Tanda Tangan Digital]")
    r_meterai.italic = True
    r_meterai.font.size = Pt(8.5)
    r_meterai.font.color.rgb = RGBColor(120, 120, 120)

    p_sig_name = doc.add_paragraph()
    p_sig_name.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig_name.paragraph_format.space_before = Pt(4)
    p_sig_name.paragraph_format.space_after = Pt(0)
    r_name = p_sig_name.add_run("Muhammad Alif Nur Darwanza\n")
    r_name.bold = True
    r_name.font.size = Pt(11)
    r_name.font.name = "Times New Roman"

    r_aff = p_sig_name.add_run("Universitas Bhinneka Nusantara\nEmail: alif.darwanza@stiki.ac.id")
    r_aff.font.size = Pt(9.5)
    r_aff.font.name = "Times New Roman"

    doc.save(out_path)
    print("Success generating PERNYATAAN_TURNITIN_ELANG.docx")

if __name__ == '__main__':
    generate_turnitin_statement()
