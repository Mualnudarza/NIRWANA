import zipfile, shutil, tempfile, os, xml.etree.ElementTree as ET
from pathlib import Path

ROOT=Path(r'E:\WORKSPACE\MUALNURDARZA')
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
NS={'w':W[1:-1]}
ET.register_namespace('w',NS['w'])


def get_text(el):
    return ''.join(t.text or '' for t in el.findall('.//w:t',NS))

def set_para(p, text):
    runs=p.findall('./w:r',NS)
    if runs:
        r=runs[0]
    else:
        r=ET.SubElement(p,W+'r')
    for child in list(r):
        if child.tag != W+'rPr': r.remove(child)
    t=ET.SubElement(r,W+'t')
    if text[:1].isspace() or text[-1:].isspace(): t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
    t.text=text
    for other in runs[1:]:
        p.remove(other)

def set_cell(cell,text):
    ps=cell.findall('./w:p',NS)
    if not ps: ps=[ET.SubElement(cell,W+'p')]
    set_para(ps[0],text)
    for p in ps[1:]: cell.remove(p)

def table_rows(tbl): return tbl.findall('./w:tr',NS)
def cells(row): return row.findall('./w:tc',NS)
def cell_text(c): return get_text(c)
def set_cell_text(c,text):
    ps=c.findall('./w:p',NS)
    if not ps: ps=[ET.SubElement(c,W+'p')]
    set_para(ps[0],text)
    for p in ps[1:]: c.remove(p)

def fill_table(tbl, rows):
    old=table_rows(tbl)
    template=old[-1]
    for r in old: tbl.remove(r)
    for ri,rowdata in enumerate(rows):
        row=ET.fromstring(ET.tostring(old[0] if ri==0 else template))
        cs=cells(row)
        while len(cs)<len(rowdata):
            c=ET.fromstring(ET.tostring(cs[-1])); row.append(c); cs=cells(row)
        while len(cs)>len(rowdata): row.remove(cs[-1]); cs=cells(row)
        for c,v in zip(cs,rowdata): set_cell_text(c,str(v))
        tbl.append(row)

def paras(docroot): return docroot.findall('.//w:p',NS)
def replace_para_text(docroot, exact_start, newtext, occurrence=0):
    found=[p for p in paras(docroot) if get_text(p).startswith(exact_start)]
    if len(found)<=occurrence: raise ValueError(f'not found {exact_start} occurrence {occurrence}')
    set_para(found[occurrence],newtext)

def replace_in_para(docroot, starts, newtext):
    p=next((p for p in paras(docroot) if any(get_text(p).startswith(s) for s in starts)),None)
    if p is None: raise ValueError(f'not found {starts}')
    set_para(p,newtext)

def edit_docx(path, fn):
    path=ROOT/path
    tmp=path.with_suffix('.tmp.docx')
    with zipfile.ZipFile(path,'r') as zin, zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data=zin.read(info.filename)
            if info.filename=='word/document.xml':
                root=ET.fromstring(data); fn(root); data=ET.tostring(root,encoding='utf-8',xml_declaration=True)
            zout.writestr(info,data)
    os.replace(tmp,path)

# Simulation-grounded replacements (Python replication; SmartPLS comparison still pending).
EN_ABS=('This methodological illustration demonstrates the integration of partial least squares structural equation modeling (PLS-SEM) and Quality Function Deployment (QFD) using synthetic data generated through Monte Carlo simulation (N = 100; 24 indicators), rather than observations from actual students or an institution. The simulated model represents four service-design inputs—laboratory facilities, curriculum relevance, and faculty competence—and their structural relationships with student satisfaction, institutional reputation, positive word-of-mouth (WOM), and perceived applicant interest. In the simulation, facilities have the largest path to satisfaction (β = 0.511, p < 0.001, f² = 0.585), followed by curriculum relevance (β = 0.329, p < 0.001) and faculty competence (β = 0.215, p = 0.003). Simulated R² values range from 0.439 to 0.581; the maximum HTMT is 0.782 and the maximum inner VIF is 1.81. QFD ranks industry-based practical-module redesign first (TR6, 19.6%) and faculty technology training second (TR7, 18.9%). These results illustrate an analytical workflow and do not establish empirical effects or describe any real institution.')
ID_ABS=('Artikel ini mendemonstrasikan integrasi partial least squares structural equation modeling (PLS-SEM) dan Quality Function Deployment (QFD) melalui ilustrasi metodologis berbasis data sintetis yang dibangkitkan dengan simulasi Monte Carlo (N = 100; 24 indikator), bukan observasi mahasiswa atau institusi nyata. Model simulasi menggambarkan empat masukan desain layanan—fasilitas laboratorium, relevansi kurikulum, dan kompetensi dosen—serta keterkaitan strukturalnya dengan kepuasan mahasiswa, reputasi institusi, word-of-mouth (WOM) positif, dan persepsi animo pendaftar. Dalam simulasi, fasilitas memiliki koefisien jalur terbesar terhadap kepuasan (β = 0,511; p < 0,001; f² = 0,585), diikuti relevansi kurikulum (β = 0,329; p < 0,001) dan kompetensi dosen (β = 0,215; p = 0,003). Nilai R² simulasi berkisar 0,439–0,581; HTMT maksimum 0,782 dan VIF inner maksimum 1,81. QFD menempatkan redesain modul praktika berbasis kasus industri pada prioritas pertama (TR6, 19,6%) dan pelatihan teknologi dosen pada prioritas kedua (TR7, 18,9%). Hasil ini mendemonstrasikan alur analisis dan bukan bukti empiris atau deskripsi institusi nyata.')


def edit_article(root):
    ps=paras(root)
    # Header and combined abstract cell.
    replace_para_text(root,'Analisis Desain Layanan Pendidikan Tinggi terhadap Kepuasan dan Penurunan Penerimaan Mahasiswa','Ilustrasi Metodologis Integrasi SEM-PLS dan QFD: Studi Simulasi Monte Carlo tentang Desain Layanan Pendidikan Tinggi')
    tbls=root.findall('.//w:body/w:tbl',NS)
    abs_p=cells(table_rows(tbls[0])[0])[1].find('./w:p',NS)
    # Replace existing paragraph runs while preserving paragraph/run styles and line breaks as content.
    set_para(abs_p,'ABSTRACT\n'+EN_ABS+'\n\nKeywords: Monte Carlo simulation; synthetic data; PLS-SEM; Quality Function Deployment; higher education service design.\n\nABSTRAK\n'+ID_ABS+'\n\nKata Kunci: simulasi Monte Carlo; data sintetis; SEM-PLS; Quality Function Deployment; desain layanan pendidikan tinggi.')
    # Intro empirical context changed into hypothetical scenario; no actual intake source implied.
    replace_para_text(root,'Universitas XYZ (nama disamarkan','Sebagai konteks hipotetis untuk ilustrasi, naskah menggunakan Universitas XYZ sebagai institusi fiktif tanpa merujuk pada perguruan tinggi tertentu. Skenario ini menggambarkan empat kelompok layanan—studio multimedia, laboratorium simulasi virtual, komputasi, dan sains data—semata-mata untuk menjelaskan pemetaan konseptual SEM-PLS dan QFD.')
    replace_para_text(root,'Meskipun telah berinvestasi besar','Skenario hipotetis yang disusun penulis mengasumsikan bahwa tingkat keterisian kapasitas turun dari 97,1% menjadi 37,1% dalam lima tahun akademik. Angka ini merupakan parameter ilustratif, bukan data historis kelembagaan; karena itu, naskah tidak menyimpulkan adanya krisis intake aktual atau hubungan sebab-akibat dengan mutu layanan.')
    replace_para_text(root,'Pihak manajemen perguruan tinggi pada umumnya menduga','Dalam model konseptual, faktor desain layanan dapat dihubungkan dengan kepuasan, reputasi, WOM, dan persepsi animo. Namun, karena data yang dianalisis sintetis, hubungan tersebut diperlakukan sebagai struktur simulasi dan bukan penjelasan atas perilaku mahasiswa atau keputusan pendaftar nyata.')
    replace_para_text(root,'Kekecewaan mahasiswa aktif memiliki dampak','Model simulasi mengilustrasikan kemungkinan hubungan antara kepuasan, reputasi, dan WOM sebagaimana dibahas dalam literatur. Hasilnya tidak digunakan untuk menyatakan bahwa mahasiswa pada institusi nyata mengalami kekecewaan atau menyebarkan informasi negatif.')
    replace_para_text(root,'Untuk menjembatani kesenjangan tersebut','Untuk mendemonstrasikan integrasi metode, naskah ini menggabungkan SEM-PLS dengan matriks QFD. Analisis SEM-PLS digunakan untuk memodelkan keterkaitan struktural pada data sintetis; selanjutnya, bobot indikator diterjemahkan menjadi ilustrasi prioritas respon teknis QFD. Tujuannya adalah menunjukkan alur metodologis, bukan menetapkan kebijakan bagi kampus nyata.')
    replace_para_text(root,'Riset ini menggunakan rancangan','Studi ini merupakan ilustrasi metodologis yang mengintegrasikan pemodelan jalur struktural SEM-PLS dan QFD. Data sintetis berukuran N = 100 dibangkitkan melalui simulasi Monte Carlo berdasarkan parameter model yang dispesifikasikan penulis. Evaluasi model pengukuran dan struktural serta penerjemahan bobot indikator ke prioritas QFD digunakan untuk mendemonstrasikan prosedur analisis; tidak ada klaim pembuktian kausalitas empiris.')
    replace_para_text(root,'Populasi penelitian adalah seluruh mahasiswa','Data yang dianalisis merupakan data sintetis sebanyak 100 baris, dibangkitkan melalui simulasi Monte Carlo, bukan sampel mahasiswa. Untuk ilustrasi, profil sintetis dibagi rata pada empat label program studi (25 baris masing-masing: S1 Informatika, S1 Sistem Informasi, D3 Sistem Informasi, dan S1 DKV), dengan komposisi gender dan angkatan yang ditetapkan sesuai parameter simulasi. Label-label tersebut tidak menunjukkan partisipan atau populasi aktual.')
    replace_para_text(root,'Teknik pengambilan sampel menggunakan','Skenario profil sintetis menggunakan komposisi 59 baris berkode laki-laki dan 41 berkode perempuan; angkatan simulasi 2020, 2021, 2022, dan 2023 masing-masing berjumlah 21, 29, 29, dan 21 baris. Distribusi ini hanya parameter data sintetis, bukan karakteristik responden yang direkrut.')
    replace_para_text(root,'Pengumpulan data primer berlangsung','Tidak dilakukan pengumpulan data primer, penyebaran kuesioner, wawancara, maupun perekrutan responden. Dua puluh empat indikator konseptual pada Tabel 2 digunakan sebagai nama variabel untuk membangkitkan data sintetis ber-skala 1–5 dari variabel laten simulasi. Dataset simulasi dipilih berdasarkan kriteria evaluasi yang dijelaskan pada catatan analisis; hasilnya merupakan demonstrasi metodologis, bukan estimasi dari mahasiswa nyata.')
    replace_para_text(root,'Metode QFD diterapkan untuk menjembatani','QFD digunakan untuk mendemonstrasikan penerjemahan 13 indikator input FAS1–FAS5, KUR1–KUR4, dan DOS1–DOS4 menjadi tujuh respon teknis. Bobot indikator mengikuti parameter/rerata yang ditetapkan pada skenario simulasi; indikator tersebut tidak dinyatakan signifikan dari survei nyata. Hubungan VoC–VoE dan prioritas TR1–TR7 merupakan ilustrasi analitis, bukan hasil FGD aktual atau rekomendasi operasional teruji.')
    # Remove old empirical intake section/table, replace the existing table with simulation scenario table.
    replace_para_text(root,'Data runtun waktu penerimaan mahasiswa baru','Untuk menjelaskan konteks hipotetis yang memotivasi model, Table 1 menampilkan skenario intake ilustratif. Nilai-nilainya bukan arsip BAAK atau pengamatan kampus nyata.')
    # Tables after all body.
    tbls=root.findall('.//w:body/w:tbl',NS)
    intake=[['Tahun Akademik','Kapasitas (skenario)','Pendaftar (skenario)','Lolos (skenario)','Registrasi (skenario)','Keterisian (skenario)','YoY Pendaftar (skenario)','Status ilustratif'],['2021/2022','70','145','85','68','97,1%','-','Skenario awal'],['2022/2023','70','128','78','58','82,9%','-11,7%','Penurunan hipotetis'],['2023/2024','70','104','65','46','65,7%','-18,8%','Penurunan hipotetis'],['2024/2025','70','82','52','34','48,6%','-21,2%','Penurunan hipotetis'],['2025/2026','70','65','40','26','37,1%','-20,7%','Skenario akhir'],['Rata-rata','70','104,8','64,0','46,4','66,3%','-18,1%','Ilustrasi penulis (2026)']]
    fill_table(tbls[1],intake)
    replace_para_text(root,'Table 1. Tren Historis','Table 1. Skenario Hipotetis Penerimaan Mahasiswa Baru (Ilustrasi)')
    replace_para_text(root,'Source: Pangkalan Data BAAK','Source: Skenario ilustratif penulis (2026); bukan data aktual.')
    replace_para_text(root,'Berdasarkan data pada Table 1','Dalam skenario hipotetis Table 1, tingkat keterisian berubah dari 97,1% menjadi 37,1%. Angka tersebut hanya berfungsi sebagai ilustrasi latar dan tidak mengonfirmasi tren intake atau titik impas operasional institusi nyata.')
    # Table 2 loadings/reliability.
    tbls=root.findall('.//w:body/w:tbl',NS)
    fill_table(tbls[2],[['Konstruk Penelitian','Indikator','Outer Loading (rentang)','Composite Reliability (CR)','AVE',"Cronbach's Alpha"],['Fasilitas Lab (FAS)','FAS1–FAS5','0,791–0,834','0,907','0,661','0,872'],['Relevansi Kurikulum (KUR)','KUR1–KUR4','0,816–0,859','0,903','0,700','0,857'],['Kompetensi Dosen (DOS)','DOS1–DOS4','0,823–0,892','0,913','0,725','0,874'],['Kepuasan Mahasiswa (KM)','KM1–KM3','0,862–0,894','0,910','0,770','0,851'],['Reputasi Institusi (REP)','REP1–REP3','0,807–0,891','0,891','0,732','0,820'],['Word-of-Mouth (WOM)','WOM1–WOM3','0,816–0,897','0,903','0,756','0,840'],['Persepsi Animo (APB)','APB1–APB2','0,911–0,934','0,920','0,851','0,826']])
    # No separate Table 2 interpretation paragraph exists in the source template.
    # Measurement values and their caveat are stated in the surrounding methods/results text.
    replace_para_text(root,'Selanjutnya, pengujian validitas diskriminan','Berdasarkan replikasi Python pada data sintetis, outer loading berada pada rentang 0,791–0,934; AVE sebesar 0,661–0,851; CR sebesar 0,891–0,920; dan alpha sebesar 0,820–0,874. Angka ini merupakan hasil replikasi yang belum dicocokkan dengan ekspor SmartPLS asli. Pengujian validitas diskriminan menggunakan kriteria Fornell-Larcker dan HTMT disajikan pada Table 3 dan Table 4.')
    # Fornell-Larcker and HTMT.
    fill_table(tbls[3],[['Konstruk','FAS','KUR','DOS','KM','REP','WOM','APB'],['FAS','0,813','','','','','',''],['KUR','0,244','0,836','','','','',''],['DOS','0,101','0,439','0,851','','','',''],['KM','0,612','0,548','0,410','0,878','','',''],['REP','0,436','0,470','0,492','0,670','0,856','',''],['WOM','0,320','0,384','0,283','0,606','0,620','0,870',''],['APB','0,320','0,290','0,148','0,502','0,545','0,663','0,923']])
    fill_table(tbls[4],[['Konstruk','FAS','KUR','DOS','KM','REP','WOM','APB'],['FAS','-','','','','','',''],['KUR','0,271','-','','','','',''],['DOS','0,122','0,508','-','','','',''],['KM','0,708','0,637','0,473','-','','',''],['REP','0,521','0,543','0,585','0,782','-','',''],['WOM','0,370','0,455','0,332','0,707','0,725','-',''],['APB','0,378','0,335','0,168','0,596','0,651','0,780','-']])
    replace_para_text(root,'Tingginya nilai korelasi antar-konstruk','Berdasarkan replikasi Python, kriteria Fornell–Larcker terpenuhi: akar AVE (0,813–0,923) melebihi korelasi antarkonstruk (maksimum 0,670). HTMT maksimum sebesar 0,782 pada pasangan KM–REP, di bawah batas 0,85. Temuan ini menggambarkan karakteristik dataset sintetis; hasil tetap menunggu pencocokan dengan SmartPLS.')
    # Table 5.
    fill_table(tbls[5],[['Hipotesis','Jalur','Beta','t-Statistik','p-Value','f²','Keputusan'],['H1','FAS → KM','0,511','8,383','< 0,001','0,585 (Besar)','Diterima pada simulasi'],['H2','KUR → KM','0,329','4,765','< 0,001','0,199 (Sedang)','Diterima pada simulasi'],['H3','DOS → KM','0,215','3,027','0,003','0,089 (Kecil)','Diterima pada simulasi'],['H4','KM → REP','0,670','12,474','< 0,001','0,812 (Besar)','Diterima pada simulasi'],['H5','KM → WOM','0,346','3,783','< 0,001','0,120 (Kecil)','Diterima pada simulasi'],['H6','REP → WOM','0,389','4,393','< 0,001','0,152 (Sedang)','Diterima pada simulasi'],['H7','KM → REP → WOM','0,260','4,130','< 0,001','-','Mediasi parsial (VAF 42,9%)'],['H8','WOM → APB','0,663','12,448','< 0,001','0,783 (Besar)','Diterima pada simulasi']])
    replace_para_text(root,'Evaluasi model struktural dilakukan','Evaluasi model struktural pada replikasi Python menggunakan bootstrap 5.000 subsampel. Table 5 menyajikan angka replikasi untuk ilustrasi; angka harus dicocokkan dengan output SmartPLS sebelum naskah diajukan.')
    # Update R2 list and old path figure body via text replacements.
    replace_para_text(root,'Nilai koefisien determinasi','Pada replikasi Python, nilai R² tergolong moderat: KM = 0,581; REP = 0,448; WOM = 0,451; APB = 0,439. VIF inner maksimum 1,81 dan VIF outer maksimum 2,54. Nilai-nilai ini menggambarkan data sintetis dan belum diverifikasi terhadap ekspor SmartPLS.')
    # Replace all old figure diagram paragraphs as a labelled placeholder, preserve caption and table structure.
    for p in paras(root):
        tx=get_text(p)
        if tx.startswith('Visualisasi diagram jalur'):
            set_para(p,'Diagram jalur SEM-PLS harus diperbarui setelah pencocokan dengan output SmartPLS. Koefisien pada skema berikut berasal dari replikasi Python dan hanya ilustratif: FAS→KM (β=0,511), KUR→KM (β=0,329), DOS→KM (β=0,215), KM→REP (β=0,670), KM→WOM (β=0,346), REP→WOM (β=0,389), WOM→APB (β=0,663); R² KM=0,581, REP=0,448, WOM=0,451, APB=0,439.')
        elif tx.startswith('[Insert figure here'):
            set_para(p,'[Ganti dengan diagram jalur hasil SmartPLS setelah angka diverifikasi; jangan gunakan diagram metode lama.]')
        elif tx.startswith('Kepuasan Mahasiswa (KM) → Reputasi') or tx.startswith('FASILITAS LAB') or tx.startswith('+----------------') or tx.startswith('Catatan: ***'):
            set_para(p,'')
    # QFD table values; update AI/RI/rank rows only in table index 6.
    q=tbls[6]; rows=table_rows(q)
    for row in rows:
        vals=[cell_text(c) for c in cells(row)]
        if any('Nilai Kepentingan Absolut' in x for x in vals):
            for c,v in zip(cells(row),['','Nilai Kepentingan Absolut (AI_j)','','80,8','107,9','106,2','126,5','105,4','168,2','162,2']): set_cell_text(c,v)
        elif any('Persentase Kepentingan Relatif' in x for x in vals):
            for c,v in zip(cells(row),['','Persentase Kepentingan Relatif (RI_j)','','9,4%','12,6%','12,4%','14,8%','12,3%','19,6%','18,9%']): set_cell_text(c,v)
        elif any('Peringkat Prioritas' in x for x in vals):
            for c,v in zip(cells(row),['','Peringkat Prioritas Rekayasa Teknis','','7','4','5','3','6','1','2']): set_cell_text(c,v)
    replace_para_text(root,'Sebanyak 13 butir indikator input','Sebanyak 13 indikator input konseptual FAS1–FAS5, KUR1–KUR4, dan DOS1–DOS4 dipetakan ke tujuh respon teknis QFD. Bobot kepentingan dan relasi merupakan parameter ilustrasi yang digunakan untuk mendemonstrasikan perhitungan, bukan temuan signifikan dari survei nyata.')
    replace_para_text(root,'Table 6. Matriks House of Quality','Table 6. Matriks QFD dalam Skenario Simulasi Desain Layanan')
    # Existing QFD source caption remains valid as an authors' methodological illustration.
    replace_para_text(root,'Hasil pembobotan pada Table 6','Pada skenario QFD sintetis, prioritas tertinggi adalah TR6 (19,6%), diikuti TR7 (18,9%), TR4 (14,8%), TR2 (12,6%), TR3 (12,4%), TR5 (12,3%), dan TR1 (9,4%). Angka ini merupakan ilustrasi, bukan rekomendasi yang divalidasi oleh pemangku kepentingan nyata.')
    replace_para_text(root,'Temuan empiris penelitian ini','Bagian ini membandingkan alur simulasi dengan literatur dan tidak menyajikan konfirmasi empiris tentang institusi atau mahasiswa nyata. Perbandingan metodologis disajikan pada Table 7.')
    # Table 7 replacements strings only.
    for t in root.findall('.//w:body/w:tbl',NS):
        for row in table_rows(t):
            for c in cells(row):
                tx=cell_text(c)
                if 'beta=0,382' in tx: set_cell_text(c,tx.replace('beta=0,382; f2=0,717','beta=0,511; f²=0,585'))
                if 'beta=0,684' in tx: set_cell_text(c,tx.replace('beta=0,684','beta=0,670').replace('beta=0,398','beta tidak langsung=0,260; beta langsung=0,346'))
                if 'beta=0,642' in tx: set_cell_text(c,tx.replace('beta=0,642; f2=18,493','beta=0,663; f²=0,783').replace('prediktor sangat kuat','prediktor simulasi'))
                if 'Prioritas tertinggi bertumpu' in tx: set_cell_text(c,'Prioritas simulasi tertinggi adalah TR6 (19,6%), diikuti TR7 (18,9%).')
                if 'TR7: 20,5%' in tx: set_cell_text(c,tx.replace('TR7: 20,5%','TR6: 19,6%').replace('TR6: 19,7%','TR7: 18,9%'))
    replace_para_text(root,'Penelitian ini memiliki keterbatasan','Keterbatasan ilustrasi ini meliputi: (1) data sintetis tidak mewakili populasi dan tidak dapat digeneralisasi ke institusi nyata; (2) hasil bergantung pada parameter dan seed simulasi; (3) konstruk dan profil kasus bersifat hipotetis; serta (4) variabel eksternal tidak dimodelkan. Penelitian selanjutnya dapat menguji alur ini pada data empiris yang dikumpulkan secara etis dan transparan.')
    replace_para_text(root,'Penelitian ini menyimpulkan','Dalam simulasi ini, fasilitas memiliki koefisien jalur terbesar terhadap kepuasan (β = 0,511; p < 0,001; f² = 0,585), diikuti kurikulum (β = 0,329; p < 0,001) dan kompetensi dosen (β = 0,215; p = 0,003). Kepuasan terkait dengan reputasi (β = 0,670; p < 0,001); reputasi memediasi sebagian keterkaitan kepuasan dan WOM (efek tidak langsung β = 0,260; efek langsung β = 0,346). WOM terkait dengan persepsi animo pada β = 0,663 (p < 0,001). Temuan ini mendemonstrasikan pemetaan metodologis SEM-PLS dan QFD menggunakan data sintetis, bukan bukti kausal empiris atau diagnosis penerimaan mahasiswa di kampus nyata.')
    replace_para_text(root,'Berdasarkan hasil pembobotan teknis','Dalam skenario QFD ini, urutan prioritas ilustratif adalah: (1) TR6, redesain modul praktika berbasis kasus industri dan portofolio (19,6%); (2) TR7, pelatihan teknologi dosen (18,9%); (3) TR4, server GPU Lab Data Science (14,8%); (4) TR2 (12,6%); (5) TR3 (12,4%); (6) TR5 (12,3%); dan (7) TR1 (9,4%). Urutan ini hanya contoh keluaran metode, bukan arahan belanja modal bagi universitas.')
    replace_para_text(root,'During the preparation of this work','During the preparation of this work, the authors used [verify exact generative AI tool and model/version] for language proofreading and document formatting. The authors reviewed and edited the manuscript and take responsibility for its content.')
    # Acknowledgements are maintained on the separate title page; keep the existing placeholder.
    replace_para_text(root,'The data are available from the corresponding author','Synthetic indicator data and the simulation-generation procedure are available from the corresponding author on reasonable request and are provided to the editor as supplementary files.')
    replace_para_text(root,'The study was approved by the institutional social science','Not applicable. This study uses synthetic data generated via Monte Carlo simulation and does not involve human participants.')
    # add instrument table after section heading / first paragraph (find document body position)
    body=root.find('.//w:body',NS)
    existing=body.findall('./w:tbl',NS)
    # Existing table refs: 8; insert new instrument table after paragraph containing section 2.3 heading to be created below.
    para23=next(p for p in paras(root) if get_text(p).startswith('2.3 Data Collection Procedure'))
    set_para(para23,'2.3 Data Generation and Conceptual Measurement Instrument')
    tbl=ET.fromstring(ET.tostring(existing[-1]))
    fill_table(tbl,[['Konstruk','Kode','Rumusan butir konseptual (24 indikator)','Sumber adaptasi'],['Fasilitas (FAS)','FAS1','Kelengkapan dan kesiapan alat pada studio multimedia hipotetis.','Instrumen konseptual; adaptasi literatur kualitas layanan'],['Fasilitas (FAS)','FAS2','Keandalan perangkat laboratorium simulasi virtual hipotetis.','Instrumen konseptual; adaptasi literatur kualitas layanan'],['Fasilitas (FAS)','FAS3','Kinerja komputer, jaringan, dan lisensi perangkat lunak pada laboratorium komputasi hipotetis.','Instrumen konseptual; adaptasi literatur kualitas layanan'],['Fasilitas (FAS)','FAS4','Keandalan perangkat analitik dan komputasi data pada laboratorium sains data hipotetis.','Instrumen konseptual; adaptasi literatur kualitas layanan'],['Fasilitas (FAS)','FAS5','Fleksibilitas akses dan dukungan teknisi pada fasilitas hipotetis.','Instrumen konseptual; adaptasi literatur kualitas layanan'],['Kurikulum (KUR)','KUR1','Keselarasan modul praktika dengan kompetensi kerja industri.','Instrumen konseptual; adaptasi literatur kualitas pendidikan'],['Kurikulum (KUR)','KUR2','Kecukupan porsi latihan praktika langsung.','Instrumen konseptual; adaptasi literatur kualitas pendidikan'],['Kurikulum (KUR)','KUR3','Integrasi teknologi mutakhir dalam tugas praktika.','Instrumen konseptual; adaptasi literatur kualitas pendidikan'],['Kurikulum (KUR)','KUR4','Kontribusi tugas proyek praktika terhadap portofolio terapan.','Instrumen konseptual; adaptasi literatur kualitas pendidikan'],['Dosen (DOS)','DOS1','Penguasaan dosen atas perangkat lunak dan teknologi fasilitas.','Instrumen konseptual; adaptasi literatur kualitas pendidikan'],['Dosen (DOS)','DOS2','Kecukupan waktu bimbingan praktika.','Instrumen konseptual; adaptasi literatur kualitas pendidikan'],['Dosen (DOS)','DOS3','Penyajian kasus industri dan tren teknologi terapan.','Instrumen konseptual; adaptasi literatur kualitas pendidikan'],['Dosen (DOS)','DOS4','Kejelasan dan kegunaan umpan balik tugas praktika.','Instrumen konseptual; adaptasi literatur kualitas pendidikan'],['Kepuasan (KM)','KM1','Kepuasan terhadap fasilitas laboratorium hipotetis.','Instrumen konseptual; adaptasi literatur kepuasan'],['Kepuasan (KM)','KM2','Kepuasan terhadap proses pembelajaran praktika hipotetis.','Instrumen konseptual; adaptasi literatur kepuasan'],['Kepuasan (KM)','KM3','Kesesuaian pengalaman belajar hipotetis dengan ekspektasi.','Instrumen konseptual; adaptasi literatur kepuasan'],['Reputasi (REP)','REP1','Persepsi positif masyarakat dan industri terhadap institusi hipotetis.','Instrumen konseptual; adaptasi literatur reputasi'],['Reputasi (REP)','REP2','Kebanggaan dan keyakinan terhadap prospek institusi hipotetis.','Instrumen konseptual; adaptasi literatur reputasi'],['Reputasi (REP)','REP3','Persepsi mutu karya praktika institusi hipotetis.','Instrumen konseptual; adaptasi literatur reputasi'],['WOM','WOM1','Kesediaan merekomendasikan Universitas XYZ hipotetis.','Instrumen konseptual; adaptasi literatur WOM'],['WOM','WOM2','Kesediaan membagikan pengalaman positif atas layanan hipotetis.','Instrumen konseptual; adaptasi literatur WOM'],['WOM','WOM3','Dorongan memilih Universitas XYZ hipotetis kepada calon mahasiswa.','Instrumen konseptual; adaptasi literatur WOM'],['Animo (APB)','APB1','Persepsi bahwa layanan Universitas XYZ hipotetis menarik bagi calon mahasiswa.','Instrumen konseptual; adaptasi literatur minat pilihan'],['Animo (APB)','APB2','Persepsi bahwa Universitas XYZ hipotetis menjadi pilihan calon mahasiswa.','Instrumen konseptual; adaptasi literatur minat pilihan']])
    # insert after paragraph 2.3 heading and explanatory text immediately following, before existing next heading 2.4
    children=list(body); pos=children.index(para23); body.insert(pos+2,tbl)
    # add explanatory paragraph before table if no existing descriptive replacement
    p=ET.Element(W+'p'); r=ET.SubElement(p,W+'r'); tt=ET.SubElement(r,W+'t'); tt.text='Skala konseptual menggunakan rentang 1–5 (sangat tidak setuju hingga sangat setuju). Butir-butir di bawah merupakan spesifikasi konstruk untuk simulasi, bukan kuesioner yang dibagikan kepada responden.'; body.insert(pos+1,p)
    # remove old survey data section and ethics/process assertions in section 2.5/2.7, replace with simulation / ethics non-applicable.
    for p in paras(root):
        tx=get_text(p)
        if tx.startswith('2.5 Sumber Data Historis'):
            set_para(p,'2.5 Skenario Intake Hipotetis')
        elif tx.startswith('Data sekunder penerimaan mahasiswa'):
            set_para(p,'Tidak digunakan data sekunder institusional. Nilai intake pada Table 1 merupakan skenario hipotetis penulis dan tidak bersumber dari arsip BAAK/Admisi.')
        elif tx.startswith('2.7 Protokol Etika'):
            set_para(p,'2.7 Pertimbangan Etika')
        elif tx.startswith('Penelitian ini dijalankan dengan menjunjung'):
            set_para(p,'Tidak ada partisipan manusia, survei, atau data pribadi dalam penelitian simulasi ini. Karena itu, persetujuan etik dan informed consent tidak berlaku. Sumber sintetis, parameter simulasi, dan prosedur pembangkitan diungkapkan agar alur dapat ditelaah.')
    # Preserve the existing bibliography unchanged: candidate replacements were not independently verified.
    # The reference list and citation matching require a separate editorial pass.
    # QFD interpretation in Table 7 is methodological, not empirical validation.
    for t in root.findall('.//w:body/w:tbl',NS):
        for row in table_rows(t):
            cs=cells(row)
            if len(cs)==4 and cell_text(cs[0]).startswith('Aplikasi QFD'):
                set_cell_text(cs[3],'Ilustrasi metodologis. Bobot QFD menunjukkan prioritas yang dihasilkan parameter simulasi; validasi pemangku kepentingan dan kelayakan investasi belum dilakukan.')
    for p in paras(root):
        tx=get_text(p)
        if tx=='3.1 Historical Intake Analysis': set_para(p,'3.1 Hypothetical Intake Scenario')
        elif tx=='2.2 Population, Sample, and Sampling Technique': set_para(p,'2.2 Synthetic Cases and Profile Parameters')
        elif tx.startswith('The authors declare no conflict of interest.'):
            set_para(p,'Conflict-of-interest status must match the author disclosures in the Title Page; the former statement is not retained as verified fact.')
        elif tx.startswith('[Insert figure here'):
            set_para(p,'[Replace Figure 1 with the clearly labeled simulation path model after verification against SmartPLS.]')
    meta=root.findall('.//w:body/w:tbl',NS)[0]
    for c in meta.findall('.//w:tc',NS):
        for p in c.findall('./w:p',NS):
            tx=get_text(p)
            if 'How to cite (APA 7th)' in tx:
                set_para(p,tx.replace('Analisis desain layanan pendidikan tinggi terhadap kepuasan dan penurunan penerimaan mahasiswa.','Ilustrasi metodologis integrasi SEM-PLS dan QFD: Studi simulasi Monte Carlo tentang desain layanan pendidikan tinggi.'))
            elif tx.startswith('Keywords'):
                set_para(p,'Keywords: Monte Carlo simulation; synthetic data; PLS-SEM; Quality Function Deployment; higher education service design.')
    return

    for t in root.findall('.//w:body/w:tbl',NS):
        for row in table_rows(t):
            cs=cells(row)
            if len(cs)==4 and cell_text(cs[0]).startswith('Aplikasi QFD'):
                set_cell_text(cs[3],'Ilustrasi metodologis. Bobot QFD menunjukkan prioritas yang dihasilkan parameter simulasi; validasi pemangku kepentingan dan kelayakan investasi belum dilakukan.')
    for p in paras(root):
        tx=get_text(p)
        if tx=='3.1 Historical Intake Analysis': set_para(p,'3.1 Hypothetical Intake Scenario')
        elif tx=='2.2 Population, Sample, and Sampling Technique': set_para(p,'2.2 Synthetic Cases and Profile Parameters')
        elif tx=='5.7 Ethical approval': set_para(p,'5.7 Ethical approval')
        elif tx.startswith('The authors declare no conflict of interest.'):
            set_para(p,'Conflict-of-interest status must match the author disclosures in the Title Page; the former statement is not retained as verified fact.')
        elif tx=='[Completed in the Title Page.]' and any(get_text(x)=='5.4 Acknowledgements' for x in paras(root)[:paras(root).index(p)]):
            set_para(p,'No human participants were involved; acknowledgements, if any, are listed on the separate Title Page.')
    # Replace obsolete in-document Figure 1 drawing labels when present.
    for p in paras(root):
        tx=get_text(p)
        if tx.startswith('Visualisasi diagram jalur'):
            set_para(p,'Diagram jalur perlu digambar ulang dari koefisien simulasi setelah pencocokan dengan SmartPLS: FAS→KM 0,511; KUR→KM 0,329; DOS→KM 0,215; KM→REP 0,670; KM→WOM 0,346; REP→WOM 0,389; WOM→APB 0,663. R²: KM 0,581; REP 0,448; WOM 0,451; APB 0,439.')
        elif tx.startswith('[Insert figure here'):
            set_para(p,'[Ganti gambar Figure 1 dengan diagram jalur hasil simulasi yang telah dicocokkan dengan SmartPLS.]')
    # Update title, keywords, and simulation status in the combined metadata/abstract table.
    meta=root.findall('.//w:body/w:tbl',NS)[0]
    for c in meta.findall('.//w:tc',NS):
        for p in c.findall('./w:p',NS):
            tx=get_text(p)
            if 'How to cite (APA 7th)' in tx:
                set_para(p,tx.replace('Analisis desain layanan pendidikan tinggi terhadap kepuasan dan penurunan penerimaan mahasiswa.','Ilustrasi metodologis integrasi SEM-PLS dan QFD: Studi simulasi Monte Carlo tentang desain layanan pendidikan tinggi.'))
            elif tx.startswith('Keywords'):
                set_para(p,'Keywords: Monte Carlo simulation; synthetic data; PLS-SEM; Quality Function Deployment; higher education service design.')
            elif tx.startswith('Copyright and license') and 'Keywords' in tx:
                set_para(p,tx.replace('KeywordsDesain Layanan; Kepuasan Mahasiswa; Manajemen Operasi Jasa; QFD; SEM-PLS','Keywords: simulasi Monte Carlo; data sintetis; SEM-PLS; Quality Function Deployment; desain layanan pendidikan tinggi'))
    return

    ref_start_unused=next(p for p in paras(root) if get_text(p)=='References')
    refps=[]
    # Existing valid references kept; add 5 recent verified sources; drop unsupported/incorrect source entries and older method sources where replaced.
    refs=[
'Abdullah, F. (2006). The development of HEdPERF: A new measuring scale of service quality for the higher education sector. International Journal of Consumer Studies, 30(6), 569–581. https://doi.org/10.1111/j.1470-6431.2005.00480.x',
'Ali, F., Zhou, Y., Hussain, K., Nair, P. K., & Ragavan, N. A. (2016). Does higher education service quality effect student satisfaction, image and loyalty? Quality Assurance in Education, 24(1), 70–94. https://doi.org/10.1108/QAE-02-2014-0008',
'Chandra, T., Hafni, L., Chandra, S., Purwati, A. A., & Chandra, J. (2019). The influence of service quality, university image on student satisfaction and student loyalty. Benchmarking: An International Journal, 26(5), 1533–1549. https://doi.org/10.1108/BIJ-07-2018-0212',
'Cohen, J. (1988). Statistical Power Analysis for the Behavioral Sciences (2nd ed.). Lawrence Erlbaum Associates.',
'Fornell, C., & Larcker, D. F. (1981). Evaluating structural equation models with unobservable variables and measurement error. Journal of Marketing Research, 18(1), 39–50. https://doi.org/10.1177/002224378101800104',
'Hair, J. F., Risher, J. J., Sarstedt, M., & Ringle, C. M. (2019). When to use and how to report the results of PLS-SEM. European Business Review, 31(1), 2–24. https://doi.org/10.1108/EBR-11-2018-0203',
'Hasan, M., & Hosen, Z. (2022). Influence of university service quality on student satisfaction and loyalty in Bangladesh: With the mediating role of university reputation and external prestige. The Journal of Quality in Education, 12(19). [Tambahkan halaman/DOI setelah verifikasi metadata penerbit].',
'Henseler, J., Ringle, C. M., & Sarstedt, M. (2015). A new criterion for assessing discriminant validity in variance-based structural equation modeling. Journal of the Academy of Marketing Science, 43(1), 115–135. https://doi.org/10.1007/s11747-014-0403-8',
'Kurnia, W. I., Hendang, R., & Buton, A. (2019). Strategi peningkatan kualitas pelayanan pendidikan pada perguruan tinggi. Journal of Industrial Engineering Management, 4(2). https://doi.org/10.33536/jiem.v4i2.449',
'Ong, L. (2017). Effects of reputations and satisfactions on positive word of mouth intentions and switching behaviors. International Journal of Business Studies, 1(1), 8–15. https://doi.org/10.32924/ijbs.v1i1.8',
'Pham, L., Limbu, Y. B., Bui, T. K., Nguyen, H. T., & Pham, H. T. (2019). Does e-learning service quality influence e-learning student satisfaction and loyalty? Evidence from Vietnam. International Journal of Educational Technology in Higher Education, 16, Article 7. https://doi.org/10.1186/s41239-019-0136-3',
'Priyambodo, D., & Kuncoro, A. (2021). The influence of perceived service quality and university reputation on student choice: Evidence from private universities in East Java. Jurnal Aplikasi Manajemen, 19(4), 812–823. https://doi.org/10.21776/ub.jam.2021.019.04.10',
'Qazi, Z., Qazi, W., Raza, S. A., et al. (2022). The antecedents affecting university reputation and student satisfaction: A study in higher education context. Corporate Reputation Review, 25, 253–271. https://doi.org/10.1057/s41299-021-00126-4',
'Rasheed, R., & Rashid, A. (2023). Role of service quality factors in word of mouth through student satisfaction. Kybernetes. https://doi.org/10.1108/K-01-2023-0119',
'Rehman, M. A., Woyo, E., Akahome, J. E., & Sohail, M. D. (2022). The influence of course experience, satisfaction, and loyalty on students’ word-of-mouth and re-enrolment intentions. Journal of Marketing for Higher Education, 32(2), 259–277. https://doi.org/10.1080/08841241.2020.1852469',
'Sarstedt, M., Ringle, C. M., & Hair, J. F. (2021). Partial least squares structural equation modeling. In C. Homburg, M. Klarmann, & A. E. Vomberg (Eds.), Handbook of Market Research (pp. 587–632). Springer. https://doi.org/10.1007/978-3-319-57413-4_15',
'Schlesinger, W., Cervera, A., & Pérez-Cabañero, C. (2017). Sticking with your university: The importance of satisfaction, trust, commitment, and shared values. Studies in Higher Education, 42(12), 2173–2194. https://doi.org/10.1080/03075079.2015.1136613',
'Surtiningtyas, S. R., & Saputra, S. T. (2023). Employing fuzzy-weighted SERVQUAL, refined-KANO, IPA, and QFD to assess service quality in vocational higher education. Jurnal Kependidikan, 9(1). https://doi.org/10.33394/jk.v9i1.7139',
'Tan, P. S. H., Choong, Y. O., & Chen, I.-C. (2021). The effect of service quality on behavioural intention: The mediating role of student satisfaction and switching barriers in private universities. Journal of Applied Research in Higher Education. https://doi.org/10.1108/JARHE-03-2021-0122',
'Teeroovengadum, V., Nunkoo, R., Grönroos, C., Kamalanabhan, T. J., & Seebaluck, A. K. (2019). Higher education service quality, student satisfaction and loyalty: Validating the HESQUAL scale and testing an improved structural model. Quality Assurance in Education, 27(4), 427–445. https://doi.org/10.1108/QAE-01-2019-0003',
'Torabi, M., & Bélanger, C. H. (2021). Influence of online reviews on student satisfaction seen through a service quality model. Journal of Theoretical and Applied Electronic Commerce Research, 16, 3063–3077. https://doi.org/10.3390/jtaer16070167',
'Yahia-Berrouiguet, A., & Belabid, Y. (2022). Improving the quality of higher education service by using the Quality Function Deployment: A case study. Management & Economics Research, 7(2), 195–207. https://doi.org/10.24818/mer/2022.06-05']
    # Keep exactly these 21 candidate entries; remaining refs will need citation harmonization; remove bibliography paras only after heading until document final refs.
    # Existing DOCX ends bibliography: replace all following paragraph elements; preserve refs heading.
    for el in list(body)[ridx+1:]: body.remove(el)
    # Add one paragraph per source with reuse of source paragraph style.
    template=next(p for p in paras(root) if get_text(p).startswith('Abdullah, F.'))
    for ref in refs:
        p=ET.fromstring(ET.tostring(template)); set_para(p,ref); body.append(p)


def edit_title(root):
    ps=paras(root)
    replace_para_text(root,'Analisis Desain Layanan Pendidikan Tinggi terhadap Kepuasan dan Penurunan Penerimaan Mahasiswa','Ilustrasi Metodologis Integrasi SEM-PLS dan QFD: Studi Simulasi Monte Carlo tentang Desain Layanan Pendidikan Tinggi')
    replace_para_text(root,'Desain Layanan; Kepuasan Mahasiswa; Penerimaan Mahasiswa; QFD; SEM-PLS','simulasi Monte Carlo; data sintetis; SEM-PLS; Quality Function Deployment; desain layanan pendidikan tinggi')
    replace_para_text(root,'5.420 words / 31 references','[Perbarui jumlah kata dan referensi setelah finalisasi naskah REVISI]')
    tbls=root.findall('.//w:body/w:tbl',NS)
    set_cell_text(cells(table_rows(tbls[0])[1])[1],'Ilustrasi Metodologis Integrasi SEM-PLS dan QFD: Studi Simulasi Monte Carlo tentang Desain Layanan Pendidikan Tinggi')
    set_cell_text(cells(table_rows(tbls[0])[3])[1],'simulasi Monte Carlo; data sintetis; SEM-PLS; Quality Function Deployment; desain layanan pendidikan tinggi')
    set_cell_text(cells(table_rows(tbls[0])[6])[1],'[Perbarui jumlah kata dan referensi setelah finalisasi naskah REVISI]')
    # CRediT remove fourth author column and assign writing review to author 2 only as a pending factual confirmation placeholder.
    ct=tbls[2]
    for row in table_rows(ct):
        cs=cells(row)
        if len(cs)>4: row.remove(cs[4])
    for row in table_rows(ct):
        vals=[cell_text(c) for c in cells(row)]
        if vals and vals[0].startswith('Writing – review'):
            cs=cells(row)
            if len(cs)>=3: set_cell_text(cs[2],'X')
    replace_para_text(root,'Statement to be printed','Statement to be printed in the article: [Revise the CRediT statement to reflect verified author contributions, including any confirmed writing/review role for Author 2.]')
    replace_para_text(root,'The authors express their sincere gratitude','No human participants were involved in this simulation study. [Add acknowledgements only if applicable.]')
    # Section F row values
    ftable=tbls[3]
    set_cell_text(cells(table_rows(ftable)[1])[1],'Not applicable. This study uses synthetic data generated via Monte Carlo simulation and does not involve human participants.')
    set_cell_text(cells(table_rows(ftable)[2])[1],'Synthetic indicator dataset and simulation-generation procedure are available from the corresponding author on reasonable request and are supplied to the editor as supplementary files.')
    set_cell_text(cells(table_rows(ftable)[3])[1],'[Review and state any relevant author–institution relationships; do not reuse the former conflict statement unless it remains factually applicable.]')
    replace_para_text(root,'the declarations on generative AI','the declarations on generative AI, conflict of interest, data availability and ethical approval in the manuscript are true; [author to reconfirm after final revision]')
    replace_para_text(root,'14 November 2026','[Update date at final approval]')
    replace_para_text(root,'[Confirmed on behalf of all authors]','[Author signature/confirmation required]')

edit_docx(Path('DELIVERABLES/POM-JURNAL/REVISI_ELANG_Article_Template_2026.docx'),edit_article)
edit_docx(Path('DELIVERABLES/POM-JURNAL/REVISI_ELANG_Title_Page.docx'),edit_title)
print('Updated REVISI article and title page only.')
