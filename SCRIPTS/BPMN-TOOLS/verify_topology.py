# verify_topology.py
import sys

processes = {
    'Pelanggan': {
        'starts': ['Pelanggan_Start'],
        'ends': ['Pelanggan_End_Ditolak', 'Pelanggan_End_BatalBiaya', 'Pelanggan_End_BatalBayar', 'Pelanggan_End_LayananAktif'],
        'edges': [
            ('Pelanggan_Start', 'Pelanggan_Task_Ajukan'),
            ('Pelanggan_Task_Ajukan', 'Pelanggan_GW_StatusPermohonan'),
            ('Pelanggan_GW_StatusPermohonan', 'Pelanggan_Task_LengkapiDokumen'),
            ('Pelanggan_Task_LengkapiDokumen', 'Pelanggan_GW_StatusPermohonan'),
            ('Pelanggan_GW_StatusPermohonan', 'Pelanggan_Task_TerimaPenolakan'),
            ('Pelanggan_Task_TerimaPenolakan', 'Pelanggan_End_Ditolak'),
            ('Pelanggan_GW_StatusPermohonan', 'Pelanggan_Task_TinjauBiaya'),
            ('Pelanggan_Task_TinjauBiaya', 'Pelanggan_GW_SetujuBiaya'),
            ('Pelanggan_GW_SetujuBiaya', 'Pelanggan_End_BatalBiaya'),
            ('Pelanggan_GW_SetujuBiaya', 'Pelanggan_GW_MenujuBayar'),
            ('Pelanggan_GW_StatusPermohonan', 'Pelanggan_GW_MenujuBayar'),
            ('Pelanggan_GW_MenujuBayar', 'Pelanggan_Task_TerimaInvoice'),
            ('Pelanggan_Task_TerimaInvoice', 'Pelanggan_GW_MergeBayar'),
            ('Pelanggan_GW_MergeBayar', 'Pelanggan_Task_Bayar'),
            ('Pelanggan_Task_Bayar', 'Pelanggan_GW_StatusBayar'),
            ('Pelanggan_GW_StatusBayar', 'Pelanggan_GW_MergeBayar'),
            ('Pelanggan_GW_StatusBayar', 'Pelanggan_End_BatalBayar'),
            ('Pelanggan_GW_StatusBayar', 'Pelanggan_Task_KonfirmasiJadwal'),
            ('Pelanggan_Task_KonfirmasiJadwal', 'Pelanggan_Task_DampingiInstalasi'),
            ('Pelanggan_Task_DampingiInstalasi', 'Pelanggan_Task_TerimaAktivasi'),
            ('Pelanggan_Task_TerimaAktivasi', 'Pelanggan_End_LayananAktif')
        ]
    },
    'Teknisi': {
        'starts': ['Teknisi_Start'],
        'ends': ['Teknisi_End_Survei', 'Teknisi_End_InstalasiSukses', 'Teknisi_End_InstalasiGagal'],
        'edges': [
            ('Teknisi_Start', 'Teknisi_GW_JenisTugas'),
            ('Teknisi_GW_JenisTugas', 'Teknisi_Task_Survei'),
            ('Teknisi_Task_Survei', 'Teknisi_Task_KirimSurvei'),
            ('Teknisi_Task_KirimSurvei', 'Teknisi_End_Survei'),
            ('Teknisi_GW_JenisTugas', 'Teknisi_Task_Instalasi'),
            ('Teknisi_Task_Instalasi', 'Teknisi_Task_CekFisik'),
            ('Teknisi_Task_CekFisik', 'Teknisi_Task_UjiKonektivitas'),
            ('Teknisi_Task_UjiKonektivitas', 'Teknisi_GW_HasilInstalasi'),
            ('Teknisi_GW_HasilInstalasi', 'Teknisi_Task_KirimBeritaAcara'),
            ('Teknisi_Task_KirimBeritaAcara', 'Teknisi_End_InstalasiSukses'),
            ('Teknisi_GW_HasilInstalasi', 'Teknisi_Task_LaporanKendala'),
            ('Teknisi_Task_LaporanKendala', 'Teknisi_Task_KirimKendala'),
            ('Teknisi_Task_KirimKendala', 'Teknisi_End_InstalasiGagal')
        ]
    },
    'PaymentGateway': {
        'starts': ['PG_Start'],
        'ends': ['PG_End_Sukses', 'PG_End_Gagal', 'PG_End_Timeout'],
        'edges': [
            ('PG_Start', 'PG_Task_ProsesTransaksi'),
            ('PG_Task_ProsesTransaksi', 'PG_GW_HasilTransaksi'),
            ('PG_GW_HasilTransaksi', 'PG_Task_KirimSukses'),
            ('PG_Task_KirimSukses', 'PG_End_Sukses'),
            ('PG_GW_HasilTransaksi', 'PG_Task_KirimGagal'),
            ('PG_Task_KirimGagal', 'PG_End_Gagal'),
            ('PG_GW_HasilTransaksi', 'PG_Task_KirimTimeout'),
            ('PG_Task_KirimTimeout', 'PG_End_Timeout')
        ]
    },
    'ISP': {
        'starts': ['ISP_Start'],
        'ends': [
            'CS_End_DitolakJaringan', 'CS_End_BatalSurvei', 'CS_End_BatalBiaya',
            'CS_End_BatalTimeout', 'CS_End_BatalRetry', 'CS_End_BatalInstalasi',
            'CS_End_BatalJaringan', 'ISP_End_OrderCompleted'
        ],
        'edges': [
            ('ISP_Start', 'Sales_Task_CatatData'),
            ('Sales_Task_CatatData', 'CS_GW_MergeDokumen'),
            ('CS_GW_MergeDokumen', 'CS_Task_ValidasiDokumen'),
            ('CS_Task_ValidasiDokumen', 'CS_GW_DokumenLengkap'),
            ('CS_GW_DokumenLengkap', 'CS_Task_MintaDokumen'),
            ('CS_Task_MintaDokumen', 'CS_Task_TerimaDokumenSusulan'),
            ('CS_Task_TerimaDokumenSusulan', 'CS_GW_MergeDokumen'),
            ('CS_GW_DokumenLengkap', 'NP_Task_PeriksaJaringan'),
            ('NP_Task_PeriksaJaringan', 'NP_GW_HasilJaringan'),
            ('NP_GW_HasilJaringan', 'CS_Task_NotifDitolak'),
            ('CS_Task_NotifDitolak', 'CS_End_DitolakJaringan'),
            ('NP_GW_HasilJaringan', 'Finance_GW_MergeReady'),
            ('NP_GW_HasilJaringan', 'IC_Task_JadwalSurvei'),
            ('IC_Task_JadwalSurvei', 'NP_Task_PeriksaSurvei'),
            ('NP_Task_PeriksaSurvei', 'NP_GW_KelayakanSurvei'),
            ('NP_GW_KelayakanSurvei', 'CS_Task_NotifSurveiGagal'),
            ('CS_Task_NotifSurveiGagal', 'CS_End_BatalSurvei'),
            ('NP_GW_KelayakanSurvei', 'Finance_GW_MergeReady'),
            ('NP_GW_KelayakanSurvei', 'NP_Task_EstimasiBiaya'),
            ('NP_Task_EstimasiBiaya', 'Sales_Task_KirimEstimasi'),
            ('Sales_Task_KirimEstimasi', 'Sales_Task_TerimaKeputusanBiaya'),
            ('Sales_Task_TerimaKeputusanBiaya', 'Sales_GW_SetujuBiaya'),
            ('Sales_GW_SetujuBiaya', 'CS_Task_NotifBatalBiaya'),
            ('CS_Task_NotifBatalBiaya', 'CS_End_BatalBiaya'),
            ('Sales_GW_SetujuBiaya', 'Finance_GW_MergeReady'),
            ('Finance_GW_MergeReady', 'Finance_Task_BuatInvoice'),
            ('Finance_Task_BuatInvoice', 'Finance_Task_KirimInvoice'),
            ('Finance_Task_KirimInvoice', 'Finance_GW_MergeBayar'),
            ('Finance_GW_MergeBayar', 'Finance_Task_TungguBayar'),
            ('Finance_Task_TungguBayar', 'Finance_GW_StatusBayar'),
            ('Finance_Task_TungguBayar', 'CS_Task_BatalTimeout'),
            ('CS_Task_BatalTimeout', 'CS_End_BatalTimeout'),
            ('Finance_GW_StatusBayar', 'Finance_Task_VerifikasiSukses'),
            ('Finance_GW_StatusBayar', 'Finance_Task_HitungRetry'),
            ('Finance_Task_HitungRetry', 'Finance_GW_CekRetry'),
            ('Finance_GW_CekRetry', 'CS_Task_NotifRetryBayar'),
            ('CS_Task_NotifRetryBayar', 'Finance_GW_MergeBayar'),
            ('Finance_GW_CekRetry', 'CS_Task_BatalRetry'),
            ('CS_Task_BatalRetry', 'CS_End_BatalRetry'),
            ('Finance_Task_VerifikasiSukses', 'ISP_Fork_Persiapan'),
            ('ISP_Fork_Persiapan', 'WH_Task_CekPerangkat'),
            ('WH_Task_CekPerangkat', 'WH_GW_PerangkatAda'),
            ('WH_GW_PerangkatAda', 'WH_GW_MergeSiap'),
            ('WH_GW_PerangkatAda', 'WH_Task_MintaPengadaan'),
            ('WH_Task_MintaPengadaan', 'WH_Task_TerimaPasokan'),
            ('WH_Task_TerimaPasokan', 'WH_GW_MergeSiap'),
            ('WH_GW_MergeSiap', 'WH_Task_SiapkanPerangkat'),
            ('WH_Task_SiapkanPerangkat', 'ISP_Join_Persiapan'),
            ('ISP_Fork_Persiapan', 'IC_Task_AturJadwal'),
            ('IC_Task_AturJadwal', 'IC_Task_TugaskanTeknisi'),
            ('IC_Task_TugaskanTeknisi', 'ISP_Join_Persiapan'),
            ('ISP_Join_Persiapan', 'IC_GW_MergeInstalasi'),
            ('IC_GW_MergeInstalasi', 'IC_Task_MonitorInstalasi'),
            ('IC_Task_MonitorInstalasi', 'IC_Task_TerimaLaporanTeknisi'),
            ('IC_Task_TerimaLaporanTeknisi', 'IC_GW_EvaluasiHasilInstalasi'),
            ('IC_GW_EvaluasiHasilInstalasi', 'IC_Task_EvaluasiKendala'),
            ('IC_Task_EvaluasiKendala', 'IC_GW_KeputusanKunjungan'),
            ('IC_GW_KeputusanKunjungan', 'IC_Task_JadwalkanUlang'),
            ('IC_Task_JadwalkanUlang', 'IC_GW_MergeInstalasi'),
            ('IC_GW_KeputusanKunjungan', 'CS_Task_BatalInstalasi'),
            ('CS_Task_BatalInstalasi', 'CS_End_BatalInstalasi'),
            ('IC_GW_EvaluasiHasilInstalasi', 'NOC_GW_MergeAktivasi'),
            ('NOC_GW_MergeAktivasi', 'NOC_Task_TerimaLaporan'),
            ('NOC_Task_TerimaLaporan', 'NOC_Task_Konfigurasi'),
            ('NOC_Task_Konfigurasi', 'NOC_Task_UjiKonektivitas'),
            ('NOC_Task_UjiKonektivitas', 'NOC_GW_HasilUji'),
            ('NOC_GW_HasilUji', 'NOC_Task_AktifkanLayanan'),
            ('NOC_GW_HasilUji', 'NOC_Task_Troubleshoot'),
            ('NOC_Task_Troubleshoot', 'NOC_GW_HasilTroubleshoot'),
            ('NOC_GW_HasilTroubleshoot', 'NOC_GW_MergeAktivasi'),
            ('NOC_GW_HasilTroubleshoot', 'NOC_Task_EskalasiNetPlan'),
            ('NOC_Task_EskalasiNetPlan', 'NP_Task_InvestigasiLanjut'),
            ('NP_Task_InvestigasiLanjut', 'NP_GW_SolusiDitemukan'),
            ('NP_GW_SolusiDitemukan', 'NP_Task_KirimSolusi'),
            ('NP_Task_KirimSolusi', 'NOC_GW_MergeAktivasi'),
            ('NP_GW_SolusiDitemukan', 'CS_Task_BatalJaringan'),
            ('CS_Task_BatalJaringan', 'CS_End_BatalJaringan'),
            ('NOC_Task_AktifkanLayanan', 'CS_Task_UpdateStatusCRM'),
            ('CS_Task_UpdateStatusCRM', 'CS_Task_KirimNotifAktivasi'),
            ('CS_Task_KirimNotifAktivasi', 'Finance_Task_UpdateTransaksi'),
            ('Finance_Task_UpdateTransaksi', 'ISP_End_OrderCompleted')
        ]
    }
}

for name, p in processes.items():
    print(f"=== AUDIT PROSES: {name} ===")
    nodes = set()
    for u, v in p['edges']:
        nodes.add(u)
        nodes.add(v)

    reachable_from_start = set(p['starts'])
    queue = list(p['starts'])
    while queue:
        curr = queue.pop(0)
        for u, v in p['edges']:
            if u == curr and v not in reachable_from_start:
                reachable_from_start.add(v)
                queue.append(v)

    unreachable = nodes - reachable_from_start
    print(f"  Total nodes: {len(nodes)}")
    print(f"  Unreachable from start: {len(unreachable)} {list(unreachable)}")

    can_reach_end = set(p['ends'])
    queue = list(p['ends'])
    rev_edges = [(v, u) for u, v in p['edges']]
    while queue:
        curr = queue.pop(0)
        for u, v in rev_edges:
            if u == curr and v not in can_reach_end:
                can_reach_end.add(v)
                queue.append(v)

    cannot_reach_end = nodes - can_reach_end
    print(f"  Cannot reach any end: {len(cannot_reach_end)} {list(cannot_reach_end)}")
    if not unreachable and not cannot_reach_end:
        print(f"  STATUS: 100% PERFECT REACHABILITY AND NO DEADLOCKS!\n")
