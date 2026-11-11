# Comprehensive Generator and Quality Gate for O2A Internet Service BPMN 2.0
# Generates: DELIVERABLES/TEMPORARY/PROSES-O2A-LAYANAN-INTERNET.bpmn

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
shapes['Finance_Boundary_Timeout']    = {'box': (3767, 627, 36, 36), 'label': (3725, 610, 120, 14)} # attached boundary event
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

# Check collisions
shape_errs = 0
shape_keys = list(shapes.keys())
for i in range(len(shape_keys)):
    for j in range(i+1, len(shape_keys)):
        k1, k2 = shape_keys[i], shape_keys[j]
        s1, s2 = shapes[k1], shapes[k2]
        if s1.get('is_part') or s2.get('is_part') or s1.get('is_lane') or s2.get('is_lane'):
            continue
        # Boundary event attached to task can overlap its border
        if k1 == 'Finance_Boundary_Timeout' and k2 == 'Finance_Task_TungguBayar':
            continue
        if k2 == 'Finance_Boundary_Timeout' and k1 == 'Finance_Task_TungguBayar':
            continue
        if overlap(s1['box'], s2['box']):
            print(f"COLLISION DETECTED between {k1} and {k2}!")
            shape_errs += 1

label_errs = 0
for k, s in shapes.items():
    if s.get('label'):
        for k2, s2 in shapes.items():
            if s2.get('is_part') or s2.get('is_lane'):
                continue
            if k == k2:
                continue
            if overlap(s['label'], s2['box']):
                print(f"LABEL COLLISION: label of {k} overlaps shape {k2}!")
                label_errs += 1

print(f"Total shape collisions: {shape_errs}")
print(f"Total label collisions: {label_errs}")
if shape_errs > 0 or label_errs > 0:
    print("WARNING: Geometri belum sempurna, perbaiki koordinat!")
else:
    print("GEOMETRI PRAGMATIS 100% SEMPURNA (Zero Collisions)!")
