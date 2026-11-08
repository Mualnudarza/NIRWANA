# generate_perfect_o2a_bpmn.py
# Comprehensive BPMN 2.0 Generator & Simulator Validator for O2A Layanan Internet ISP
# Output: DELIVERABLES/TEMPORARY/PROSES-O2A-LAYANAN-INTERNET.bpmn

import xml.etree.ElementTree as ET
from xml.dom import minidom
import os

TOTAL_WIDTH = 9800

shapes = {}
edges = {}

def rect_center(box):
    return (box[0] + box[2] // 2, box[1] + box[3] // 2)

def top_center(box):
    return (box[0] + box[2] // 2, box[1])

def bottom_center(box):
    return (box[0] + box[2] // 2, box[1] + box[3])

def left_center(box):
    return (box[0], box[1] + box[3] // 2)

def right_center(box):
    return (box[0] + box[2], box[1] + box[3] // 2)

def overlap(b1, b2, margin=0):
    x1, y1, w1, h1 = b1
    x2, y2, w2, h2 = b2
    return not (x1 + w1 + margin <= x2 or
                x2 + w2 + margin <= x1 or
                y1 + h1 + margin <= y2 or
                y2 + h2 + margin <= y1)

# ==================== 1. DEFINISI SHAPES (BOUNDS & LABELS) ====================

# Pools & Lanes
shapes['Participant_Pelanggan'] = {'box': (60, 40, TOTAL_WIDTH, 180), 'is_part': True}
shapes['Participant_ISP']       = {'box': (60, 280, TOTAL_WIDTH, 1140), 'is_part': True}
shapes['Lane_Sales']            = {'box': (90, 280, TOTAL_WIDTH - 30, 160), 'is_lane': True}
shapes['Lane_CS']               = {'box': (90, 440, TOTAL_WIDTH - 30, 160), 'is_lane': True}
shapes['Lane_Finance']          = {'box': (90, 600, TOTAL_WIDTH - 30, 160), 'is_lane': True}
shapes['Lane_NetPlan']          = {'box': (90, 760, TOTAL_WIDTH - 30, 160), 'is_lane': True}
shapes['Lane_Warehouse']        = {'box': (90, 920, TOTAL_WIDTH - 30, 160), 'is_lane': True}
shapes['Lane_InstallCoord']     = {'box': (90, 1080, TOTAL_WIDTH - 30, 160), 'is_lane': True}
shapes['Lane_NOC']              = {'box': (90, 1240, TOTAL_WIDTH - 30, 180), 'is_lane': True}
shapes['Participant_PG']        = {'box': (60, 1480, TOTAL_WIDTH, 200), 'is_part': True}
shapes['Participant_Teknisi']   = {'box': (60, 1720, TOTAL_WIDTH, 240), 'is_part': True}

# POOL 1: PELANGGAN (Y Center = 130)
shapes['Pelanggan_Start']               = {'box': (180, 112, 36, 36), 'label': (140, 155, 120, 27)}
shapes['Pelanggan_Task_Ajukan']         = {'box': (260, 95, 150, 70)}
shapes['Pelanggan_GW_StatusPermohonan'] = {'box': (480, 105, 50, 50), 'label': (445, 65, 120, 27)}
shapes['Pelanggan_Task_LengkapiDokumen']= {'box': (600, 95, 150, 70)}
shapes['Pelanggan_Task_TerimaPenolakan']= {'box': (1260, 95, 150, 70)}
shapes['Pelanggan_End_Ditolak']         = {'box': (1450, 112, 36, 36), 'label': (1410, 155, 120, 27)}
shapes['Pelanggan_Task_TinjauBiaya']    = {'box': (2470, 95, 150, 70)}
shapes['Pelanggan_GW_SetujuBiaya']      = {'box': (2680, 105, 50, 50), 'label': (2645, 65, 120, 27)}
shapes['Pelanggan_End_BatalBiaya']      = {'box': (2850, 112, 36, 36), 'label': (2810, 155, 120, 27)}
shapes['Pelanggan_GW_MenujuBayar']      = {'box': (3000, 105, 50, 50), 'label': (2965, 65, 120, 27)}
shapes['Pelanggan_Task_TerimaInvoice']  = {'box': (3430, 95, 150, 70)}
shapes['Pelanggan_GW_MergeBayar']       = {'box': (3620, 105, 50, 50), 'label': (3585, 65, 120, 27)}
shapes['Pelanggan_Task_Bayar']          = {'box': (3710, 95, 150, 70)}
shapes['Pelanggan_GW_StatusBayar']      = {'box': (3910, 105, 50, 50), 'label': (3875, 65, 120, 27)}
shapes['Pelanggan_End_BatalBayar']      = {'box': (4050, 112, 36, 36), 'label': (4010, 155, 120, 27)}
shapes['Pelanggan_Task_KonfirmasiJadwal']= {'box': (4780, 95, 150, 70)}
shapes['Pelanggan_Task_DampingiInstalasi']= {'box': (5650, 95, 150, 70)}
shapes['Pelanggan_Task_TerimaAktivasi'] = {'box': (8840, 95, 150, 70)}
shapes['Pelanggan_End_LayananAktif']    = {'box': (9050, 112, 36, 36), 'label': (9010, 155, 120, 27)}

# POOL 2: ISP (INTERNAL BUSINESS PROCESS)
# FASE A: Pengajuan & Validasi
shapes['ISP_Start']                   = {'box': (312, 342, 36, 36), 'label': (270, 385, 120, 27)}
shapes['Sales_Task_CatatData']        = {'box': (390, 325, 150, 70)}
shapes['CS_GW_MergeDokumen']          = {'box': (590, 495, 50, 50), 'label': (555, 455, 120, 27)}
shapes['CS_Task_ValidasiDokumen']     = {'box': (680, 485, 140, 70)}
shapes['CS_GW_DokumenLengkap']        = {'box': (860, 495, 50, 50), 'label': (825, 455, 120, 27)}
shapes['CS_Task_MintaDokumen']        = {'box': (950, 485, 150, 70)}
shapes['CS_Task_TerimaDokumenSusulan']= {'box': (1140, 485, 140, 70)}
shapes['NP_Task_PeriksaJaringan']     = {'box': (950, 805, 150, 70)}
shapes['NP_GW_HasilJaringan']         = {'box': (1140, 815, 50, 50), 'label': (1105, 775, 120, 27)}
shapes['CS_Task_NotifDitolak']        = {'box': (1320, 485, 140, 70)}
shapes['CS_End_DitolakJaringan']      = {'box': (1530, 502, 36, 36), 'label': (1490, 545, 120, 27)}

# FASE B: Survei & Persetujuan Teknis
shapes['IC_Task_JadwalSurvei']        = {'box': (1520, 1125, 150, 70)}
shapes['NP_Task_PeriksaSurvei']       = {'box': (1950, 805, 160, 70)}
shapes['NP_GW_KelayakanSurvei']       = {'box': (2160, 815, 50, 50), 'label': (2125, 775, 120, 27)}
shapes['CS_Task_NotifSurveiGagal']    = {'box': (2260, 485, 150, 70)}
shapes['CS_End_BatalSurvei']          = {'box': (2450, 502, 36, 36), 'label': (2410, 545, 120, 27)}
shapes['NP_Task_EstimasiBiaya']       = {'box': (2260, 805, 160, 70)}
shapes['Sales_Task_KirimEstimasi']    = {'box': (2470, 325, 160, 70)}
shapes['Sales_Task_TerimaKeputusanBiaya'] = {'box': (2680, 325, 150, 70)}
shapes['Sales_GW_SetujuBiaya']        = {'box': (2870, 335, 50, 50), 'label': (2835, 295, 120, 27)}
shapes['CS_Task_NotifBatalBiaya']     = {'box': (2960, 485, 150, 70)}
shapes['CS_End_BatalBiaya']           = {'box': (3150, 502, 36, 36), 'label': (3110, 545, 120, 27)}

# FASE C: Pembayaran
shapes['Finance_GW_MergeReady']       = {'box': (3150, 655, 50, 50), 'label': (3115, 615, 120, 27)}
shapes['Finance_Task_BuatInvoice']    = {'box': (3240, 645, 150, 70)}
shapes['Finance_Task_KirimInvoice']   = {'box': (3430, 645, 150, 70)}
shapes['Finance_GW_MergeBayar']       = {'box': (3620, 655, 50, 50), 'label': (3585, 615, 120, 27)}
shapes['Finance_Task_TungguBayar']    = {'box': (3710, 645, 150, 70)}
shapes['Finance_Boundary_Timeout']    = {'box': (3767, 627, 36, 36), 'label': (3725, 610, 120, 14)}
shapes['Finance_GW_StatusBayar']      = {'box': (3910, 655, 50, 50), 'label': (3875, 615, 120, 27)}
shapes['Finance_Task_VerifikasiSukses'] = {'box': (4010, 645, 150, 70)}
shapes['Finance_Task_HitungRetry']    = {'box': (4010, 725, 150, 60)}
shapes['Finance_GW_CekRetry']         = {'box': (4200, 730, 50, 50), 'label': (4165, 690, 120, 27)}
shapes['CS_Task_BatalTimeout']        = {'box': (3910, 485, 150, 70)}
shapes['CS_End_BatalTimeout']         = {'box': (4100, 502, 36, 36), 'label': (4060, 545, 110, 27)}
shapes['CS_Task_NotifRetryBayar']     = {'box': (4240, 485, 150, 70)}
shapes['CS_Task_BatalRetry']          = {'box': (4430, 485, 150, 70)}
shapes['CS_End_BatalRetry']           = {'box': (4620, 502, 36, 36), 'label': (4580, 545, 120, 27)}

# FASE D: Persiapan Instalasi Paralel
shapes['ISP_Fork_Persiapan']          = {'box': (4480, 655, 50, 50), 'label': (4445, 615, 120, 27)}
shapes['WH_Task_CekPerangkat']        = {'box': (4590, 965, 150, 70)}
shapes['WH_GW_PerangkatAda']          = {'box': (4780, 975, 50, 50), 'label': (4745, 935, 120, 27)}
shapes['WH_Task_MintaPengadaan']      = {'box': (4870, 965, 150, 70)}
shapes['WH_Task_TerimaPasokan']       = {'box': (5060, 965, 150, 70)}
shapes['WH_GW_MergeSiap']             = {'box': (5250, 975, 50, 50), 'label': (5215, 935, 120, 27)}
shapes['WH_Task_SiapkanPerangkat']    = {'box': (5340, 965, 150, 70)}
shapes['IC_Task_AturJadwal']          = {'box': (4590, 1125, 150, 70)}
shapes['IC_Task_TugaskanTeknisi']     = {'box': (4780, 1125, 150, 70)}
shapes['ISP_Join_Persiapan']          = {'box': (5530, 1135, 50, 50), 'label': (5495, 1095, 120, 27)}

# FASE E: Instalasi Lapangan
shapes['IC_GW_MergeInstalasi']        = {'box': (5620, 1135, 50, 50), 'label': (5585, 1095, 120, 27)}
shapes['IC_Task_MonitorInstalasi']    = {'box': (5710, 1125, 140, 70)}
shapes['IC_Task_TerimaLaporanTeknisi']= {'box': (6400, 1125, 150, 70)}
shapes['IC_GW_EvaluasiHasilInstalasi']= {'box': (6590, 1135, 50, 50), 'label': (6555, 1095, 120, 27)}
shapes['IC_Task_EvaluasiKendala']     = {'box': (6680, 1125, 150, 70)}
shapes['IC_GW_KeputusanKunjungan']    = {'box': (6870, 1135, 50, 50), 'label': (6835, 1095, 120, 27)}
shapes['IC_Task_JadwalkanUlang']      = {'box': (6960, 1125, 150, 70)}
shapes['CS_Task_BatalInstalasi']      = {'box': (6950, 485, 160, 70)}
shapes['CS_End_BatalInstalasi']       = {'box': (7150, 502, 36, 36), 'label': (7110, 545, 120, 27)}

# FASE F: Provisioning & Aktivasi
shapes['NOC_GW_MergeAktivasi']        = {'box': (7050, 1295, 50, 50), 'label': (7015, 1255, 120, 27)}
shapes['NOC_Task_TerimaLaporan']      = {'box': (7140, 1285, 150, 70)}
shapes['NOC_Task_Konfigurasi']        = {'box': (7330, 1285, 160, 70)}
shapes['NOC_Task_UjiKonektivitas']    = {'box': (7530, 1285, 160, 70)}
shapes['NOC_GW_HasilUji']             = {'box': (7730, 1295, 50, 50), 'label': (7695, 1255, 120, 27)}
shapes['NOC_Task_AktifkanLayanan']    = {'box': (7820, 1285, 150, 70)}
shapes['NOC_Task_Troubleshoot']       = {'box': (7820, 1365, 150, 60)}
shapes['NOC_GW_HasilTroubleshoot']    = {'box': (8010, 1370, 50, 50), 'label': (7975, 1330, 120, 27)}
shapes['NOC_Task_EskalasiNetPlan']    = {'box': (8100, 1365, 150, 60)}
shapes['NP_Task_InvestigasiLanjut']   = {'box': (8100, 805, 150, 70)}
shapes['NP_GW_SolusiDitemukan']       = {'box': (8290, 815, 50, 50), 'label': (8255, 775, 120, 27)}
shapes['NP_Task_KirimSolusi']         = {'box': (8380, 805, 150, 70)}
shapes['CS_Task_BatalJaringan']       = {'box': (8380, 485, 150, 70)}
shapes['CS_End_BatalJaringan']        = {'box': (8570, 502, 36, 36), 'label': (8530, 545, 120, 27)}

# FASE G: Penutupan Pesanan
shapes['CS_Task_UpdateStatusCRM']     = {'box': (8650, 485, 150, 70)}
shapes['CS_Task_KirimNotifAktivasi']  = {'box': (8840, 485, 150, 70)}
shapes['Finance_Task_UpdateTransaksi']= {'box': (9030, 645, 160, 70)}
shapes['ISP_End_OrderCompleted']      = {'box': (9230, 662, 36, 36), 'label': (9190, 705, 120, 27)}

# POOL 3: PAYMENT GATEWAY (Y Center = 1580)
shapes['PG_Start']                    = {'box': (3637, 1562, 36, 36), 'label': (3595, 1605, 120, 27)}
shapes['PG_Task_ProsesTransaksi']     = {'box': (3720, 1545, 150, 70)}
shapes['PG_GW_HasilTransaksi']        = {'box': (3910, 1555, 50, 50), 'label': (3875, 1515, 120, 27)}
shapes['PG_Task_KirimSukses']         = {'box': (4010, 1510, 140, 60)}
shapes['PG_End_Sukses']               = {'box': (4190, 1522, 36, 36), 'label': (4150, 1485, 120, 27)}
shapes['PG_Task_KirimGagal']          = {'box': (4010, 1600, 140, 60)}
shapes['PG_End_Gagal']                = {'box': (4190, 1612, 36, 36), 'label': (4150, 1655, 120, 27)}
shapes['PG_Task_KirimTimeout']        = {'box': (4270, 1510, 140, 60)}
shapes['PG_End_Timeout']              = {'box': (4450, 1522, 36, 36), 'label': (4410, 1485, 120, 27)}

# POOL 4: TIM LAPANGAN / TEKNISI (Y Center = 1840)
shapes['Teknisi_Start']               = {'box': (1520, 1822, 36, 36), 'label': (1475, 1865, 125, 27)}
shapes['Teknisi_GW_JenisTugas']       = {'box': (1600, 1815, 50, 50), 'label': (1565, 1775, 120, 27)}
shapes['Teknisi_Task_Survei']         = {'box': (1700, 1755, 150, 70)}
shapes['Teknisi_Task_KirimSurvei']    = {'box': (1890, 1755, 150, 70)}
shapes['Teknisi_End_Survei']          = {'box': (2080, 1772, 36, 36), 'label': (2045, 1815, 110, 27)}

shapes['Teknisi_Task_Instalasi']      = {'box': (5620, 1855, 150, 70)}
shapes['Teknisi_Task_CekFisik']       = {'box': (5810, 1855, 150, 70)}
shapes['Teknisi_Task_UjiKonektivitas']= {'box': (6000, 1855, 150, 70)}
shapes['Teknisi_GW_HasilInstalasi']   = {'box': (6190, 1865, 50, 50), 'label': (6155, 1825, 120, 27)}
shapes['Teknisi_Task_KirimBeritaAcara']={'box': (6280, 1775, 150, 65)}
shapes['Teknisi_End_InstalasiSukses'] = {'box': (6470, 1790, 36, 36), 'label': (6430, 1750, 120, 27)}
shapes['Teknisi_Task_LaporanKendala'] = {'box': (6280, 1870, 150, 60)}
shapes['Teknisi_Task_KirimKendala']   = {'box': (6470, 1870, 140, 60)}
shapes['Teknisi_End_InstalasiGagal']  = {'box': (6650, 1882, 36, 36), 'label': (6610, 1925, 120, 27)}

# ==================== 2. DEFINISI EDGES & WAYPOINTS ====================

def add_edge(eid, u, v, wps, name=None, label_pt=None):
    edges[eid] = {
        'source': u,
        'target': v,
        'waypoints': wps,
        'name': name,
        'label': label_pt
    }

# POOL 1: PELANGGAN FLOWS
add_edge('Flow_Pel_1', 'Pelanggan_Start', 'Pelanggan_Task_Ajukan',
         [right_center(shapes['Pelanggan_Start']['box']), left_center(shapes['Pelanggan_Task_Ajukan']['box'])])
add_edge('Flow_Pel_2', 'Pelanggan_Task_Ajukan', 'Pelanggan_GW_StatusPermohonan',
         [right_center(shapes['Pelanggan_Task_Ajukan']['box']), left_center(shapes['Pelanggan_GW_StatusPermohonan']['box'])])
add_edge('Flow_Pel_3_Dokumen', 'Pelanggan_GW_StatusPermohonan', 'Pelanggan_Task_LengkapiDokumen',
         [right_center(shapes['Pelanggan_GW_StatusPermohonan']['box']), left_center(shapes['Pelanggan_Task_LengkapiDokumen']['box'])],
         name="Dokumen Kurang", label_pt=(525, 110, 80, 14))
# Loop Dokumen: dari Task Lengkapi kembali ke GW Status Permohonan
add_edge('Flow_Pel_3_LoopDokumen', 'Pelanggan_Task_LengkapiDokumen', 'Pelanggan_GW_StatusPermohonan',
         [(675, 165), (675, 190), (505, 190), (505, 155)])
add_edge('Flow_Pel_3_Tolak', 'Pelanggan_GW_StatusPermohonan', 'Pelanggan_Task_TerimaPenolakan',
         [(505, 105), (505, 70), (1335, 70), (1335, 95)],
         name="Ditolak", label_pt=(520, 55, 45, 14))
add_edge('Flow_Pel_4_EndTolak', 'Pelanggan_Task_TerimaPenolakan', 'Pelanggan_End_Ditolak',
         [right_center(shapes['Pelanggan_Task_TerimaPenolakan']['box']), left_center(shapes['Pelanggan_End_Ditolak']['box'])])
add_edge('Flow_Pel_3_Biaya', 'Pelanggan_GW_StatusPermohonan', 'Pelanggan_Task_TinjauBiaya',
         [(505, 155), (505, 200), (2545, 200), (2545, 165)],
         name="Biaya Tambahan", label_pt=(515, 175, 90, 14))
add_edge('Flow_Pel_5_Biaya', 'Pelanggan_Task_TinjauBiaya', 'Pelanggan_GW_SetujuBiaya',
         [right_center(shapes['Pelanggan_Task_TinjauBiaya']['box']), left_center(shapes['Pelanggan_GW_SetujuBiaya']['box'])])
add_edge('Flow_Pel_6_BatalBiaya', 'Pelanggan_GW_SetujuBiaya', 'Pelanggan_End_BatalBiaya',
         [right_center(shapes['Pelanggan_GW_SetujuBiaya']['box']), left_center(shapes['Pelanggan_End_BatalBiaya']['box'])],
         name="Tolak", label_pt=(2740, 110, 40, 14))
add_edge('Flow_Pel_6_SetujuBiaya', 'Pelanggan_GW_SetujuBiaya', 'Pelanggan_GW_MenujuBayar',
         [(2705, 105), (2705, 70), (3025, 70), (3025, 105)],
         name="Setuju", label_pt=(2715, 55, 45, 14))
add_edge('Flow_Pel_3_Lanjut', 'Pelanggan_GW_StatusPermohonan', 'Pelanggan_GW_MenujuBayar',
         [(505, 105), (505, 60), (3025, 60), (3025, 105)],
         name="Lolos", label_pt=(540, 45, 40, 14))
add_edge('Flow_Pel_7_Invoice', 'Pelanggan_GW_MenujuBayar', 'Pelanggan_Task_TerimaInvoice',
         [right_center(shapes['Pelanggan_GW_MenujuBayar']['box']), left_center(shapes['Pelanggan_Task_TerimaInvoice']['box'])])
add_edge('Flow_Pel_8_MergeBayar', 'Pelanggan_Task_TerimaInvoice', 'Pelanggan_GW_MergeBayar',
         [right_center(shapes['Pelanggan_Task_TerimaInvoice']['box']), left_center(shapes['Pelanggan_GW_MergeBayar']['box'])])
add_edge('Flow_Pel_9_Bayar', 'Pelanggan_GW_MergeBayar', 'Pelanggan_Task_Bayar',
         [right_center(shapes['Pelanggan_GW_MergeBayar']['box']), left_center(shapes['Pelanggan_Task_Bayar']['box'])])
add_edge('Flow_Pel_10_StatusBayar', 'Pelanggan_Task_Bayar', 'Pelanggan_GW_StatusBayar',
         [right_center(shapes['Pelanggan_Task_Bayar']['box']), left_center(shapes['Pelanggan_GW_StatusBayar']['box'])])
add_edge('Flow_Pel_11_RetryBayar', 'Pelanggan_GW_StatusBayar', 'Pelanggan_GW_MergeBayar',
         [(3935, 155), (3935, 190), (3645, 190), (3645, 155)],
         name="Coba Lagi", label_pt=(3770, 195, 60, 14))
add_edge('Flow_Pel_11_BatalBayar', 'Pelanggan_GW_StatusBayar', 'Pelanggan_End_BatalBayar',
         [(3935, 105), (3935, 70), (4068, 70), (4068, 112)],
         name="Batal / Timeout", label_pt=(3940, 55, 90, 14))
add_edge('Flow_Pel_11_SuksesBayar', 'Pelanggan_GW_StatusBayar', 'Pelanggan_Task_KonfirmasiJadwal',
         [right_center(shapes['Pelanggan_GW_StatusBayar']['box']), left_center(shapes['Pelanggan_Task_KonfirmasiJadwal']['box'])],
         name="Sukses", label_pt=(3965, 110, 45, 14))
add_edge('Flow_Pel_12_Instalasi', 'Pelanggan_Task_KonfirmasiJadwal', 'Pelanggan_Task_DampingiInstalasi',
         [right_center(shapes['Pelanggan_Task_KonfirmasiJadwal']['box']), left_center(shapes['Pelanggan_Task_DampingiInstalasi']['box'])])
add_edge('Flow_Pel_13_Aktivasi', 'Pelanggan_Task_DampingiInstalasi', 'Pelanggan_Task_TerimaAktivasi',
         [right_center(shapes['Pelanggan_Task_DampingiInstalasi']['box']), left_center(shapes['Pelanggan_Task_TerimaAktivasi']['box'])])
add_edge('Flow_Pel_14_End', 'Pelanggan_Task_TerimaAktivasi', 'Pelanggan_End_LayananAktif',
         [right_center(shapes['Pelanggan_Task_TerimaAktivasi']['box']), left_center(shapes['Pelanggan_End_LayananAktif']['box'])])

# POOL 2: ISP FLOWS
# FASE A
add_edge('Flow_ISP_1', 'ISP_Start', 'Sales_Task_CatatData',
         [right_center(shapes['ISP_Start']['box']), left_center(shapes['Sales_Task_CatatData']['box'])])
add_edge('Flow_ISP_2', 'Sales_Task_CatatData', 'CS_GW_MergeDokumen',
         [right_center(shapes['Sales_Task_CatatData']['box']), (565, 360), (565, 520), left_center(shapes['CS_GW_MergeDokumen']['box'])])
add_edge('Flow_ISP_3', 'CS_GW_MergeDokumen', 'CS_Task_ValidasiDokumen',
         [right_center(shapes['CS_GW_MergeDokumen']['box']), left_center(shapes['CS_Task_ValidasiDokumen']['box'])])
add_edge('Flow_ISP_4', 'CS_Task_ValidasiDokumen', 'CS_GW_DokumenLengkap',
         [right_center(shapes['CS_Task_ValidasiDokumen']['box']), left_center(shapes['CS_GW_DokumenLengkap']['box'])])
add_edge('Flow_ISP_5_TidakLengkap', 'CS_GW_DokumenLengkap', 'CS_Task_MintaDokumen',
         [right_center(shapes['CS_GW_DokumenLengkap']['box']), left_center(shapes['CS_Task_MintaDokumen']['box'])],
         name="Tidak Lengkap", label_pt=(895, 500, 80, 14))
add_edge('Flow_ISP_6_TerimaSusulan', 'CS_Task_MintaDokumen', 'CS_Task_TerimaDokumenSusulan',
         [right_center(shapes['CS_Task_MintaDokumen']['box']), left_center(shapes['CS_Task_TerimaDokumenSusulan']['box'])])
add_edge('Flow_ISP_7_LoopDokumen', 'CS_Task_TerimaDokumenSusulan', 'CS_GW_MergeDokumen',
         [(1210, 555), (1210, 580), (615, 580), (615, 545)])
add_edge('Flow_ISP_5_Lengkap', 'CS_GW_DokumenLengkap', 'NP_Task_PeriksaJaringan',
         [(885, 545), (885, 840), left_center(shapes['NP_Task_PeriksaJaringan']['box'])],
         name="Lengkap", label_pt=(895, 670, 50, 14))
add_edge('Flow_ISP_8', 'NP_Task_PeriksaJaringan', 'NP_GW_HasilJaringan',
         [right_center(shapes['NP_Task_PeriksaJaringan']['box']), left_center(shapes['NP_GW_HasilJaringan']['box'])])
add_edge('Flow_ISP_9_NotAvail', 'NP_GW_HasilJaringan', 'CS_Task_NotifDitolak',
         [(1165, 815), (1165, 520), left_center(shapes['CS_Task_NotifDitolak']['box'])],
         name="Not Available", label_pt=(1175, 680, 80, 14))
add_edge('Flow_ISP_10_EndTolak', 'CS_Task_NotifDitolak', 'CS_End_DitolakJaringan',
         [right_center(shapes['CS_Task_NotifDitolak']['box']), left_center(shapes['CS_End_DitolakJaringan']['box'])])
add_edge('Flow_ISP_9_Available', 'NP_GW_HasilJaringan', 'Finance_GW_MergeReady',
         [(1165, 815), (1165, 680), left_center(shapes['Finance_GW_MergeReady']['box'])],
         name="Available", label_pt=(1175, 740, 60, 14))
add_edge('Flow_ISP_9_NeedSurvey', 'NP_GW_HasilJaringan', 'IC_Task_JadwalSurvei',
         [(1165, 865), (1165, 1160), left_center(shapes['IC_Task_JadwalSurvei']['box'])],
         name="Need Survey", label_pt=(1175, 1010, 75, 14))

# FASE B
add_edge('Flow_ISP_11_Survei', 'IC_Task_JadwalSurvei', 'NP_Task_PeriksaSurvei',
         [right_center(shapes['IC_Task_JadwalSurvei']['box']), (1800, 1160), (1800, 840), left_center(shapes['NP_Task_PeriksaSurvei']['box'])])
add_edge('Flow_ISP_12_EvaluasiSurvei', 'NP_Task_PeriksaSurvei', 'NP_GW_KelayakanSurvei',
         [right_center(shapes['NP_Task_PeriksaSurvei']['box']), left_center(shapes['NP_GW_KelayakanSurvei']['box'])])
add_edge('Flow_ISP_13_TidakLayak', 'NP_GW_KelayakanSurvei', 'CS_Task_NotifSurveiGagal',
         [(2185, 815), (2185, 520), left_center(shapes['CS_Task_NotifSurveiGagal']['box'])],
         name="Tidak Layak", label_pt=(2195, 680, 70, 14))
add_edge('Flow_ISP_14_EndBatalSurvei', 'CS_Task_NotifSurveiGagal', 'CS_End_BatalSurvei',
         [right_center(shapes['CS_Task_NotifSurveiGagal']['box']), left_center(shapes['CS_End_BatalSurvei']['box'])])
add_edge('Flow_ISP_13_LayakStandar', 'NP_GW_KelayakanSurvei', 'Finance_GW_MergeReady',
         [(2185, 815), (2185, 680), left_center(shapes['Finance_GW_MergeReady']['box'])],
         name="Layak Standar", label_pt=(2200, 740, 85, 14))
add_edge('Flow_ISP_13_PerluTambahan', 'NP_GW_KelayakanSurvei', 'NP_Task_EstimasiBiaya',
         [right_center(shapes['NP_GW_KelayakanSurvei']['box']), left_center(shapes['NP_Task_EstimasiBiaya']['box'])],
         name="Perlu Tambahan", label_pt=(2205, 820, 90, 14))
add_edge('Flow_ISP_15_KirimEstimasi', 'NP_Task_EstimasiBiaya', 'Sales_Task_KirimEstimasi',
         [right_center(shapes['NP_Task_EstimasiBiaya']['box']), (2440, 840), (2440, 360), left_center(shapes['Sales_Task_KirimEstimasi']['box'])])
add_edge('Flow_ISP_16_TerimaBiaya', 'Sales_Task_KirimEstimasi', 'Sales_Task_TerimaKeputusanBiaya',
         [right_center(shapes['Sales_Task_KirimEstimasi']['box']), left_center(shapes['Sales_Task_TerimaKeputusanBiaya']['box'])])
add_edge('Flow_ISP_17_SetujuBiaya', 'Sales_Task_TerimaKeputusanBiaya', 'Sales_GW_SetujuBiaya',
         [right_center(shapes['Sales_Task_TerimaKeputusanBiaya']['box']), left_center(shapes['Sales_GW_SetujuBiaya']['box'])])
add_edge('Flow_ISP_18_TolakBiaya', 'Sales_GW_SetujuBiaya', 'CS_Task_NotifBatalBiaya',
         [(2895, 385), (2895, 520), left_center(shapes['CS_Task_NotifBatalBiaya']['box'])],
         name="Tolak", label_pt=(2905, 430, 40, 14))
add_edge('Flow_ISP_19_EndBatalBiaya', 'CS_Task_NotifBatalBiaya', 'CS_End_BatalBiaya',
         [right_center(shapes['CS_Task_NotifBatalBiaya']['box']), left_center(shapes['CS_End_BatalBiaya']['box'])])
add_edge('Flow_ISP_18_SetujuBiaya', 'Sales_GW_SetujuBiaya', 'Finance_GW_MergeReady',
         [(2895, 385), (2895, 680), left_center(shapes['Finance_GW_MergeReady']['box'])],
         name="Setuju", label_pt=(2905, 590, 45, 14))

# FASE C
add_edge('Flow_ISP_20_BuatInvoice', 'Finance_GW_MergeReady', 'Finance_Task_BuatInvoice',
         [right_center(shapes['Finance_GW_MergeReady']['box']), left_center(shapes['Finance_Task_BuatInvoice']['box'])])
add_edge('Flow_ISP_21_KirimInvoice', 'Finance_Task_BuatInvoice', 'Finance_Task_KirimInvoice',
         [right_center(shapes['Finance_Task_BuatInvoice']['box']), left_center(shapes['Finance_Task_KirimInvoice']['box'])])
add_edge('Flow_ISP_22_MergeBayar', 'Finance_Task_KirimInvoice', 'Finance_GW_MergeBayar',
         [right_center(shapes['Finance_Task_KirimInvoice']['box']), left_center(shapes['Finance_GW_MergeBayar']['box'])])
add_edge('Flow_ISP_23_TungguBayar', 'Finance_GW_MergeBayar', 'Finance_Task_TungguBayar',
         [right_center(shapes['Finance_GW_MergeBayar']['box']), left_center(shapes['Finance_Task_TungguBayar']['box'])])
# Boundary Timer Outgoing to CS Cancel Timeout
add_edge('Flow_ISP_TimeoutBayar', 'Finance_Boundary_Timeout', 'CS_Task_BatalTimeout',
         [(3785, 627), (3785, 520), left_center(shapes['CS_Task_BatalTimeout']['box'])],
         name="Timeout (24 Jam)", label_pt=(3795, 570, 95, 14))
add_edge('Flow_ISP_EndTimeout', 'CS_Task_BatalTimeout', 'CS_End_BatalTimeout',
         [right_center(shapes['CS_Task_BatalTimeout']['box']), left_center(shapes['CS_End_BatalTimeout']['box'])])
add_edge('Flow_ISP_24_StatusBayar', 'Finance_Task_TungguBayar', 'Finance_GW_StatusBayar',
         [right_center(shapes['Finance_Task_TungguBayar']['box']), left_center(shapes['Finance_GW_StatusBayar']['box'])])
add_edge('Flow_ISP_25_BayarSukses', 'Finance_GW_StatusBayar', 'Finance_Task_VerifikasiSukses',
         [right_center(shapes['Finance_GW_StatusBayar']['box']), left_center(shapes['Finance_Task_VerifikasiSukses']['box'])],
         name="Sukses", label_pt=(3940, 660, 45, 14))
add_edge('Flow_ISP_25_BayarGagal', 'Finance_GW_StatusBayar', 'Finance_Task_HitungRetry',
         [(3935, 705), (3935, 755), left_center(shapes['Finance_Task_HitungRetry']['box'])],
         name="Gagal", label_pt=(3940, 725, 40, 14))
add_edge('Flow_ISP_26_CekRetry', 'Finance_Task_HitungRetry', 'Finance_GW_CekRetry',
         [right_center(shapes['Finance_Task_HitungRetry']['box']), left_center(shapes['Finance_GW_CekRetry']['box'])])
add_edge('Flow_ISP_27_RetryOk', 'Finance_GW_CekRetry', 'CS_Task_NotifRetryBayar',
         [(4225, 730), (4225, 520), left_center(shapes['CS_Task_NotifRetryBayar']['box'])],
         name="Retry < 3", label_pt=(4235, 630, 55, 14))
add_edge('Flow_ISP_28_LoopBayar', 'CS_Task_NotifRetryBayar', 'Finance_GW_MergeBayar',
         [(4315, 485), (4315, 460), (3645, 460), (3645, 655)])
add_edge('Flow_ISP_27_BatalRetry', 'Finance_GW_CekRetry', 'CS_Task_BatalRetry',
         [(4225, 780), (4410, 780), (4410, 520), left_center(shapes['CS_Task_BatalRetry']['box'])],
         name="Retry >= 3", label_pt=(4235, 790, 65, 14))
add_edge('Flow_ISP_29_EndBatalRetry', 'CS_Task_BatalRetry', 'CS_End_BatalRetry',
         [right_center(shapes['CS_Task_BatalRetry']['box']), left_center(shapes['CS_End_BatalRetry']['box'])])

# FASE D: Paralel Persiapan
add_edge('Flow_ISP_30_ForkPersiapan', 'Finance_Task_VerifikasiSukses', 'ISP_Fork_Persiapan',
         [right_center(shapes['Finance_Task_VerifikasiSukses']['box']), left_center(shapes['ISP_Fork_Persiapan']['box'])])
add_edge('Flow_ISP_31_ForkWH', 'ISP_Fork_Persiapan', 'WH_Task_CekPerangkat',
         [(4505, 705), (4505, 1000), left_center(shapes['WH_Task_CekPerangkat']['box'])])
add_edge('Flow_ISP_31_ForkIC', 'ISP_Fork_Persiapan', 'IC_Task_AturJadwal',
         [(4505, 705), (4505, 1160), left_center(shapes['IC_Task_AturJadwal']['box'])])
add_edge('Flow_ISP_32_CekStok', 'WH_Task_CekPerangkat', 'WH_GW_PerangkatAda',
         [right_center(shapes['WH_Task_CekPerangkat']['box']), left_center(shapes['WH_GW_PerangkatAda']['box'])])
add_edge('Flow_ISP_33_StokAda', 'WH_GW_PerangkatAda', 'WH_GW_MergeSiap',
         [(4805, 975), (4805, 940), (5275, 940), (5275, 975)],
         name="Ada", label_pt=(4815, 925, 30, 14))
add_edge('Flow_ISP_33_StokKosong', 'WH_GW_PerangkatAda', 'WH_Task_MintaPengadaan',
         [right_center(shapes['WH_GW_PerangkatAda']['box']), left_center(shapes['WH_Task_MintaPengadaan']['box'])],
         name="Kosong", label_pt=(4830, 1000, 45, 14))
add_edge('Flow_ISP_34_TerimaPasokan', 'WH_Task_MintaPengadaan', 'WH_Task_TerimaPasokan',
         [right_center(shapes['WH_Task_MintaPengadaan']['box']), left_center(shapes['WH_Task_TerimaPasokan']['box'])])
add_edge('Flow_ISP_35_MergeSiap', 'WH_Task_TerimaPasokan', 'WH_GW_MergeSiap',
         [right_center(shapes['WH_Task_TerimaPasokan']['box']), left_center(shapes['WH_GW_MergeSiap']['box'])])
add_edge('Flow_ISP_36_SiapkanAlat', 'WH_GW_MergeSiap', 'WH_Task_SiapkanPerangkat',
         [right_center(shapes['WH_GW_MergeSiap']['box']), left_center(shapes['WH_Task_SiapkanPerangkat']['box'])])
add_edge('Flow_ISP_37_JoinWH', 'WH_Task_SiapkanPerangkat', 'ISP_Join_Persiapan',
         [right_center(shapes['WH_Task_SiapkanPerangkat']['box']), (5505, 1000), (5505, 1160), (5530, 1160)])
add_edge('Flow_ISP_38_TugaskanTeknisi', 'IC_Task_AturJadwal', 'IC_Task_TugaskanTeknisi',
         [right_center(shapes['IC_Task_AturJadwal']['box']), left_center(shapes['IC_Task_TugaskanTeknisi']['box'])])
add_edge('Flow_ISP_39_JoinIC', 'IC_Task_TugaskanTeknisi', 'ISP_Join_Persiapan',
         [right_center(shapes['IC_Task_TugaskanTeknisi']['box']), left_center(shapes['ISP_Join_Persiapan']['box'])])

# FASE E: Instalasi
add_edge('Flow_ISP_40_StartInstalasi', 'ISP_Join_Persiapan', 'IC_GW_MergeInstalasi',
         [right_center(shapes['ISP_Join_Persiapan']['box']), left_center(shapes['IC_GW_MergeInstalasi']['box'])])
add_edge('Flow_ISP_41_Monitor', 'IC_GW_MergeInstalasi', 'IC_Task_MonitorInstalasi',
         [right_center(shapes['IC_GW_MergeInstalasi']['box']), left_center(shapes['IC_Task_MonitorInstalasi']['box'])])
add_edge('Flow_ISP_42_TerimaLaporan', 'IC_Task_MonitorInstalasi', 'IC_Task_TerimaLaporanTeknisi',
         [right_center(shapes['IC_Task_MonitorInstalasi']['box']), left_center(shapes['IC_Task_TerimaLaporanTeknisi']['box'])])
add_edge('Flow_ISP_43_EvaluasiInstalasi', 'IC_Task_TerimaLaporanTeknisi', 'IC_GW_EvaluasiHasilInstalasi',
         [right_center(shapes['IC_Task_TerimaLaporanTeknisi']['box']), left_center(shapes['IC_GW_EvaluasiHasilInstalasi']['box'])])
add_edge('Flow_ISP_44_KendalaInstalasi', 'IC_GW_EvaluasiHasilInstalasi', 'IC_Task_EvaluasiKendala',
         [right_center(shapes['IC_GW_EvaluasiHasilInstalasi']['box']), left_center(shapes['IC_Task_EvaluasiKendala']['box'])],
         name="Gagal / Kendala", label_pt=(6600, 1140, 85, 14))
add_edge('Flow_ISP_45_KeputusanKunjungan', 'IC_Task_EvaluasiKendala', 'IC_GW_KeputusanKunjungan',
         [right_center(shapes['IC_Task_EvaluasiKendala']['box']), left_center(shapes['IC_GW_KeputusanKunjungan']['box'])])
add_edge('Flow_ISP_46_JadwalUlang', 'IC_GW_KeputusanKunjungan', 'IC_Task_JadwalkanUlang',
         [right_center(shapes['IC_GW_KeputusanKunjungan']['box']), left_center(shapes['IC_Task_JadwalkanUlang']['box'])],
         name="Kunjungan < 2", label_pt=(6880, 1140, 75, 14))
add_edge('Flow_ISP_47_LoopInstalasi', 'IC_Task_JadwalkanUlang', 'IC_GW_MergeInstalasi',
         [(7035, 1195), (7035, 1220), (5645, 1220), (5645, 1185)])
add_edge('Flow_ISP_46_BatalInstalasi', 'IC_GW_KeputusanKunjungan', 'CS_Task_BatalInstalasi',
         [(6895, 1135), (6895, 520), left_center(shapes['CS_Task_BatalInstalasi']['box'])],
         name="Kunjungan >= 2", label_pt=(6905, 830, 85, 14))
add_edge('Flow_ISP_48_EndBatalInstalasi', 'CS_Task_BatalInstalasi', 'CS_End_BatalInstalasi',
         [right_center(shapes['CS_Task_BatalInstalasi']['box']), left_center(shapes['CS_End_BatalInstalasi']['box'])])
add_edge('Flow_ISP_44_SuksesInstalasi', 'IC_GW_EvaluasiHasilInstalasi', 'NOC_GW_MergeAktivasi',
         [(6615, 1185), (6615, 1320), left_center(shapes['NOC_GW_MergeAktivasi']['box'])],
         name="Sukses", label_pt=(6625, 1250, 45, 14))

# FASE F: NOC Aktivasi
add_edge('Flow_ISP_49_TerimaLaporanNOC', 'NOC_GW_MergeAktivasi', 'NOC_Task_TerimaLaporan',
         [right_center(shapes['NOC_GW_MergeAktivasi']['box']), left_center(shapes['NOC_Task_TerimaLaporan']['box'])])
add_edge('Flow_ISP_50_Konfigurasi', 'NOC_Task_TerimaLaporan', 'NOC_Task_Konfigurasi',
         [right_center(shapes['NOC_Task_TerimaLaporan']['box']), left_center(shapes['NOC_Task_Konfigurasi']['box'])])
add_edge('Flow_ISP_51_UjiKoneksi', 'NOC_Task_Konfigurasi', 'NOC_Task_UjiKonektivitas',
         [right_center(shapes['NOC_Task_Konfigurasi']['box']), left_center(shapes['NOC_Task_UjiKonektivitas']['box'])])
add_edge('Flow_ISP_52_HasilUji', 'NOC_Task_UjiKonektivitas', 'NOC_GW_HasilUji',
         [right_center(shapes['NOC_Task_UjiKonektivitas']['box']), left_center(shapes['NOC_GW_HasilUji']['box'])])
add_edge('Flow_ISP_53_UjiSukses', 'NOC_GW_HasilUji', 'NOC_Task_AktifkanLayanan',
         [right_center(shapes['NOC_GW_HasilUji']['box']), left_center(shapes['NOC_Task_AktifkanLayanan']['box'])],
         name="Sukses", label_pt=(7745, 1300, 45, 14))
add_edge('Flow_ISP_53_UjiGagal', 'NOC_GW_HasilUji', 'NOC_Task_Troubleshoot',
         [(7755, 1345), (7755, 1395), left_center(shapes['NOC_Task_Troubleshoot']['box'])],
         name="Gagal", label_pt=(7765, 1370, 40, 14))
add_edge('Flow_ISP_54_HasilTS', 'NOC_Task_Troubleshoot', 'NOC_GW_HasilTroubleshoot',
         [right_center(shapes['NOC_Task_Troubleshoot']['box']), left_center(shapes['NOC_GW_HasilTroubleshoot']['box'])])
add_edge('Flow_ISP_55_TSSukses', 'NOC_GW_HasilTroubleshoot', 'NOC_GW_MergeAktivasi',
         [(8035, 1420), (8035, 1445), (7075, 1445), (7075, 1345)],
         name="Terselesaikan", label_pt=(7550, 1450, 85, 14))
add_edge('Flow_ISP_55_Eskalasi', 'NOC_GW_HasilTroubleshoot', 'NOC_Task_EskalasiNetPlan',
         [right_center(shapes['NOC_GW_HasilTroubleshoot']['box']), left_center(shapes['NOC_Task_EskalasiNetPlan']['box'])],
         name="Kendala Core", label_pt=(8020, 1375, 80, 14))
add_edge('Flow_ISP_56_Investigasi', 'NOC_Task_EskalasiNetPlan', 'NP_Task_InvestigasiLanjut',
         [right_center(shapes['NOC_Task_EskalasiNetPlan']['box']), (8270, 1395), (8270, 840), (8250, 840)])
add_edge('Flow_ISP_57_SolusiGW', 'NP_Task_InvestigasiLanjut', 'NP_GW_SolusiDitemukan',
         [right_center(shapes['NP_Task_InvestigasiLanjut']['box']), left_center(shapes['NP_GW_SolusiDitemukan']['box'])])
add_edge('Flow_ISP_58_SolusiAda', 'NP_GW_SolusiDitemukan', 'NP_Task_KirimSolusi',
         [right_center(shapes['NP_GW_SolusiDitemukan']['box']), left_center(shapes['NP_Task_KirimSolusi']['box'])],
         name="Solusi Ada", label_pt=(8300, 820, 65, 14))
add_edge('Flow_ISP_59_LoopSolusi', 'NP_Task_KirimSolusi', 'NOC_GW_MergeAktivasi',
         [(8455, 875), (8455, 1455), (7075, 1455), (7075, 1345)])
add_edge('Flow_ISP_58_SolusiGagal', 'NP_GW_SolusiDitemukan', 'CS_Task_BatalJaringan',
         [(8315, 815), (8315, 520), left_center(shapes['CS_Task_BatalJaringan']['box'])],
         name="Gagal Total", label_pt=(8325, 670, 70, 14))
add_edge('Flow_ISP_60_EndBatalJaringan', 'CS_Task_BatalJaringan', 'CS_End_BatalJaringan',
         [right_center(shapes['CS_Task_BatalJaringan']['box']), left_center(shapes['CS_End_BatalJaringan']['box'])])

# FASE G: Selesai
add_edge('Flow_ISP_61_UpdateCRM', 'NOC_Task_AktifkanLayanan', 'CS_Task_UpdateStatusCRM',
         [right_center(shapes['NOC_Task_AktifkanLayanan']['box']), (8620, 1320), (8620, 520), left_center(shapes['CS_Task_UpdateStatusCRM']['box'])])
add_edge('Flow_ISP_62_NotifPelanggan', 'CS_Task_UpdateStatusCRM', 'CS_Task_KirimNotifAktivasi',
         [right_center(shapes['CS_Task_UpdateStatusCRM']['box']), left_center(shapes['CS_Task_KirimNotifAktivasi']['box'])])
add_edge('Flow_ISP_63_UpdateBilling', 'CS_Task_KirimNotifAktivasi', 'Finance_Task_UpdateTransaksi',
         [right_center(shapes['CS_Task_KirimNotifAktivasi']['box']), (9000, 520), (9000, 680), left_center(shapes['Finance_Task_UpdateTransaksi']['box'])])
add_edge('Flow_ISP_64_OrderCompleted', 'Finance_Task_UpdateTransaksi', 'ISP_End_OrderCompleted',
         [right_center(shapes['Finance_Task_UpdateTransaksi']['box']), left_center(shapes['ISP_End_OrderCompleted']['box'])])

# POOL 3: PAYMENT GATEWAY FLOWS
add_edge('Flow_PG_1', 'PG_Start', 'PG_Task_ProsesTransaksi',
         [right_center(shapes['PG_Start']['box']), left_center(shapes['PG_Task_ProsesTransaksi']['box'])])
add_edge('Flow_PG_2', 'PG_Task_ProsesTransaksi', 'PG_GW_HasilTransaksi',
         [right_center(shapes['PG_Task_ProsesTransaksi']['box']), left_center(shapes['PG_GW_HasilTransaksi']['box'])])
add_edge('Flow_PG_3_Sukses', 'PG_GW_HasilTransaksi', 'PG_Task_KirimSukses',
         [(3935, 1555), (3935, 1540), left_center(shapes['PG_Task_KirimSukses']['box'])],
         name="Sukses", label_pt=(3940, 1525, 45, 14))
add_edge('Flow_PG_4_EndSukses', 'PG_Task_KirimSukses', 'PG_End_Sukses',
         [right_center(shapes['PG_Task_KirimSukses']['box']), left_center(shapes['PG_End_Sukses']['box'])])
add_edge('Flow_PG_3_Gagal', 'PG_GW_HasilTransaksi', 'PG_Task_KirimGagal',
         [(3935, 1605), (3935, 1630), left_center(shapes['PG_Task_KirimGagal']['box'])],
         name="Gagal", label_pt=(3940, 1615, 40, 14))
add_edge('Flow_PG_4_EndGagal', 'PG_Task_KirimGagal', 'PG_End_Gagal',
         [right_center(shapes['PG_Task_KirimGagal']['box']), left_center(shapes['PG_End_Gagal']['box'])])
add_edge('Flow_PG_3_Timeout', 'PG_GW_HasilTransaksi', 'PG_Task_KirimTimeout',
         [(3935, 1555), (3935, 1490), (4240, 1490), (4240, 1540), left_center(shapes['PG_Task_KirimTimeout']['box'])],
         name="Timeout", label_pt=(3940, 1475, 45, 14))
add_edge('Flow_PG_4_EndTimeout', 'PG_Task_KirimTimeout', 'PG_End_Timeout',
         [right_center(shapes['PG_Task_KirimTimeout']['box']), left_center(shapes['PG_End_Timeout']['box'])])

# POOL 4: TIM LAPANGAN / TEKNISI FLOWS
add_edge('Flow_Tek_1', 'Teknisi_Start', 'Teknisi_GW_JenisTugas',
         [right_center(shapes['Teknisi_Start']['box']), left_center(shapes['Teknisi_GW_JenisTugas']['box'])])
add_edge('Flow_Tek_2_Survei', 'Teknisi_GW_JenisTugas', 'Teknisi_Task_Survei',
         [(1625, 1815), (1625, 1790), left_center(shapes['Teknisi_Task_Survei']['box'])],
         name="Survei Lokasi", label_pt=(1630, 1775, 75, 14))
add_edge('Flow_Tek_3_KirimSurvei', 'Teknisi_Task_Survei', 'Teknisi_Task_KirimSurvei',
         [right_center(shapes['Teknisi_Task_Survei']['box']), left_center(shapes['Teknisi_Task_KirimSurvei']['box'])])
add_edge('Flow_Tek_4_EndSurvei', 'Teknisi_Task_KirimSurvei', 'Teknisi_End_Survei',
         [right_center(shapes['Teknisi_Task_KirimSurvei']['box']), left_center(shapes['Teknisi_End_Survei']['box'])])
add_edge('Flow_Tek_2_Instalasi', 'Teknisi_GW_JenisTugas', 'Teknisi_Task_Instalasi',
         [(1625, 1865), (1625, 1940), (5590, 1940), (5590, 1890), left_center(shapes['Teknisi_Task_Instalasi']['box'])],
         name="Instalasi Layanan", label_pt=(1630, 1925, 95, 14))
add_edge('Flow_Tek_5_CekFisik', 'Teknisi_Task_Instalasi', 'Teknisi_Task_CekFisik',
         [right_center(shapes['Teknisi_Task_Instalasi']['box']), left_center(shapes['Teknisi_Task_CekFisik']['box'])])
add_edge('Flow_Tek_6_UjiKoneksi', 'Teknisi_Task_CekFisik', 'Teknisi_Task_UjiKonektivitas',
         [right_center(shapes['Teknisi_Task_CekFisik']['box']), left_center(shapes['Teknisi_Task_UjiKonektivitas']['box'])])
add_edge('Flow_Tek_7_Evaluasi', 'Teknisi_Task_UjiKonektivitas', 'Teknisi_GW_HasilInstalasi',
         [right_center(shapes['Teknisi_Task_UjiKonektivitas']['box']), left_center(shapes['Teknisi_GW_HasilInstalasi']['box'])])
add_edge('Flow_Tek_8_Sukses', 'Teknisi_GW_HasilInstalasi', 'Teknisi_Task_KirimBeritaAcara',
         [(6215, 1865), (6215, 1810), left_center(shapes['Teknisi_Task_KirimBeritaAcara']['box'])],
         name="Sukses", label_pt=(6220, 1795, 45, 14))
add_edge('Flow_Tek_9_EndSukses', 'Teknisi_Task_KirimBeritaAcara', 'Teknisi_End_InstalasiSukses',
         [right_center(shapes['Teknisi_Task_KirimBeritaAcara']['box']), left_center(shapes['Teknisi_End_InstalasiSukses']['box'])])
add_edge('Flow_Tek_8_Gagal', 'Teknisi_GW_HasilInstalasi', 'Teknisi_Task_LaporanKendala',
         [(6215, 1915), (6215, 1900), left_center(shapes['Teknisi_Task_LaporanKendala']['box'])],
         name="Gagal", label_pt=(6220, 1905, 40, 14))
add_edge('Flow_Tek_10_KirimKendala', 'Teknisi_Task_LaporanKendala', 'Teknisi_Task_KirimKendala',
         [right_center(shapes['Teknisi_Task_LaporanKendala']['box']), left_center(shapes['Teknisi_Task_KirimKendala']['box'])])
add_edge('Flow_Tek_11_EndGagal', 'Teknisi_Task_KirimKendala', 'Teknisi_End_InstalasiGagal',
         [right_center(shapes['Teknisi_Task_KirimKendala']['box']), left_center(shapes['Teknisi_End_InstalasiGagal']['box'])])

# MESSAGE FLOWS (INTER-POOL COMMUNICATION)
add_edge('MF_Pelanggan_Sales_Permohonan', 'Pelanggan_Task_Ajukan', 'ISP_Start',
         [(335, 165), (335, 342)], name="Permohonan Pemasangan Internet")
add_edge('MF_CS_Pelanggan_MintaDokumen', 'CS_Task_MintaDokumen', 'Pelanggan_Task_LengkapiDokumen',
         [(1025, 485), (1025, 250), (675, 250), (675, 165)], name="Permintaan Dokumen Susulan")
add_edge('MF_Pelanggan_CS_KirimDokumen', 'Pelanggan_Task_LengkapiDokumen', 'CS_Task_TerimaDokumenSusulan',
         [(720, 165), (720, 260), (1210, 260), (1210, 485)], name="Dokumen Susulan Pelanggan")
add_edge('MF_CS_Pelanggan_Ditolak', 'CS_Task_NotifDitolak', 'Pelanggan_Task_TerimaPenolakan',
         [(1390, 485), (1390, 165)], name="Notifikasi Area Belum Terjangkau")
add_edge('MF_IC_Teknisi_Survei', 'IC_Task_JadwalSurvei', 'Teknisi_Task_Survei',
         [(1595, 1195), (1595, 1755)], name="Surat Perintah Kerja (SPK) Survei")
add_edge('MF_Teknisi_NP_HasilSurvei', 'Teknisi_Task_KirimSurvei', 'NP_Task_PeriksaSurvei',
         [(1965, 1755), (1965, 875)], name="Laporan Hasil Pengukuran ODP")
add_edge('MF_Sales_Pelanggan_Biaya', 'Sales_Task_KirimEstimasi', 'Pelanggan_Task_TinjauBiaya',
         [(2550, 325), (2550, 165)], name="RAB Biaya Tambahan Penarikan Kabel")
add_edge('MF_Pelanggan_Sales_Biaya', 'Pelanggan_Task_TinjauBiaya', 'Sales_Task_TerimaKeputusanBiaya',
         [(2600, 165), (2600, 250), (2755, 250), (2755, 325)], name="Keputusan Biaya Tambahan")
add_edge('MF_CS_Pelanggan_BatalBiaya', 'CS_Task_NotifBatalBiaya', 'Pelanggan_End_BatalBiaya',
         [(3035, 485), (3035, 250), (2868, 250), (2868, 148)], name="Konfirmasi Pembatalan Pesanan")
add_edge('MF_Finance_Pelanggan_Invoice', 'Finance_Task_KirimInvoice', 'Pelanggan_Task_TerimaInvoice',
         [(3505, 645), (3505, 165)], name="Invoice Tagihan Biaya Berlangganan")
add_edge('MF_Pelanggan_PG_Bayar', 'Pelanggan_Task_Bayar', 'PG_Task_ProsesTransaksi',
         [(3785, 165), (3785, 1545)], name="Instruksi Pembayaran Tagihan")
add_edge('MF_PG_Finance_Sukses', 'PG_Task_KirimSukses', 'Finance_Task_TungguBayar',
         [(4080, 1510), (4080, 715)], name="Callback Notifikasi Pembayaran Sukses")
add_edge('MF_PG_Finance_Gagal', 'PG_Task_KirimGagal', 'Finance_Task_TungguBayar',
         [(4080, 1600), (4080, 1450), (3810, 1450), (3810, 715)], name="Callback Notifikasi Pembayaran Gagal")
add_edge('MF_PG_Finance_Timeout', 'PG_Task_KirimTimeout', 'Finance_Boundary_Timeout',
         [(4340, 1510), (4340, 1460), (3785, 1460), (3785, 663)], name="Callback Notifikasi Kedaluwarsa")
add_edge('MF_CS_Pelanggan_Timeout', 'CS_Task_BatalTimeout', 'Pelanggan_End_BatalBayar',
         [(3985, 485), (3985, 250), (4068, 250), (4068, 148)], name="Pemberitahuan Waktu Bayar Habis")
add_edge('MF_CS_Pelanggan_BatalRetry', 'CS_Task_BatalRetry', 'Pelanggan_End_BatalBayar',
         [(4505, 485), (4505, 250), (4068, 250), (4068, 148)], name="Pemberitahuan Batas Percobaan Habis")
add_edge('MF_IC_Pelanggan_Jadwal', 'IC_Task_AturJadwal', 'Pelanggan_Task_KonfirmasiJadwal',
         [(4665, 1125), (4665, 250), (4855, 250), (4855, 165)], name="Konfirmasi Jadwal Instalasi")
add_edge('MF_IC_Teknisi_Instalasi', 'IC_Task_TugaskanTeknisi', 'Teknisi_Task_Instalasi',
         [(4855, 1195), (4855, 1890), (5620, 1890)], name="SPK Instalasi & Penugasan Teknisi")
add_edge('MF_Teknisi_IC_BeritaAcara', 'Teknisi_Task_KirimBeritaAcara', 'IC_Task_TerimaLaporanTeknisi',
         [(6355, 1775), (6355, 1400), (6475, 1400), (6475, 1195)], name="Berita Acara Instalasi Sukses")
add_edge('MF_Teknisi_IC_Kendala', 'Teknisi_Task_KirimKendala', 'IC_Task_TerimaLaporanTeknisi',
         [(6540, 1870), (6540, 1420), (6475, 1420), (6475, 1195)], name="Laporan Kendala Instalasi")
add_edge('MF_CS_Pelanggan_Aktivasi', 'CS_Task_KirimNotifAktivasi', 'Pelanggan_Task_TerimaAktivasi',
         [(8915, 485), (8915, 165)], name="Surat Selamat Datang & Kredensial Wi-Fi")

# ==================== 3. PERAKITAN DOKUMEN XML BPMN 2.0 ====================

NS_BPMN = "http://www.omg.org/spec/BPMN/20100524/MODEL"
NS_BPMNDI = "http://www.omg.org/spec/BPMN/20100524/DI"
NS_DC = "http://www.omg.org/spec/DD/20100524/DC"
NS_DI = "http://www.omg.org/spec/DD/20100524/DI"
NS_XSI = "http://www.w3.org/2001/XMLSchema-instance"

root = ET.Element(f"{{{NS_BPMN}}}definitions", {
    "xmlns:bpmn": NS_BPMN,
    "xmlns:bpmndi": NS_BPMNDI,
    "xmlns:dc": NS_DC,
    "xmlns:di": NS_DI,
    "xmlns:xsi": NS_XSI,
    "id": "Definitions_O2A_Layanan_Internet",
    "targetNamespace": "http://bpmn.io/schema/bpmn",
    "exporter": "Camunda Modeler / MUALNURDARZA Framework",
    "exporterVersion": "5.20.0"
})

# Deklarasi Messages
msg_defs = {
    'Msg_Permohonan': 'Permohonan Pemasangan Internet Baru',
    'Msg_MintaDokumen': 'Permintaan Kelengkapan Dokumen',
    'Msg_KirimDokumen': 'Pengiriman Dokumen Susulan',
    'Msg_NotifDitolak': 'Pemberitahuan Penolakan Area Jaringan',
    'Msg_SPKSurvei': 'SPK Survei Lapangan',
    'Msg_HasilSurvei': 'Hasil Pengukuran Lapangan ODP',
    'Msg_EstimasiBiaya': 'Estimasi Biaya Tambahan Penarikan Kabel',
    'Msg_KeputusanBiaya': 'Keputusan Biaya Tambahan Pelanggan',
    'Msg_BatalBiaya': 'Konfirmasi Pembatalan Biaya Tambahan',
    'Msg_Invoice': 'Tagihan Invoice Pembayaran Paket & Pasang',
    'Msg_Bayar': 'Instruksi Pembayaran Tagihan',
    'Msg_StatusSukses': 'Notifikasi Transaksi Pembayaran Berhasil',
    'Msg_StatusGagal': 'Notifikasi Transaksi Pembayaran Gagal',
    'Msg_StatusTimeout': 'Notifikasi Transaksi Kedaluwarsa',
    'Msg_BatalTimeout': 'Pemberitahuan Pembatalan Waktu Bayar',
    'Msg_BatalRetry': 'Pemberitahuan Pembatalan Batas Percobaan',
    'Msg_JadwalInstalasi': 'Konfirmasi Jadwal Kedatangan Teknisi',
    'Msg_SPKInstalasi': 'SPK Instalasi & Penugasan Teknisi',
    'Msg_BeritaAcara': 'Berita Acara Instalasi Sukses',
    'Msg_LaporanKendala': 'Laporan Kendala Instalasi Lapangan',
    'Msg_NotifAktivasi': 'Surat Selamat Datang & Kredensial Layanan'
}
for mid, mname in msg_defs.items():
    ET.SubElement(root, f"{{{NS_BPMN}}}message", {"id": mid, "name": mname})

# Collaboration
collab = ET.SubElement(root, f"{{{NS_BPMN}}}collaboration", {"id": "Collaboration_O2A_ISP"})
ET.SubElement(collab, f"{{{NS_BPMN}}}participant", {
    "id": "Participant_Pelanggan", "name": "Pelanggan", "processRef": "Process_Pelanggan"
})
ET.SubElement(collab, f"{{{NS_BPMN}}}participant", {
    "id": "Participant_ISP", "name": "ISP — Internal Business Process", "processRef": "Process_ISP"
})
ET.SubElement(collab, f"{{{NS_BPMN}}}participant", {
    "id": "Participant_PG", "name": "Payment Gateway", "processRef": "Process_PG"
})
ET.SubElement(collab, f"{{{NS_BPMN}}}participant", {
    "id": "Participant_Teknisi", "name": "Tim Lapangan / Teknisi", "processRef": "Process_Teknisi"
})

# Message Flows in Collaboration
mf_list = [
    ('MF_Pelanggan_Sales_Permohonan', 'Pelanggan_Task_Ajukan', 'ISP_Start', 'Msg_Permohonan', 'Permohonan Pemasangan'),
    ('MF_CS_Pelanggan_MintaDokumen', 'CS_Task_MintaDokumen', 'Pelanggan_Task_LengkapiDokumen', 'Msg_MintaDokumen', 'Minta Dokumen Susulan'),
    ('MF_Pelanggan_CS_KirimDokumen', 'Pelanggan_Task_LengkapiDokumen', 'CS_Task_TerimaDokumenSusulan', 'Msg_KirimDokumen', 'Kirim Dokumen Susulan'),
    ('MF_CS_Pelanggan_Ditolak', 'CS_Task_NotifDitolak', 'Pelanggan_Task_TerimaPenolakan', 'Msg_NotifDitolak', 'Notifikasi Ditolak'),
    ('MF_IC_Teknisi_Survei', 'IC_Task_JadwalSurvei', 'Teknisi_Task_Survei', 'Msg_SPKSurvei', 'Tugaskan Survei Lokasi'),
    ('MF_Teknisi_NP_HasilSurvei', 'Teknisi_Task_KirimSurvei', 'NP_Task_PeriksaSurvei', 'Msg_HasilSurvei', 'Kirim Hasil Pengukuran'),
    ('MF_Sales_Pelanggan_Biaya', 'Sales_Task_KirimEstimasi', 'Pelanggan_Task_TinjauBiaya', 'Msg_EstimasiBiaya', 'Kirim Estimasi RAB'),
    ('MF_Pelanggan_Sales_Biaya', 'Pelanggan_Task_TinjauBiaya', 'Sales_Task_TerimaKeputusanBiaya', 'Msg_KeputusanBiaya', 'Kirim Keputusan Biaya'),
    ('MF_CS_Pelanggan_BatalBiaya', 'CS_Task_NotifBatalBiaya', 'Pelanggan_End_BatalBiaya', 'Msg_BatalBiaya', 'Notifikasi Batal Biaya'),
    ('MF_Finance_Pelanggan_Invoice', 'Finance_Task_KirimInvoice', 'Pelanggan_Task_TerimaInvoice', 'Msg_Invoice', 'Kirim Invoice Tagihan'),
    ('MF_Pelanggan_PG_Bayar', 'Pelanggan_Task_Bayar', 'PG_Task_ProsesTransaksi', 'Msg_Bayar', 'Bayar via Gateway'),
    ('MF_PG_Finance_Sukses', 'PG_Task_KirimSukses', 'Finance_Task_TungguBayar', 'Msg_StatusSukses', 'Callback Bayar Sukses'),
    ('MF_PG_Finance_Gagal', 'PG_Task_KirimGagal', 'Finance_Task_TungguBayar', 'Msg_StatusGagal', 'Callback Bayar Gagal'),
    ('MF_PG_Finance_Timeout', 'PG_Task_KirimTimeout', 'Finance_Boundary_Timeout', 'Msg_StatusTimeout', 'Callback Timeout'),
    ('MF_CS_Pelanggan_Timeout', 'CS_Task_BatalTimeout', 'Pelanggan_End_BatalBayar', 'Msg_BatalTimeout', 'Notif Batal Timeout'),
    ('MF_CS_Pelanggan_BatalRetry', 'CS_Task_BatalRetry', 'Pelanggan_End_BatalBayar', 'Msg_BatalRetry', 'Notif Batal Percobaan'),
    ('MF_IC_Pelanggan_Jadwal', 'IC_Task_AturJadwal', 'Pelanggan_Task_KonfirmasiJadwal', 'Msg_JadwalInstalasi', 'Konfirmasi Jadwal Instalasi'),
    ('MF_IC_Teknisi_Instalasi', 'IC_Task_TugaskanTeknisi', 'Teknisi_Task_Instalasi', 'Msg_SPKInstalasi', 'SPK Penugasan Teknisi'),
    ('MF_Teknisi_IC_BeritaAcara', 'Teknisi_Task_KirimBeritaAcara', 'IC_Task_TerimaLaporanTeknisi', 'Msg_BeritaAcara', 'Kirim Berita Acara Sukses'),
    ('MF_Teknisi_IC_Kendala', 'Teknisi_Task_KirimKendala', 'IC_Task_TerimaLaporanTeknisi', 'Msg_LaporanKendala', 'Kirim Laporan Kendala'),
    ('MF_CS_Pelanggan_Aktivasi', 'CS_Task_KirimNotifAktivasi', 'Pelanggan_Task_TerimaAktivasi', 'Msg_NotifAktivasi', 'Kirim Kredensial & Aktivasi')
]
for mfid, sref, tref, mref, mlabel in mf_list:
    ET.SubElement(collab, f"{{{NS_BPMN}}}messageFlow", {
        "id": mfid, "name": mlabel, "sourceRef": sref, "targetRef": tref, "messageRef": mref
    })

# PROCESS 1: PELANGGAN
proc_pelanggan = ET.SubElement(root, f"{{{NS_BPMN}}}process", {"id": "Process_Pelanggan", "name": "Pelanggan", "isExecutable": "false"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}startEvent", {"id": "Pelanggan_Start", "name": "Permohonan Layanan Dimulai"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_Ajukan", "name": "Ajukan Permohonan Pemasangan Internet"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Pelanggan_GW_StatusPermohonan", "name": "Status Evaluasi dari ISP?"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_LengkapiDokumen", "name": "Lengkapi Persyaratan Dokumen"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_TerimaPenolakan", "name": "Terima Notifikasi Penolakan Layanan"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}endEvent", {"id": "Pelanggan_End_Ditolak", "name": "Permohonan Ditolak"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_TinjauBiaya", "name": "Tinjau Estimasi Biaya Tambahan"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Pelanggan_GW_SetujuBiaya", "name": "Setujui Biaya Tambahan?"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}endEvent", {"id": "Pelanggan_End_BatalBiaya", "name": "Pesanan Dibatalkan Pelanggan"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Pelanggan_GW_MenujuBayar", "name": "Merge Menuju Pembayaran"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_TerimaInvoice", "name": "Terima Tagihan Invoice"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Pelanggan_GW_MergeBayar", "name": "Merge Percobaan Bayar"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_Bayar", "name": "Lakukan Pembayaran Tagihan"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Pelanggan_GW_StatusBayar", "name": "Hasil Pembayaran?"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}endEvent", {"id": "Pelanggan_End_BatalBayar", "name": "Pembayaran Dibatalkan"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_KonfirmasiJadwal", "name": "Konfirmasi Jadwal Instalasi"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_DampingiInstalasi", "name": "Dampingi Teknisi & Tanda Tangan Uji Terima"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}userTask", {"id": "Pelanggan_Task_TerimaAktivasi", "name": "Terima Notifikasi & Kredensial Layanan Aktif"})
ET.SubElement(proc_pelanggan, f"{{{NS_BPMN}}}endEvent", {"id": "Pelanggan_End_LayananAktif", "name": "Layanan Internet Dinikmati"})

# PROCESS 2: ISP
proc_isp = ET.SubElement(root, f"{{{NS_BPMN}}}process", {"id": "Process_ISP", "name": "ISP — Internal Business Process", "isExecutable": "true"})
lane_set = ET.SubElement(proc_isp, f"{{{NS_BPMN}}}laneSet", {"id": "LaneSet_ISP"})

lanes_cfg = {
    'Lane_Sales': ('Sales', [
        'ISP_Start', 'Sales_Task_CatatData', 'Sales_Task_KirimEstimasi',
        'Sales_Task_TerimaKeputusanBiaya', 'Sales_GW_SetujuBiaya'
    ]),
    'Lane_CS': ('Customer Service', [
        'CS_GW_MergeDokumen', 'CS_Task_ValidasiDokumen', 'CS_GW_DokumenLengkap',
        'CS_Task_MintaDokumen', 'CS_Task_TerimaDokumenSusulan', 'CS_Task_NotifDitolak',
        'CS_End_DitolakJaringan', 'CS_Task_NotifSurveiGagal', 'CS_End_BatalSurvei',
        'CS_Task_NotifBatalBiaya', 'CS_End_BatalBiaya', 'CS_Task_BatalTimeout',
        'CS_End_BatalTimeout', 'CS_Task_NotifRetryBayar', 'CS_Task_BatalRetry',
        'CS_End_BatalRetry', 'CS_Task_BatalInstalasi', 'CS_End_BatalInstalasi',
        'CS_Task_BatalJaringan', 'CS_End_BatalJaringan', 'CS_Task_UpdateStatusCRM',
        'CS_Task_KirimNotifAktivasi'
    ]),
    'Lane_Finance': ('Finance', [
        'Finance_GW_MergeReady', 'Finance_Task_BuatInvoice', 'Finance_Task_KirimInvoice',
        'Finance_GW_MergeBayar', 'Finance_Task_TungguBayar', 'Finance_Boundary_Timeout',
        'Finance_GW_StatusBayar', 'Finance_Task_VerifikasiSukses', 'Finance_Task_HitungRetry',
        'Finance_GW_CekRetry', 'ISP_Fork_Persiapan', 'Finance_Task_UpdateTransaksi',
        'ISP_End_OrderCompleted'
    ]),
    'Lane_NetPlan': ('Network Planning', [
        'NP_Task_PeriksaJaringan', 'NP_GW_HasilJaringan', 'NP_Task_PeriksaSurvei',
        'NP_GW_KelayakanSurvei', 'NP_Task_EstimasiBiaya', 'NP_Task_InvestigasiLanjut',
        'NP_GW_SolusiDitemukan', 'NP_Task_KirimSolusi'
    ]),
    'Lane_Warehouse': ('Warehouse', [
        'WH_Task_CekPerangkat', 'WH_GW_PerangkatAda', 'WH_Task_MintaPengadaan',
        'WH_Task_TerimaPasokan', 'WH_GW_MergeSiap', 'WH_Task_SiapkanPerangkat'
    ]),
    'Lane_InstallCoord': ('Installation Coordinator', [
        'IC_Task_JadwalSurvei', 'IC_Task_AturJadwal', 'IC_Task_TugaskanTeknisi',
        'ISP_Join_Persiapan', 'IC_GW_MergeInstalasi', 'IC_Task_MonitorInstalasi',
        'IC_Task_TerimaLaporanTeknisi', 'IC_GW_EvaluasiHasilInstalasi', 'IC_Task_EvaluasiKendala',
        'IC_GW_KeputusanKunjungan', 'IC_Task_JadwalkanUlang'
    ]),
    'Lane_NOC': ('Provisioning / NOC', [
        'NOC_GW_MergeAktivasi', 'NOC_Task_TerimaLaporan', 'NOC_Task_Konfigurasi',
        'NOC_Task_UjiKonektivitas', 'NOC_GW_HasilUji', 'NOC_Task_AktifkanLayanan',
        'NOC_Task_Troubleshoot', 'NOC_GW_HasilTroubleshoot', 'NOC_Task_EskalasiNetPlan'
    ])
}

for lid, (lname, fn_list) in lanes_cfg.items():
    lane_elem = ET.SubElement(lane_set, f"{{{NS_BPMN}}}lane", {"id": lid, "name": lname})
    for fn in fn_list:
        ET.SubElement(lane_elem, f"{{{NS_BPMN}}}flowNodeRef").text = fn

# Nodes in Process_ISP
# Lane Sales
start_elem = ET.SubElement(proc_isp, f"{{{NS_BPMN}}}startEvent", {"id": "ISP_Start", "name": "Permohonan Diterima"})
ET.SubElement(start_elem, f"{{{NS_BPMN}}}messageEventDefinition", {"id": "MsgEventDef_ISPStart", "messageRef": "Msg_Permohonan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "Sales_Task_CatatData", "name": "Catat Data Pemohon & Alamat Pemasangan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "Sales_Task_KirimEstimasi", "name": "Kirim Estimasi RAB Biaya Tambahan", "messageRef": "Msg_EstimasiBiaya"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "Sales_Task_TerimaKeputusanBiaya", "name": "Terima Keputusan Biaya Pelanggan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Sales_GW_SetujuBiaya", "name": "Apakah Pelanggan Menyetujui Biaya?"})

# Lane CS
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "CS_GW_MergeDokumen", "name": "Merge Validasi Dokumen"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "CS_Task_ValidasiDokumen", "name": "Validasi Kelengkapan Dokumen KTP & Legalitas"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "CS_GW_DokumenLengkap", "name": "Apakah Dokumen Lengkap?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_MintaDokumen", "name": "Minta Kelengkapan Dokumen Susulan", "messageRef": "Msg_MintaDokumen"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "CS_Task_TerimaDokumenSusulan", "name": "Terima Dokumen Susulan dari Pelanggan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_NotifDitolak", "name": "Kirim Notifikasi Penolakan Permohonan", "messageRef": "Msg_NotifDitolak"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}endEvent", {"id": "CS_End_DitolakJaringan", "name": "Permohonan Ditolak (Coverage Tidak Tersedia)"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_NotifSurveiGagal", "name": "Kirim Notifikasi Lokasi Tidak Layak", "messageRef": "Msg_NotifDitolak"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}endEvent", {"id": "CS_End_BatalSurvei", "name": "Pesanan Dibatalkan (Survei Tidak Layak)"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_NotifBatalBiaya", "name": "Kirim Notifikasi Pembatalan Pesanan", "messageRef": "Msg_BatalBiaya"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}endEvent", {"id": "CS_End_BatalBiaya", "name": "Pesanan Dibatalkan (Biaya Ditolak)"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_BatalTimeout", "name": "Batalkan Pesanan & Notifikasi Timeout", "messageRef": "Msg_BatalTimeout"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}endEvent", {"id": "CS_End_BatalTimeout", "name": "Pesanan Dibatalkan (Payment Timeout)"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_NotifRetryBayar", "name": "Kirim Notifikasi Pembayaran Ulang", "messageRef": "Msg_Invoice"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_BatalRetry", "name": "Batalkan Pesanan & Notifikasi Batas Percobaan", "messageRef": "Msg_BatalRetry"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}endEvent", {"id": "CS_End_BatalRetry", "name": "Pesanan Dibatalkan (Batas Percobaan Habis)"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_BatalInstalasi", "name": "Batalkan Pesanan & Notifikasi Kendala Lapangan", "messageRef": "Msg_NotifDitolak"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}endEvent", {"id": "CS_End_BatalInstalasi", "name": "Pesanan Dibatalkan (Batas Kunjungan Terlampaui)"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_BatalJaringan", "name": "Batalkan Pesanan & Notifikasi Kendala Core", "messageRef": "Msg_NotifDitolak"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}endEvent", {"id": "CS_End_BatalJaringan", "name": "Pesanan Dibatalkan (Kendala Fisik Jaringan)"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "CS_Task_UpdateStatusCRM", "name": "Perbarui Status Pelanggan Aktif di CRM"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "CS_Task_KirimNotifAktivasi", "name": "Kirim Selamat Datang & Kredensial Layanan", "messageRef": "Msg_NotifAktivasi"})

# Lane Finance
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Finance_GW_MergeReady", "name": "Merge Kesiapan Invoice"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "Finance_Task_BuatInvoice", "name": "Buat Invoice Tagihan Paket & Pemasangan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "Finance_Task_KirimInvoice", "name": "Kirim Tagihan Invoice ke Pelanggan", "messageRef": "Msg_Invoice"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Finance_GW_MergeBayar", "name": "Merge Siklus Pembayaran"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "Finance_Task_TungguBayar", "name": "Tunggu Konfirmasi Pembayaran Pelanggan"})

# Boundary Timer Event on Finance_Task_TungguBayar
b_timer = ET.SubElement(proc_isp, f"{{{NS_BPMN}}}boundaryEvent", {
    "id": "Finance_Boundary_Timeout", "name": "Batas Waktu Bayar (24 Jam)",
    "attachedToRef": "Finance_Task_TungguBayar", "cancelActivity": "true"
})
timer_def = ET.SubElement(b_timer, f"{{{NS_BPMN}}}timerEventDefinition", {"id": "TimerDef_Bayar24H"})
ET.SubElement(timer_def, f"{{{NS_BPMN}}}timeDuration").text = "PT24H"

ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Finance_GW_StatusBayar", "name": "Apakah Transaksi Berhasil?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "Finance_Task_VerifikasiSukses", "name": "Verifikasi Sukses & Terbitkan Kuitansi"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "Finance_Task_HitungRetry", "name": "Hitung Jumlah Percobaan Pembayaran Gagal"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Finance_GW_CekRetry", "name": "Apakah Percobaan Kurang dari 3 Kali?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}parallelGateway", {"id": "ISP_Fork_Persiapan", "name": "Fork Persiapan Paralel"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "Finance_Task_UpdateTransaksi", "name": "Perbarui Status Transaksi & Buka Siklus Billing"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}endEvent", {"id": "ISP_End_OrderCompleted", "name": "Order Completed (Layanan Aktif)"})

# Lane NetPlan
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "NP_Task_PeriksaJaringan", "name": "Pemeriksaan Ketersediaan Jaringan Optik"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "NP_GW_HasilJaringan", "name": "Hasil Pemeriksaan Jaringan?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "NP_Task_PeriksaSurvei", "name": "Terima & Periksa Hasil Survei Lapangan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "NP_GW_KelayakanSurvei", "name": "Hasil Kelayakan Survei?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "NP_Task_EstimasiBiaya", "name": "Hitung Estimasi Biaya Pekerjaan Tambahan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "NP_Task_InvestigasiLanjut", "name": "Investigasi Mendalam Redaman Core Fiber"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "NP_GW_SolusiDitemukan", "name": "Apakah Solusi Fisik Ditemukan?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "NP_Task_KirimSolusi", "name": "Reroute Core Optik & Kirim Panduan Perbaikan"})

# Lane Warehouse
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "WH_Task_CekPerangkat", "name": "Cek Ketersediaan Stok ONT & Material"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "WH_GW_PerangkatAda", "name": "Apakah Perangkat Tersedia?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "WH_Task_MintaPengadaan", "name": "Buat Permintaan Pengadaan Cepat ke Vendor"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "WH_Task_TerimaPasokan", "name": "Terima Pasokan Perangkat dari Vendor"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "WH_GW_MergeSiap", "name": "Merge Kesiapan Perangkat"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "WH_Task_SiapkanPerangkat", "name": "Siapkan Unit ONT & Material Kabel"})

# Lane Installation Coordinator
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "IC_Task_JadwalSurvei", "name": "Buat Jadwal Survei & Terbitkan SPK"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "IC_Task_AturJadwal", "name": "Atur Jadwal Instalasi Bersama Pelanggan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "IC_Task_TugaskanTeknisi", "name": "Tugaskan Teknisi & Terbitkan SPK Instalasi", "messageRef": "Msg_SPKInstalasi"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}parallelGateway", {"id": "ISP_Join_Persiapan", "name": "Join Persiapan Paralel"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "IC_GW_MergeInstalasi", "name": "Merge Siklus Kunjungan Instalasi"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "IC_Task_MonitorInstalasi", "name": "Monitor Progres Instalasi Lapangan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "IC_Task_TerimaLaporanTeknisi", "name": "Terima Hasil Pekerjaan dari Teknisi"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "IC_GW_EvaluasiHasilInstalasi", "name": "Hasil Instalasi Lapangan?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "IC_Task_EvaluasiKendala", "name": "Evaluasi Laporan Kendala Lapangan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "IC_GW_KeputusanKunjungan", "name": "Apakah Kunjungan Ulang Masih Layak?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "IC_Task_JadwalkanUlang", "name": "Jadwalkan Ulang Kunjungan Teknisi"})

# Lane NOC
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "NOC_GW_MergeAktivasi", "name": "Merge Aktivasi Layanan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "NOC_Task_TerimaLaporan", "name": "Terima Berita Acara & Data Serial Number ONT"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "NOC_Task_Konfigurasi", "name": "Konfigurasi Port OLT, VLAN, & Bandwidth Profile"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "NOC_Task_UjiKonektivitas", "name": "Uji Konektivitas Jaringan PPPoE & Radius"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "NOC_GW_HasilUji", "name": "Apakah Konfigurasi & Uji Berhasil?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}serviceTask", {"id": "NOC_Task_AktifkanLayanan", "name": "Aktifkan Layanan Internet secara Penuh"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}userTask", {"id": "NOC_Task_Troubleshoot", "name": "Troubleshooting Konfigurasi & Port Jaringan"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "NOC_GW_HasilTroubleshoot", "name": "Apakah Troubleshooting Berhasil?"})
ET.SubElement(proc_isp, f"{{{NS_BPMN}}}sendTask", {"id": "NOC_Task_EskalasiNetPlan", "name": "Eskalasi Kendala Fisik ke Network Planning", "messageRef": "Msg_LaporanKendala"})

# PROCESS 3: PAYMENT GATEWAY
proc_pg = ET.SubElement(root, f"{{{NS_BPMN}}}process", {"id": "Process_PG", "name": "Payment Gateway", "isExecutable": "false"})
pg_start = ET.SubElement(proc_pg, f"{{{NS_BPMN}}}startEvent", {"id": "PG_Start", "name": "Permintaan Transaksi Diterima"})
ET.SubElement(pg_start, f"{{{NS_BPMN}}}messageEventDefinition", {"id": "MsgEventDef_PGStart", "messageRef": "Msg_Bayar"})
ET.SubElement(proc_pg, f"{{{NS_BPMN}}}serviceTask", {"id": "PG_Task_ProsesTransaksi", "name": "Proses & Validasi Transaksi Pembayaran"})
ET.SubElement(proc_pg, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "PG_GW_HasilTransaksi", "name": "Hasil Transaksi?"})
ET.SubElement(proc_pg, f"{{{NS_BPMN}}}sendTask", {"id": "PG_Task_KirimSukses", "name": "Kirim Notifikasi Pembayaran Berhasil", "messageRef": "Msg_StatusSukses"})
ET.SubElement(proc_pg, f"{{{NS_BPMN}}}endEvent", {"id": "PG_End_Sukses", "name": "Transaksi Sukses"})
ET.SubElement(proc_pg, f"{{{NS_BPMN}}}sendTask", {"id": "PG_Task_KirimGagal", "name": "Kirim Notifikasi Pembayaran Gagal", "messageRef": "Msg_StatusGagal"})
ET.SubElement(proc_pg, f"{{{NS_BPMN}}}endEvent", {"id": "PG_End_Gagal", "name": "Transaksi Gagal"})
ET.SubElement(proc_pg, f"{{{NS_BPMN}}}sendTask", {"id": "PG_Task_KirimTimeout", "name": "Kirim Notifikasi Kedaluwarsa", "messageRef": "Msg_StatusTimeout"})
ET.SubElement(proc_pg, f"{{{NS_BPMN}}}endEvent", {"id": "PG_End_Timeout", "name": "Transaksi Kedaluwarsa"})

# PROCESS 4: TIM LAPANGAN / TEKNISI
proc_teknisi = ET.SubElement(root, f"{{{NS_BPMN}}}process", {"id": "Process_Teknisi", "name": "Tim Lapangan / Teknisi", "isExecutable": "false"})
tek_start = ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}startEvent", {"id": "Teknisi_Start", "name": "Penugasan Lapangan Diterima"})
ET.SubElement(tek_start, f"{{{NS_BPMN}}}messageEventDefinition", {"id": "MsgEventDef_TekStart", "messageRef": "Msg_SPKSurvei"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Teknisi_GW_JenisTugas", "name": "Jenis Tugas Lapangan?"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}userTask", {"id": "Teknisi_Task_Survei", "name": "Lakukan Survei & Pengukuran Jalur ODP"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}sendTask", {"id": "Teknisi_Task_KirimSurvei", "name": "Kirim Hasil Pengukuran ke NetPlan", "messageRef": "Msg_HasilSurvei"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}endEvent", {"id": "Teknisi_End_Survei", "name": "Tugas Survei Selesai"})

ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}userTask", {"id": "Teknisi_Task_Instalasi", "name": "Instalasi Drop Cable & Pasang ONT"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}userTask", {"id": "Teknisi_Task_CekFisik", "name": "Pemeriksaan Fisik Kabel, Konektor, & ONT"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}userTask", {"id": "Teknisi_Task_UjiKonektivitas", "name": "Uji Redaman Optik (OPM) & Konektivitas"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}exclusiveGateway", {"id": "Teknisi_GW_HasilInstalasi", "name": "Apakah Instalasi Fisik Berhasil?"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}sendTask", {"id": "Teknisi_Task_KirimBeritaAcara", "name": "Kirim Berita Acara Sukses ke Koordinator", "messageRef": "Msg_BeritaAcara"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}endEvent", {"id": "Teknisi_End_InstalasiSukses", "name": "Instalasi Sukses"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}userTask", {"id": "Teknisi_Task_LaporanKendala", "name": "Susun Laporan Kendala Lapangan"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}sendTask", {"id": "Teknisi_Task_KirimKendala", "name": "Kirim Laporan Kendala ke Koordinator", "messageRef": "Msg_LaporanKendala"})
ET.SubElement(proc_teknisi, f"{{{NS_BPMN}}}endEvent", {"id": "Teknisi_End_InstalasiGagal", "name": "Instalasi Terkendala"})

# Menambahkan Sequence Flows ke Proses Masing-Masing
proc_map = {
    'Flow_Pel': proc_pelanggan,
    'Flow_ISP': proc_isp,
    'Flow_PG': proc_pg,
    'Flow_Tek': proc_teknisi
}

for eid, edata in edges.items():
    if eid.startswith('MF_'):
        continue
    prefix = eid.split('_')[0] + '_' + eid.split('_')[1]
    target_proc = proc_map.get(prefix, proc_isp)
    flow_attrs = {
        "id": eid,
        "sourceRef": edata['source'],
        "targetRef": edata['target']
    }
    if edata.get('name'):
        flow_attrs["name"] = edata['name']
    ET.SubElement(target_proc, f"{{{NS_BPMN}}}sequenceFlow", flow_attrs)

# ==================== 4. PERAKITAN BPMNDI (DIAGRAM & PLANE) ====================

diagram = ET.SubElement(root, f"{{{NS_BPMNDI}}}BPMNDiagram", {"id": "BPMNDiagram_O2A_ISP"})
plane = ET.SubElement(diagram, f"{{{NS_BPMNDI}}}BPMNPlane", {"id": "BPMNPlane_O2A_ISP", "bpmnElement": "Collaboration_O2A_ISP"})

# Add Shapes
for sid, sdata in shapes.items():
    shape_attrs = {"id": f"{sid}_di", "bpmnElement": sid}
    if sdata.get('is_part') or sdata.get('is_lane'):
        shape_attrs["isHorizontal"] = "true"
    elif 'GW_' in sid:
        shape_attrs["isMarkerVisible"] = "true"

    shape_elem = ET.SubElement(plane, f"{{{NS_BPMNDI}}}BPMNShape", shape_attrs)
    bx, by, bw, bh = sdata['box']
    ET.SubElement(shape_elem, f"{{{NS_DC}}}Bounds", {
        "x": str(bx), "y": str(by), "width": str(bw), "height": str(bh)
    })
    if sdata.get('label'):
        lx, ly, lw, lh = sdata['label']
        label_elem = ET.SubElement(shape_elem, f"{{{NS_BPMNDI}}}BPMNLabel")
        ET.SubElement(label_elem, f"{{{NS_DC}}}Bounds", {
            "x": str(lx), "y": str(ly), "width": str(lw), "height": str(lh)
        })

# Add Edges
for eid, edata in edges.items():
    edge_elem = ET.SubElement(plane, f"{{{NS_BPMNDI}}}BPMNEdge", {
        "id": f"{eid}_di", "bpmnElement": eid
    })
    for wp in edata['waypoints']:
        ET.SubElement(edge_elem, f"{{{NS_DI}}}waypoint", {
            "x": str(wp[0]), "y": str(wp[1])
        })
    if edata.get('label'):
        lx, ly, lw, lh = edata['label']
        label_elem = ET.SubElement(edge_elem, f"{{{NS_BPMNDI}}}BPMNLabel")
        ET.SubElement(label_elem, f"{{{NS_DC}}}Bounds", {
            "x": str(lx), "y": str(ly), "width": str(lw), "height": str(lh)
        })

# Output Formatting
xml_str = ET.tostring(root, encoding='utf-8')
pretty_xml = minidom.parseString(xml_str).toprettyxml(indent="  ", encoding="utf-8")

output_path = "DELIVERABLES/TEMPORARY/PROSES-O2A-LAYANAN-INTERNET.bpmn"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
with open(output_path, "wb") as f:
    f.write(pretty_xml)

print(f"SUCCESS: Generated BPMN 2.0 file at {output_path}")
print(f"File size: {os.path.getsize(output_path)} bytes")
