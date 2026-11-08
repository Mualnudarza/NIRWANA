import os
import xml.etree.ElementTree as ET
import xml.dom.minidom as minidom

def build_bpmn():
    bpmn = ET.Element('bpmn:definitions', {
        'xmlns:bpmn': 'http://www.omg.org/spec/BPMN/20100524/MODEL',
        'xmlns:bpmndi': 'http://www.omg.org/spec/BPMN/20100524/DI',
        'xmlns:dc': 'http://www.omg.org/spec/DD/20100524/DC',
        'xmlns:di': 'http://www.omg.org/spec/DD/20100524/DI',
        'xmlns:xsi': 'http://www.w3.org/2001/XMLSchema-instance',
        'id': 'Definitions_TataKelola_Retensi_Kohort',
        'targetNamespace': 'http://bpmn.io/schema/bpmn',
        'exporter': 'Camunda Modeler / MUALNURDARZA Framework',
        'exporterVersion': '5.20.0'
    })

    # Data Store Definitions
    ET.SubElement(bpmn, 'bpmn:dataStore', {
        'id': 'DataStore_ERP_Global',
        'name': 'Sistem ERP & Database Kualitas Retensi'
    })
    ET.SubElement(bpmn, 'bpmn:dataStore', {
        'id': 'DataStore_Reg_Global',
        'name': 'Issue Register Retensi (Google Sheets / Portal)'
    })

    # Collaboration
    collab = ET.SubElement(bpmn, 'bpmn:collaboration', {'id': 'Collaboration_Retensi_Kohort'})
    ET.SubElement(collab, 'bpmn:participant', {
        'id': 'Participant_Retensi',
        'name': 'Tata Kelola Kualitas Retensi Kohort & Pengendalian Churn',
        'processRef': 'Process_Retensi'
    })

    # Process
    proc = ET.SubElement(bpmn, 'bpmn:process', {
        'id': 'Process_Retensi',
        'name': 'Proses Tata Kelola Retensi Kohort & Pengendalian Churn',
        'isExecutable': 'false'
    })

    # LaneSet
    lane_set = ET.SubElement(proc, 'bpmn:laneSet', {'id': 'LaneSet_Retensi'})

    lanes_def = [
        ('Lane_Aul', 'Aul / Tim Retensi (Manajemen Eksekutif & Pengendali Program)'),
        ('Lane_BP', 'BP (HRBP / HCBP) (Poros Pelaksana Monitoring & Triase Mingguan)'),
        ('Lane_BA', 'BA (Business Analyst) (Investigasi Insidental Proses & Anomali Perilaku)'),
        ('Lane_PCO', 'PCO (People and Culture Officer) (Penanganan Insidental Gap Pemahaman & Refreshment)'),
        ('Lane_BI', 'BI (Business Intelligence) (Analisa Makro ERP, Tata Kelola Metrik, & KPI AE)')
    ]

    lane_elems = {}
    for lid, lname in lanes_def:
        lane_elems[lid] = ET.SubElement(lane_set, 'bpmn:lane', {'id': lid, 'name': lname})

    # Helper function for documentation
    def add_doc(elem, text):
        d = ET.SubElement(elem, 'bpmn:documentation')
        d.text = text

    # Data store references
    ET.SubElement(proc, 'bpmn:dataStoreReference', {
        'id': 'Ref_DataStore_ERP',
        'name': 'Sistem ERP & Dashboard Kohort',
        'dataStoreRef': 'DataStore_ERP_Global'
    })
    ET.SubElement(proc, 'bpmn:dataStoreReference', {
        'id': 'Ref_DataStore_Reg',
        'name': 'Issue Register Terpadu',
        'dataStoreRef': 'DataStore_Reg_Global'
    })

    # Data object reference
    ET.SubElement(proc, 'bpmn:dataObjectReference', {
        'id': 'Ref_DataObject_Lap',
        'name': 'Laporan Mingguan Retensi',
        'dataObjectRef': 'DO_Laporan_Mingguan'
    })
    ET.SubElement(proc, 'bpmn:dataObject', {'id': 'DO_Laporan_Mingguan', 'name': 'Dokumen Laporan Mingguan'})

    lane_nodes = {lid: [] for lid, _ in lanes_def}
    lane_nodes['Lane_BP'].extend(['Ref_DataStore_ERP', 'Ref_DataStore_Reg', 'Ref_DataObject_Lap'])

    # 1. LANE BP (HRBP / HCBP)
    bp_start = ET.SubElement(proc, 'bpmn:startEvent', {'id': 'BP_Start', 'name': 'Timer Mingguan (Tanggal Acuan Tetap)'})
    ET.SubElement(bp_start, 'bpmn:timerEventDefinition', {'id': 'TED_BP'})
    add_doc(bp_start, 'RACI: [R: BP, A: BP, C: -, I: Aul]. Pemicu waktu rutin setiap minggu pada tanggal acuan tetap untuk memulai siklus monitoring retensi kohort.')
    lane_nodes['Lane_BP'].append('BP_Start')

    bp_t1_1 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BP_Task1_1', 'name': '1.1 Akses ERP & Tarik Mandiri Data Kohort'})
    add_doc(bp_t1_1, 'RACI: [R: BP, A: BP, C: BI (Sedia Sistem), I: -]. BP membuka langsung Dashboard Kualitas Retensi: Matriks Kohort x Pembayaran P2-P4, Tabel Observasi Branch, Sales/AE, dan data visit isolir.')
    lane_nodes['Lane_BP'].append('BP_Task1_1')

    bp_t1_2 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BP_Task1_2', 'name': '1.2 Identifikasi Flag Branch, AE, & Audit Visit Isolir'})
    add_doc(bp_t1_2, 'RACI: [R: BP, A: BP, C: -, I: -]. Memindai indikator penyimpangan: Ambang Churn (+Langkah > 3% atau %Kum P4 > 9%), kontribusi terminate AE, tren 3 kohort, dan kepatuhan visit isolir (maks 1x/hari).')
    lane_nodes['Lane_BP'].append('BP_Task1_2')

    bp_gw1 = ET.SubElement(proc, 'bpmn:exclusiveGateway', {'id': 'BP_GW1_Validasi', 'name': 'Validasi Kelayakan Flag & Data?'})
    add_doc(bp_gw1, 'Verifikasi 3 hal: data janggal sistem, status final vs belum final kohort (~60 hari), dan kecukupan ukuran sampel akuisisi.')
    lane_nodes['Lane_BP'].append('BP_GW1_Validasi')

    bp_t1_2b = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BP_Task1_2b', 'name': '1.2b Catat Khusus Ukuran Sampel Kecil'})
    add_doc(bp_t1_2b, 'RACI: [R: BP, A: BP, C: -, I: -]. Sampel sangat kecil tidak dikenakan penalti utama; cukup diberi catatan khusus agar tidak bias.')
    lane_nodes['Lane_BP'].append('BP_Task1_2b')

    bp_t1_2c = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BP_Task1_2c', 'name': '1.2c Tetapkan Nilai Minimum untuk Kohort Belum Final'})
    add_doc(bp_t1_2c, 'RACI: [R: BP, A: BP, C: BI, I: -]. Mengingat masa aktif + isolir ~60 hari, gunakan nilai terminate pasti saat ini (Minimum) sebagai dasar evaluasi.')
    lane_nodes['Lane_BP'].append('BP_Task1_2c')

    bp_t1_2d = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BP_Task1_2d', 'name': '1.2d Tetapkan Flag Valid'})
    add_doc(bp_t1_2d, 'RACI: [R: BP, A: BP, C: -, I: -]. Sampel akuisisi cukup dan melewati ambang batas churn ditetapkan sebagai temuan valid.')
    lane_nodes['Lane_BP'].append('BP_Task1_2d')

    bp_gw1_j = ET.SubElement(proc, 'bpmn:exclusiveGateway', {'id': 'BP_GW1_Join', 'name': 'Join Validasi Flag'})
    lane_nodes['Lane_BP'].append('BP_GW1_Join')

    bp_t1_3 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BP_Task1_3', 'name': '1.3 Pemutakhiran Issue Register'})
    add_doc(bp_t1_3, 'RACI: [R: BP, A: BP, C: BA/PCO, I: Aul]. Mencatat flag baru dan memperbarui status tiket lama (Baru, Ditangani, Selesai, Lewat Tenggat, PIC, batas waktu) ke Issue Register.')
    lane_nodes['Lane_BP'].append('BP_Task1_3')

    bp_gw2 = ET.SubElement(proc, 'bpmn:inclusiveGateway', {'id': 'BP_GW2_Triase', 'name': 'Triase Kategorisasi Temuan (OR Split)'})
    add_doc(bp_gw2, 'Triase kategorisasi temuan: Proses/Anomali (ke BA), Gap Pemahaman (ke PCO), Kebutuhan Tabel/Rumus (ke BI), Kasus Prioritas Tinggi (ke Aul), atau Normal (lanjut laporan).')
    lane_nodes['Lane_BP'].append('BP_GW2_Triase')

    bp_gw2_j = ET.SubElement(proc, 'bpmn:inclusiveGateway', {'id': 'BP_GW2_Join', 'name': 'Join Koordinasi Temuan'})
    lane_nodes['Lane_BP'].append('BP_GW2_Join')

    bp_t1_4 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BP_Task1_4', 'name': '1.4 Penyusunan & Pengiriman Laporan Mingguan'})
    add_doc(bp_t1_4, 'RACI: [R: BP, A: BP, C: BA/BI/PCO, I: Aul (Penerima Utama)]. Mengompilasi data kohort ERP, hasil visit isolir, tiket BA, progres PCO, dan catatan BI menjadi Laporan Mingguan resmi.')
    lane_nodes['Lane_BP'].append('BP_Task1_4')

    # 2. LANE BA (Business Analyst)
    ba_t2_1 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BA_Task2_1', 'name': '2.1 Klarifikasi Lapangan & Validasi Bukti Kasus'})
    add_doc(ba_t2_1, 'RACI: [R: BA, A: BA, C: BP, I: Aul]. Investigasi anomali: klarifikasi AE/pengelola cabang, cek komplain CC, verifikasi janji di luar ketentuan (gratis bln 1), status AE Off, atau manipulasi visit.')
    lane_nodes['Lane_BA'].append('BA_Task2_1')

    ba_t2_2 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BA_Task2_2', 'name': '2.2 Analisis Akar Masalah (RCA) & Dampak Terminate'})
    add_doc(ba_t2_2, 'RACI: [R: BA, A: BA, C: BP, I: -]. Memetakan pola penyimpangan per cabang/AE dan menghitung seberapa besar kontribusi anomali terhadap kenaikan terminate.')
    lane_nodes['Lane_BA'].append('BA_Task2_2')

    ba_gw3 = ET.SubElement(proc, 'bpmn:exclusiveGateway', {'id': 'BA_GW3_Akar', 'name': 'Akar Masalah Murni Gap Pemahaman?'})
    add_doc(ba_gw3, 'Jika terbukti murni ketidaktahuan/belum teredukasi, eskalasi ke PCO. Jika pelanggaran proses, perilaku, atau kinerja, tetapkan masa pantau perbaikan.')
    lane_nodes['Lane_BA'].append('BA_GW3_Akar')

    ba_t2_3 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BA_Task2_3', 'name': '2.3 Penetapan & Pemantauan Tenggat Perbaikan AE'})
    add_doc(ba_t2_3, 'RACI: [R: BA, A: BA, C: BP, I: -]. Memberikan teguran/klarifikasi, menetapkan masa pantau 2 siklus (Bulan Ini + Bulan Depan), memantau tren %Kum P4, dan mencatat progres di Issue Register.')
    lane_nodes['Lane_BA'].append('BA_Task2_3')

    ba_t2_4 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BA_Task2_4', 'name': '2.4 Serah Terima Analisis & Rekomendasi ke Aul'})
    add_doc(ba_t2_4, 'RACI: [R: BA, A: BA, C: -, I: BP/Aul]. Menyerahkan dokumen ringkasan investigasi dan rekomendasi tindak lanjut bagi kasus selesai maupun AE lewat tenggat tanpa perbaikan.')
    lane_nodes['Lane_BA'].append('BA_Task2_4')

    # 3. LANE PCO (People and Culture Officer)
    pco_gw_in = ET.SubElement(proc, 'bpmn:exclusiveGateway', {'id': 'PCO_GW_In', 'name': 'Join Pemicu Masalah Pemahaman'})
    lane_nodes['Lane_PCO'].append('PCO_GW_In')

    pco_t3_1 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'PCO_Task3_1', 'name': '3.1 Penyusunan Materi Refreshment Kohort & Isolir'})
    add_doc(pco_t3_1, 'RACI: [R: PCO, A: PCO, C: Product Specialist & April, C: BI (Validasi Rumus/Angka), I: BP]. Menyusun materi pelatihan skema bayar-isolir dan kohort; divalidasi keakuratan angka dan formulanya oleh BI.')
    lane_nodes['Lane_PCO'].append('PCO_Task3_1')

    pco_t3_2 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'PCO_Task3_2', 'name': '3.2 Pelaksanaan Sesi Refreshment / Training'})
    add_doc(pco_t3_2, 'RACI: [R: PCO, A: PCO, C: -, I: BP]. Mengeksekusi sesi refreshment/briefing kepada sasaran terkait (AE/SPVR/BL); memastikan pemateri memahami materi secara mendalam.')
    lane_nodes['Lane_PCO'].append('PCO_Task3_2')

    pco_t3_3 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'PCO_Task3_3', 'name': '3.3 Pengukuran Pemahaman dengan Lembar Observasi'})
    add_doc(pco_t3_3, 'RACI: [R: PCO, A: PCO, C: BP, I: -]. Melakukan uji pemahaman menggunakan Lembar Observasi Pemahaman untuk mengukur skor Sebelum vs Sesudah refreshment.')
    lane_nodes['Lane_PCO'].append('PCO_Task3_3')

    pco_gw4 = ET.SubElement(proc, 'bpmn:exclusiveGateway', {'id': 'PCO_GW4_Evaluasi', 'name': 'Evaluasi Hasil Cek Pemahaman?'})
    lane_nodes['Lane_PCO'].append('PCO_GW4_Evaluasi')

    pco_t3_3b = ET.SubElement(proc, 'bpmn:userTask', {'id': 'PCO_Task3_3b', 'name': '3.3b Jadwalkan Re-Briefing Minggu Depan'})
    add_doc(pco_t3_3b, 'RACI: [R: PCO, A: PCO, C: -, I: BP]. Jika skor belum memenuhi standar, masukkan ke dalam jadwal pengulangan briefing pada rencana minggu depan.')
    lane_nodes['Lane_PCO'].append('PCO_Task3_3b')

    pco_t3_3c = ET.SubElement(proc, 'bpmn:userTask', {'id': 'PCO_Task3_3c', 'name': '3.3c Eskalasi Isu Kepatuhan / Perilaku ke BP & BA'})
    add_doc(pco_t3_3c, 'RACI: [R: PCO, A: PCO, C: -, I: BP/BA]. Peserta terbukti paham namun angka tetap menyimpang; akar masalah dialihkan ke kepatuhan proses/perilaku.')
    lane_nodes['Lane_PCO'].append('PCO_Task3_3c')

    pco_t3_3d = ET.SubElement(proc, 'bpmn:userTask', {'id': 'PCO_Task3_3d', 'name': '3.3d Eskalasi Kebutuhan Kebijakan ke Aul'})
    add_doc(pco_t3_3d, 'RACI: [R: PCO, A: PCO, C: -, I: Aul]. Meminta dukungan keputusan manajemen atau alokasi sumber daya khusus.')
    lane_nodes['Lane_PCO'].append('PCO_Task3_3d')

    pco_gw4_j = ET.SubElement(proc, 'bpmn:exclusiveGateway', {'id': 'PCO_GW4_Join', 'name': 'Join Hasil Evaluasi Pemahaman'})
    lane_nodes['Lane_PCO'].append('PCO_GW4_Join')

    pco_t3_4 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'PCO_Task3_4', 'name': '3.4 Pelaporan Progres Refreshment ke BP'})
    add_doc(pco_t3_4, 'RACI: [R: PCO, A: PCO, C: -, I: BP (Kompilator)]. Mengirimkan rekap progres pelatihan, skor observasi, miskonsepsi berulang, dan rencana tindak lanjut ke BP.')
    lane_nodes['Lane_PCO'].append('PCO_Task3_4')

    # 4. LANE BI (Business Intelligence)
    bi_gw_4a_in = ET.SubElement(proc, 'bpmn:exclusiveGateway', {'id': 'BI_GW_4A_In', 'name': 'Join Permintaan Data BP'})
    lane_nodes['Lane_BI'].append('BI_GW_4A_In')

    bi_t4a_1 = ET.SubElement(proc, 'bpmn:serviceTask', {'id': 'BI_Task4A_1', 'name': '4A.1 Validasi Anomali Data ERP & Keseragaman Metrik'})
    add_doc(bi_t4a_1, 'RACI: [R: BI, A: BI, C: BP, I: Semua Peran]. Menangani tiket data janggal (duplikat, bulan langganan vs bayar, status isolir), menjaga keseragaman rumus metrik, dan mengumumkan perubahan.')
    lane_nodes['Lane_BI'].append('BI_Task4A_1')

    bi_t4a_2 = ET.SubElement(proc, 'bpmn:serviceTask', {'id': 'BI_Task4A_2', 'name': '4A.2 Pembangunan & Pemeliharaan Tabel Visit Isolir'})
    add_doc(bi_t4a_2, 'RACI: [R: BI, A: BP (Pemilik Kebutuhan), C: -, I: BP]. Membangun dan memelihara tabel monitoring visit isolir di sistem ERP sesuai spesifikasi kebutuhan BP.')
    lane_nodes['Lane_BI'].append('BI_Task4A_2')

    bi_end_4a = ET.SubElement(proc, 'bpmn:endEvent', {'id': 'BI_End_4A', 'name': 'Data & Tabel Siap di ERP'})
    lane_nodes['Lane_BI'].append('BI_End_4A')

    bi_start_4b = ET.SubElement(proc, 'bpmn:startEvent', {'id': 'BI_Start_4B', 'name': 'Inisiasi Analisa Makro ERP & KPI AE'})
    add_doc(bi_start_4b, 'Pemicu independen BI untuk membedah data transaksi, billing, dan pola churn sistemik.')
    lane_nodes['Lane_BI'].append('BI_Start_4B')

    bi_t4b_1 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'BI_Task4B_1', 'name': '4B.1 Analisa Menyeluruh Data ERP & Pola Churn Historis'})
    add_doc(bi_t4b_1, 'RACI: [R: BI, A: BI, C: -, I: -]. Menganalisis data ERP secara makro di luar monitoring rutin untuk mengidentifikasi korelasi dengan retensi.')
    lane_nodes['Lane_BI'].append('BI_Task4B_1')

    bi_gw5 = ET.SubElement(proc, 'bpmn:exclusiveGateway', {'id': 'BI_GW5_Irisan', 'name': 'Beririsan dengan Kualitas / Kohort Retensi?'})
    lane_nodes['Lane_BI'].append('BI_GW5_Irisan')

    bi_end_non = ET.SubElement(proc, 'bpmn:endEvent', {'id': 'BI_End_NonKohort', 'name': 'Dikelola sebagai Laporan Makro Umum'})
    lane_nodes['Lane_BI'].append('BI_End_NonKohort')

    # SubProcess KPI AE
    bi_sp_kpi = ET.SubElement(proc, 'bpmn:subProcess', {'id': 'BI_SP_KPI', 'name': '4B.2 Perancangan & Evaluasi Mekanisme KPI AE Berbasis Churn', 'triggeredByEvent': 'false'})
    add_doc(bi_sp_kpi, '5 Tahap Mekanisme KPI AE: Identifikasi indikator, penyusunan formula target, simulasi historis, monitoring pencapaian, dan evaluasi berkala.')
    lane_nodes['Lane_BI'].append('BI_SP_KPI')

    kpi_s = ET.SubElement(bi_sp_kpi, 'bpmn:startEvent', {'id': 'KPI_s', 'name': 'Mulai Rancang KPI'})
    kpi_t1 = ET.SubElement(bi_sp_kpi, 'bpmn:userTask', {'id': 'KPI_t1', 'name': '4B.2a Identifikasi Indikator Kinerja AE'})
    kpi_t2 = ET.SubElement(bi_sp_kpi, 'bpmn:userTask', {'id': 'KPI_t2', 'name': '4B.2b Perumusan Formula & Toleransi Target Churn'})
    kpi_t3 = ET.SubElement(bi_sp_kpi, 'bpmn:serviceTask', {'id': 'KPI_t3', 'name': '4B.2c Simulasi & Validasi Model Historis'})
    kpi_t4 = ET.SubElement(bi_sp_kpi, 'bpmn:userTask', {'id': 'KPI_t4', 'name': '4B.2d Monitoring Pencapaian KPI per AE/Branch'})
    kpi_t5 = ET.SubElement(bi_sp_kpi, 'bpmn:userTask', {'id': 'KPI_t5', 'name': '4B.2e Evaluasi Efektivitas & Rekomendasi Penyesuaian'})
    kpi_e = ET.SubElement(bi_sp_kpi, 'bpmn:endEvent', {'id': 'KPI_e', 'name': 'Mekanisme KPI Teruji'})

    ET.SubElement(bi_sp_kpi, 'bpmn:sequenceFlow', {'id': 'F_kpi_s', 'sourceRef': 'KPI_s', 'targetRef': 'KPI_t1'})
    ET.SubElement(bi_sp_kpi, 'bpmn:sequenceFlow', {'id': 'F_kpi_1', 'sourceRef': 'KPI_t1', 'targetRef': 'KPI_t2'})
    ET.SubElement(bi_sp_kpi, 'bpmn:sequenceFlow', {'id': 'F_kpi_2', 'sourceRef': 'KPI_t2', 'targetRef': 'KPI_t3'})
    ET.SubElement(bi_sp_kpi, 'bpmn:sequenceFlow', {'id': 'F_kpi_3', 'sourceRef': 'KPI_t3', 'targetRef': 'KPI_t4'})
    ET.SubElement(bi_sp_kpi, 'bpmn:sequenceFlow', {'id': 'F_kpi_4', 'sourceRef': 'KPI_t4', 'targetRef': 'KPI_t5'})
    ET.SubElement(bi_sp_kpi, 'bpmn:sequenceFlow', {'id': 'F_kpi_e', 'sourceRef': 'KPI_t5', 'targetRef': 'KPI_e'})

    bi_end_4b = ET.SubElement(proc, 'bpmn:endEvent', {'id': 'BI_End_4B', 'name': 'KPI AE Berbasis Churn Terintegrasi'})
    lane_nodes['Lane_BI'].append('BI_End_4B')

    # 5. LANE AUL (Aul / Tim Retensi)
    aul_t_notif = ET.SubElement(proc, 'bpmn:userTask', {'id': 'AUL_Task_Notif', 'name': 'Terima Tembusan Kasus Prioritas Tinggi'})
    add_doc(aul_t_notif, 'RACI: [R: Aul, A: Aul, C: BP, I: -]. Menerima dan memantau temuan kritis/anomali berat yang membutuhkan atensi segera.')
    lane_nodes['Lane_Aul'].append('AUL_Task_Notif')

    aul_t2_5 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'AUL_Task2_5', 'name': '2.5 Keputusan Final Tindak Lanjut AE'})
    add_doc(aul_t2_5, 'RACI: [R: Aul, A: Aul, C: BP/BA, I: -]. Mengambil keputusan manajemen atas AE (pembinaan terstruktur, mutasi, atau evaluasi lanjutan) berdasarkan rekomendasi BA.')
    lane_nodes['Lane_Aul'].append('AUL_Task2_5')

    aul_t_terima = ET.SubElement(proc, 'bpmn:userTask', {'id': 'AUL_Task_TerimaLap', 'name': 'Terima & Telaah Laporan Mingguan BP'})
    add_doc(aul_t_terima, 'RACI: [R: Aul, A: Aul, C: BP, I: -]. Menerima kompilasi Laporan Mingguan dari BP sebagai dasar akuntabilitas review.')
    lane_nodes['Lane_Aul'].append('AUL_Task_TerimaLap')

    aul_t5_1 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'AUL_Task5_1', 'name': '5.1 Review Mingguan Lintas Peran'})
    add_doc(aul_t5_1, 'RACI: [R: BP, A: Aul, C: BA/BI/PCO, I: -]. Sinkronisasi persepsi mingguan: meninjau kasus berjalan, tiket lewat tenggat, dan kebutuhan keputusan.')
    lane_nodes['Lane_Aul'].append('AUL_Task5_1')

    aul_t5_2 = ET.SubElement(proc, 'bpmn:userTask', {'id': 'AUL_Task5_2', 'name': '5.2 Evaluasi Program Berkala (Awal & Akhir Des / Jan)'})
    add_doc(aul_t5_2, 'RACI: [R: Aul, A: Aul, C: BP/BA/BI/PCO, I: -]. Milestone evaluasi menyeluruh manajemen menilai perbaikan nyata angka churn kohort P1-P4.')
    lane_nodes['Lane_Aul'].append('AUL_Task5_2')

    aul_end = ET.SubElement(proc, 'bpmn:endEvent', {'id': 'AUL_End', 'name': 'Siklus Tata Kelola Retensi Selesai'})
    lane_nodes['Lane_Aul'].append('AUL_End')

    # Populate flowNodeRef into lanes
    for lid, nodes in lane_nodes.items():
        for nid in nodes:
            fn = ET.SubElement(lane_elems[lid], 'bpmn:flowNodeRef')
            fn.text = nid

    # HELPER SEQUENCE FLOW
    flows = []
    def add_flow(fid, sref, tref, name=None):
        attr = {'id': fid, 'sourceRef': sref, 'targetRef': tref}
        if name:
            attr['name'] = name
        elem = ET.SubElement(proc, 'bpmn:sequenceFlow', attr)
        flows.append((fid, sref, tref, name))
        return elem

    # SEQUENCE FLOWS DEFINITION
    add_flow('F_BP_1', 'BP_Start', 'BP_Task1_1')
    add_flow('F_BP_2', 'BP_Task1_1', 'BP_Task1_2')
    add_flow('F_BP_3', 'BP_Task1_2', 'BP_GW1_Validasi')

    add_flow('F_GW1_AnomaliData', 'BP_GW1_Validasi', 'BI_GW_4A_In', name='Data Janggal ERP')
    add_flow('F_GW1_SampelKecil', 'BP_GW1_Validasi', 'BP_Task1_2b', name='Sampel Sangat Kecil')
    add_flow('F_GW1_BelumFinal', 'BP_GW1_Validasi', 'BP_Task1_2c', name='Kohort Belum Final (~60 Hari)')
    add_flow('F_GW1_Valid', 'BP_GW1_Validasi', 'BP_Task1_2d', name='Sampel Cukup & Melewati Ambang')

    add_flow('F_GW1_J_b', 'BP_Task1_2b', 'BP_GW1_Join')
    add_flow('F_GW1_J_c', 'BP_Task1_2c', 'BP_GW1_Join')
    add_flow('F_GW1_J_d', 'BP_Task1_2d', 'BP_GW1_Join')
    add_flow('F_GW1_J_Reg', 'BP_GW1_Join', 'BP_Task1_3')

    add_flow('F_BP_Triase', 'BP_Task1_3', 'BP_GW2_Triase')

    add_flow('F_Triase_BA', 'BP_GW2_Triase', 'BA_Task2_1', name='Kategori Proses / Anomali / Perilaku')
    add_flow('F_Triase_PCO', 'BP_GW2_Triase', 'PCO_GW_In', name='Kategori Gap Pemahaman / Miskonsepsi')
    add_flow('F_Triase_BI', 'BP_GW2_Triase', 'BI_GW_4A_In', name='Kebutuhan Tabel Baru / Rumus Metrik')
    add_flow('F_Triase_Aul', 'BP_GW2_Triase', 'AUL_Task_Notif', name='Tembusan Kasus Prioritas Tinggi')
    add_flow('F_Triase_Normal', 'BP_GW2_Triase', 'BP_GW2_Join', name='Monitoring Normal / Tanpa Eskalasi')

    # BA flows
    add_flow('F_BA_1', 'BA_Task2_1', 'BA_Task2_2')
    add_flow('F_BA_2', 'BA_Task2_2', 'BA_GW3_Akar')
    add_flow('F_BA_to_PCO', 'BA_GW3_Akar', 'PCO_GW_In', name='Murni Gap Pemahaman')
    add_flow('F_BA_Proses', 'BA_GW3_Akar', 'BA_Task2_3', name='Masalah Proses / Kinerja AE')
    add_flow('F_BA_3', 'BA_Task2_3', 'BA_Task2_4')
    add_flow('F_BA_to_Aul', 'BA_Task2_4', 'AUL_Task2_5')
    add_flow('F_BA_to_Join', 'BA_Task2_4', 'BP_GW2_Join')

    # PCO flows
    add_flow('F_PCO_In', 'PCO_GW_In', 'PCO_Task3_1')
    add_flow('F_PCO_1', 'PCO_Task3_1', 'PCO_Task3_2')
    add_flow('F_PCO_2', 'PCO_Task3_2', 'PCO_Task3_3')
    add_flow('F_PCO_3', 'PCO_Task3_3', 'PCO_GW4_Evaluasi')

    add_flow('F_PCO_Ulang', 'PCO_GW4_Evaluasi', 'PCO_Task3_3b', name='Belum Paham Standar')
    add_flow('F_PCO_Perilaku', 'PCO_GW4_Evaluasi', 'PCO_Task3_3c', name='Paham Tapi Angka Tetap Menyimpang')
    add_flow('F_PCO_Kebijakan', 'PCO_GW4_Evaluasi', 'PCO_Task3_3d', name='Butuh Keputusan Manajemen')
    add_flow('F_PCO_Lulus', 'PCO_GW4_Evaluasi', 'PCO_GW4_Join', name='Lulus Uji Pemahaman')

    add_flow('F_PCO_J_b', 'PCO_Task3_3b', 'PCO_GW4_Join')
    add_flow('F_PCO_J_c', 'PCO_Task3_3c', 'PCO_GW4_Join')
    add_flow('F_PCO_J_d', 'PCO_Task3_3d', 'PCO_GW4_Join')

    add_flow('F_PCO_4', 'PCO_GW4_Join', 'PCO_Task3_4')
    add_flow('F_PCO_to_Join', 'PCO_Task3_4', 'BP_GW2_Join')

    # BI Sub-alur 4A flows
    add_flow('F_BI_4A_1', 'BI_GW_4A_In', 'BI_Task4A_1')
    add_flow('F_BI_4A_2', 'BI_Task4A_1', 'BI_Task4A_2')
    add_flow('F_BI_4A_3', 'BI_Task4A_2', 'BI_End_4A')
    add_flow('F_BI_to_Join', 'BI_Task4A_2', 'BP_GW2_Join')

    # BI Sub-alur 4B flows
    add_flow('F_BI_4B_1', 'BI_Start_4B', 'BI_Task4B_1')
    add_flow('F_BI_4B_2', 'BI_Task4B_1', 'BI_GW5_Irisan')
    add_flow('F_BI_4B_No', 'BI_GW5_Irisan', 'BI_End_NonKohort', name='Tidak Beririsan')
    add_flow('F_BI_4B_Ya', 'BI_GW5_Irisan', 'BI_SP_KPI', name='Beririsan dengan Kohort/Kualitas')
    add_flow('F_BI_4B_End', 'BI_SP_KPI', 'BI_End_4B')

    # Aul flows
    add_flow('F_Aul_Notif_Join', 'AUL_Task_Notif', 'AUL_Task_TerimaLap')
    add_flow('F_Aul_Putusan_Join', 'AUL_Task2_5', 'AUL_Task_TerimaLap')

    # Closing to Weekly Report
    add_flow('F_Join_to_Lap', 'BP_GW2_Join', 'BP_Task1_4')
    add_flow('F_Lap_to_Aul', 'BP_Task1_4', 'AUL_Task_TerimaLap')
    add_flow('F_Aul_Review', 'AUL_Task_TerimaLap', 'AUL_Task5_1')
    add_flow('F_Aul_Eval', 'AUL_Task5_1', 'AUL_Task5_2')
    add_flow('F_Aul_End', 'AUL_Task5_2', 'AUL_End')

    # BPMNDI DIAGRAM GENERATION
    dm = ET.SubElement(bpmn, 'bpmndi:BPMNDiagram', {'id': 'BPMNDiagram_Retensi_Kohort'})
    plane = ET.SubElement(dm, 'bpmndi:BPMNPlane', {'id': 'BPMNPlane_Retensi_Kohort', 'bpmnElement': 'Collaboration_Retensi_Kohort'})

    # Geometric coordinates dictionary
    pool_box = (160, 80, 4300, 1500)
    lane_boxes = {
        'Lane_Aul': (190, 80, 4270, 240),
        'Lane_BP':  (190, 320, 4270, 360),
        'Lane_BA':  (190, 680, 4270, 280),
        'Lane_PCO': (190, 960, 4270, 280),
        'Lane_BI':  (190, 1240, 4270, 340)
    }

    # Shape bounds (x, y, w, h) - Completely isolated, ZERO collisions
    node_boxes = {
        # Data stores & object in Lane BP
        'Ref_DataStore_ERP': (375, 355, 60, 50),
        'Ref_DataStore_Reg': (1125, 355, 60, 50),
        'Ref_DataObject_Lap': (3340, 355, 50, 60),

        # Lane BP
        'BP_Start': (250, 482, 36, 36),
        'BP_Task1_1': (340, 465, 130, 70),
        'BP_Task1_2': (520, 465, 140, 70),
        'BP_GW1_Validasi': (710, 475, 50, 50),
        'BP_Task1_2b': (810, 370, 130, 70),
        'BP_Task1_2c': (810, 465, 130, 70),
        'BP_Task1_2d': (810, 560, 130, 70),
        'BP_GW1_Join': (990, 475, 50, 50),
        'BP_Task1_3': (1090, 465, 130, 70),
        'BP_GW2_Triase': (1270, 475, 50, 50),
        'BP_GW2_Join': (3150, 475, 50, 50),
        'BP_Task1_4': (3260, 465, 140, 70),

        # Lane BA
        'BA_Task2_1': (1390, 785, 130, 70),
        'BA_Task2_2': (1570, 785, 130, 70),
        'BA_GW3_Akar': (1750, 795, 50, 50),
        'BA_Task2_3': (1860, 785, 130, 70),
        'BA_Task2_4': (2040, 785, 130, 70),

        # Lane PCO
        'PCO_GW_In': (1800, 1075, 50, 50),
        'PCO_Task3_1': (1900, 1065, 130, 70),
        'PCO_Task3_2': (2080, 1065, 130, 70),
        'PCO_Task3_3': (2260, 1065, 130, 70),
        'PCO_GW4_Evaluasi': (2440, 1075, 50, 50),
        'PCO_Task3_3b': (2540, 990, 130, 70),
        'PCO_Task3_3c': (2540, 1065, 130, 70),
        'PCO_Task3_3d': (2540, 1140, 130, 70),
        'PCO_GW4_Join': (2720, 1075, 50, 50),
        'PCO_Task3_4': (2820, 1065, 130, 70),

        # Lane BI Sub-alur 4A
        'BI_GW_4A_In': (810, 1315, 50, 50),
        'BI_Task4A_1': (910, 1305, 140, 70),
        'BI_Task4A_2': (1100, 1305, 140, 70),
        'BI_End_4A': (1290, 1322, 36, 36),

        # Lane BI Sub-alur 4B
        'BI_Start_4B': (1440, 1432, 36, 36),
        'BI_Task4B_1': (1530, 1415, 140, 70),
        'BI_GW5_Irisan': (1720, 1425, 50, 50),
        'BI_End_NonKohort': (1727, 1515, 36, 36), # Placed strictly below GW5 at X=1727, Y=1515 (outside KPI subProcess)
        'BI_SP_KPI': (1860, 1345, 960, 175),      # Placed strictly to the right from X=1860
        'BI_End_4B': (2880, 1412, 36, 36),

        # Inside KPI SubProcess (X: 1860 to 2820, Y: 1345 to 1520)
        'KPI_s': (1885, 1412, 36, 36),
        'KPI_t1': (1945, 1395, 120, 70),
        'KPI_t2': (2095, 1395, 120, 70),
        'KPI_t3': (2245, 1395, 120, 70),
        'KPI_t4': (2395, 1395, 120, 70),
        'KPI_t5': (2545, 1395, 120, 70),
        'KPI_e': (2700, 1412, 36, 36),

        # Lane Aul
        'AUL_Task_Notif': (1390, 165, 130, 70),
        'AUL_Task2_5': (2100, 165, 130, 70),
        'AUL_Task_TerimaLap': (3470, 165, 140, 70),
        'AUL_Task5_1': (3670, 165, 140, 70),
        'AUL_Task5_2': (3870, 165, 140, 70),
        'AUL_End': (4070, 182, 36, 36)
    }

    # Labels for events and gateways
    labels = {
        'BP_Start': (215, 525, 110, 40),
        'BP_GW1_Validasi': (690, 435, 90, 30),
        'BP_GW1_Join': (980, 535, 70, 20),
        'BP_GW2_Triase': (1240, 435, 110, 30),
        'BP_GW2_Join': (3120, 535, 110, 30),
        'BA_GW3_Akar': (1720, 755, 110, 30),
        'PCO_GW_In': (1770, 1135, 110, 30),
        'PCO_GW4_Evaluasi': (2410, 1035, 110, 30),
        'PCO_GW4_Join': (2690, 1135, 110, 30),
        'BI_GW_4A_In': (780, 1275, 110, 30),
        'BI_End_4A': (1260, 1365, 100, 30),
        'BI_Start_4B': (1400, 1475, 120, 40),
        'BI_GW5_Irisan': (1690, 1385, 110, 30),
        'BI_End_NonKohort': (1695, 1555, 100, 30),
        'BI_End_4B': (2850, 1455, 100, 30),
        'KPI_s': (1870, 1452, 70, 20),
        'KPI_e': (2685, 1452, 70, 20),
        'AUL_End': (4045, 225, 90, 30)
    }

    # Add Participant Shape
    part_shape = ET.SubElement(plane, 'bpmndi:BPMNShape', {
        'id': 'Participant_Retensi_di',
        'bpmnElement': 'Participant_Retensi',
        'isHorizontal': 'true'
    })
    ET.SubElement(part_shape, 'dc:Bounds', {
        'x': str(pool_box[0]), 'y': str(pool_box[1]),
        'width': str(pool_box[2]), 'height': str(pool_box[3])
    })

    # Add Lanes Shapes
    for lid, box in lane_boxes.items():
        ls = ET.SubElement(plane, 'bpmndi:BPMNShape', {
            'id': f'{lid}_di',
            'bpmnElement': lid,
            'isHorizontal': 'true'
        })
        ET.SubElement(ls, 'dc:Bounds', {
            'x': str(box[0]), 'y': str(box[1]),
            'width': str(box[2]), 'height': str(box[3])
        })

    # Add Flow Nodes Shapes
    for nid, box in node_boxes.items():
        is_sub = (nid == 'BI_SP_KPI')
        attr = {'id': f'{nid}_di', 'bpmnElement': nid}
        if is_sub:
            attr['isExpanded'] = 'true'
        ns = ET.SubElement(plane, 'bpmndi:BPMNShape', attr)
        ET.SubElement(ns, 'dc:Bounds', {
            'x': str(box[0]), 'y': str(box[1]),
            'width': str(box[2]), 'height': str(box[3])
        })
        if nid in labels:
            lbl = labels[nid]
            l_elem = ET.SubElement(ns, 'bpmndi:BPMNLabel')
            ET.SubElement(l_elem, 'dc:Bounds', {
                'x': str(lbl[0]), 'y': str(lbl[1]),
                'width': str(lbl[2]), 'height': str(lbl[3])
            })

    def get_center(box):
        return (box[0] + box[2] // 2, box[1] + box[3] // 2)

    def get_right(box):
        return (box[0] + box[2], box[1] + box[3] // 2)

    def get_left(box):
        return (box[0], box[1] + box[3] // 2)

    def get_top(box):
        return (box[0] + box[2] // 2, box[1])

    def get_bottom(box):
        return (box[0] + box[2] // 2, box[1] + box[3])

    # Sequence Flow Waypoints
    waypoints = {
        'F_BP_1': [get_right(node_boxes['BP_Start']), get_left(node_boxes['BP_Task1_1'])],
        'F_BP_2': [get_right(node_boxes['BP_Task1_1']), get_left(node_boxes['BP_Task1_2'])],
        'F_BP_3': [get_right(node_boxes['BP_Task1_2']), get_left(node_boxes['BP_GW1_Validasi'])],

        'F_GW1_AnomaliData': [
            get_bottom(node_boxes['BP_GW1_Validasi']),
            (735, 1340),
            get_left(node_boxes['BI_GW_4A_In'])
        ],
        'F_GW1_SampelKecil': [
            get_top(node_boxes['BP_GW1_Validasi']),
            (735, 405),
            get_left(node_boxes['BP_Task1_2b'])
        ],
        'F_GW1_BelumFinal': [
            get_right(node_boxes['BP_GW1_Validasi']),
            get_left(node_boxes['BP_Task1_2c'])
        ],
        'F_GW1_Valid': [
            get_bottom(node_boxes['BP_GW1_Validasi']),
            (735, 595),
            get_left(node_boxes['BP_Task1_2d'])
        ],

        'F_GW1_J_b': [
            get_right(node_boxes['BP_Task1_2b']),
            (1015, 405),
            get_top(node_boxes['BP_GW1_Join'])
        ],
        'F_GW1_J_c': [
            get_right(node_boxes['BP_Task1_2c']),
            get_left(node_boxes['BP_GW1_Join'])
        ],
        'F_GW1_J_d': [
            get_right(node_boxes['BP_Task1_2d']),
            (1015, 595),
            get_bottom(node_boxes['BP_GW1_Join'])
        ],
        'F_GW1_J_Reg': [
            get_right(node_boxes['BP_GW1_Join']),
            get_left(node_boxes['BP_Task1_3'])
        ],
        'F_BP_Triase': [
            get_right(node_boxes['BP_Task1_3']),
            get_left(node_boxes['BP_GW2_Triase'])
        ],

        'F_Triase_BA': [
            get_bottom(node_boxes['BP_GW2_Triase']),
            (1295, 820),
            get_left(node_boxes['BA_Task2_1'])
        ],
        'F_Triase_PCO': [
            get_bottom(node_boxes['BP_GW2_Triase']),
            (1295, 1100),
            get_left(node_boxes['PCO_GW_In'])
        ],
        'F_Triase_BI': [
            get_bottom(node_boxes['BP_GW2_Triase']),
            (1295, 1270),
            (835, 1270),
            get_top(node_boxes['BI_GW_4A_In'])
        ],
        'F_Triase_Aul': [
            get_top(node_boxes['BP_GW2_Triase']),
            (1295, 200),
            get_left(node_boxes['AUL_Task_Notif'])
        ],
        'F_Triase_Normal': [
            get_right(node_boxes['BP_GW2_Triase']),
            get_left(node_boxes['BP_GW2_Join'])
        ],

        # BA
        'F_BA_1': [get_right(node_boxes['BA_Task2_1']), get_left(node_boxes['BA_Task2_2'])],
        'F_BA_2': [get_right(node_boxes['BA_Task2_2']), get_left(node_boxes['BA_GW3_Akar'])],
        'F_BA_to_PCO': [
            get_bottom(node_boxes['BA_GW3_Akar']),
            (1775, 1100),
            get_left(node_boxes['PCO_GW_In'])
        ],
        'F_BA_Proses': [get_right(node_boxes['BA_GW3_Akar']), get_left(node_boxes['BA_Task2_3'])],
        'F_BA_3': [get_right(node_boxes['BA_Task2_3']), get_left(node_boxes['BA_Task2_4'])],
        'F_BA_to_Aul': [
            get_top(node_boxes['BA_Task2_4']),
            (2105, 235),
            get_bottom(node_boxes['AUL_Task2_5'])
        ],
        'F_BA_to_Join': [
            get_right(node_boxes['BA_Task2_4']),
            (3175, 820),
            get_bottom(node_boxes['BP_GW2_Join'])
        ],

        # PCO
        'F_PCO_In': [get_right(node_boxes['PCO_GW_In']), get_left(node_boxes['PCO_Task3_1'])],
        'F_PCO_1': [get_right(node_boxes['PCO_Task3_1']), get_left(node_boxes['PCO_Task3_2'])],
        'F_PCO_2': [get_right(node_boxes['PCO_Task3_2']), get_left(node_boxes['PCO_Task3_3'])],
        'F_PCO_3': [get_right(node_boxes['PCO_Task3_3']), get_left(node_boxes['PCO_GW4_Evaluasi'])],

        'F_PCO_Ulang': [
            get_top(node_boxes['PCO_GW4_Evaluasi']),
            (2465, 1025),
            get_left(node_boxes['PCO_Task3_3b'])
        ],
        'F_PCO_Perilaku': [
            get_right(node_boxes['PCO_GW4_Evaluasi']),
            get_left(node_boxes['PCO_Task3_3c'])
        ],
        'F_PCO_Kebijakan': [
            get_bottom(node_boxes['PCO_GW4_Evaluasi']),
            (2465, 1175),
            get_left(node_boxes['PCO_Task3_3d'])
        ],
        'F_PCO_Lulus': [
            get_bottom(node_boxes['PCO_GW4_Evaluasi']),
            (2465, 1220),
            (2745, 1220),
            get_bottom(node_boxes['PCO_GW4_Join'])
        ],

        'F_PCO_J_b': [
            get_right(node_boxes['PCO_Task3_3b']),
            (2745, 1025),
            get_top(node_boxes['PCO_GW4_Join'])
        ],
        'F_PCO_J_c': [
            get_right(node_boxes['PCO_Task3_3c']),
            get_left(node_boxes['PCO_GW4_Join'])
        ],
        'F_PCO_J_d': [
            get_right(node_boxes['PCO_Task3_3d']),
            (2745, 1175),
            get_bottom(node_boxes['PCO_GW4_Join'])
        ],
        'F_PCO_4': [get_right(node_boxes['PCO_GW4_Join']), get_left(node_boxes['PCO_Task3_4'])],
        'F_PCO_to_Join': [
            get_right(node_boxes['PCO_Task3_4']),
            (3165, 1100),
            get_bottom(node_boxes['BP_GW2_Join'])
        ],

        # BI Sub 4A
        'F_BI_4A_1': [get_right(node_boxes['BI_GW_4A_In']), get_left(node_boxes['BI_Task4A_1'])],
        'F_BI_4A_2': [get_right(node_boxes['BI_Task4A_1']), get_left(node_boxes['BI_Task4A_2'])],
        'F_BI_4A_3': [get_right(node_boxes['BI_Task4A_2']), get_left(node_boxes['BI_End_4A'])],
        'F_BI_to_Join': [
            get_bottom(node_boxes['BI_Task4A_2']),
            (1170, 1400),
            (3140, 1400),
            get_bottom(node_boxes['BP_GW2_Join'])
        ],

        # BI Sub 4B
        'F_BI_4B_1': [get_right(node_boxes['BI_Start_4B']), get_left(node_boxes['BI_Task4B_1'])],
        'F_BI_4B_2': [get_right(node_boxes['BI_Task4B_1']), get_left(node_boxes['BI_GW5_Irisan'])],
        'F_BI_4B_No': [
            get_bottom(node_boxes['BI_GW5_Irisan']),
            get_top(node_boxes['BI_End_NonKohort'])
        ],
        'F_BI_4B_Ya': [get_right(node_boxes['BI_GW5_Irisan']), get_left(node_boxes['BI_SP_KPI'])],
        'F_BI_4B_End': [get_right(node_boxes['BI_SP_KPI']), get_left(node_boxes['BI_End_4B'])],

        # KPI inside sub-process
        'F_kpi_s': [get_right(node_boxes['KPI_s']), get_left(node_boxes['KPI_t1'])],
        'F_kpi_1': [get_right(node_boxes['KPI_t1']), get_left(node_boxes['KPI_t2'])],
        'F_kpi_2': [get_right(node_boxes['KPI_t2']), get_left(node_boxes['KPI_t3'])],
        'F_kpi_3': [get_right(node_boxes['KPI_t3']), get_left(node_boxes['KPI_t4'])],
        'F_kpi_4': [get_right(node_boxes['KPI_t4']), get_left(node_boxes['KPI_t5'])],
        'F_kpi_e': [get_right(node_boxes['KPI_t5']), get_left(node_boxes['KPI_e'])],

        # Aul
        'F_Aul_Notif_Join': [
            get_right(node_boxes['AUL_Task_Notif']),
            (3420, 200),
            (3420, 200),
            get_left(node_boxes['AUL_Task_TerimaLap'])
        ],
        'F_Aul_Putusan_Join': [
            get_right(node_boxes['AUL_Task2_5']),
            get_left(node_boxes['AUL_Task_TerimaLap'])
        ],

        # Closing flows
        'F_Join_to_Lap': [get_right(node_boxes['BP_GW2_Join']), get_left(node_boxes['BP_Task1_4'])],
        'F_Lap_to_Aul': [
            get_right(node_boxes['BP_Task1_4']),
            (3430, 500),
            (3430, 200),
            get_left(node_boxes['AUL_Task_TerimaLap'])
        ],
        'F_Aul_Review': [get_right(node_boxes['AUL_Task_TerimaLap']), get_left(node_boxes['AUL_Task5_1'])],
        'F_Aul_Eval': [get_right(node_boxes['AUL_Task5_1']), get_left(node_boxes['AUL_Task5_2'])],
        'F_Aul_End': [get_right(node_boxes['AUL_Task5_2']), get_left(node_boxes['AUL_End'])]
    }

    # Add edges
    for fid, pts in waypoints.items():
        edge = ET.SubElement(plane, 'bpmndi:BPMNEdge', {
            'id': f'{fid}_di',
            'bpmnElement': fid
        })
        for pt in pts:
            ET.SubElement(edge, 'di:waypoint', {'x': str(pt[0]), 'y': str(pt[1])})

    return bpmn

if __name__ == '__main__':
    root = build_bpmn()
    xml_str = ET.tostring(root, encoding='utf-8')
    parsed = minidom.parseString(xml_str)
    pretty_xml = parsed.toprettyxml(indent='  ', encoding='utf-8')

    out_dir = os.path.join('DELIVERABLES', 'TATA-KELOLA-RETENSI-KOHORT')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'TATA-KELOLA-RETENSI-KOHORT.bpmn')

    with open(out_path, 'wb') as f:
        f.write(pretty_xml)
    print(f"Generated BPMN successfully at {out_path}")
