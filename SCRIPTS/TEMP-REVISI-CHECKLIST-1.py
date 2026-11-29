from pathlib import Path
import zipfile, os, xml.etree.ElementTree as ET

ROOT = Path(r'E:\WORKSPACE\MUALNURDARZA')
TARGET = ROOT / 'DELIVERABLES/POM-JURNAL/REVISI_ELANG_ARTICLE_2026.docx'
TMP = TARGET.with_name(TARGET.stem + '.work.docx')
WURI = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
W = '{%s}' % WURI
NS = {'w': WURI}
ET.register_namespace('w', WURI)


def text(el):
    return ''.join(x.text or '' for x in el.findall('.//w:t', NS))


def set_paragraph(p, value):
    # Keep paragraph properties and first run formatting, replacing run text only.
    runs = p.findall('./w:r', NS)
    run = runs[0] if runs else ET.SubElement(p, W + 'r')
    for child in list(run):
        if child.tag != W + 'rPr':
            run.remove(child)
    t = ET.SubElement(run, W + 't')
    if value[:1].isspace() or value[-1:].isspace():
        t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    t.text = value
    for other in runs[1:]:
        p.remove(other)


def paras(root):
    return root.findall('.//w:body//w:p', NS)


def replace_start(root, start, value, occurrence=0):
    matches = [p for p in paras(root) if text(p).strip().startswith(start)]
    if len(matches) <= occurrence:
        raise ValueError('Paragraph not found: ' + start)
    set_paragraph(matches[occurrence], value)


def cells(row):
    return row.findall('./w:tc', NS)


def cell_text(cell):
    return text(cell).strip()


def set_cell(cell, value):
    ps = cell.findall('./w:p', NS)
    if not ps:
        ps = [ET.SubElement(cell, W + 'p')]
    set_paragraph(ps[0], value)
    for p in ps[1:]:
        cell.remove(p)


def set_table(tbl, data):
    rows = tbl.findall('./w:tr', NS)
    if len(rows) != len(data):
        raise ValueError(f'Expected {len(data)} rows, found {len(rows)}')
    for ri, row in enumerate(rows):
        cs = cells(row)
        if len(cs) != len(data[ri]):
            raise ValueError(f'Row {ri} expected {len(data[ri])} cells, found {len(cs)}')
        for c, v in zip(cs, data[ri]):
            set_cell(c, v)


def main():
    with zipfile.ZipFile(TARGET, 'r') as zin:
        root = ET.fromstring(zin.read('word/document.xml'))
        body = root.find('.//w:body', NS)
        tables = body.findall('./w:tbl', NS)
        if len(tables) != 8:
            raise ValueError(f'Unexpected table count: {len(tables)}')

        # Title and two abstracts: maintain separate paragraphs in the abstract cell.
        replace_start(root, 'Analisis Desain Layanan Pendidikan Tinggi terhadap Kepuasan dan Penurunan Penerimaan Mahasiswa',
                      'Ilustrasi Metodologis Integrasi SEM-PLS dan QFD: Skenario Simulasi Data Sintetis')
        abstract_cell = cells(tables[0].findall('./w:tr', NS)[0])[1]
        ap = abstract_cell.findall('./w:p', NS)
        set_paragraph(ap[1], 'This methodological illustration demonstrates an integrated PLS-SEM and QFD workflow using a synthetic dataset of 100 cases and 24 indicators from DATA.xlsx. The case profiles, Likert-scale responses, and intake series are simulated and do not represent recruited students or verified institutional records. The workbook’s QFD matrix yields absolute-importance values of 78.11, 106.37, 99.77, 121.77, 95.48, 166.62, and 174.80 for TR1–TR7, respectively; relative priorities are 9.27%, 12.62%, 11.84%, 14.45%, 11.33%, 19.77%, and 20.74%, ranking TR7 first and TR6 second. Measurement-model statistics, structural paths, significance tests, R², f², and SmartPLS bootstrapping have not been verified for this workbook and are not reported as findings. The example illustrates a workflow rather than empirical effects or recommendations for a real institution.')
        set_paragraph(ap[3], 'Artikel ini mendemonstrasikan alur integrasi PLS-SEM dan QFD menggunakan dataset sintetis dalam DATA.xlsx, berisi 100 kasus dan 24 indikator. Profil kasus, skor skala Likert, dan seri intake merupakan simulasi, bukan mahasiswa yang direkrut atau catatan institusi yang terverifikasi. Matriks QFD dalam workbook menghasilkan nilai kepentingan absolut TR1–TR7 sebesar 78,11; 106,37; 99,77; 121,77; 95,48; 166,62; dan 174,80; prioritas relatifnya 9,27%; 12,62%; 11,84%; 14,45%; 11,33%; 19,77%; dan 20,74%, sehingga TR7 berada pada peringkat pertama dan TR6 kedua. Statistik model pengukuran, jalur struktural, uji signifikansi, R², f², dan bootstrap SmartPLS belum diverifikasi untuk workbook ini dan tidak dilaporkan sebagai temuan. Contoh ini mendemonstrasikan alur analisis, bukan efek empiris atau rekomendasi bagi institusi nyata.')
        set_paragraph(ap[4], 'Kata kunci: simulasi; data sintetis; PLS-SEM; Quality Function Deployment; desain layanan pendidikan tinggi.')
        for c in tables[0].findall('.//w:tc', NS):
            for p in c.findall('./w:p', NS):
                if text(p).strip().startswith('Desain Layanan; Kepuasan Mahasiswa;'):
                    set_paragraph(p, 'simulasi; data sintetis; PLS-SEM; Quality Function Deployment; desain layanan pendidikan tinggi.')

        # Disclose synthetic context in introduction and methodology.
        replace_start(root, 'Universitas XYZ (nama disamarkan',
                      'Universitas XYZ dalam naskah ini adalah konteks hipotetis untuk ilustrasi metodologis dan tidak merujuk pada institusi tertentu. Deskripsi fasilitas dan dinamika penerimaan hanya digunakan sebagai skenario simulasi.')
        replace_start(root, 'Meskipun telah berinvestasi besar',
                      'Skenario intake hipotetis dalam workbook mengasumsikan perubahan kapasitas terisi dari 97,1% menjadi 37,1% selama lima tahun akademik. Angka tersebut bukan data historis atau catatan resmi BAAK/Admisi dan tidak menjadi bukti adanya krisis penerimaan nyata.')
        replace_start(root, 'Pihak manajemen perguruan tinggi pada umumnya menduga',
                      'Model konseptual ini dipakai untuk mendemonstrasikan bagaimana desain layanan dapat dipetakan ke konstruk kepuasan, reputasi, word-of-mouth (WOM), dan persepsi minat calon pendaftar. Data sintetis tidak menjelaskan perilaku mahasiswa atau keputusan pendaftar nyata.')
        replace_start(root, 'Kekecewaan mahasiswa aktif memiliki dampak',
                      'Hubungan antara kepuasan, reputasi, dan WOM diperlakukan sebagai struktur simulasi yang diinformasikan oleh literatur, bukan deskripsi pengalaman mahasiswa pada institusi nyata.')
        replace_start(root, 'Untuk menjembatani kesenjangan tersebut',
                      'Untuk mendemonstrasikan integrasi metode, artikel ini menggunakan data sintetis pada pemodelan jalur struktural PLS-SEM dan menerjemahkan bobot indikator ke matriks QFD. Tujuannya adalah memperlihatkan alur analitis, bukan menguji dampak empiris atau menetapkan kebijakan bagi kampus tertentu.')
        replace_start(root, 'Riset ini menggunakan rancangan terpadu',
                      'Studi ini merupakan ilustrasi metodologis berbasis dataset sintetis DATA.xlsx (100 kasus; 24 indikator). Struktur PLS-SEM dan matriks QFD digunakan untuk menunjukkan langkah analisis. Dataset berisi kasus simulasi, bukan hasil pengumpulan data dari partisipan manusia; karena itu, jalur yang dirumuskan tidak ditafsirkan sebagai bukti kausal empiris.')
        replace_start(root, 'Populasi penelitian adalah seluruh mahasiswa aktif',
                      'Dataset analisis memuat 100 kasus sintetis dan bukan sampel mahasiswa. Variabel profil angkatan, gender, dan program studi berfungsi sebagai label simulasi, tidak mengidentifikasi populasi aktual, serta tidak digunakan untuk mengklaim representativitas.')
        replace_start(root, 'Teknik pengambilan sampel menggunakan',
                      'Tidak ada teknik perekrutan atau pengambilan sampel manusia. Workbook menyertakan komposisi profil sintetis (59 label L dan 41 label P; angkatan 2020–2023 berjumlah 21, 29, 29, dan 21) semata-mata sebagai atribut kasus simulasi.')
        replace_start(root, 'Pengumpulan data primer berlangsung',
                      'Tidak dilakukan pengumpulan data primer, survei Januari–Maret 2026, kuesioner cetak, Google Forms, atau pendampingan responden. DATA.xlsx memuat 100 baris sintetis untuk 24 indikator dengan skor 1–5; butir tersebut diperlakukan sebagai spesifikasi variabel simulasi, bukan jawaban responden. Analisis inferensial PLS-SEM untuk dataset ini belum tersedia dalam ekspor SmartPLS; hasil tabel pengukuran dan struktural ditahan sampai analisis tersebut dilakukan.')
        replace_start(root, 'Metode QFD diterapkan untuk menjembatani',
                      'Matriks QFD pada DATA.xlsx digunakan sebagai ilustrasi pemetaan 13 bobot indikator input ke tujuh respons teknis. Bobot berasal dari kolom Tingkat Kepentingan pada sheet Matriks_QFD_HoQ dan matriks hubungan yang disediakan di workbook; keduanya diperlakukan sebagai parameter ilustratif, bukan hasil FGD yang terverifikasi atau prioritas tervalidasi pemangku kepentingan.')

        # Table 1 is an illustrative intake scenario, not institutional history.
        replace_start(root, 'Data runtun waktu penerimaan mahasiswa baru',
                      'Table 1 menyajikan skenario intake hipotetis sebagaimana tercantum dalam DATA.xlsx. Angka hanya berfungsi sebagai ilustrasi dan bukan data historis kelembagaan.')
        replace_start(root, '3.1 Analisis Asupan Historis', '3.1 Skenario Intake Hipotetis')
        # Remove the legacy structural-results image; the SmartPLS output for this workbook is unavailable.
        drawing_paras = [p for p in paras(root) if p.find('.//w:drawing', NS) is not None]
        if len(drawing_paras) != 1:
            raise ValueError(f'Expected one legacy figure drawing, found {len(drawing_paras)}')
        drawing_p = drawing_paras[0]
        for run in drawing_p.findall('./w:r', NS):
            drawing_p.remove(run)
        run = ET.SubElement(drawing_p, W + 'r')
        t = ET.SubElement(run, W + 't')
        t.text = 'Diagram jalur SmartPLS dihilangkan sementara karena hasil untuk DATA.xlsx belum tersedia.'
        replace_start(root, 'Figure 1. Diagram Jalur Model Struktural SEM-PLS',
                      'Figure 1. Placeholder: diagram jalur hasil SmartPLS menunggu analisis DATA.xlsx.')
        # The original figure source caption follows its caption and is handled separately by occurrence count.
        replace_start(root, 'Table 1. Tren Historis Penerimaan Mahasiswa Baru Universitas XYZ',
                      'Table 1. Skenario Hipotetis Penerimaan Mahasiswa Baru (DATA.xlsx)')
        replace_start(root, 'Source: Pangkalan Data BAAK', 'Source: Skenario ilustratif penulis (2026); bukan data aktual.')
        replace_start(root, 'Berdasarkan data pada Table 1',
                      'Dalam skenario Table 1, tingkat keterisian berubah dari 97,1% menjadi 37,1%. Perubahan ini merupakan asumsi ilustratif workbook dan tidak membuktikan tren intake atau kondisi operasional institusi nyata.')

        # Replace PLS-SEM result tables with transparent pending status, rather than reuse values from another dataset.
        set_table(tables[2], [
            ['Konstruk Penelitian','Indikator','Outer Loading','Composite Reliability (CR)','Average Variance Extracted (AVE)',"Cronbach's Alpha"],
            ['Fasilitas Lab (FAS)','FAS1–FAS5','Pending SmartPLS','Pending','Pending','Pending'],
            ['Relevansi Kurikulum (KUR)','KUR1–KUR4','Pending SmartPLS','Pending','Pending','Pending'],
            ['Kompetensi Dosen (DOS)','DOS1–DOS4','Pending SmartPLS','Pending','Pending','Pending'],
            ['Kepuasan Mahasiswa (KM)','KM1–KM3','Pending SmartPLS','Pending','Pending','Pending'],
            ['Reputasi Institusi (REP)','REP1–REP3','Pending SmartPLS','Pending','Pending','Pending'],
            ['Word-of-Mouth (WOM)','WOM1–WOM3','Pending SmartPLS','Pending','Pending','Pending'],
            ['Persepsi Animo (APB)','APB1–APB2','Pending SmartPLS','Pending','Pending','Pending']])
        replace_start(root, 'Evaluasi model pengukuran dilakukan',
                      'Pemeriksaan model pengukuran harus dijalankan pada skor sintetis DATA.xlsx di SmartPLS. Sampai hasil PLS-SEM Algorithm dan ekspor yang sesuai dataset tersedia, outer loading, CR, AVE, dan alpha tidak dilaporkan; Table 2 menandai seluruh nilai sebagai pending.')
        replace_start(root, 'Selanjutnya, pengujian validitas diskriminan',
                      'Validitas diskriminan belum diverifikasi melalui SmartPLS untuk DATA.xlsx. Karena itu, nilai Fornell–Larcker dan HTMT dari catatan simulasi lain tidak dipindahkan ke tabel ini; pengisian Table 3 dan Table 4 menunggu analisis dataset yang benar.')
        set_table(tables[3], [['Konstruk','FAS','KUR','DOS','KM','REP','WOM','APB']]+[[k]+['Pending']*7 for k in ['FAS','KUR','DOS','KM','REP','WOM','APB']])
        set_table(tables[4], [['Konstruk','FAS','KUR','DOS','KM','REP','WOM','APB']]+[[k]+['Pending']*7 for k in ['FAS','KUR','DOS','KM','REP','WOM','APB']])
        replace_start(root, 'Tingginya nilai korelasi antar-konstruk',
                      'Tidak ditarik kesimpulan validitas diskriminan dari angka dataset atau catatan lain. Interpretasi Fornell–Larcker dan HTMT baru dapat ditambahkan setelah perhitungan SmartPLS dijalankan pada DATA.xlsx.')
        replace_start(root, 'Evaluasi model struktural dilakukan',
                      'Koefisien jalur, t-statistik, p-value, R², f², dan efek mediasi harus dihitung ulang pada dataset DATA.xlsx. Ekspor PLS-SEM Algorithm dan bootstrapping SmartPLS (5.000 subsampel, two-tailed) belum tersedia, sehingga Table 5 hanya menunjukkan status nilai yang menunggu verifikasi dan bukan hasil pengujian.')
        set_table(tables[5], [
            ['Hipotesis','Jalur konseptual','Koefisien Jalur','t-Statistik','p-Value','f²','Status'],
            ['H1','FAS → KM','Pending SmartPLS','Pending','Pending','Pending','Belum diuji'],
            ['H2','KUR → KM','Pending SmartPLS','Pending','Pending','Pending','Belum diuji'],
            ['H3','DOS → KM','Pending SmartPLS','Pending','Pending','Pending','Belum diuji'],
            ['H4','KM → REP','Pending SmartPLS','Pending','Pending','Pending','Belum diuji'],
            ['H5','KM → WOM','Pending SmartPLS','Pending','Pending','Pending','Belum diuji'],
            ['H6','REP → WOM','Pending SmartPLS','Pending','Pending','Pending','Belum diuji'],
            ['H7','KM → REP → WOM','Pending SmartPLS','Pending','Pending','-','Belum diuji'],
            ['H8','WOM → APB','Pending SmartPLS','Pending','Pending','Pending','Belum diuji']])
        replace_start(root, 'Nilai koefisien determinasi membuktikan',
                      'Nilai R², VIF, koefisien jalur, dan ukuran efek belum dihitung ulang atau diverifikasi untuk DATA.xlsx. Angka pada catatan simulasi terdahulu merujuk pada dataset berbeda, sehingga tidak digunakan di sini. Figure 1 belum dapat menampilkan hasil jalur SmartPLS sampai ekspor untuk workbook ini tersedia.')
        # Keep the existing method flowchart image but label its role accurately; it is not a SmartPLS path result.
        replace_start(root, 'Figure 1. Diagram Jalur Model Struktural SEM-PLS',
                      'Figure 1. Diagram Alur Metode (bukan diagram hasil model struktural SmartPLS; diagram jalur diperbarui setelah analisis DATA.xlsx).')

        # QFD: compute from workbook values supplied in that workbook. Preserve the existing table style/shape.
        # First 13 VoC rows and 7 technical response relationship scores.
        import pandas as pd
        import numpy as np
        data_path = ROOT / 'DELIVERABLES/POM-JURNAL/DATA.xlsx'
        qfd = pd.read_excel(data_path, sheet_name='Matriks_QFD_HoQ', header=3)
        weights = qfd.iloc[:13, 3].astype(float).to_numpy()
        relations = qfd.iloc[:13, 4:11].astype(float).to_numpy()
        ai = np.dot(weights, relations)
        ri = ai / ai.sum() * 100
        ranks = (-ri).argsort().argsort() + 1
        qtable = tables[6]
        for row in qtable.findall('./w:tr', NS):
            vals = [cell_text(c) for c in cells(row)]
            if any('Nilai Kepentingan Absolut' in v for v in vals):
                set_cell(cells(row)[1], 'Nilai Kepentingan Absolut (AI_j)')
                for j in range(7): set_cell(cells(row)[j+3], f'{ai[j]:.2f}'.replace('.', ','))
            elif any('Persentase Kepentingan Relatif' in v for v in vals):
                set_cell(cells(row)[1], 'Persentase Kepentingan Relatif (RI_j)')
                for j in range(7): set_cell(cells(row)[j+3], f'{ri[j]:.2f}%'.replace('.', ','))
            elif any('Peringkat Prioritas' in v for v in vals):
                set_cell(cells(row)[1], 'Peringkat Prioritas Rekayasa Teknis')
                for j in range(7): set_cell(cells(row)[j+3], str(int(ranks[j])))
        replace_start(root, 'Sebanyak 13 butir indikator input',
                      'Table 6 memetakan 13 bobot kepentingan dan hubungan VoC–VoE yang tercantum dalam DATA.xlsx ke tujuh respons teknis. AI dan RI dihitung ulang dari sheet Matriks_QFD_HoQ; prioritas relatifnya adalah TR7 (20,74%), TR6 (19,77%), TR4 (14,45%), TR2 (12,62%), TR3 (11,84%), TR5 (11,33%), dan TR1 (9,27%). Karena data sintetis serta hubungan matriks bersifat ilustratif, urutan ini tidak divalidasi sebagai keputusan pemangku kepentingan nyata.')
        replace_start(root, 'Table 6. Matriks House of Quality', 'Table 6. Matriks QFD Ilustratif dari DATA.xlsx')
        # Replace the QFD table source caption only (after five earlier result-table captions).
        replace_start(root, "Source: authors' own work (2026)", 'Source: Perhitungan ilustratif penulis berdasarkan DATA.xlsx (2026).', occurrence=4)

        # Comparison and conclusion must not retain unsupported old coefficients/empirical interpretations.
        replace_start(root, 'Temuan empiris penelitian ini',
                      'Table 7 perlu dibaca sebagai perbandingan metodologis dengan literatur, bukan konfirmasi empiris dari data sintetis. Semua nilai beta, f², dan klaim dukungan hipotesis yang merujuk pada hasil model lama harus diperbarui setelah SmartPLS dijalankan pada DATA.xlsx.')
        # Replace legacy numeric result table cells with explicit pending status where present.
        for row in tables[7].findall('./w:tr', NS):
            cs = cells(row)
            if len(cs) == 4 and cell_text(cs[0]).startswith(('Pengaruh Fasilitas', 'Peran Mediasi', 'Dampak Rekomendasi')):
                set_cell(cs[1], 'Belum dihitung ulang pada DATA.xlsx; menunggu output SmartPLS.')
                set_cell(cs[3], 'Tidak ditafsirkan sebagai temuan empiris; revisi setelah analisis dataset ini.')
            elif len(cs) == 4 and cell_text(cs[0]).startswith('Aplikasi QFD'):
                set_cell(cs[1], 'Prioritas workbook: TR7 (20,74%) dan TR6 (19,77%).')
                set_cell(cs[3], 'Prioritas aritmetis pada skenario sintetis; bukan rekomendasi tervalidasi.')
        replace_start(root, 'Penelitian ini memiliki keterbatasan',
                      'Ilustrasi ini memiliki keterbatasan: (1) dataset sintetis tidak mewakili populasi dan tidak dapat digeneralisasi ke institusi nyata; (2) statistik PLS-SEM untuk DATA.xlsx belum diverifikasi melalui SmartPLS; (3) intake dan matriks hubungan QFD adalah parameter ilustratif, bukan data institusional atau konsensus FGD terverifikasi; dan (4) variabel eksternal tidak dimodelkan. Pekerjaan lanjutan perlu menjalankan dan mendokumentasikan analisis SmartPLS pada dataset ini sebelum interpretasi jalur.')
        replace_start(root, 'Penelitian ini menyimpulkan',
                      'Artikel ini mendemonstrasikan penggunaan DATA.xlsx sebagai dataset sintetis untuk alur analisis SEM-PLS dan QFD. Koefisien jalur, signifikansi, R², f², dan validitas diskriminan belum dilaporkan karena output SmartPLS untuk workbook ini belum tersedia. Perhitungan QFD pada workbook menempatkan TR7 (20,74%) sebagai prioritas pertama dan TR6 (19,77%) kedua, diikuti TR4 (14,45%), TR2 (12,62%), TR3 (11,84%), TR5 (11,33%), dan TR1 (9,27%). Hasil QFD ini hanya ilustrasi metode, bukan bukti empiris atau rekomendasi untuk institusi nyata.')
        replace_start(root, 'Berdasarkan hasil pembobotan teknis matriks House of Quality',
                      'Dalam ilustrasi DATA.xlsx, urutan keluaran aritmetis QFD adalah: (1) TR7, pelatihan dosen (20,74%); (2) TR6, redesain modul praktika berbasis kasus (19,77%); (3) TR4 (14,45%); (4) TR2 (12,62%); (5) TR3 (11,84%); (6) TR5 (11,33%); dan (7) TR1 (9,27%). Urutan tersebut tidak divalidasi pemangku kepentingan dan bukan rekomendasi belanja.')

        # Correct data/ethics disclosure in the article.
        replace_start(root, 'The data are available from the corresponding author',
                      'The synthetic dataset in DATA.xlsx and the workbook-based generation/calculation procedure are available to the editor and from the corresponding author on reasonable request.')
        replace_start(root, 'The study was approved by the institutional social science',
                      'Not applicable. This study uses synthetic data and does not involve human participants.')
        replace_start(root, 'The authors declare no conflict of interest.',
                      'Conflict-of-interest status must be confirmed by the authors; the prior statement is not independently verified in this revision.')

        data = ET.tostring(root, encoding='utf-8', xml_declaration=True)
        with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED) as zout:
            for info in zin.infolist():
                payload = data if info.filename == 'word/document.xml' else zin.read(info.filename)
                zout.writestr(info, payload)
    os.replace(TMP, TARGET)
    print('Revised only:', TARGET)
    print('QFD AI:', [round(v, 2) for v in ai])
    print('QFD RI:', [round(v, 2) for v in ri])
    print('QFD ranks:', ranks.tolist())

if __name__ == '__main__':
    main()
