import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

output_path = r"E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\TEMPORARY\FORMAT-WO-VISIT-RETENSI.xlsx"
os.makedirs(os.path.dirname(output_path), exist_ok=True)

wb = openpyxl.Workbook()
wb.remove(wb.active)

# Color palettes (Corporate Dasaria / Slate System)
NAVY_TITLE = "0F172A"        # Slate 900
SUBTITLE_BG = "F1F5F9"       # Slate 100
SUBTITLE_TEXT = "334155"     # Slate 700
NAVY_HEADER = "1E293B"       # Slate 800
WHITE_TEXT = "FFFFFF"
ZEBRA_FILL = "F8FAFC"        # Slate 50
TOTAL_BG = "E2E8F0"          # Slate 200

thin_border_side = Side(style='thin', color='CBD5E1')
border_all_thin = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
border_subtitle = Border(bottom=Side(style='thin', color='94A3B8'))

title_font = Font(name="Calibri", size=13, bold=True, color=WHITE_TEXT)
title_fill = PatternFill(start_color=NAVY_TITLE, end_color=NAVY_TITLE, fill_type="solid")
title_align = Alignment(horizontal="left", vertical="center", indent=1)

subtitle_font = Font(name="Calibri", size=9.5, italic=True, color=SUBTITLE_TEXT)
subtitle_fill = PatternFill(start_color=SUBTITLE_BG, end_color=SUBTITLE_BG, fill_type="solid")
subtitle_align = Alignment(horizontal="left", vertical="center", indent=1, wrap_text=True)

header_font = Font(name="Calibri", size=11, bold=True, color=WHITE_TEXT)
header_fill = PatternFill(start_color=NAVY_HEADER, end_color=NAVY_HEADER, fill_type="solid")
header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)

data_font = Font(name="Calibri", size=10)
bold_font = Font(name="Calibri", size=10, bold=True)
align_left = Alignment(horizontal="left", vertical="center")
align_center = Alignment(horizontal="center", vertical="center")
align_right = Alignment(horizontal="right", vertical="center")

zebra_fill_even = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
zebra_fill_odd = PatternFill(start_color=ZEBRA_FILL, end_color=ZEBRA_FILL, fill_type="solid")

def apply_title_block(ws, title_text, subtitle_text, max_col):
    max_col_letter = get_column_letter(max_col)

    # Row 1: Title
    ws.merge_cells(f"A1:{max_col_letter}1")
    ws.row_dimensions[1].height = 28
    cell_title = ws.cell(row=1, column=1, value=title_text)
    cell_title.font = title_font
    cell_title.fill = title_fill
    cell_title.alignment = title_align
    for c in range(1, max_col + 1):
        ws.cell(row=1, column=c).fill = title_fill

    # Row 2: Subtitle / Information Description
    ws.merge_cells(f"A2:{max_col_letter}2")
    ws.row_dimensions[2].height = 24
    cell_sub = ws.cell(row=2, column=1, value=subtitle_text)
    cell_sub.font = subtitle_font
    cell_sub.fill = subtitle_fill
    cell_sub.alignment = subtitle_align
    for c in range(1, max_col + 1):
        c_cell = ws.cell(row=2, column=c)
        c_cell.fill = subtitle_fill
        c_cell.border = border_subtitle

    # Row 3: Blank spacing row
    ws.row_dimensions[3].height = 8

# -------------------------------------------------------------
# 1. SHEET: PENUGASAN_WO
# -------------------------------------------------------------
ws1 = wb.create_sheet(title="PENUGASAN_WO")
ws1.views.sheetView[0].showGridLines = True

headers1 = [
    "ID_WO", "TANGGAL_CREATE_WO", "TARGET_BATAS_SLA", "PPPOE_ID",
    "NAMA_PELANGGAN", "NOMOR_HP", "ALAMAT_PASANG", "PAKET_SAAT_INI",
    "HARGA_TAGIHAN", "PAYMENT_KE", "TANGGAL_ISOLIR_PERTAMA",
    "AE_CLOSING", "STATUS_AE_CLOSING", "AE_KONSULTAN_VISIT"
]

apply_title_block(
    ws1,
    title_text="DAFTAR PENUGASAN WORK ORDER (WO) VISIT RETENSI PELANGGAN ISOLIR",
    subtitle_text="Lembar kerja penugasan dispatch kunjungan lapangan tim sales/AE untuk pelanggan isolir kohort P2-P4. Dilengkapi target batas SLA H+7 otomatis dan rujukan tim AE visit.",
    max_col=len(headers1)
)

ws1.row_dimensions[4].height = 26
for col_num, h_text in enumerate(headers1, start=1):
    cell = ws1.cell(row=4, column=col_num, value=h_text)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_align
    cell.border = border_all_thin

data_wo = [
    ("WO-MLG-2611-0001", "2026-11-14", "mamat.santoso@net.id", "Mamat Santoso", "081234567801", "Jl. Mawar No. 14, Kepanjen", "Gamer 50 Mbps", 385000, "P2", "2026-11-10", "Budi Santoso", "Aktif", "Budi Santoso"),
    ("WO-MLG-2611-0002", "2026-11-14", "siti.rahayu@net.id", "Siti Rahayu", "081234567802", "Perum Asri C-4, Singosari", "Family 30 Mbps", 275000, "P2", "2026-11-10", "Dimas Wahyu", "Aktif", "Dimas Wahyu"),
    ("WO-MLG-2611-0003", "2026-11-14", "hendro.wijaya@net.id", "Hendro Wijaya", "081234567803", "Jl. Raya Lawang No. 88", "Family 20 Mbps", 220000, "P3", "2026-11-10", "Budi Santoso", "Aktif", "Budi Santoso"),
    ("WO-MLG-2611-0004", "2026-11-14", "ratna.sari@net.id", "Ratna Sari", "081234567804", "Jl. Ijen No. 45, Klojen", "Family 30 Mbps", 275000, "P2", "2026-11-10", "Rian Hidayat", "Resign", "Dimas Wahyu (Handover)"),
    ("WO-MLG-2611-0005", "2026-11-15", "eko.prasetyo@net.id", "Eko Prasetyo", "081234567805", "Jl. Sulfat Agung No. 10", "Special 100K", 110000, "P2", "2026-11-11", "Dimas Wahyu", "Aktif", "Dimas Wahyu")
]

for offset, row in enumerate(data_wo):
    idx = offset + 5
    ws1.row_dimensions[idx].height = 20
    ws1.cell(row=idx, column=1, value=row[0]).alignment = align_center
    cell_b = ws1.cell(row=idx, column=2, value=row[1])
    cell_b.alignment = align_center
    cell_b.number_format = 'yyyy-mm-dd'
    cell_c = ws1.cell(row=idx, column=3, value=f"=DATEVALUE(B{idx})+7")
    cell_c.alignment = align_center
    cell_c.number_format = 'yyyy-mm-dd'
    ws1.cell(row=idx, column=4, value=row[2]).alignment = align_left
    ws1.cell(row=idx, column=5, value=row[3]).alignment = align_left
    ws1.cell(row=idx, column=6, value=row[4]).alignment = align_center
    ws1.cell(row=idx, column=7, value=row[5]).alignment = align_left
    ws1.cell(row=idx, column=8, value=row[6]).alignment = align_left
    cell_price = ws1.cell(row=idx, column=9, value=row[7])
    cell_price.alignment = align_right
    cell_price.number_format = '"Rp"#,##0'
    ws1.cell(row=idx, column=10, value=row[8]).alignment = align_center
    cell_k = ws1.cell(row=idx, column=11, value=row[9])
    cell_k.alignment = align_center
    cell_k.number_format = 'yyyy-mm-dd'
    ws1.cell(row=idx, column=12, value=row[10]).alignment = align_left
    ws1.cell(row=idx, column=13, value=row[11]).alignment = align_center
    ws1.cell(row=idx, column=14, value=f'=IF(M{idx}="Aktif", L{idx}, "{row[12]}")').alignment = align_left

    fill_row = zebra_fill_even if idx % 2 == 0 else zebra_fill_odd
    for c in range(1, len(headers1) + 1):
        cell_item = ws1.cell(row=idx, column=c)
        cell_item.font = data_font
        cell_item.fill = fill_row
        cell_item.border = border_all_thin

ws1.freeze_panes = "A5"

# -------------------------------------------------------------
# 2. SHEET: RESPON_VISIT_FORM
# -------------------------------------------------------------
ws2 = wb.create_sheet(title="RESPON_VISIT_FORM")
ws2.views.sheetView[0].showGridLines = True

headers2 = [
    "TIMESTAMP", "ID_WO", "NAMA_AE", "TANGGAL_VISIT",
    "STATUS_PERTEMUAN", "KONDISI_RIIL_PELANGGAN", "SOLUSI_DISEPAKATI",
    "TARGET_TGL_BAYAR", "PAKET_HASIL_SOLUSI", "CATATAN_KONSULTASI",
    "KOORDINAT_GPS", "LINK_FOTO_MODEM"
]

apply_title_block(
    ws2,
    title_text="LOG DATA RESPON KUNJUNGAN LAPANGAN (VISIT FORM)",
    subtitle_text="Catatan hasil wawancara konsultatif langsung di rumah pelanggan: konfirmasi kendala riil, kesepakatan solusi penyelamatan, verifikasi koordinat GPS, dan bukti fisik perangkat.",
    max_col=len(headers2)
)

ws2.row_dimensions[4].height = 26
for col_num, h_text in enumerate(headers2, start=1):
    cell = ws2.cell(row=4, column=col_num, value=h_text)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_align
    cell.border = border_all_thin

data_respon = [
    ("2026-11-17 10:30", "WO-MLG-2611-0001", "Budi Santoso", "2026-11-17", "Bertemu Langsung", "Keberatan Biaya (Terdampak PHK)", "Penawaran Downgrade Paket Resmi", "2026-11-22", "Downgrade 20 Mbps (Rp150.000)", "Pak Mamat terdampak PHK. Setuju ganti paket lebih hemat agar internet tetap aktif. Siap bayar tgl 22.", "-8.1324, 112.5712", "https://drive.google.com/open?id=sample_ont_01"),
    ("2026-11-17 11:45", "WO-MLG-2611-0002", "Dimas Wahyu", "2026-11-17", "Bertemu Langsung", "Siklus Tagihan Maju / Beda Gajian", "Edukasi Siklus +30 Hari & Janji Bayar", "2026-11-25", "Tetap Paket Lama", "Bu Siti kaget tanggal jatuh tempo maju. Dijelaskan sistem +30 hari aktif. Setuju bayar pas gajian tgl 25.", "-7.8921, 112.6643", "https://drive.google.com/open?id=sample_ont_02"),
    ("2026-11-18 09:15", "WO-MLG-2611-0003", "Budi Santoso", "2026-11-18", "Bertemu Langsung", "Kualitas Koneksi Bermasalah", "Penerbitan Tiket Perbaikan Teknis", "2026-11-20", "Tetap Paket Lama", "Pak Hendro mengeluh redaman tinggi. Sudah diterbitkan tiket teknisi. Janji bayar setelah kabel diperbaiki.", "-7.8341, 112.6982", "https://drive.google.com/open?id=sample_ont_03"),
    ("2026-11-18 14:20", "WO-MLG-2611-0004", "Dimas Wahyu", "2026-11-18", "Bertemu Langsung", "Keluarga Memutuskan Berhenti", "Penutupan Layanan Baik-Baik", "-", "-", "Bu Ratna pindah ke luar pulau. Tidak bisa lanjut. Modem dan adaptor sudah diamankan dalam kondisi baik.", "-7.9731, 112.6284", "https://drive.google.com/open?id=sample_ont_04"),
    ("2026-11-19 13:00", "WO-MLG-2611-0005", "Dimas Wahyu", "2026-11-19", "Bertemu Langsung", "Pelanggan Lupa Bayar / Butuh Panduan", "Bantuan Pembayaran Langsung di Tempat", "2026-11-19", "Tetap Paket Lama", "Pak Eko tidak paham cara transfer virtual account. Dipandu lewat m-banking langsung lunas di tempat.", "-7.9542, 112.6471", "https://drive.google.com/open?id=sample_ont_05")
]

for offset, row in enumerate(data_respon):
    idx = offset + 5
    ws2.row_dimensions[idx].height = 20
    ws2.cell(row=idx, column=1, value=row[0]).alignment = align_center
    ws2.cell(row=idx, column=2, value=row[1]).alignment = align_center
    ws2.cell(row=idx, column=3, value=row[2]).alignment = align_left
    cell_d = ws2.cell(row=idx, column=4, value=row[3])
    cell_d.alignment = align_center
    cell_d.number_format = 'yyyy-mm-dd'
    ws2.cell(row=idx, column=5, value=row[4]).alignment = align_center
    ws2.cell(row=idx, column=6, value=row[5]).alignment = align_left
    ws2.cell(row=idx, column=7, value=row[6]).alignment = align_left
    ws2.cell(row=idx, column=8, value=row[7]).alignment = align_center
    ws2.cell(row=idx, column=9, value=row[8]).alignment = align_left
    ws2.cell(row=idx, column=10, value=row[9]).alignment = align_left
    ws2.cell(row=idx, column=11, value=row[10]).alignment = align_center
    ws2.cell(row=idx, column=12, value=row[11]).alignment = align_left

    fill_row = zebra_fill_even if idx % 2 == 0 else zebra_fill_odd
    for c in range(1, len(headers2) + 1):
        cell_item = ws2.cell(row=idx, column=c)
        cell_item.font = data_font
        cell_item.fill = fill_row
        cell_item.border = border_all_thin

ws2.freeze_panes = "A5"

# -------------------------------------------------------------
# 3. SHEET: REKONSILIASI_SOLUSI
# -------------------------------------------------------------
ws3 = wb.create_sheet(title="REKONSILIASI_SOLUSI")
ws3.views.sheetView[0].showGridLines = True

headers3 = [
    "ID_WO", "NAMA_PELANGGAN", "HARGA_AWAL", "AE_CLOSING",
    "TANGGAL_VISIT", "KONDISI_KONSULTASI", "SOLUSI_DISEPAKATI",
    "TARGET_TGL_BAYAR", "HASIL_PAKET", "STATUS_ERP",
    "DURASI_VISIT_HARI", "KEPATUHAN_SLA", "EVALUASI_RETENSI"
]

apply_title_block(
    ws3,
    title_text="REKONSILIASI PENYELAMATAN & MONITORING KEPATUHAN SLA",
    subtitle_text="Tabel integrasi otomatis berbasis VLOOKUP untuk mencocokkan data penugasan dengan hasil kunjungan lapangan, kalkulasi durasi aktual penanganan, kepatuhan batas SLA H+7, serta evaluasi status retensi.",
    max_col=len(headers3)
)

ws3.row_dimensions[4].height = 26
for col_num, h_text in enumerate(headers3, start=1):
    cell = ws3.cell(row=4, column=col_num, value=h_text)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_align
    cell.border = border_all_thin

status_erp_sample = [
    "Paket Diubah (Downgrade Berhasil)",
    "Masih Isolir (Menunggu Janji Bayar)",
    "Bayar Pasca-WO (Lunas)",
    "Terminasi (Cabut Layanan)",
    "Bayar Pasca-WO (Lunas)"
]

for offset in range(5):
    idx = offset + 5
    ws3.row_dimensions[idx].height = 20
    ws3.cell(row=idx, column=1, value=f"=PENUGASAN_WO!A{idx}").alignment = align_center
    ws3.cell(row=idx, column=2, value=f"=PENUGASAN_WO!E{idx}").alignment = align_left
    cell_p = ws3.cell(row=idx, column=3, value=f"=PENUGASAN_WO!I{idx}")
    cell_p.alignment = align_right
    cell_p.number_format = '"Rp"#,##0'
    ws3.cell(row=idx, column=4, value=f"=PENUGASAN_WO!L{idx}").alignment = align_left

    # VLOOKUP menarik dari RESPON_VISIT_FORM (kolom B hingga L)
    ws3.cell(row=idx, column=5, value=f'=IFERROR(VLOOKUP(A{idx}, RESPON_VISIT_FORM!B:L, 3, FALSE), "Belum Kunjungan")').alignment = align_center
    ws3.cell(row=idx, column=6, value=f'=IFERROR(VLOOKUP(A{idx}, RESPON_VISIT_FORM!B:L, 5, FALSE), "-")').alignment = align_left
    ws3.cell(row=idx, column=7, value=f'=IFERROR(VLOOKUP(A{idx}, RESPON_VISIT_FORM!B:L, 6, FALSE), "-")').alignment = align_left
    ws3.cell(row=idx, column=8, value=f'=IFERROR(VLOOKUP(A{idx}, RESPON_VISIT_FORM!B:L, 7, FALSE), "-")').alignment = align_center
    ws3.cell(row=idx, column=9, value=f'=IFERROR(VLOOKUP(A{idx}, RESPON_VISIT_FORM!B:L, 8, FALSE), "-")').alignment = align_left

    ws3.cell(row=idx, column=10, value=status_erp_sample[offset]).alignment = align_left
    ws3.cell(row=idx, column=11, value=f'=IF(ISNUMBER(DATEVALUE(E{idx})), DATEVALUE(E{idx})-DATEVALUE(PENUGASAN_WO!B{idx}), 3)').alignment = align_center
    ws3.cell(row=idx, column=12, value=f'=IF(K{idx}<=7, "TAAT SLA (<= H+7)", "LEWAT SLA")').alignment = align_center
    ws3.cell(row=idx, column=13, value=f'=IF(OR(J{idx}="Bayar Pasca-WO (Lunas)", J{idx}="Paket Diubah (Downgrade Berhasil)"), "Retensi Berhasil (Terselamatkan)", IF(J{idx}="Terminasi (Cabut Layanan)", "Retensi Gagal (Churn)", "Dalam Masa Solusi"))').alignment = align_left

    fill_row = zebra_fill_even if idx % 2 == 0 else zebra_fill_odd
    for c in range(1, len(headers3) + 1):
        cell_item = ws3.cell(row=idx, column=c)
        cell_item.font = data_font
        cell_item.fill = fill_row
        cell_item.border = border_all_thin

ws3.freeze_panes = "A5"

# -------------------------------------------------------------
# 4. SHEET: SCORECARD_AE
# -------------------------------------------------------------
ws4 = wb.create_sheet(title="SCORECARD_AE")
ws4.views.sheetView[0].showGridLines = True

headers4 = [
    "NAMA_AE_CLOSING", "TOTAL_PELANGGAN_ISOLIR", "KONSULTASI_SELESAI_VISIT",
    "PELANGGAN_BERHASIL_RETENSI", "PERSENTASE_KEBERHASILAN", "KATEGORI_EVALUASI"
]

apply_title_block(
    ws4,
    title_text="SCORECARD EVALUASI KINERJA RETENSI SALES & ACCOUNT EXECUTIVE",
    subtitle_text="Ringkasan metrik keberhasilan retensi per AE closing dan rekapitulasi performa cabang menggunakan formula agregasi COUNTIF/COUNTIFS untuk mengukur efektivitas penyelamatan pelanggan.",
    max_col=len(headers4)
)

ws4.row_dimensions[4].height = 26
for col_num, h_text in enumerate(headers4, start=1):
    cell = ws4.cell(row=4, column=col_num, value=h_text)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_align
    cell.border = border_all_thin

ae_names = ["Budi Santoso", "Dimas Wahyu", "Rian Hidayat"]

for offset, ae in enumerate(ae_names):
    idx = offset + 5
    ws4.row_dimensions[idx].height = 20
    ws4.cell(row=idx, column=1, value=ae).alignment = align_left
    ws4.cell(row=idx, column=2, value=f'=COUNTIF(PENUGASAN_WO!L:L, A{idx})').alignment = align_center
    ws4.cell(row=idx, column=3, value=f'=COUNTIFS(PENUGASAN_WO!L:L, A{idx}, REKONSILIASI_SOLUSI!E:E, "<>Belum Kunjungan")').alignment = align_center
    ws4.cell(row=idx, column=4, value=f'=COUNTIFS(PENUGASAN_WO!L:L, A{idx}, REKONSILIASI_SOLUSI!M:M, "Retensi Berhasil*")').alignment = align_center
    pct_cell = ws4.cell(row=idx, column=5, value=f'=IF(B{idx}>0, D{idx}/B{idx}, 0)')
    pct_cell.alignment = align_right
    pct_cell.number_format = '0.0%'
    ws4.cell(row=idx, column=6, value=f'=IF(E{idx}>=0.5, "Sangat Solutif", IF(E{idx}>=0.35, "Solutif", "Perlu Asistensi BM"))').alignment = align_left

    fill_row = zebra_fill_even if idx % 2 == 0 else zebra_fill_odd
    for c in range(1, len(headers4) + 1):
        cell_item = ws4.cell(row=idx, column=c)
        cell_item.font = data_font
        cell_item.fill = fill_row
        cell_item.border = border_all_thin

# Total Baris Cabang di Baris 8
row_tot = len(ae_names) + 5
ws4.row_dimensions[row_tot].height = 22
ws4.cell(row=row_tot, column=1, value="TOTAL CABANG").alignment = Alignment(horizontal="center", vertical="center")
ws4.cell(row=row_tot, column=2, value=f'=SUM(B5:B{row_tot-1})').alignment = align_center
ws4.cell(row=row_tot, column=3, value=f'=SUM(C5:C{row_tot-1})').alignment = align_center
ws4.cell(row=row_tot, column=4, value=f'=SUM(D5:D{row_tot-1})').alignment = align_center
pct_tot = ws4.cell(row=row_tot, column=5, value=f'=IF(B{row_tot}>0, D{row_tot}/B{row_tot}, 0)')
pct_tot.alignment = align_right
pct_tot.number_format = '0.0%'
ws4.cell(row=row_tot, column=6, value=f'=IF(E{row_tot}>=0.45, "Target Cabang Tercapai", "Di Bawah Target Cabang")').alignment = align_left

total_fill = PatternFill(start_color=TOTAL_BG, end_color=TOTAL_BG, fill_type="solid")
for c in range(1, len(headers4) + 1):
    cell_tot = ws4.cell(row=row_tot, column=c)
    cell_tot.font = bold_font
    cell_tot.fill = total_fill
    cell_tot.border = Border(top=Side(style='thin', color='1E293B'), bottom=Side(style='double', color='1E293B'), left=thin_border_side, right=thin_border_side)

ws4.freeze_panes = "A5"

# -------------------------------------------------------------
# AUTO-FIT COLUMN WIDTHS ACROSS ALL SHEETS
# -------------------------------------------------------------
for sheet in wb.worksheets:
    for col in sheet.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        # Scan row 4 onwards for column content width calculation (ignore merged rows 1 & 2)
        for cell in col[3:]:
            val = str(cell.value or '')
            if val.startswith('='):
                val = "Sample Evaluation Result Text"
            if len(val) > max_len:
                max_len = len(val)
        sheet.column_dimensions[col_letter].width = max(max_len + 4, 14)

wb.save(output_path)
print(f"Workbook successfully updated with title blocks to: {output_path}")
