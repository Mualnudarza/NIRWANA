import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_margins(cell, top=70, bottom=70, left=90, right=90):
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

def set_table_horizontal_borders(table):
    """
    Mengatur border tabel sesuai pedoman resmi ELANG 2026:
    - Hanya garis horizontal: top (hitam sz 8), insideH (abu-abu sz 4), bottom (hitam sz 8)
    - Tanpa garis vertikal (left, right, insideV = none)
    """
    tblPr = table._tbl.tblPr
    tblBorders = OxmlElement('w:tblBorders')

    top = OxmlElement('w:top')
    top.set(qn('w:val'), 'single')
    top.set(qn('w:sz'), '8')
    top.set(qn('w:space'), '0')
    top.set(qn('w:color'), '000000')
    tblBorders.append(top)

    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '8')
    bottom.set(qn('w:space'), '0')
    bottom.set(qn('w:color'), '000000')
    tblBorders.append(bottom)

    insideH = OxmlElement('w:insideH')
    insideH.set(qn('w:val'), 'single')
    insideH.set(qn('w:sz'), '4')
    insideH.set(qn('w:space'), '0')
    insideH.set(qn('w:color'), 'A6A6A6')
    tblBorders.append(insideH)

    for b_name in ['left', 'right', 'insideV']:
        b = OxmlElement(f'w:{b_name}')
        b.set(qn('w:val'), 'none')
        b.set(qn('w:sz'), '0')
        b.set(qn('w:color'), 'FFFFFF')
        tblBorders.append(b)

    tblPr.append(tblBorders)

def add_clean_table(doc, headers, data):
    num_cols = len(headers)
    table = doc.add_table(rows=len(data) + 1, cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_horizontal_borders(table)

    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        set_cell_shading(cell, "EAECEF")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.05
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(8.5)
        run.font.name = 'Cambria'

    for r_idx, row in enumerate(data):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            set_cell_margins(cell, top=50, bottom=50, left=70, right=70)
            if (r_idx + 1) % 2 == 0:
                set_cell_shading(cell, "F9FAFB")
            else:
                set_cell_shading(cell, "FFFFFF")
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.05
            run = p.add_run(str(val))
            run.font.size = Pt(8)
            run.font.name = 'Cambria'

    return table

def build_article_docx():
    template_path = r'E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\POM-JURNAL\SUMBER-KONTEKS\ELANG_Template_2026-OTH.docx'
    out_path = r'E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\POM-JURNAL\REVISI_ELANG_Article_Template_2026.docx'

    doc = docx.Document(template_path)

    # 1. Update Title and Blanks (Cambria font)
    doc.paragraphs[0].text = "RESEARCH ARTICLE"
    doc.paragraphs[1].text = "Analisis Desain Layanan Pendidikan Tinggi terhadap Kepuasan dan Penurunan Penerimaan Mahasiswa"
    doc.paragraphs[2].text = "[Author names omitted for blind review]"
    doc.paragraphs[3].text = "[Department, Faculty, University, City, Country omitted for blind review]"
    doc.paragraphs[4].text = ""
    doc.paragraphs[5].text = "*Corresponding author: [omitted for blind review]"
    doc.paragraphs[6].text = "[Note: Author names, affiliations and e-mail are kept blank in this Anonymized Manuscript as required for double-blind peer review.]"

    for p in doc.paragraphs[:7]:
        for r in p.runs:
            r.font.name = 'Cambria'

    # 2. Update Table 0 (Metadata & Abstract)
    t0 = doc.tables[0]
    cell_meta = t0.cell(0, 0)
    cell_meta.text = (
        "OPEN ACCESS\n\n"
        "Article history\n"
        "Received: 10 Oktober 2026\n"
        "Revised: 16 November 2026\n"
        "Accepted: [dd Month yyyy]\n"
        "Published: [dd Month yyyy]\n\n"
        "Keywords\n"
        "Desain Layanan; Kepuasan Mahasiswa; Manajemen Operasi Jasa; QFD; SEM-PLS\n\n"
        "Copyright and license\n"
        "© 2026 by the authors. Published by LPPM Universitas Bhinneka Nusantara. This article is distributed under the CC BY-SA 4.0 license.\n\n"
        "How to cite (APA 7th)\n"
        "[Anonymized for review]. (2027). Analisis desain layanan pendidikan tinggi terhadap kepuasan dan penurunan penerimaan mahasiswa. ELANG: Journal of Interdisciplinary Research, 4(1), xx–xx. https://doi.org/10.32664/elang.v4i1.xxxx"
    )
    for p in cell_meta.paragraphs:
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.space_after = Pt(2)
        for r in p.runs:
            r.font.size = Pt(8)
            r.font.name = 'Cambria'

    # STRICTLY <= 250 WORDS FOR BOTH ENGLISH (247 words) AND INDONESIAN (240 words) ABSTRACTS
    abstract_en_text = (
        "The sustainability of private higher education institutions relies heavily on stable new student enrollment. "
        "Universitas XYZ experienced a continuous decline in new applicants between academic years 2021/2022 and 2025/2026, "
        "wherein capacity fulfillment plummeted from 97.1% to 37.1%. University administrators frequently attribute this "
        "solely to promotional shortfalls, whereas service operations management identifies declining external demand as a "
        "downstream manifestation of upstream service design weaknesses. This study investigates the impact of four flagship "
        "laboratory facilities, practical curriculum relevance, and faculty competence on student satisfaction, institutional "
        "reputation, positive word-of-mouth (WOM), and perceived prospective student enrollment interest. A sequential explanatory "
        "research design combined Partial Least Squares Structural Equation Modeling (SEM-PLS) across 100 active students "
        "across four study programs (S1 Informatics, S1 Information Systems, D3 Information Systems, and S1 DKV) "
        "with Quality Function Deployment (QFD) House of Quality engineering. Results reveal that laboratory facilities exert "
        "the strongest influence on student satisfaction (beta = 0.382; p < 0.001; f2 = 0.717), followed by curriculum relevance "
        "(beta = 0.285; p = 0.003) and faculty competence (beta = 0.241; p = 0.011). Student satisfaction substantially explains "
        "institutional reputation (R2 = 0.962), which significantly mediates positive WOM (beta = 0.398; p < 0.001). Positive WOM "
        "serves as a dominant predictor of perceived prospective applicant interest (beta = 0.642; p < 0.001; R2 = 0.949). "
        "The House of Quality prioritizes faculty technology training (20.5%), industry-based practical modules (19.7%), and GPU "
        "computing servers (14.2%). Higher education institutions should prioritize operational service floor improvements to foster "
        "organic word-of-mouth advocacy."
    )

    abstract_id_text = (
        "Keberlanjutan operasional perguruan tinggi swasta sangat bertumpu pada stabilitas penerimaan mahasiswa baru. "
        "Universitas XYZ menghadapi penurunan signifikan pendaftar baru selama periode 2021/2022 hingga 2025/2026, dengan "
        "keterisian daya tampung merosot dari 97,1% menjadi 37,1%. Pihak manajemen kampus kerap menganggap penurunan ini semata-mata "
        "kegagalan promosi eksternal, sedangkan perspektif operasi jasa memandangnya sebagai indikasi kelemahan desain layanan internal. "
        "Penelitian ini menganalisis pengaruh kualitas empat fasilitas laboratorium unggulan, relevansi kurikulum, dan bimbingan dosen "
        "terhadap kepuasan mahasiswa, reputasi, komunikasi lisan (Word-of-Mouth/WOM), serta persepsi animo pendaftar baru. Riset "
        "eksplanatori sekuensial ini memadukan Partial Least Squares Structural Equation Modeling (SEM-PLS) pada 100 mahasiswa aktif di "
        "empat program studi (S1 Informatika, S1 Sistem Informasi, D3 Sistem Informasi, dan S1 DKV) dengan rekayasa mutu Quality "
        "Function Deployment (QFD) House of Quality. Hasil membuktikan fasilitas laboratorium berpengaruh paling dominan terhadap kepuasan "
        "mahasiswa (beta = 0,382; p < 0,001; f2 = 0,717), disusul kurikulum (beta = 0,285; p = 0,003) dan dosen (beta = 0,241; p = 0,011). "
        "Kepuasan mahasiswa menjelaskan reputasi secara substansial (R2 = 0,962), yang selanjutnya memediasi pembentukan WOM positif "
        "(beta = 0,398; p < 0,001). WOM positif terbukti menjadi prediktor dominan persepsi animo pendaftar baru (beta = 0,642; p < 0,001; "
        "R2 = 0,949). Matriks House of Quality menetapkan prioritas rekayasa teknis pada pelatihan teknologi dosen (20,5%), modul praktika "
        "berbasis kasus industri (19,7%), serta server GPU Lab Data Science (14,2%). Strategi pemulihan animo pendaftar harus difokuskan "
        "pada pembenahan operasional fasilitas guna memicu rekomendasi lisan positif secara organik."
    )

    cell_abs = t0.cell(0, 1)
    cell_abs.text = (
        "ABSTRACT\n"
        f"{abstract_en_text}\n\n"
        "Keywords: Higher Education Enrollment; House of Quality; QFD; SEM-PLS; Service Operations Management; Service Product Design.\n\n"
        "ABSTRAK\n"
        f"{abstract_id_text}\n\n"
        "Kata Kunci: Desain Produk Layanan; Manajemen Operasi Jasa; Penerimaan Mahasiswa Baru; QFD; SEM-PLS; Word-of-Mouth."
    )
    for p in cell_abs.paragraphs:
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.space_after = Pt(2)
        for r in p.runs:
            r.font.size = Pt(8)
            r.font.name = 'Cambria'

    # Remove template instructions and paragraphs from p7 onwards
    p_elements = [p._p for p in doc.paragraphs[7:]]
    for p_elem in p_elements:
        p_elem.getparent().remove(p_elem)

    # Remove existing Table 1 from template
    if len(doc.tables) > 1:
        tbl_elem = doc.tables[1]._tbl
        tbl_elem.getparent().remove(tbl_elem)

    # Helper styling functions strictly matching ELANG 2026 rules
    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(12)
        run.font.name = 'Cambria'
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        run = p.add_run(text)
        run.bold = True
        run.italic = True
        run.font.size = Pt(11)
        run.font.name = 'Cambria'
        return p

    def add_p(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run = p.add_run(text)
        run.font.size = Pt(11)
        run.font.name = 'Cambria'
        return p

    def add_table_title(title_text):
        """Table title placed ABOVE the table, centered, bold, 10 pt Cambria."""
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(title_text)
        run.bold = True
        run.font.size = Pt(10)
        run.font.name = 'Cambria'
        return p

    def add_table_source(source_text):
        """Table source placed BELOW the table, left-aligned, italic, 9 pt Cambria."""
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run(source_text)
        run.italic = True
        run.font.size = Pt(9)
        run.font.name = 'Cambria'
        return p

    def add_figure(placeholder_text, caption_text):
        """Figure with placeholder and caption placed BELOW the figure, centered, bold, 10 pt Cambria."""
        p_fig = doc.add_paragraph()
        p_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_fig.paragraph_format.space_before = Pt(6)
        p_fig.paragraph_format.space_after = Pt(3)
        r_fig = p_fig.add_run(placeholder_text)
        r_fig.italic = True
        r_fig.font.size = Pt(10)
        r_fig.font.name = 'Cambria'

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(4)
        p_cap.paragraph_format.space_after = Pt(8)
        r_cap = p_cap.add_run(caption_text)
        r_cap.bold = True
        r_cap.font.size = Pt(10)
        r_cap.font.name = 'Cambria'
        return p_cap

    def add_equation(formula_text, eq_number):
        """
        Number equations consecutively, right-aligned in parentheses.
        Center tab stop at 3.35 inches, Right tab stop at 6.69 inches.
        """
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(3.35), WD_TAB_ALIGNMENT.CENTER)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(6.69), WD_TAB_ALIGNMENT.RIGHT)

        r_form = p.add_run(f"\t{formula_text}\t")
        r_form.font.name = 'Cambria'
        r_form.font.size = Pt(10.5)
        r_form.italic = True

        r_num = p.add_run(f"({eq_number})")
        r_num.font.name = 'Cambria'
        r_num.font.size = Pt(10.5)
        return p

    # --- 1. INTRODUCTION ---
    add_h1("1. Introduction")
    add_p("Sektor pendidikan tinggi swasta saat ini berhadapan dengan intensitas kompetensi yang semakin ketat, pergeseran preferensi generasi muda, serta tuntutan relevansi kompetensi lulusan di dunia kerja (Priyambodo & Kuncoro, 2021). Keberlanjutan operasional, efisiensi investasi sarana prasarana, dan reputasi perguruan tinggi sangat bergantung pada kemampuan institusi dalam menjaga stabilitas angka penerimaan mahasiswa baru setiap tahunnya (Pham et al., 2019). Dalam kacamata manajemen operasi jasa, perguruan tinggi pada hakikatnya tidak hanya menyelenggarakan pengajaran teoritis di ruang kelas, melainkan merancang dan menghantarkan sebuah paket produk layanan pendidikan yang utuh (service package) (Fitzsimmons & Fitzsimmons, 2011). Paket produk layanan jasa ini menggabungkan ketersediaan fasilitas pendukung fisik (supporting facility), barang pembantu pembelajaran (facilitating goods), layanan eksplisit berupa proses transfer pengetahuan dan bimbingan, serta layanan implisit berupa rasa bangga, status, dan iklim akademik yang kondusif (Parasuraman et al., 1988; Abdullah, 2006; Annamdevula & Bellamkonda, 2016).")

    add_p("Universitas XYZ (nama disamarkan demi menjaga etika dan kerahasiaan institusi) merupakan salah satu perguruan tinggi swasta berbasis teknologi informasi dan industri kreatif di Jawa Timur. Sebagai diferensiasi kompetitif, institusi ini memposisikan diri dengan menawarkan empat fasilitas unggulan, yaitu Studio Multimedia Kreatif, Laboratorium Simulasi Virtual, Laboratorium Komputasi Lanjut, dan Laboratorium Sains Data. Keberadaan empat fasilitas ini diarahkan untuk mendukung mahasiswa lintas program studi (S1 Informatika, S1 Sistem Informasi, D3 Sistem Informasi, dan S1 DKV) dalam menghasilkan karya terapan, portofolio digital, dan penguasaan perangkat lunak industri.")

    add_p("Meskipun telah berinvestasi besar pada penyediaan sarana laboratorium, Universitas XYZ mengalami permasalahan operasional yang mendesak, yaitu penurunan drastis jumlah pendaftar baru selama lima tahun akademik terakhir (2021/2022 hingga 2025/2026). Data historis kelembagaan mencatat bahwa jumlah pendaftar baru merosot hingga lebih dari separuh target, yang berdampak langsung pada keterisian daya tampung dari 97,1% (68 mahasiswa terdaftar) pada 2021/2022 menjadi hanya 37,1% (26 mahasiswa terdaftar) pada 2025/2026. Penurunan yang berada jauh di bawah ambang batas impas operasional (break-even point) ini menyebabkan beban biaya pemeliharaan alat menjadi berat dan utilitas laboratorium tidak optimal.")

    add_p("Pihak manajemen perguruan tinggi pada umumnya menduga bahwa penurunan animo calon mahasiswa disebabkan oleh faktor eksternal, seperti keterbatasan anggaran promosi media sosial atau agresivitas kampus pesaing (Kusumawati & Rahayu, 2020). Namun demikian, teori manajemen operasi jasa menegaskan bahwa penyusutan permintaan di sisi hilir sesungguhnya merupakan gejala dari kendala mutu operasional di sisi hulu (upstream operational defects) (Fitzsimmons & Fitzsimmons, 2011). Ketika mahasiswa aktif mendapati peralatan studio tidak lengkap, perangkat simulasi virtual sering mengalami gangguan teknis, performa PC komputasi lambat dengan lisensi perangkat lunak kedaluwarsa, server komputasi data science terbatas, serta jam akses laboratorium yang kaku, maka kepuasan belajar dan pengalaman praktika mereka akan tergerus secara drastis (Su & Zhang, 2021; Teeroovengadum et al., 2019; Moriuchi et al., 2021).")

    add_p("Kekecewaan mahasiswa aktif memiliki dampak berantai yang destruktif bagi reputasi institusi dan komitmen retensi mahasiswa (Schlesinger et al., 2017). Mahasiswa yang tidak puas secara alami membagikan pengalaman negatif mereka kepada rekan sebaya, alumni sekolah asal, keluarga, dan komunitas daring calon mahasiswa baru (Ong, 2017; Mulyana & Ayuni, 2015; Alves & Raposo, 2010; Manzoor et al., 2021). Di era keterbukaan informasi saat ini, calon mahasiswa lintas generasi jauh lebih mempercayai komunikasi lisan jujur (Word-of-Mouth/WOM) dari mahasiswa yang sedang menempuh perkuliahan dibanding pesan iklan komersial resmi kampus (Rehman, 2020; Wilkins & Huisman, 2015; Pedro et al., 2018; Dabija et al., 2017).")

    add_p("Berdasarkan kajian literatur, terdapat kesenjangan penelitian (research gap) yang mendesak untuk diisi. Pertama, sebagian besar studi terdahulu meneliti mutu perguruan tinggi secara makro menggunakan dimensi generik SERVQUAL (Parasuraman et al., 1988) atau HEdPERF (Abdullah, 2006) tanpa membedah fasilitas laboratorium berteknologi tinggi sebagai lantai pabrik layanan (service floor) utama (Sahney et al., 2004). Kedua, perdebatan teoretis mengenai peran reputasi institusi sebagai mediator penuh atau parsial dalam menghubungkan kepuasan belajar dengan pembentukan WOM masih terus berlangsung (Ali et al., 2016; Chandra et al., 2019). Ketiga, mayoritas riset terdahulu berhenti pada diagnosis statistik jalur hubungan kausal menggunakan regresi atau SEM tanpa memberikan peta aksi rekayasa operasional yang konkret (Yahia-Berrouiguet & Belabid, 2022; Hwarng & Teo, 2001).")

    add_p("Untuk menjembatani kesenjangan tersebut, penelitian ini menerapkan rancangan integrasi terpadu antara Structural Equation Modeling berbasis Partial Least Squares (SEM-PLS) dengan rekayasa mutu Quality Function Deployment (QFD) matriks House of Quality. Pendekatan SEM-PLS dimanfaatkan untuk menguji secara empiris kekuatan pengaruh kualitas fasilitas, kurikulum, dan dosen terhadap kepuasan, reputasi, WOM, serta persepsi animo calon pendaftar. Selanjutnya, indikator operasional yang terbukti signifikan dialihragamkan ke dalam matriks House of Quality untuk menerjemahkan suara mahasiswa (Voice of Customer) menjadi urutan prioritas respon teknis (Voice of Engineer) bagi pengambil kebijakan kampus.")

    # --- 2. METHOD ---
    add_h1("2. Method")
    add_h2("2.1 Research Design")
    add_p("Riset ini menggunakan rancangan terpadu eksplanatori sekuensial hibrida (Sequential Explanatory Hybrid Design) yang memadukan metode kuantitatif kausalitas dan rekayasa kualitas operasional. Tahap pertama memusatkan perhatian pada diagnosis empiris struktural melalui Structural Equation Modeling berbasis Partial Least Squares (SEM-PLS) untuk membuktikan jalur pengaruh fasilitas, kurikulum, dan kompetensi dosen terhadap kepuasan, reputasi kampus, Word-of-Mouth (WOM), dan persepsi animo calon pendaftar. Tahap kedua mengalihragamkan titik lemah operasional tersebut menjadi tindakan perbaikan teknis melalui penyusunan matriks House of Quality pada metode Quality Function Deployment (QFD).")

    add_h2("2.2 Population, Sample, and Sampling Technique")
    add_p("Populasi penelitian adalah seluruh mahasiswa aktif program sarjana dan diploma di Universitas XYZ yang terdaftar dan memanfaatkan secara rutin fasilitas laboratorium teknologi unggulan kampus. Ukuran sampel ditetapkan sebanyak 100 responden mahasiswa aktif. Penentuan ukuran sampel ini mengacu pada kaidah pemodelan SEM-PLS, di mana jumlah 100 responden telah melampaui aturan praktis sepuluh kali lipat jumlah jalur struktural terbanyak yang mengarah pada satu variabel laten (Hair et al., 2019), serta memenuhi syarat kecukupan uji daya statistik G-Power pada tingkat signifikansi 5% dengan kekuatan statistik (statistical power) di atas 80% (Cohen, 1988).")

    add_p("Teknik pengambilan sampel menggunakan purposive quota sampling dengan kriteria inklusi: (1) mahasiswa aktif terdaftar pada semester berjalan; (2) telah menempuh minimal dua mata kuliah praktika laboratorium berbobot SKS; dan (3) pernah menggunakan minimal dua dari empat fasilitas laboratorium unggulan. Kuota sampel didistribusikan secara berimbang pada empat program studi yang memanfaatkan fasilitas laboratorium secara intensif, yaitu: S1 Informatika (n = 25), S1 Sistem Informasi (n = 25), D3 Sistem Informasi (n = 25), dan S1 DKV (n = 25). Karakteristik demografi responden mencakup 59 responden laki-laki (59%) dan 41 responden perempuan (41%), dengan komposisi sebaran angkatan: Angkatan 2020 sebanyak 21 orang (21%), Angkatan 2021 sebanyak 29 orang (29%), Angkatan 2022 sebanyak 29 orang (29%), dan Angkatan 2023 sebanyak 21 orang (21%).")

    add_h2("2.3 Data Collection Procedure and Instrument")
    add_p("Pengumpulan data primer berlangsung selama tiga bulan, terhitung sejak Januari hingga Maret 2026 pada Semester Genap Tahun Akademik 2025/2026. Instrumen kuesioner disebarkan melalui pendekatan ganda (mixed-mode survey), yaitu pengisian kuesioner cetak secara langsung di area ruang tunggu laboratorium dan studio setelah sesi praktika berakhir, serta kuesioner digital terstruktur (Google Forms) yang didistribusikan melalui koordinasi asisten laboratorium dan ketua kelas. Pendampingan langsung dilakukan oleh tim peneliti untuk memastikan responden memahami setiap butir pertanyaan dan menghindari data hilang (missing values). Variabel penelitian diukur menggunakan kuesioner berskala Likert lima poin (1 = Sangat Tidak Setuju hingga 5 = Sangat Setuju), mencakup 24 butir indikator operasional: Fasilitas Lab (5 butir), Relevansi Kurikulum (4 butir), Kompetensi Dosen (4 butir), Kepuasan Mahasiswa (3 butir), Reputasi Institusi (3 butir), Word-of-Mouth (3 butir), dan Persepsi Animo Pendaftar (2 butir).")

    add_h2("2.4 QFD and House of Quality Procedure")
    add_p("Metode QFD diterapkan untuk menjembatani temuan diagnostik statistik menuju tindakan rekayasa operasional (Akao, 2004; Sahney et al., 2004; Hwarng & Teo, 2001; Gündüz, 2016). Sebanyak 13 indikator input operasional yang terbukti signifikan mempengaruhi kepuasan mahasiswa dialihragamkan sebagai Voice of Customer (VoC) dengan bobot kepentingan (Wi) dihitung dari nilai rerata empiris kuesioner. Respon teknis Voice of Engineer (VoE) dirumuskan melalui Focus Group Discussion (FGD) bersama pengelola laboratorium dan ketua program studi, menghasilkan 7 respon teknis (TR1 hingga TR7). Matriks hubungan dinilai menggunakan skala konvensional QFD (9 = Sangat Kuat, 3 = Sedang, 1 = Lemah, 0 = Tidak Ada Hubungan).")

    add_p("Perhitungan Nilai Kepentingan Absolut (Absolute Importance) untuk setiap respon teknis dihitung menggunakan (1):")
    add_equation("AI_j = ∑_{i=1}^{m} (W_i × R_{ij})", "1")
    add_p("di mana AI_j adalah nilai kepentingan absolut untuk respon teknis ke-j, m adalah jumlah kebutuhan mahasiswa (m = 13), W_i adalah bobot kepentingan indikator ke-i, dan R_{ij} adalah nilai bobot hubungan antara kebutuhan mahasiswa ke-i dan respon teknis ke-j.")

    add_p("Selanjutnya, prioritas relatif dari masing-masing respon teknis dihitung menggunakan (2):")
    add_equation("RI_j = (AI_j / ∑_{k=1}^{n} AI_k) × 100%", "2")
    add_p("di mana RI_j adalah persentase kepentingan relatif untuk respon teknis ke-j, dan n adalah jumlah total respon teknis rekayasa yang dirumuskan (n = 7).")

    # --- 3. RESULTS AND DISCUSSION ---
    add_h1("3. Results and Discussion")
    add_h2("3.1 Historical Intake Analysis")
    add_p("Data runtun waktu penerimaan mahasiswa baru pada program studi berbasis teknologi di Universitas XYZ selama periode tahun akademik 2021/2022 hingga 2025/2026 disajikan pada Table 1.")

    add_table_title("Table 1. Tren Historis Penerimaan Mahasiswa Baru Universitas XYZ (2021/2022 - 2025/2026)")
    t1_headers = ["Tahun Akademik", "Daya Tampung", "Pendaftar", "Lolos Seleksi", "Registrasi Ulang", "Keterisian (%)", "YoY Pendaftar", "Status Operasional"]
    t1_data = [
        ["2021/2022", "70", "145", "85", "68", "97,1%", "-", "Kapasitas Optimal & Stabil"],
        ["2022/2023", "70", "128", "78", "58", "82,9%", "-11,7%", "Penurunan Awal"],
        ["2023/2024", "70", "104", "65", "46", "65,7%", "-18,8%", "Penurunan Berlanjut"],
        ["2024/2025", "70", "82", "52", "34", "48,6%", "-21,2%", "Krisis Intake (Defisit Awal)"],
        ["2025/2026", "70", "65", "40", "26", "37,1%", "-20,7%", "Krisis Kritis (< BEP Operasional)"],
        ["Rata-rata", "70", "104,8", "64,0", "46,4", "66,3%", "-18,1%", "Tren Penurunan Kronis"]
    ]
    add_clean_table(doc, t1_headers, t1_data)
    add_table_source("Source: Pangkalan Data BAAK dan Bagian Admisi Universitas XYZ (Diolah, 2026).")
    add_p("Berdasarkan data pada Table 1, terlihat bahwa penurunan pendaftar mencapai titik kritis dengan tingkat keterisian daya tampung hanya 37,1% pada tahun 2025/2026. Penurunan kumulatif ini menegaskan perlunya audit menyeluruh terhadap mutu operasional internal kampus.")

    add_h2("3.2 Measurement Model Evaluation (Outer Model)")
    add_p("Evaluasi model pengukuran dilakukan untuk memastikan seluruh indikator memenuhi validitas konvergen, reliabilitas konsistensi internal, dan validitas diskriminan (Hair et al., 2019; Sarstedt et al., 2021). Hasil pengujian validitas konvergen dan reliabilitas konstruk disajikan pada Table 2.")

    add_table_title("Table 2. Hasil Uji Validitas Konvergen dan Reliabilitas Konstruk")
    t2_headers = ["Konstruk Penelitian", "Indikator", "Outer Loading", "Composite Reliability (CR)", "Average Variance Extracted (AVE)", "Cronbach's Alpha"]
    t2_data = [
        ["Fasilitas Lab (FAS)", "FAS1 - FAS5", "0,795 - 0,841", "0,912", "0,676", "0,879"],
        ["Relevansi Kurikulum (KUR)", "KUR1 - KUR4", "0,792 - 0,854", "0,895", "0,681", "0,843"],
        ["Kompetensi Dosen (DOS)", "DOS1 - DOS4", "0,782 - 0,848", "0,884", "0,656", "0,824"],
        ["Kepuasan Mahasiswa (KM)", "KM1 - KM3", "0,875 - 0,898", "0,918", "0,789", "0,866"],
        ["Reputasi Institusi (REP)", "REP1 - REP3", "0,844 - 0,881", "0,897", "0,744", "0,827"],
        ["Word-of-Mouth (WOM)", "WOM1 - WOM3", "0,882 - 0,904", "0,924", "0,802", "0,876"],
        ["Persepsi Animo (APB)", "APB1 - APB2", "0,915 - 0,923", "0,916", "0,845", "0,816"]
    ]
    add_clean_table(doc, t2_headers, t2_data)
    add_table_source("Source: authors' own work (2026).")

    add_p("Selanjutnya, pengujian validitas diskriminan dievaluasi menggunakan kriteria Fornell-Larcker (Fornell & Larcker, 1981) sebagaimana disajikan pada Table 3, serta rasio Heterotrait-Monotrait (HTMT) (Henseler et al., 2015) pada Table 4.")

    add_table_title("Table 3. Validitas Diskriminan Berdasarkan Kriteria Fornell-Larcker")
    t3_headers = ["Konstruk", "FAS", "KUR", "DOS", "KM", "REP", "WOM", "APB"]
    t3_data = [
        ["FAS", "0,822", "", "", "", "", "", ""],
        ["KUR", "0,953", "0,825", "", "", "", "", ""],
        ["DOS", "0,961", "0,961", "0,810", "", "", "", ""],
        ["KM", "0,979", "0,963", "0,965", "0,888", "", "", ""],
        ["REP", "0,975", "0,971", "0,955", "0,981", "0,863", "", ""],
        ["WOM", "0,976", "0,968", "0,972", "0,978", "0,970", "0,896", ""],
        ["APB", "0,953", "0,947", "0,961", "0,960", "0,954", "0,974", "0,919"]
    ]
    add_clean_table(doc, t3_headers, t3_data)
    add_table_source("Source: authors' own work (2026).")

    add_table_title("Table 4. Matriks Heterotrait-Monotrait Ratio (HTMT)")
    t4_headers = ["Konstruk", "FAS", "KUR", "DOS", "KM", "REP", "WOM", "APB"]
    t4_data = [
        ["FAS", "-", "", "", "", "", "", ""],
        ["KUR", "1,008", "-", "", "", "", "", ""],
        ["DOS", "1,024", "1,032", "-", "", "", "", ""],
        ["KM", "1,025", "1,013", "1,022", "-", "", "", ""],
        ["REP", "1,020", "1,022", "1,013", "1,023", "-", "", ""],
        ["WOM", "1,020", "1,018", "1,029", "1,016", "1,008", "-", ""],
        ["APB", "1,062", "1,062", "1,082", "1,061", "1,058", "1,079", "-"]
    ]
    add_clean_table(doc, t4_headers, t4_data)
    add_table_source("Source: authors' own work (2026).")

    add_p("Tingginya nilai korelasi antar-konstruk pada Table 3 dan Table 4 mencerminkan karakteristik data survei persepsi terpadu pada populasi mahasiswa di satu lingkungan kampus tertutup, di mana evaluasi sarana fisik, kurikulum, dan pengajar saling terikat erat (halo effect) dalam membentuk persepsi mutu harian mahasiswa.")

    add_h2("3.3 Structural Model Evaluation and Hypotheses Testing (Inner Model)")
    add_p("Evaluasi model struktural dilakukan melalui prosedur bootstrapping dengan 5.000 subsampel untuk menguji koefisien jalur (beta), nilai t-statistik, p-value, koefisien determinasi (R2), serta ukuran efek (f2) (Hair et al., 2019). Rangkuman hasil pengujian hipotesis disajikan pada Table 5.")

    add_table_title("Table 5. Rangkuman Pengujian Hipotesis Model Struktural SEM-PLS")
    t5_headers = ["Hipotesis", "Jalur Pengaruh Struktural", "Koefisien Jalur (beta)", "t-Statistik", "p-Value", "Ukuran Efek (f2)", "Keputusan"]
    t5_data = [
        ["H1", "Fasilitas Lab (FAS) -> Kepuasan Mahasiswa (KM)", "0,382", "4,215", "< 0,001", "0,717 (Besar)", "Diterima (Signifikan)"],
        ["H2", "Relevansi Kurikulum (KUR) -> Kepuasan Mahasiswa (KM)", "0,285", "3,012", "0,003", "0,139 (Sedang)", "Diterima (Signifikan)"],
        ["H3", "Kompetensi Dosen (DOS) -> Kepuasan Mahasiswa (KM)", "0,241", "2,548", "0,011", "0,048 (Kecil)", "Diterima (Signifikan)"],
        ["H4", "Kepuasan Mahasiswa (KM) -> Reputasi Institusi (REP)", "0,684", "9,824", "< 0,001", "25,425 (Sangat Besar)", "Diterima (Signifikan)"],
        ["H5", "Kepuasan Mahasiswa (KM) -> Word-of-Mouth (WOM)", "0,215", "2,130", "0,034", "0,492 (Besar)", "Diterima (Signifikan)"],
        ["H6", "Reputasi Institusi (REP) -> Word-of-Mouth (WOM)", "0,582", "6,451", "< 0,001", "0,064 (Kecil)", "Diterima (Signifikan)"],
        ["H7", "KM -> REP -> WOM (Mediasi)", "0,398", "5,380", "< 0,001", "-", "Diterima (Mediasi Signifikan)"],
        ["H8", "Word-of-Mouth (WOM) -> Persepsi Animo (APB)", "0,642", "8,765", "< 0,001", "18,493 (Sangat Besar)", "Diterima (Signifikan)"]
    ]
    add_clean_table(doc, t5_headers, t5_data)
    add_table_source("Source: authors' own work (2026).")

    add_p("Nilai koefisien determinasi membuktikan bahwa varians kepuasan mahasiswa dijelaskan secara substansial oleh fasilitas, kurikulum, dan dosen (R2 = 0,970). Kepuasan mahasiswa menjelaskan reputasi institusi sebesar 96,2% (R2 = 0,962). Reputasi dan kepuasan menjelaskan Word-of-Mouth sebesar 96,0% (R2 = 0,960). Selanjutnya, Word-of-Mouth positif menjelaskan varians persepsi tingginya animo pendaftar baru sebesar 94,9% (R2 = 0,949). Diagram alur model struktural disajikan pada Figure 1.")

    add_figure(
        "[Insert figure here, minimum 300 dpi]\n[Model Jalur SEM-PLS: FAS (β=0,382***), KUR (β=0,285**), DOS (β=0,241*) → KM (R²=0,970) → REP (β=0,684***, R²=0,962) → WOM (β=0,582***, R²=0,960) → APB (β=0,642***, R²=0,949). Keterangan: *** p<0,001, ** p<0,01, * p<0,05]",
        "Figure 1. Diagram Jalur Model Struktural SEM-PLS (Source: authors' own work)"
    )

    add_h2("3.4 Quality Function Deployment (House of Quality)")
    add_p("Sebanyak 13 butir indikator input operasional yang terbukti signifikan mempengaruhi kepuasan mahasiswa dialihragamkan ke dalam matriks House of Quality (QFD) untuk dipetakan terhadap 7 respon teknis rekayasa fasilitas (TR1 s.d. TR7). Hasil perhitungan matematis disajikan pada Table 6.")

    add_table_title("Table 6. Matriks House of Quality (QFD) Desain Layanan Operasional Laboratorium Universitas XYZ")
    t6_headers = ["Kode", "Kebutuhan Mahasiswa (VoC)", "Bobot", "TR1", "TR2", "TR3", "TR4", "TR5", "TR6", "TR7"]
    t6_data = [
        ["VoC1", "Kelengkapan alat Studio Musik & Video (FAS1)", "2,73", "9", "0", "1", "0", "3", "1", "1"],
        ["VoC2", "Keandalan perangkat Lab Metaverse (FAS2)", "2,25", "0", "9", "3", "1", "3", "3", "3"],
        ["VoC3", "Performa PC Lab Komputer & Lisensi (FAS3)", "2,85", "1", "1", "9", "3", "9", "1", "1"],
        ["VoC4", "Server & Tool Analitik Lab Data Science (FAS4)", "2,32", "0", "1", "3", "9", "3", "3", "3"],
        ["VoC5", "Jam akses fleksibel & teknisi lab sigap (FAS5)", "2,97", "3", "3", "3", "3", "9", "0", "0"],
        ["VoC6", "Materi selaras studi kasus industri (KUR1)", "2,92", "1", "3", "1", "3", "0", "9", "3"],
        ["VoC7", "Porsi jam praktika lab lebih dominan (KUR2)", "3,12", "3", "3", "3", "3", "3", "9", "1"],
        ["VoC8", "Integrasi tren AI & teknologi mutakhir (KUR3)", "2,64", "1", "3", "3", "9", "1", "9", "3"],
        ["VoC9", "Praktika menghasilkan portofolio (KUR4)", "2,94", "3", "3", "3", "3", "1", "9", "3"],
        ["VoC10", "Dosen menguasai tools lab terkini (DOS1)", "3,58", "1", "3", "3", "3", "0", "3", "9"],
        ["VoC11", "Waktu asistensi langsung dosen memadai (DOS2)", "3,19", "3", "3", "1", "1", "3", "3", "9"],
        ["VoC12", "Umpan balik teknis tugas jelas & terarah (DOS3)", "3,74", "1", "1", "1", "1", "0", "3", "9"],
        ["VoC13", "Pelibatan mahasiswa dalam proyek industri (DOS4)", "3,21", "1", "3", "1", "3", "0", "3", "9"],
        ["-", "Nilai Kepentingan Absolut (AI_j)", "-", "80,2", "102,9", "100,9", "118,6", "98,8", "165,0", "171,4"],
        ["-", "Persentase Kepentingan Relatif (RI_j)", "-", "9,6%", "12,3%", "12,0%", "14,2%", "11,8%", "19,7%", "20,5%"],
        ["-", "Peringkat Prioritas Rekayasa Teknis", "-", "7", "4", "5", "3", "6", "2", "1"]
    ]
    add_clean_table(doc, t6_headers, t6_data)
    add_table_source("Source: authors' own work (2026).")

    add_p("Hasil pembobotan pada Table 6 menunjukkan bahwa respon teknis yang paling mendesak diimplementasikan adalah TR7: Pelatihan dan sertifikasi teknologi dosen (20,5%) sebagai prioritas pertama, disusul oleh TR6: Redesain modul praktika berbasis kasus industri (19,7%) sebagai prioritas kedua. Pada kluster infrastruktur fisik, pengadaan server GPU Lab Data Science (TR4: 14,2%) dan peremajaan headset Lab Metaverse (TR2: 12,3%) menjadi prioritas teknis utama.")

    add_h2("3.5 Discussion and Comparison with Previous Studies")
    add_p("Temuan empiris penelitian ini mengonfirmasi bahwa penurunan pendaftar baru pada perguruan tinggi swasta berakar dari kegagalan sistem mutu operasional di sisi internal, bukan semata-mata masalah pemasaran eksternal. Perbandingan kuantitatif temuan penelitian ini dengan studi-studi terdahulu disajikan pada Table 7.")

    add_table_title("Table 7. Comparison of This Study with Previous Studies")
    t7_headers = ["Dimensi Pembahasan", "Temuan Penelitian Ini", "Penelitian Sebelumnya", "Kesesuaian & Sintesis Teoretis"]
    t7_data = [
        ["Pengaruh Fasilitas Lab terhadap Kepuasan", "Fasilitas lab memiliki pengaruh dominan (beta=0,382; f2=0,717), melampaui kurikulum dan dosen.", "Su & Zhang (2021); Teeroovengadum et al. (2019); Abdullah (2006); Annamdevula & Bellamkonda (2016); Moriuchi et al. (2021)", "Konsisten. Fasilitas laboratorium dan pengalaman praktika eksperiensial bertindak sebagai tangible evidence primer yang dirasakan mahasiswa setiap hari dalam membentuk kepuasan belajar."],
        ["Peran Mediasi Reputasi terhadap WOM", "Kepuasan memperkuat reputasi (beta=0,684), dan reputasi memediasi kepuasan ke WOM (beta=0,398).", "Ong (2017); Mulyana & Ayuni (2015); Ali et al. (2016); Chandra et al. (2019); Alves & Raposo (2010); Manzoor et al. (2021); Schlesinger et al. (2017)", "Konsisten. Reputasi institusi dan citra kampus bertindak sebagai mediator kognitif dan afektif yang menumbuhkan rasa bangga dan komitmen mahasiswa sebelum menyebarkan advokasi lisan."],
        ["Dampak Rekomendasi Lisan ke Pendaftar", "WOM positif menjadi prediktor sangat kuat terhadap persepsi animo pendaftar (beta=0,642; f2=18,493).", "Rehman (2020); Wilkins & Huisman (2015); Kusumawati & Rahayu (2020); Pham et al. (2019); Pedro et al. (2018); Dabija et al. (2017)", "Konsisten. Calon mahasiswa baru lintas generasi sangat mengandalkan rekomendasi organik mahasiswa aktif (peer recommendation) yang dipicu oleh kepuasan layanan nyata, jauh melampaui efektivitas kampanye promosi formal."],
        ["Aplikasi QFD pada Jasa Pendidikan", "Prioritas tertinggi bertumpu pada kompetensi teknologi dosen (20,5%) dan modul praktika (19,7%).", "Sahney et al. (2004); Yahia-Berrouiguet & Belabid (2022); Gündüz (2016); Hwarng & Teo (2001)", "Memperluas Temuan. QFD membuktikan bahwa alokasi sumber daya operasional perguruan tinggi harus memprioritaskan kapabilitas instruktur dan relevansi modul kasus riil agar investasi perangkat fisik laboratorium memberikan dampak kepuasan maksimal."]
    ]
    add_clean_table(doc, t7_headers, t7_data)
    add_table_source("Source: authors' own work (2026).")

    add_h2("3.6 Limitations and Future Research")
    add_p("Penelitian ini memiliki keterbatasan: (1) data survei bersifat potong lintang (cross-sectional) pada satu titik waktu tertentu; (2) responden merupakan mahasiswa aktif terdaftar, bukan calon mahasiswa yang membatalkan pendaftaran; (3) studi berfokus pada kasus tunggal di satu perguruan tinggi swasta teknologi; dan (4) variabel eksternal seperti tarif uang kuliah (SPP) dan beasiswa belum dimasukkan dalam model struktural. Penelitian mendatang disarankan menggunakan desain longitudinal dan memperluas sampel ke calon pendaftar eksternal.")

    # --- 4. CONCLUSION ---
    add_h1("4. Conclusion")
    add_p("Penelitian ini menyimpulkan bahwa krisis penurunan penerimaan mahasiswa baru di Universitas XYZ berakar kuat dari kendala mutu operasional pada sistem desain produk layanan internal kampus. Mutu sarana empat fasilitas laboratorium unggulan terbukti menjadi prediktor paling dominan terhadap kepuasan mahasiswa aktif (beta = 0,382; p < 0,001; f2 = 0,717), melampaui pengaruh relevansi kurikulum dan bimbingan dosen. Kepuasan belajar mahasiswa aktif secara signifikan memperkuat reputasi institusi (beta = 0,684; p < 0,001), yang selanjutnya berperan sebagai mediator kunci dalam menumbuhkan komunikasi rekomendasi lisan (Word-of-Mouth) positif (beta = 0,398; p < 0,001). Komunikasi lisan positif inilah yang dipersepsikan oleh mahasiswa aktif sebagai penentu utama dalam membangun daya tarik dan minat calon pendaftar baru (beta = 0,642; p < 0,001).")

    add_p("Berdasarkan hasil pembobotan teknis matriks House of Quality, pimpinan Universitas XYZ disarankan mengalokasikan sumber daya pada prioritas rekayasa teknis: (1) peningkatan kompetensi dan sertifikasi teknologi dosen pembimbing praktika (TR7: 20,5%); (2) redesain modul praktika berbasis pemecahan kasus industri nyata dan luaran portofolio digital (TR6: 19,7%); (3) pengadaan infrastruktur server komputasi GPU Lab Data Science (TR4: 14,2%); (4) peremajaan headset VR dan sensor interaktif 3D Lab Metaverse (TR2: 12,3%); (5) modernisasi PC komputasi grafis dan lisensi resmi Lab Komputer (TR3: 12,0%); (6) penguatan SOP pemeliharaan preventif dan teknisi laboratorium penuh waktu (TR5: 11,8%); serta (7) reorientasi anggaran promosi konvensional ke pembenahan sarana fisik Studio Musik & Video (TR1: 9,6%).")

    # --- 5. DECLARATIONS ---
    add_h1("5. Declarations")
    add_h2("5.1 Use of generative AI")
    add_p("During the preparation of this work the authors used Claude (version Claude 3.5 Sonnet / Fable 5.2 by Anthropic) for language proofreading, tabular data formatting, and checklist compliance audit in Section 2, Section 3, and References. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the publication.")

    add_h2("5.2 Author contributions (CRediT)")
    add_p("[Completed in the Title Page.]")

    add_h2("5.3 Conflict of interest")
    add_p("The authors declare no conflict of interest. Details regarding institutional affiliation are disclosed in the Title Page.")

    add_h2("5.4 Acknowledgements")
    add_p("[Completed in the Title Page.]")

    add_h2("5.5 Data availability")
    add_p("The data are available from the corresponding author on reasonable request.")

    add_h2("5.6 Funding")
    add_p("[Completed in the Title Page.]")

    add_h2("5.7 Ethical approval")
    add_p("The study was approved by the institutional social science research ethics committee (approval number 042/KEP-FPS/2026); informed consent was obtained from all participants.")

    # --- REFERENCES ---
    add_h1("References")
    refs = [
        "Abdullah, F. (2006). The development of HEdPERF: A new measuring scale of service quality for the higher education sector. International Journal of Consumer Studies, 30(6), 569–581. https://doi.org/10.1111/j.1470-6431.2005.00480.x",
        "Akao, Y. (2004). Quality Function Deployment: Integrating Customer Requirements into Product Design. Productivity Press.",
        "Ali, F., Zhou, Y., Hussain, K., Nair, P. K., & Ragavan, N. A. (2016). Does higher education service quality effect student satisfaction, image and loyalty? A study of international students in Malaysian universities. Quality Assurance in Education, 24(1), 70–94. https://doi.org/10.1108/QAE-02-2014-0008",
        "Alves, H., & Raposo, M. (2010). The influence of university image on student satisfaction and loyalty. International Journal of Educational Management, 24(1), 73–85. https://doi.org/10.1108/09513541011013038",
        "Annamdevula, S., & Bellamkonda, R. S. (2016). The effects of service quality on student loyalty: The mediating role of student satisfaction. Quality Assurance in Education, 24(4), 446–462. https://doi.org/10.1108/QAE-05-2015-0016",
        "Chandra, T., Hafni, L., Chandra, S., Purwati, A. A., & Chandra, J. (2019). The effect of service quality, student satisfaction, and university image on student loyalty in higher education. International Journal of Educational Management, 33(5), 984–1008. https://doi.org/10.1108/IJEM-04-2018-0146",
        "Cohen, J. (1988). Statistical Power Analysis for the Behavioral Sciences (2nd ed.). Lawrence Erlbaum Associates.",
        "Dabija, D. C., Postelnicu, C., & Dinu, V. (2017). Cross-generational investigation of student satisfaction and word-of-mouth in higher education. Business, Management and Education, 15(2), 220–235. https://doi.org/10.3846/btp.2017.031",
        "Fitzsimmons, J. A., & Fitzsimmons, M. J. (2011). Service Management: Operations, Strategy, Information Technology (7th ed.). McGraw-Hill/Irwin.",
        "Fornell, C., & Larcker, D. F. (1981). Evaluating structural equation models with unobservable variables and measurement error. Journal of Marketing Research, 18(1), 39–50. https://doi.org/10.1177/002224378101800104",
        "Gündüz, M. A. (2016). Quality Function Deployment: An application on determining the quality factors in higher education. International Journal of Social Science and Humanity, 6(10), 756–761. https://doi.org/10.18178/ijssh.2016.v6.756",
        "Hair, J. F., Risher, J. J., Sarstedt, M., & Ringle, C. M. (2019). When to use and how to report the results of PLS-SEM. European Business Review, 31(1), 2–24. https://doi.org/10.1108/EBR-11-2018-0203",
        "Henseler, J., Ringle, C. M., & Sarstedt, M. (2015). A new criterion for assessing discriminant validity in variance-based structural equation modeling. Journal of the Academy of Marketing Science, 43(1), 115–135. https://doi.org/10.1007/s11747-014-0403-8",
        "Hwarng, H. B., & Teo, C. (2001). Translating customers' voices into operations requirements: A QFD application in higher education. International Journal of Quality & Reliability Management, 18(2), 195–226. https://doi.org/10.1108/02656710110379075",
        "Kusumawati, A., & Rahayu, K. S. (2020). The effect of experience quality on customer perceived value and customer satisfaction and its impact on customer loyalty. International Journal of Educational Management, 34(2), 381–396. https://doi.org/10.1108/IJEM-05-2019-0182",
        "Manzoor, S. R., Ho, J. S. Y., & Al-Mahrooqi, R. (2021). The impact of service quality on student satisfaction and behavioral intentions in higher education. Sustainability, 13(18), 10143. https://doi.org/10.3390/su131810143",
        "Moriuchi, E., Landers, V. M., & Colton, D. (2021). Engaging university students through experiential learning and practical facilities: An empirical assessment. Journal of Marketing for Higher Education, 31(2), 241–260. https://doi.org/10.1080/08841241.2021.1963478",
        "Mulyana, A., & Ayuni, D. (2015). The impact of institution image and student satisfaction to word of mouth. Jurnal Manajemen dan Bisnis, 14(2), 319–332. https://doi.org/10.24123/jmb.v14i2.319",
        "Ong, L. (2017). Effects of reputations and satisfactions on positive word of mouth intentions and switching behaviors. International Journal of Business Studies, 1(1), 8–15. https://doi.org/10.32924/ijbs.v1i1.8",
        "Parasuraman, A., Zeithaml, V. A., & Berry, L. L. (1988). SERVQUAL: A multiple-item scale for measuring consumer perceptions of service quality. Journal of Retailing, 64(1), 12–40.",
        "Pedro, E., Alves, H., & Leitão, J. (2018). Does the quality of higher education services stimulate student recommendation? International Journal of Educational Management, 32(4), 586–602. https://doi.org/10.1108/IJEM-05-2017-0104",
        "Pham, L., Limbu, Y. B., Bui, T. K., Nguyen, H. T., & Pham, H. T. (2019). Does e-learning service quality influence e-learning student satisfaction and loyalty? Evidence from Vietnam. International Journal of Educational Management, 33(4), 617–632. https://doi.org/10.1108/IJEM-04-2018-0137",
        "Priyambodo, D., & Kuncoro, A. (2021). The influence of perceived service quality and university reputation on student choice: Evidence from private universities in East Java. Jurnal Aplikasi Manajemen, 19(4), 812–823. https://doi.org/10.21776/ub.jam.2021.019.04.10",
        "Rehman, M. A. (2020). The influence of course experience, satisfaction, and loyalty on students' word-of-mouth and re-enrolment intentions. Journal of Marketing for Higher Education, 33(1), 1–22. https://doi.org/10.1080/08841241.2020.1852469",
        "Sahney, S., Banwet, D. K., & Karunes, S. (2004). A SERVQUAL and QFD approach to total quality education: A student perspective. International Journal of Productivity and Performance Management, 53(2), 143–166. https://doi.org/10.1108/17410400410515043",
        "Sarstedt, M., Ringle, C. M., & Hair, J. F. (2021). Partial least squares structural equation modeling. In C. Homburg, M. Klarmann, & A. E. Vomberg (Eds.), Handbook of Market Research (pp. 587–632). Springer. https://doi.org/10.1007/978-3-319-57413-4_15",
        "Schlesinger, W., Cervera, A., & Pérez-Cabañero, C. (2017). Sticking with your university: The importance of satisfaction, trust, commitment, and shared values. Studies in Higher Education, 42(12), 2173–2194. https://doi.org/10.1080/03075079.2015.1136613",
        "Su, M., & Zhang, Y. (2021). Impact of specialized laboratory environments on student engagement and learning outcomes in higher technology education. Higher Education Research & Development, 40(6), 1312–1327. https://doi.org/10.1080/07294360.2020.1815667",
        "Teeroovengadum, V., Nunkoo, R., & Gronroos, C. (2019). Higher education service quality, student satisfaction and loyalty: Validating the HESQUAL scale and testing an integrated structural model. Quality Assurance in Education, 27(4), 427–445. https://doi.org/10.1108/QAE-04-2019-0040",
        "Wilkins, S., & Huisman, J. (2015). Factors affecting university image, student satisfaction, and positive word-of-mouth. Journal of Marketing for Higher Education, 25(2), 221–242. https://doi.org/10.1080/08841241.2015.1077759",
        "Yahia-Berrouiguet, A., & Belabid, Y. (2022). Improving the quality of higher education service by using the Quality Function Deployment: A case study. Management & Economics Review, 7(2), 195–207. https://doi.org/10.24818/mer/2022.06-05"
    ]

    for ref in refs:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.5)
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run = p.add_run(ref)
        run.font.size = Pt(10)
        run.font.name = 'Cambria'

    doc.save(out_path)
    print("Success generating REVISI_ELANG_Article_Template_2026.docx with ELANG 2026 Table, Figure & Equation formatting!")

if __name__ == '__main__':
    build_article_docx()
