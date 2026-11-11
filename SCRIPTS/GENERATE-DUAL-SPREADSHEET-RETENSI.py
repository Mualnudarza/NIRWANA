import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

DIR_DELIVERABLE = r"E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\TATA-KELOLA-RETENSI-KOHORT"
os.makedirs(DIR_DELIVERABLE, exist_ok=True)

PATH_CABANG = os.path.join(DIR_DELIVERABLE, "SPREADSHEET-MONITORING-CABANG.xlsx")
PATH_ALL_BRANCH = os.path.join(DIR_DELIVERABLE, "SPREADSHEET-REKAPAN-ALL-BRANCH.xlsx")

# Palet Warna Korporat Dasaria (Slate / Navy Design System)
NAVY_TITLE = "0F172A"       # Slate 900
SUBTITLE_BG = "F1F5F9"      # Slate 100
SUBTITLE_TEXT = "334155"    # Slate 700
NAVY_HEADER = "1E293B"      # Slate 800
WHITE_TEXT = "FFFFFF"
ZEBRA_FILL = "F8FAFC"       # Slate 50
TOTAL_BG = "E2E8F0"         # Slate 200

# Group Header Fills
GRP_ERP = "1E3A8A"          # Deep Blue (ERP Data)
GRP_VISIT = "0F766E"        # Teal (Visit Lapangan)
GRP_CLOSING = "B45309"      # Amber/Bronze (Closing & Bayar)
GRP_KPI = "065F46"          # Forest Emerald (KPI All Branch)

# Card Fills (Row 4-6)
CARD_BLUE_BG = "EFF6FF"
CARD_BLUE_BORDER = "3B82F6"
CARD_TEAL_BG = "F0FDFA"
CARD_TEAL_BORDER = "14B8A6"
CARD_GREEN_BG = "F0FDF4"
CARD_GREEN_BORDER = "22C55E"
CARD_AMBER_BG = "FFFBEB"
CARD_AMBER_BORDER = "F59E0B"
CARD_PURPLE_BG = "FAF5FF"
CARD_PURPLE_BORDER = "A855F7"

thin_border_side = Side(style='thin', color='CBD5E1')
border_all_thin = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
border_header_group = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=Side(style='medium', color='FFFFFF'))

font_title = Font(name="Calibri", size=13, bold=True, color=WHITE_TEXT)
font_subtitle = Font(name="Calibri", size=9.5, italic=True, color=SUBTITLE_TEXT)
font_group_header = Font(name="Calibri", size=11, bold=True, color=WHITE_TEXT)
font_col_header = Font(name="Calibri", size=10, bold=True, color=WHITE_TEXT)
font_data = Font(name="Calibri", size=10)
font_data_bold = Font(name="Calibri", size=10, bold=True)
font_total_bold = Font(name="Calibri", size=11, bold=True, color=NAVY_TITLE)

align_left = Alignment(horizontal="left", vertical="center")
align_center = Alignment(horizontal="center", vertical="center")
align_right = Alignment(horizontal="right", vertical="center")
align_header = Alignment(horizontal="center", vertical="center", wrap_text=True)

fill_title = PatternFill(start_color=NAVY_TITLE, end_color=NAVY_TITLE, fill_type="solid")
fill_subtitle = PatternFill(start_color=SUBTITLE_BG, end_color=SUBTITLE_BG, fill_type="solid")
fill_header = PatternFill(start_color=NAVY_HEADER, end_color=NAVY_HEADER, fill_type="solid")
fill_zebra_even = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
fill_zebra_odd = PatternFill(start_color=ZEBRA_FILL, end_color=ZEBRA_FILL, fill_type="solid")
fill_total = PatternFill(start_color=TOTAL_BG, end_color=TOTAL_BG, fill_type="solid")

def apply_title_block(ws, title_text, subtitle_text, max_col):
    max_col_letter = get_column_letter(max_col)
    ws.merge_cells(f"A1:{max_col_letter}1")
    ws.row_dimensions[1].height = 28
    c1 = ws.cell(row=1, column=1, value=title_text)
    c1.font = font_title
    c1.fill = fill_title
    c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for c in range(1, max_col + 1):
        ws.cell(row=1, column=c).fill = fill_title

    ws.merge_cells(f"A2:{max_col_letter}2")
    ws.row_dimensions[2].height = 22
    c2 = ws.cell(row=2, column=1, value=subtitle_text)
    c2.font = font_subtitle
    c2.fill = fill_subtitle
    c2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for c in range(1, max_col + 1):
        ws.cell(row=2, column=c).fill = fill_subtitle

def build_monitoring_cabang(wb):
    ws = wb.create_sheet(title="MONITORING_CABANG")
    ws.views.sheetView[0].showGridLines = True
    max_col = 22
    apply_title_block(
        ws,
        "MONITORING WORK ORDER VISIT ISOLIR - CABANG MALANG (KOHORT P1-P4)",
        "Sistem Pengendalian Churn & Action Tracker Kunjungan Cabang - Terintegrasi Google Form Lapangan & Rewrite Otomatis",
        max_col
    )

    # KPI Summary Cards (Row 4-6)
    cards = [
        ("TOTAL PELANGGAN ISOLIR", "=COUNTA(C10:C30)", 2, 4, CARD_BLUE_BG, CARD_BLUE_BORDER, "0"),
        ("SUDAH DIKUNJUNGI", '=COUNTIF(K10:K30, "Sudah Dikunjungi")', 6, 8, CARD_TEAL_BG, CARD_TEAL_BORDER, "0"),
        ("BERHASIL DISELAMATKAN", '=COUNTIF(V10:V30, "CLOSED (Terselamatkan)")', 10, 12, CARD_GREEN_BG, CARD_GREEN_BORDER, "0"),
        ("MENUNGGU PROSES / OPEN", '=COUNTIF(V10:V30, "OPEN")', 14, 16, CARD_AMBER_BG, CARD_AMBER_BORDER, "0"),
    ]
    for label, formula, start_c, end_c, bg_color, border_color, num_fmt in cards:
        ws.merge_cells(start_row=4, start_column=start_c, end_row=4, end_column=end_c)
        ws.merge_cells(start_row=5, start_column=start_c, end_row=6, end_column=end_c)
        c_lbl = ws.cell(row=4, column=start_c, value=label)
        c_lbl.font = Font(name="Calibri", size=9, bold=True, color="475569")
        c_lbl.alignment = align_center
        c_val = ws.cell(row=5, column=start_c, value=formula)
        c_val.font = Font(name="Calibri", size=16, bold=True, color=NAVY_TITLE)
        c_val.alignment = align_center
        c_val.number_format = num_fmt

        card_fill = PatternFill(start_color=bg_color, end_color=bg_color, fill_type="solid")
        card_border = Border(
            left=Side(style='medium', color=border_color),
            right=Side(style='medium', color=border_color),
            top=Side(style='medium', color=border_color),
            bottom=Side(style='medium', color=border_color)
        )
        for r in range(4, 7):
            for c in range(start_c, end_c + 1):
                ws.cell(row=r, column=c).fill = card_fill
                ws.cell(row=r, column=c).border = card_border

    # Status Legend (Col 18-22, Row 4-6)
    ws.merge_cells("R4:V4")
    c_leg = ws.cell(row=4, column=18, value="LEGENDA WARNA STATUS OPERASIONAL")
    c_leg.font = Font(name="Calibri", size=9, bold=True, color="334155")
    c_leg.alignment = align_center
    ws.cell(row=4, column=18).fill = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")

    legends = [
        (5, 18, 19, "● CLOSED (Terselamatkan)", "15803D", "F0FDF4"),
        (5, 20, 22, "● CLOSED (Terminate)", "475569", "F8FAFC"),
        (6, 18, 19, "● OPEN (Dalam Proses)", "B45309", "FFFBEB"),
        (6, 20, 22, "● SCHEDULED (Visit Ulang)", "4338CA", "EEF2FF")
    ]
    for r, sc, ec, txt, f_col, b_col in legends:
        ws.merge_cells(start_row=r, start_column=sc, end_row=r, end_column=ec)
        cl = ws.cell(row=r, column=sc, value=txt)
        cl.font = Font(name="Calibri", size=8.5, bold=True, color=f_col)
        cl.alignment = align_center
        for c in range(sc, ec + 1):
            ws.cell(row=r, column=c).fill = PatternFill(start_color=b_col, end_color=b_col, fill_type="solid")
            ws.cell(row=r, column=c).border = border_all_thin

    # Row 8: Group Headers
    ws.row_dimensions[8].height = 24
    groups = [
        (1, 10, "1. DATA AWAL WO DARI BILLING CABANG (ERP)", GRP_ERP),
        (11, 19, "2. STATUS & HASIL VISIT TERKINI (Otomatis dari Form Terakhir - Rewrite)", GRP_VISIT),
        (20, 22, "3. STATUS PEMBAYARAN & CLOSING WO (Validasi Cabang / BM)", GRP_CLOSING)
    ]
    for sc, ec, text, color in groups:
        ws.merge_cells(start_row=8, start_column=sc, end_row=8, end_column=ec)
        cell = ws.cell(row=8, column=sc, value=text)
        cell.font = font_group_header
        cell.alignment = align_header
        fill_grp = PatternFill(start_color=color, end_color=color, fill_type="solid")
        for c in range(sc, ec + 1):
            ws.cell(row=8, column=c).fill = fill_grp
            ws.cell(row=8, column=c).border = border_header_group

    # Row 9: Column Headers
    headers = [
        ("No", 5),
        ("Tanggal Create WO", 15),
        ("PPPoE (ID Pelanggan)", 18),
        ("Nama Pelanggan", 20),
        ("No. WhatsApp / HP", 16),
        ("Titik Koordinat / Alamat", 30),
        ("Paket Internet", 15),
        ("Harga Paket", 14),
        ("Payment Ke-", 13),
        ("AE Closing (Pemilik)", 18),
        ("Status Visit", 16),
        ("Jumlah Visit", 13),
        ("Tgl Visit Terakhir", 16),
        ("AE Pelaksana Visit", 18),
        ("Validasi Fisik", 18),
        ("Pain Point Utama", 18),
        ("Kelompok Detail Kendala", 28),
        ("Kategori Upaya", 16),
        ("Rencana Tgl Bayar", 16),
        ("Status Bayar Kasir", 22),
        ("Tindak Lanjut Cabang", 28),
        ("Status Akhir WO", 22)
    ]
    ws.row_dimensions[9].height = 28
    for col_idx, (h_name, width) in enumerate(headers, 1):
        cell = ws.cell(row=9, column=col_idx, value=h_name)
        cell.font = font_col_header
        cell.fill = fill_header
        cell.alignment = align_header
        cell.border = border_all_thin
        col_letter = get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = max(width, len(h_name) + 3)

    # Sample Data (Rows 10-14)
    # Notice: Row 10 is 'griya-mlg-00124' which is visited TWICE in RESPON_FORM_VISIT.
    # The XLOOKUP bottom-up automatically pulls the 2nd visit, and Jumlah Visit = 2!
    sample_rows = [
        [
            1, "15/11/2026", "griya-mlg-00124", "Mamat Santoso", "0812-3456-7890",
            "Jl. Mawar No. 14, Kepanjen (-8.1342, 112.5712)", "50 Mbps", 385000, "P2", "Budi Santoso",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C10)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C10)',
            '=IFERROR(_xlfn.XLOOKUP(C10, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$A$5:$A$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C10, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$C$5:$C$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C10, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$H$5:$H$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C10, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$Q$5:$Q$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C10, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$R$5:$R$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C10, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$S$5:$S$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C10, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$T$5:$T$100, "-", 0, -1), "-")',
            "Lunas (Paket Disesuaikan)", "Paket resmi diubah ke 20 Mbps Rp150.000 di billing pasca re-visit.", "CLOSED (Terselamatkan)"
        ],
        [
            2, "15/11/2026", "griya-mlg-00188", "Bu Siti Rahayu", "0813-9876-5432",
            "Perum Asri C-4, Singosari (-7.8921, 112.6654)", "30 Mbps", 275000, "P3", "Dimas Wahyu",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C11)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C11)',
            '=IFERROR(_xlfn.XLOOKUP(C11, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$A$5:$A$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C11, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$C$5:$C$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C11, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$H$5:$H$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C11, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$Q$5:$Q$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C11, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$R$5:$R$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C11, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$S$5:$S$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C11, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$T$5:$T$100, "-", 0, -1), "-")',
            "Menunggu Pembayaran", "Menunggu tanggal gajian Bu Siti (tgl 25). Dijadwalkan follow up.", "OPEN"
        ],
        [
            3, "16/11/2026", "griya-mlg-00205", "Pak Hendro", "0821-4567-8912",
            "Jl. Raya Lawang No. 88 (-7.8341, 112.6987)", "20 Mbps", 165000, "P2", "Budi Santoso",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C12)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C12)',
            '=IFERROR(_xlfn.XLOOKUP(C12, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$A$5:$A$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C12, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$C$5:$C$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C12, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$H$5:$H$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C12, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$Q$5:$Q$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C12, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$R$5:$R$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C12, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$S$5:$S$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C12, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$T$5:$T$100, "-", 0, -1), "-")',
            "Lunas (Aktif Kembali)", "Teknisi ganti dropcore, pelanggan langsung melunasi melalui VA.", "CLOSED (Terselamatkan)"
        ],
        [
            4, "16/11/2026", "griya-mlg-00098", "Bu Ratna Sari", "0857-1234-9988",
            "Jl. Ijen No. 45, Klojen (-7.9732, 112.6241)", "30 Mbps", 275000, "P4", "Rian Pratama",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C13)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C13)',
            '=IFERROR(_xlfn.XLOOKUP(C13, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$A$5:$A$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C13, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$C$5:$C$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C13, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$H$5:$H$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C13, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$Q$5:$Q$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C13, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$R$5:$R$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C13, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$S$5:$S$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C13, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$T$5:$T$100, "-", 0, -1), "-")',
            "Batal Bayar (Terminate)", "Pindah ke Jakarta. Rumah kosong. Modem & adaptor ditarik ke kantor.", "CLOSED (Terminate)"
        ],
        [
            5, "17/11/2026", "griya-mlg-00310", "Pak Eko Prasetyo", "0818-0987-1122",
            "Jl. Sulfat Agung No. 10 (-7.9542, 112.6510)", "Paket 100K", 110000, "P2", "Dimas Wahyu",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C14)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=COUNTIF(RESPON_FORM_VISIT!$D$5:$D$100, C14)',
            '=IFERROR(_xlfn.XLOOKUP(C14, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$A$5:$A$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C14, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$C$5:$C$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C14, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$H$5:$H$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C14, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$Q$5:$Q$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C14, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$R$5:$R$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C14, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$S$5:$S$100, "-", 0, -1), "-")',
            '=IFERROR(_xlfn.XLOOKUP(C14, RESPON_FORM_VISIT!$D$5:$D$100, RESPON_FORM_VISIT!$T$5:$T$100, "-", 0, -1), "-")',
            "Lunas (Aktif Kembali)", "Dipandu langsung cara bayar m-banking oleh AE saat kunjungan.", "CLOSED (Terselamatkan)"
        ]
    ]

    for row_idx, r_data in enumerate(sample_rows, 10):
        ws.row_dimensions[row_idx].height = 20
        row_fill = fill_zebra_even if row_idx % 2 == 0 else fill_zebra_odd
        for col_idx, val in enumerate(r_data, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            cell.font = font_data
            cell.fill = row_fill
            cell.border = border_all_thin

            if col_idx in [1, 2, 9, 11, 12, 13, 15, 18, 19]:
                cell.alignment = align_center
            elif col_idx == 8:
                cell.alignment = align_right
                cell.number_format = '"Rp"#,##0'
            else:
                cell.alignment = align_left

            if col_idx == 11:
                cell.font = font_data_bold
            if col_idx == 22:
                cell.font = font_data_bold
                if val == "CLOSED (Terselamatkan)":
                    cell.fill = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
                    cell.font = Font(name="Calibri", size=10, bold=True, color="166534")
                elif val == "CLOSED (Terminate)":
                    cell.fill = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
                    cell.font = Font(name="Calibri", size=10, bold=True, color="475569")
                elif val == "OPEN":
                    cell.fill = PatternFill(start_color="FEF9C3", end_color="FEF9C3", fill_type="solid")
                    cell.font = Font(name="Calibri", size=10, bold=True, color="854D0E")

    # Data Validations (Dropdowns)
    dv_paket = DataValidation(
        type="list",
        formula1='"10 Mbps,20 Mbps,30 Mbps,50 Mbps,100 Mbps,Paket 100K,Paket Spesial"',
        allow_blank=True
    )
    dv_paket.error = "Pilih paket internet dari daftar yang valid."
    dv_paket.errorTitle = "Paket Tidak Valid"
    ws.add_data_validation(dv_paket)
    dv_paket.add("G10:G100")

    dv_payment = DataValidation(
        type="list",
        formula1='"P1,P2,P3,P4"',
        allow_blank=True
    )
    ws.add_data_validation(dv_payment)
    dv_payment.add("I10:I100")

    dv_bayar = DataValidation(
        type="list",
        formula1='"Menunggu Pembayaran,Lunas (Aktif Kembali),Lunas (Paket Disesuaikan),Batal Bayar (Terminate),Cicilan Disetujui"',
        allow_blank=True
    )
    ws.add_data_validation(dv_bayar)
    dv_bayar.add("T10:T100")

    dv_status_wo = DataValidation(
        type="list",
        formula1='"OPEN,CLOSED (Terselamatkan),CLOSED (Terminate),SCHEDULED (Visit Ulang)"',
        allow_blank=True
    )
    ws.add_data_validation(dv_status_wo)
    dv_status_wo.add("V10:V100")

def build_respon_form_visit(ws, is_master=False):
    ws.views.sheetView[0].showGridLines = True
    max_col = 20
    sub_title = "Log Kiriman Terpusat dari Seluruh AE Lapangan (Sumber Data Otomatis Master All Branch)" if is_master else "Rekaman Otomatis Kiriman Google Form / Modul Mobile AE Lapangan (Sumber Data Otomatis Sheet 1)"
    title = "LOG MASTER RESPON FORMULIR VISIT ISOLIR NASIONAL" if is_master else "LOG RESPON FORMULIR VISIT ISOLIR LAPANGAN"
    apply_title_block(ws, title, sub_title, max_col)

    headers = [
        ("Timestamp", 18),
        ("Cabang", 14),
        ("Nama AE Pelaksana", 18),
        ("PPPoE (Token Pelanggan)", 20),
        ("Nama Pelanggan", 20),
        ("Urutan Visit Hari Ini", 18),
        ("Bukti Foto Modem", 22),
        ("Validasi GPS Lokasi", 22),
        ("[T1] Kondisi Layanan", 16),
        ("[T2] Kendala Layanan", 18),
        ("[T3] Identifikasi Kepuasan", 18),
        ("[T4] Konfirmasi Kelanjutan", 18),
        ("[T5] Kendala Pembayaran", 20),
        ("[T6] Risiko Berhenti (Opsional)", 25),
        ("[T7] Solusi Retensi (Opsional)", 25),
        ("Catatan Hasil Visit (Visit Lanjutan)", 30),
        ("Kategori Pain Point", 18),
        ("Kelompok Detail Kendala", 30),
        ("Kategori Upaya", 16),
        ("Rencana Tanggal Bayar", 18)
    ]

    ws.row_dimensions[4].height = 28
    for col_idx, (h_name, width) in enumerate(headers, 1):
        cell = ws.cell(row=4, column=col_idx, value=h_name)
        cell.font = font_col_header
        cell.fill = fill_header
        cell.alignment = align_header
        cell.border = border_all_thin
        col_letter = get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = max(width, len(h_name) + 2)

    sample_responses = [
        [
            "17/11/2026 09:30:15", "Malang", "Budi Santoso", "griya-mlg-00124", "Mamat Santoso",
            "Visit Pertama Hari Ini", "Terunggah (foto_modem_124.jpg)", "Valid (-8.1341, 112.5714)",
            "Lancar", "Tidak Ada", "Terlalu Mahal", "Masih Pikir-pikir", "Keberatan Nominal",
            "Kena PHK merasa paket 385rb terlalu berat", "Ditawarkan downgrade resmi ke 20 Mbps Rp150.000",
            "-", "Financial", "Penghasilan terganggu (nganggur/usaha sepi)", "Bisa diupayakan", "20/11/2026"
        ],
        [
            "17/11/2026 11:15:40", "Malang", "Dimas Wahyu", "griya-mlg-00188", "Bu Siti Rahayu",
            "Visit Pertama Hari Ini", "Terunggah (foto_modem_188.jpg)", "Valid (-7.8920, 112.6655)",
            "Lancar", "Tidak Ada", "Puas & Sesuai", "Ya, Tetap Lanjut", "Menunggu Gajian",
            "-", "Dijelaskan sistem +30 hari aktif penuh saat bayar",
            "-", "Waktu", "Tanggal jatuh tempo tidak sesuai", "Bisa diupayakan", "25/11/2026"
        ],
        [
            "18/11/2026 10:05:22", "Malang", "Budi Santoso", "griya-mlg-00205", "Pak Hendro",
            "Visit Pertama Hari Ini", "Terunggah (foto_modem_205.jpg)", "Valid (-7.8340, 112.6989)",
            "Kadang Gangguan", "Internet Lemot", "Kurang Cepat", "Ya, Tetap Lanjut", "Tidak Ada",
            "-", "Kabel dropcore bengkok di tiang, dibuatkan tiket perbaikan darurat",
            "-", "Gangguan", "Sering putus/trouble/error", "Bisa diupayakan", "20/11/2026"
        ],
        [
            "18/11/2026 13:40:11", "Malang", "Dimas Wahyu", "griya-mlg-00098", "Bu Ratna Sari",
            "Visit Lanjutan (2, 3, dst)", "Terunggah (foto_modem_098.jpg)", "Valid (-7.9733, 112.6240)",
            "-", "-", "-", "Berniat Berhenti", "-",
            "Pindah dinas kerja ke luar kota", "Penawaran relokasi ditolak karena kantor baru ada mess",
            "Pelanggan pindah ke Jakarta. Rumah kosong. Modem dan adaptor berhasil ditarik.",
            "Pindah", "Pindah rumah/kontrakan/ruko", "Sulit diupayakan", "-"
        ],
        [
            "19/11/2026 09:50:33", "Malang", "Dimas Wahyu", "griya-mlg-00310", "Pak Eko Prasetyo",
            "Visit Pertama Hari Ini", "Terunggah (foto_modem_310.jpg)", "Valid (-7.9543, 112.6511)",
            "Lancar", "Tidak Ada", "Puas & Sesuai", "Ya, Tetap Lanjut", "Saluran Bayar Eror",
            "-", "Dipandu langsung aktivasi bayar VA m-banking di tempat",
            "-", "Pembayaran", "Tanya metode/cara bayar", "Akan lanjut", "19/11/2026"
        ],
        [
            "20/11/2026 14:10:05", "Malang", "Budi Santoso", "griya-mlg-00124", "Mamat Santoso",
            "Visit Lanjutan (2, 3, dst)", "Terunggah (foto_modem_124_v2.jpg)", "Valid (-8.1342, 112.5712)",
            "-", "-", "-", "Ya, Tetap Lanjut", "Tidak Ada",
            "-", "Downgrade resmi ke 20 Mbps disetujui BM. Pelanggan bayar tunai di tempat.",
            "Re-visit tindak lanjut: Pelanggan sepakat lanjut setelah downgrade resmi diproses. Tagihan dilunasi via kasir keliling.",
            "Financial", "Penghasilan terganggu (nganggur/usaha sepi)", "Akan lanjut", "20/11/2026"
        ]
    ]

    if is_master:
        extra_branch_rows = [
            [
                "18/11/2026 10:15:00", "Batu", "Andi Saputra", "griya-btu-00051", "Bu Linda",
                "Visit Pertama Hari Ini", "Terunggah (foto_btu_051.jpg)", "Valid (-7.8711, 112.5271)",
                "Lancar", "Tidak Ada", "Puas & Sesuai", "Ya, Tetap Lanjut", "Tidak Ada",
                "-", "-", "-", "Tidak Ada Kendala", "Sudah tentukan tanggal bayar/akan bayar", "Akan lanjut", "21/11/2026"
            ],
            [
                "19/11/2026 11:30:22", "Pasuruan", "Ferry Irawan", "griya-pas-00112", "Pak Hadi",
                "Visit Pertama Hari Ini", "Terunggah (foto_pas_112.jpg)", "Valid (-7.6441, 112.9072)",
                "Kadang Gangguan", "Sering Putus", "Kurang Cepat", "Masih Pikir-pikir", "Keberatan Nominal",
                "Komplain kabel sering putus tertabrak truk", "Jalur kabel dipindahkan lebih tinggi", "-", "Gangguan", "Sering putus/trouble/error", "Bisa diupayakan", "24/11/2026"
            ],
            [
                "19/11/2026 14:00:10", "Kediri", "Teguh Wibowo", "griya-kdr-00088", "Bu Maya",
                "Visit Pertama Hari Ini", "Terunggah (foto_kdr_088.jpg)", "Valid (-7.8166, 112.0118)",
                "Lancar", "Tidak Ada", "Puas & Sesuai", "Ya, Tetap Lanjut", "Menunggu Gajian",
                "-", "-", "-", "Waktu", "Menunggu gaji/penghasilan", "Akan lanjut", "26/11/2026"
            ]
        ]
        sample_responses.extend(extra_branch_rows)

    for row_idx, r_data in enumerate(sample_responses, 5):
        ws.row_dimensions[row_idx].height = 20
        row_fill = fill_zebra_even if row_idx % 2 == 0 else fill_zebra_odd
        for col_idx, val in enumerate(r_data, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            cell.font = font_data
            cell.fill = row_fill
            cell.border = border_all_thin
            if col_idx in [1, 2, 4, 6, 8, 19, 20]:
                cell.alignment = align_center
            else:
                cell.alignment = align_left

def build_data_master(wb):
    ws = wb.create_sheet(title="DATA_MASTER")
    ws.views.sheetView[0].showGridLines = True
    max_col = 13
    apply_title_block(
        ws,
        "KAMUS TAKSONOMI PAIN POINT, DAFTAR CABANG, & DATA MASTER RETENSI",
        "Standar Pengelompokan Kendala Pelanggan, Kategori Upaya, Status Closing, dan Parameter Sistem GriyaNet",
        max_col
    )

    headers_master = [
        (1, 4, "TAKSONOMI RESMI PAIN POINT PELANGGAN ISOLIR", GRP_ERP),
        (5, 7, "KATALOG PAKET LAYANAN GRIYANET", GRP_VISIT),
        (8, 10, "KETENTUAN STATUS WORK ORDER", GRP_CLOSING),
        (11, 13, "DAFTAR CABANG & OPERASIONAL", GRP_KPI)
    ]
    for sc, ec, txt, col in headers_master:
        ws.merge_cells(start_row=4, start_column=sc, end_row=4, end_column=ec)
        c = ws.cell(row=4, column=sc, value=txt)
        c.font = font_group_header
        c.alignment = align_header
        f = PatternFill(start_color=col, end_color=col, fill_type="solid")
        for ci in range(sc, ec + 1):
            ws.cell(row=4, column=ci).fill = f

    col_names = [
        "Kategori Pain Point", "Kelompok Detail Kendala", "Kategori Upaya Default", "Target Solusi / Script AE",
        "Nama Paket", "Kecepatan", "Harga Resmi",
        "Status Akhir WO", "Definisi Operasional", "Tindakan Lanjutan",
        "Nama Cabang", "Kode Prefix PPPoE", "Status Cabang"
    ]
    ws.row_dimensions[5].height = 25
    for ci, name in enumerate(col_names, 1):
        cell = ws.cell(row=5, column=ci, value=name)
        cell.font = font_col_header
        cell.fill = fill_header
        cell.alignment = align_header
        cell.border = border_all_thin
        ws.column_dimensions[get_column_letter(ci)].width = len(name) + 4

    pain_points_data = [
        ("Financial", "Belum ada uang/dana (tanpa penjelasan)", "Akan lanjut", "Eksplorasi siklus penghasilan pelanggan"),
        ("Financial", "Menunggu gaji/penghasilan", "Akan lanjut", "Konfirmasi tanggal gajian & catat janji bayar"),
        ("Financial", "Dana terpakai untuk kebutuhan lain", "Akan lanjut", "Tawarkan skema kelonggaran bayar sementara"),
        ("Financial", "Penghasilan terganggu (nganggur/usaha sepi)", "Bisa diupayakan", "Tawarkan paket hemat / downgrade resmi"),
        ("Tidak Ada Kendala", "Sudah tentukan tanggal bayar/akan bayar", "Akan lanjut", "Catat tanggal pasti janji bayar"),
        ("Tidak Ada Kendala", "Puas dengan layanan", "Akan lanjut", "Kunci tanggal bayar agar tidak terputus"),
        ("Tidak Ada Kendala", "Ingin berhenti tanpa alasan layanan", "Bisa diupayakan", "Cari akar masalah sebenarnya secara empatik"),
        ("Tidak Ada Kendala", "Tetap lanjut", "Akan lanjut", "Bantu proses pembayaran instan"),
        ("Waktu", "Di luar kota/pulang kampung", "Akan lanjut", "Bantu pembayaran via m-banking / link bayar"),
        ("Waktu", "Rumah kosong/jarang di rumah", "Bisa diupayakan", "Tawarkan paket khusus atau suspend resmi"),
        ("Waktu", "Minta kelonggaran/telat sementara", "Akan lanjut", "Berikan batas toleransi wajar"),
        ("Waktu", "Tanggal jatuh tempo tidak sesuai", "Bisa diupayakan", "Sesuaikan siklus penagihan di billing ERP"),
        ("Pindah", "Pindah rumah/kontrakan/ruko", "Sulit diupayakan", "Tawarkan relokasi jaringan jika tercover"),
        ("Pindah", "Sudah pasang baru di alamat baru", "Sulit diupayakan", "Tutup WO resmi & tarik perangkat modem"),
        ("Pindah", "Pindah di luar area layanan", "Sulit diupayakan", "Proses terminate resmi & tarik modem"),
        ("Pindah", "Modem/alat belum ditarik", "Sulit diupayakan", "Jadwalkan penarikan perangkat"),
        ("Lainnya", "Rumah renovasi/kosong", "Bisa diupayakan", "Tawarkan skema cuti berlangganan"),
        ("Lainnya", "Sengaja tidak bayar/alasan pribadi", "Akan lanjut", "Pendekatan personal dari BM / AE"),
        ("Lainnya", "Permintaan teknis (modem/kabel/tiang)", "Bisa diupayakan", "Kirim teknisi lapangan hari yang sama"),
        ("Lainnya", "Sakit/rumah sakit/melahirkan", "Akan lanjut", "Beri empati & dispensasi waktu wajar"),
        ("Lainnya", "Keluarga meninggal/berduka", "Akan lanjut", "Beri ucapan duka & kelonggaran bayar"),
        ("Lainnya", "Lupa bayar", "Akan lanjut", "Pandu pembayaran saat kunjungan"),
        ("Pembayaran", "Minta nomor/ID pembayaran", "Akan lanjut", "Kirimkan ulang ID & kode VA"),
        ("Pembayaran", "Tanya tanggal/jatuh tempo/cara aktif", "Akan lanjut", "Jelaskan siklus +30 hari pascabayar"),
        ("Pembayaran", "Kendala channel bayar (Indomaret/Alfa/m-banking)", "Bisa diupayakan", "Pandu alternatif transfer bank lain"),
        ("Pembayaran", "Tanya metode/cara bayar", "Akan lanjut", "Berikan panduan visual cara bayar"),
        ("Pembayaran", "Salah bayar/beda ID/dana tidak masuk", "Bisa diupayakan", "Bantu rekonsiliasi ke kasir pusat"),
        ("Gangguan", "Sering putus/trouble/error", "Bisa diupayakan", "Buatkan tiket inspeksi perbaikan dropcore"),
        ("Gangguan", "Gangguan belum ditangani", "Bisa diupayakan", "Eskalasi prioritas tinggi ke tim teknis"),
        ("Gangguan", "Kebutuhan perangkat (UPS/router)", "Bisa diupayakan", "Tawarkan solusi perangkat tambahan"),
        ("Kecepatan", "Lemot/lag/tidak stabil", "Bisa diupayakan", "Optimasi kanal frekuensi wifi router"),
        ("Kecepatan", "Paket kurang untuk jumlah perangkat", "Bisa diupayakan", "Edukasi kebutuhan bandwidth & upgrade"),
        ("Kecepatan", "Speed tidak sesuai paket", "Bisa diupayakan", "Lakukan speedtest riil kabel LAN"),
        ("Perubahan Kebutuhan", "Downgrade/minta paket lebih ringan", "Bisa diupayakan", "Proses penyesuaian paket resmi"),
        ("Perubahan Kebutuhan", "Jarang dipakai", "Bisa diupayakan", "Tawarkan paket terjangkau"),
        ("Perubahan Kebutuhan", "Upgrade/ganti paket baru", "Akan lanjut", "Proses aktivasi paket baru"),
        ("Provider lain", "Sudah pasang/ganti provider lain", "Sulit diupayakan", "Pelajari keunggulan kompetitor"),
        ("Provider lain", "Pindah karena gangguan", "Sulit diupayakan", "Tawarkan perbaikan kualitas total"),
        ("Provider lain", "Cari speed lebih besar", "Bisa diupayakan", "Tawarkan paket promo speed booster")
    ]

    paket_data = [
        ("10 Mbps", "10 Mbps", 110000),
        ("20 Mbps", "20 Mbps", 165000),
        ("30 Mbps", "30 Mbps", 275000),
        ("50 Mbps", "50 Mbps", 385000),
        ("100 Mbps", "100 Mbps", 550000),
        ("Paket 100K", "15 Mbps", 100000),
        ("Paket Spesial", "Disesuaikan", 150000)
    ]

    status_wo_data = [
        ("CLOSED (Terselamatkan)", "Pelanggan melunasi tagihan / aktif kembali / ganti paket resmi.", "Arsipkan WO sebagai keberhasilan retensi."),
        ("CLOSED (Terminate)", "Pelanggan berhenti permanen / pindah luar kota / modem ditarik.", "Putus layanan permanen di billing & catat aset modem."),
        ("OPEN", "Menunggu tanggal gajian / dalam negosiasi / perbaikan teknis.", "Pantau janji bayar pada tanggal komitmen."),
        ("SCHEDULED (Visit Ulang)", "Kunjungan pertama belum tuntas / perlu intervensi BM lanjutan.", "AE lakukan re-visit dengan token PPPoE yang sama.")
    ]

    cabang_data = [
        ("Malang", "griya-mlg-", "Aktif"),
        ("Batu", "griya-btu-", "Aktif"),
        ("Pasuruan", "griya-pas-", "Aktif"),
        ("Blitar", "griya-blt-", "Aktif"),
        ("Kediri", "griya-kdr-", "Aktif"),
        ("Jember", "griya-jbr-", "Aktif"),
        ("Madiun", "griya-mdn-", "Aktif"),
        ("Probolinggo", "griya-pro-", "Aktif")
    ]

    max_rows = max(len(pain_points_data), len(paket_data), len(status_wo_data), len(cabang_data))
    for r_idx in range(6, 6 + max_rows):
        ws.row_dimensions[r_idx].height = 19
        row_fill = fill_zebra_even if r_idx % 2 == 0 else fill_zebra_odd
        for c_idx in range(1, 14):
            ws.cell(row=r_idx, column=c_idx).border = border_all_thin
            ws.cell(row=r_idx, column=c_idx).fill = row_fill
            ws.cell(row=r_idx, column=c_idx).font = font_data

        i = r_idx - 6
        if i < len(pain_points_data):
            ws.cell(row=r_idx, column=1, value=pain_points_data[i][0]).alignment = align_left
            ws.cell(row=r_idx, column=2, value=pain_points_data[i][1]).alignment = align_left
            ws.cell(row=r_idx, column=3, value=pain_points_data[i][2]).alignment = align_center
            ws.cell(row=r_idx, column=4, value=pain_points_data[i][3]).alignment = align_left

        if i < len(paket_data):
            ws.cell(row=r_idx, column=5, value=paket_data[i][0]).alignment = align_left
            ws.cell(row=r_idx, column=6, value=paket_data[i][1]).alignment = align_center
            c_prc = ws.cell(row=r_idx, column=7, value=paket_data[i][2])
            c_prc.alignment = align_right
            c_prc.number_format = '"Rp"#,##0'

        if i < len(status_wo_data):
            c_s = ws.cell(row=r_idx, column=8, value=status_wo_data[i][0])
            c_s.alignment = align_center
            c_s.font = font_data_bold
            ws.cell(row=r_idx, column=9, value=status_wo_data[i][1]).alignment = align_left
            ws.cell(row=r_idx, column=10, value=status_wo_data[i][2]).alignment = align_left

        if i < len(cabang_data):
            ws.cell(row=r_idx, column=11, value=cabang_data[i][0]).alignment = align_left
            ws.cell(row=r_idx, column=12, value=cabang_data[i][1]).alignment = align_center
            ws.cell(row=r_idx, column=13, value=cabang_data[i][2]).alignment = align_center

def build_dashboard_kpi_cabang(ws):
    ws.views.sheetView[0].showGridLines = True
    max_col = 12
    apply_title_block(
        ws,
        "DASHBOARD MONITORING RETENSI KOHORT NASIONAL (ALL BRANCH)",
        "Konsolidasi Kinerja Retensi Pelanggan Isolir (P1-P4) & Efektivitas Intervensi Kunjungan Cabang GriyaNet",
        max_col
    )

    # Top KPI Metric Cards (Row 4-6)
    cards = [
        ("TOTAL PELANGGAN ISOLIR (NASIONAL)", "=SUM(C10:C17)", 2, 3, CARD_BLUE_BG, CARD_BLUE_BORDER, "#,##0"),
        ("TOTAL TELAH DIKUNJUNGI", "=SUM(D10:D17)", 4, 5, CARD_TEAL_BG, CARD_TEAL_BORDER, "#,##0"),
        ("BERHASIL DISELAMATKAN", "=SUM(F10:F17)", 6, 7, CARD_GREEN_BG, CARD_GREEN_BORDER, "#,##0"),
        ("TERMINATE / CHURN", "=SUM(G10:G17)", 8, 9, CARD_AMBER_BG, CARD_AMBER_BORDER, "#,##0"),
        ("NATIONAL WIN RATE CHURN", "=IFERROR(F5/(F5+G5), 0)", 10, 12, CARD_PURPLE_BG, CARD_PURPLE_BORDER, "0.0%")
    ]
    for label, formula, sc, ec, bg_col, bdr_col, num_fmt in cards:
        ws.merge_cells(start_row=4, start_column=sc, end_row=4, end_column=ec)
        ws.merge_cells(start_row=5, start_column=sc, end_row=6, end_column=ec)
        cl = ws.cell(row=4, column=sc, value=label)
        cl.font = Font(name="Calibri", size=8.5, bold=True, color="475569")
        cl.alignment = align_center
        cv = ws.cell(row=5, column=sc, value=formula)
        cv.font = Font(name="Calibri", size=15, bold=True, color=NAVY_TITLE)
        cv.alignment = align_center
        cv.number_format = num_fmt

        c_fill = PatternFill(start_color=bg_col, end_color=bg_col, fill_type="solid")
        c_bdr = Border(
            left=Side(style='medium', color=bdr_col),
            right=Side(style='medium', color=bdr_col),
            top=Side(style='medium', color=bdr_col),
            bottom=Side(style='medium', color=bdr_col)
        )
        for r in range(4, 7):
            for c in range(sc, ec + 1):
                ws.cell(row=r, column=c).fill = c_fill
                ws.cell(row=r, column=c).border = c_bdr

    # Row 8: Section Header
    ws.row_dimensions[8].height = 24
    ws.merge_cells("A8:L8")
    c_sec = ws.cell(row=8, column=1, value="MATRIKS KINERJA & TINGKAT RETENSI SETIAP CABANG (KONSOLIDASI LIVE)")
    c_sec.font = font_group_header
    c_sec.alignment = align_header
    fill_sec = PatternFill(start_color=GRP_KPI, end_color=GRP_KPI, fill_type="solid")
    for c in range(1, 13):
        ws.cell(row=8, column=c).fill = fill_sec

    headers_kpi = [
        ("No", 5),
        ("Nama Cabang", 16),
        ("Total Pelanggan Isolir", 18),
        ("Sudah Dikunjungi", 16),
        ("% Coverage Visit", 16),
        ("Closed Terselamatkan", 18),
        ("Closed Terminate", 16),
        ("Open / Dalam Proses", 18),
        ("Scheduled Visit Ulang", 18),
        ("% Win Rate Churn", 16),
        ("Status Kinerja Cabang", 18),
        ("Tautan Spreadsheet Cabang", 30)
    ]
    ws.row_dimensions[9].height = 28
    for ci, (h_name, width) in enumerate(headers_kpi, 1):
        cell = ws.cell(row=9, column=ci, value=h_name)
        cell.font = font_col_header
        cell.fill = fill_header
        cell.alignment = align_header
        cell.border = border_all_thin
        ws.column_dimensions[get_column_letter(ci)].width = max(width, len(h_name) + 2)

    branches = [
        (1, "Malang", "https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_MALANG/edit"),
        (2, "Batu", "https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_BATU/edit"),
        (3, "Pasuruan", "https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_PASURUAN/edit"),
        (4, "Blitar", "https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_BLITAR/edit"),
        (5, "Kediri", "https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_KEDIRI/edit"),
        (6, "Jember", "https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_JEMBER/edit"),
        (7, "Madiun", "https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_MADIUN/edit"),
        (8, "Probolinggo", "https://docs.google.com/spreadsheets/d/SPREADSHEET_ID_PROBOLINGGO/edit")
    ]

    for idx, (no, b_name, url) in enumerate(branches, 10):
        ws.row_dimensions[idx].height = 20
        row_fill = fill_zebra_even if idx % 2 == 0 else fill_zebra_odd
        ws.cell(row=idx, column=1, value=no).alignment = align_center
        ws.cell(row=idx, column=2, value=b_name).alignment = align_left

        ws.cell(row=idx, column=3, value=f'=COUNTIF(MASTER_DATA_WO!$B$10:$B$150, B{idx})').number_format = "#,##0"
        ws.cell(row=idx, column=4, value=f'=COUNTIFS(MASTER_DATA_WO!$B$10:$B$150, B{idx}, MASTER_DATA_WO!$L$10:$L$150, "Sudah Dikunjungi")').number_format = "#,##0"
        ws.cell(row=idx, column=5, value=f'=IFERROR(D{idx}/C{idx}, 0)').number_format = "0.0%"
        ws.cell(row=idx, column=6, value=f'=COUNTIFS(MASTER_DATA_WO!$B$10:$B$150, B{idx}, MASTER_DATA_WO!$W$10:$W$150, "CLOSED (Terselamatkan)")').number_format = "#,##0"
        ws.cell(row=idx, column=7, value=f'=COUNTIFS(MASTER_DATA_WO!$B$10:$B$150, B{idx}, MASTER_DATA_WO!$W$10:$W$150, "CLOSED (Terminate)")').number_format = "#,##0"
        ws.cell(row=idx, column=8, value=f'=COUNTIFS(MASTER_DATA_WO!$B$10:$B$150, B{idx}, MASTER_DATA_WO!$W$10:$W$150, "OPEN")').number_format = "#,##0"
        ws.cell(row=idx, column=9, value=f'=COUNTIFS(MASTER_DATA_WO!$B$10:$B$150, B{idx}, MASTER_DATA_WO!$W$10:$W$150, "SCHEDULED (Visit Ulang)")').number_format = "#,##0"
        ws.cell(row=idx, column=10, value=f'=IFERROR(F{idx}/(F{idx}+G{idx}), 0)').number_format = "0.0%"
        ws.cell(row=idx, column=11, value=f'=IF(J{idx}>=0.7, "SANGAT BAIK", IF(J{idx}>=0.5, "OPTIMAL", "PERLU EVALUASI"))').alignment = align_center
        ws.cell(row=idx, column=12, value=url).alignment = align_left

        for c in range(1, 13):
            cell = ws.cell(row=idx, column=c)
            cell.font = font_data
            cell.fill = row_fill
            cell.border = border_all_thin
            if c in [1, 3, 4, 5, 6, 7, 8, 9, 10]:
                cell.alignment = align_center

    # Row 18: Total Row
    r_tot = 18
    ws.row_dimensions[r_tot].height = 22
    ws.cell(row=r_tot, column=1, value="")
    ws.cell(row=r_tot, column=2, value="TOTAL NASIONAL").alignment = align_left
    ws.cell(row=r_tot, column=3, value="=SUM(C10:C17)").number_format = "#,##0"
    ws.cell(row=r_tot, column=4, value="=SUM(D10:D17)").number_format = "#,##0"
    ws.cell(row=r_tot, column=5, value="=IFERROR(D18/C18, 0)").number_format = "0.0%"
    ws.cell(row=r_tot, column=6, value="=SUM(F10:F17)").number_format = "#,##0"
    ws.cell(row=r_tot, column=7, value="=SUM(G10:G17)").number_format = "#,##0"
    ws.cell(row=r_tot, column=8, value="=SUM(H10:H17)").number_format = "#,##0"
    ws.cell(row=r_tot, column=9, value="=SUM(I10:I17)").number_format = "#,##0"
    ws.cell(row=r_tot, column=10, value="=IFERROR(F18/(F18+G18), 0)").number_format = "0.0%"
    ws.cell(row=r_tot, column=11, value="=IF(J18>=0.7, 'SANGAT BAIK', 'EVALUASI')").alignment = align_center
    ws.cell(row=r_tot, column=12, value="Audit Konsolidasi All Branch").alignment = align_center

    for c in range(1, 13):
        cell = ws.cell(row=r_tot, column=c)
        cell.font = font_total_bold
        cell.fill = fill_total
        cell.border = Border(top=Side(style='thin', color='475569'), bottom=Side(style='double', color='0F172A'), left=thin_border_side, right=thin_border_side)
        if c in [1, 3, 4, 5, 6, 7, 8, 9, 10]:
            cell.alignment = align_center

def build_master_data_wo(ws):
    ws.views.sheetView[0].showGridLines = True
    max_col = 23
    apply_title_block(
        ws,
        "MASTER DATABASE KONSOLIDASI WORK ORDER SELURUH CABANG",
        "Kompilasi Data WO Pelanggan Isolir Lintas Cabang - Siap Dihubungkan ke IMPORTRANGE Cabang Masing-Masing",
        max_col
    )

    # IMPORTRANGE Instructions Banner (Row 4-6)
    ws.merge_cells("A4:W4")
    c_guide1 = ws.cell(row=4, column=1, value="FORMULA PANDUAN IMPORTRANGE UNTUK PENGGABUNGAN DINAMIS GOOGLE SPREADSHEET:")
    c_guide1.font = Font(name="Calibri", size=9, bold=True, color="1E3A8A")
    c_guide1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.cell(row=4, column=1).fill = PatternFill(start_color="DBEAFE", end_color="DBEAFE", fill_type="solid")

    ws.merge_cells("A5:W6")
    formula_guide = (
        '=IFERROR(VSTACK(\n'
        '  QUERY(IMPORTRANGE("URL_SPREADSHEET_MALANG", "MONITORING_CABANG!B10:V100"), "SELECT \'Malang\', Col1, Col2, Col3, Col4, Col5, Col6, Col7, Col8, Col9, Col10, Col11, Col12, Col13, Col14, Col15, Col16, Col17, Col18, Col19, Col20, Col21 WHERE Col2 IS NOT NULL", 0),\n'
        '  QUERY(IMPORTRANGE("URL_SPREADSHEET_BATU", "MONITORING_CABANG!B10:V100"), "SELECT \'Batu\', Col1, Col2, Col3, Col4, Col5, Col6, Col7, Col8, Col9, Col10, Col11, Col12, Col13, Col14, Col15, Col16, Col17, Col18, Col19, Col20, Col21 WHERE Col2 IS NOT NULL", 0)\n'
        '), "Menunggu Tautan IMPORTRANGE")'
    )
    c_guide2 = ws.cell(row=5, column=1, value=formula_guide)
    c_guide2.font = Font(name="Consolas", size=8.5, color="1E293B")
    c_guide2.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
    for r in range(5, 7):
        for c in range(1, max_col + 1):
            ws.cell(row=r, column=c).fill = PatternFill(start_color="EFF6FF", end_color="EFF6FF", fill_type="solid")
            ws.cell(row=r, column=c).border = border_all_thin

    # Row 8: Group Headers
    ws.row_dimensions[8].height = 24
    groups = [
        (1, 2, "ASAL CABANG", GRP_KPI),
        (3, 11, "1. DATA AWAL WO DARI BILLING CABANG (ERP)", GRP_ERP),
        (12, 20, "2. STATUS & HASIL VISIT TERKINI (Otomatis dari Form Terakhir - Rewrite)", GRP_VISIT),
        (21, 23, "3. STATUS PEMBAYARAN & CLOSING WO (Validasi Cabang / BM)", GRP_CLOSING)
    ]
    for sc, ec, text, color in groups:
        ws.merge_cells(start_row=8, start_column=sc, end_row=8, end_column=ec)
        cell = ws.cell(row=8, column=sc, value=text)
        cell.font = font_group_header
        cell.alignment = align_header
        fill_grp = PatternFill(start_color=color, end_color=color, fill_type="solid")
        for c in range(sc, ec + 1):
            ws.cell(row=8, column=c).fill = fill_grp
            ws.cell(row=8, column=c).border = border_header_group

    headers = [
        ("No", 5),
        ("Cabang", 14),
        ("Tanggal Create WO", 15),
        ("PPPoE (ID Pelanggan)", 18),
        ("Nama Pelanggan", 20),
        ("No. WhatsApp / HP", 16),
        ("Titik Koordinat / Alamat", 30),
        ("Paket Internet", 15),
        ("Harga Paket", 14),
        ("Payment Ke-", 13),
        ("AE Closing (Pemilik)", 18),
        ("Status Visit", 16),
        ("Jumlah Visit", 13),
        ("Tgl Visit Terakhir", 16),
        ("AE Pelaksana Visit", 18),
        ("Validasi Fisik", 18),
        ("Pain Point Utama", 18),
        ("Kelompok Detail Kendala", 28),
        ("Kategori Upaya", 16),
        ("Rencana Tgl Bayar", 16),
        ("Status Bayar Kasir", 22),
        ("Tindak Lanjut Cabang", 28),
        ("Status Akhir WO", 22)
    ]
    ws.row_dimensions[9].height = 28
    for col_idx, (h_name, width) in enumerate(headers, 1):
        cell = ws.cell(row=9, column=col_idx, value=h_name)
        cell.font = font_col_header
        cell.fill = fill_header
        cell.alignment = align_header
        cell.border = border_all_thin
        col_letter = get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = max(width, len(h_name) + 3)

    sample_master_rows = [
        [
            1, "Malang", "15/11/2026", "griya-mlg-00124", "Mamat Santoso", "0812-3456-7890",
            "Jl. Mawar No. 14, Kepanjen (-8.1342, 112.5712)", "50 Mbps", 385000, "P2", "Budi Santoso",
            "Sudah Dikunjungi", 2, "20/11/2026", "Budi Santoso", "Valid (-8.1342, 112.5712)",
            "Financial", "Penghasilan terganggu (nganggur/usaha sepi)", "Akan lanjut", "20/11/2026",
            "Lunas (Paket Disesuaikan)", "Paket resmi diubah ke 20 Mbps Rp150.000 di billing pasca re-visit.", "CLOSED (Terselamatkan)"
        ],
        [
            2, "Malang", "15/11/2026", "griya-mlg-00188", "Bu Siti Rahayu", "0813-9876-5432",
            "Perum Asri C-4, Singosari (-7.8921, 112.6654)", "30 Mbps", 275000, "P3", "Dimas Wahyu",
            "Sudah Dikunjungi", 1, "17/11/2026", "Dimas Wahyu", "Valid (-7.8920, 112.6655)",
            "Waktu", "Tanggal jatuh tempo tidak sesuai", "Bisa diupayakan", "25/11/2026",
            "Menunggu Pembayaran", "Menunggu tanggal gajian Bu Siti (tgl 25). Dijadwalkan follow up.", "OPEN"
        ],
        [
            3, "Malang", "16/11/2026", "griya-mlg-00205", "Pak Hendro", "0821-4567-8912",
            "Jl. Raya Lawang No. 88 (-7.8341, 112.6987)", "20 Mbps", 165000, "P2", "Budi Santoso",
            "Sudah Dikunjungi", 1, "18/11/2026", "Budi Santoso", "Valid (-7.8340, 112.6989)",
            "Gangguan", "Sering putus/trouble/error", "Bisa diupayakan", "20/11/2026",
            "Lunas (Aktif Kembali)", "Teknisi ganti dropcore, pelanggan langsung melunasi melalui VA.", "CLOSED (Terselamatkan)"
        ],
        [
            4, "Malang", "16/11/2026", "griya-mlg-00098", "Bu Ratna Sari", "0857-1234-9988",
            "Jl. Ijen No. 45, Klojen (-7.9732, 112.6241)", "30 Mbps", 275000, "P4", "Rian Pratama",
            "Sudah Dikunjungi", 1, "18/11/2026", "Dimas Wahyu", "Valid (-7.9733, 112.6240)",
            "Pindah", "Pindah rumah/kontrakan/ruko", "Sulit diupayakan", "-",
            "Batal Bayar (Terminate)", "Pindah ke Jakarta. Rumah kosong. Modem & adaptor ditarik ke kantor.", "CLOSED (Terminate)"
        ],
        [
            5, "Malang", "17/11/2026", "griya-mlg-00310", "Pak Eko Prasetyo", "0818-0987-1122",
            "Jl. Sulfat Agung No. 10 (-7.9542, 112.6510)", "Paket 100K", 110000, "P2", "Dimas Wahyu",
            "Sudah Dikunjungi", 1, "19/11/2026", "Dimas Wahyu", "Valid (-7.9543, 112.6511)",
            "Pembayaran", "Tanya metode/cara bayar", "Akan lanjut", "19/11/2026",
            "Lunas (Aktif Kembali)", "Dipandu langsung cara bayar m-banking oleh AE saat kunjungan.", "CLOSED (Terselamatkan)"
        ],
        [
            6, "Batu", "15/11/2026", "griya-btu-00051", "Bu Linda", "0812-7788-9900",
            "Jl. Suropati No. 12, Batu (-7.8711, 112.5271)", "30 Mbps", 275000, "P1", "Andi Saputra",
            "Sudah Dikunjungi", 1, "18/11/2026", "Andi Saputra", "Valid (-7.8711, 112.5271)",
            "Tidak Ada Kendala", "Sudah tentukan tanggal bayar/akan bayar", "Akan lanjut", "21/11/2026",
            "Lunas (Aktif Kembali)", "Pelanggan sudah bayar via Indomaret.", "CLOSED (Terselamatkan)"
        ],
        [
            7, "Batu", "16/11/2026", "griya-btu-00062", "Pak Bambang", "0813-1122-3344",
            "Jl. Panglima Sudirman No. 5 (-7.8812, 112.5310)", "50 Mbps", 385000, "P3", "Andi Saputra",
            "Belum Dikunjungi", 0, "-", "-", "-",
            "-", "-", "-", "-",
            "Menunggu Pembayaran", "Jadwal WO kunjungan lapangan hari ini.", "OPEN"
        ],
        [
            8, "Pasuruan", "15/11/2026", "griya-pas-00112", "Pak Hadi", "0819-2233-4455",
            "Jl. Pahlawan No. 20, Pasuruan (-7.6441, 112.9072)", "20 Mbps", 165000, "P2", "Ferry Irawan",
            "Sudah Dikunjungi", 1, "19/11/2026", "Ferry Irawan", "Valid (-7.6441, 112.9072)",
            "Gangguan", "Sering putus/trouble/error", "Bisa diupayakan", "24/11/2026",
            "Menunggu Pembayaran", "Perbaikan kabel jalur tiang dijadwalkan teknisi.", "OPEN"
        ],
        [
            9, "Kediri", "16/11/2026", "griya-kdr-00088", "Bu Maya", "0822-3344-5566",
            "Jl. Dhoho No. 34, Kediri (-7.8166, 112.0118)", "30 Mbps", 275000, "P2", "Teguh Wibowo",
            "Sudah Dikunjungi", 1, "19/11/2026", "Teguh Wibowo", "Valid (-7.8166, 112.0118)",
            "Waktu", "Menunggu gaji/penghasilan", "Akan lanjut", "26/11/2026",
            "Menunggu Pembayaran", "Menunggu pencairan gaji Bu Maya.", "OPEN"
        ]
    ]

    for row_idx, r_data in enumerate(sample_master_rows, 10):
        ws.row_dimensions[row_idx].height = 20
        row_fill = fill_zebra_even if row_idx % 2 == 0 else fill_zebra_odd
        for col_idx, val in enumerate(r_data, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            cell.font = font_data
            cell.fill = row_fill
            cell.border = border_all_thin

            if col_idx in [1, 2, 3, 10, 12, 13, 14, 16, 19, 20]:
                cell.alignment = align_center
            elif col_idx == 9:
                cell.alignment = align_right
                cell.number_format = '"Rp"#,##0'
            else:
                cell.alignment = align_left

            if col_idx == 12:
                cell.font = font_data_bold
            if col_idx == 23:
                cell.font = font_data_bold
                if val == "CLOSED (Terselamatkan)":
                    cell.fill = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
                    cell.font = Font(name="Calibri", size=10, bold=True, color="166534")
                elif val == "CLOSED (Terminate)":
                    cell.fill = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
                    cell.font = Font(name="Calibri", size=10, bold=True, color="475569")
                elif val == "OPEN":
                    cell.fill = PatternFill(start_color="FEF9C3", end_color="FEF9C3", fill_type="solid")
                    cell.font = Font(name="Calibri", size=10, bold=True, color="854D0E")

# -------------------------------------------------------------
# EKSEKUSI PEMBUATAN BUKU KERJA
# -------------------------------------------------------------
if __name__ == "__main__":
    print("Mulai membuat buku kerja...")

    # 1. BUKU KERJA CABANG
    wb_cabang = openpyxl.Workbook()
    wb_cabang.remove(wb_cabang.active)
    build_monitoring_cabang(wb_cabang)
    ws_resp = wb_cabang.create_sheet(title="RESPON_FORM_VISIT")
    build_respon_form_visit(ws_resp, is_master=False)
    build_data_master(wb_cabang)
    wb_cabang.save(PATH_CABANG)
    print(f"Buku kerja Cabang berhasil disimpan di: {PATH_CABANG}")

    # 2. BUKU KERJA ALL BRANCH (KONSOLIDASI)
    wb_all = openpyxl.Workbook()
    wb_all.remove(wb_all.active)
    ws_kpi = wb_all.create_sheet(title="DASHBOARD_KPI_CABANG")
    build_dashboard_kpi_cabang(ws_kpi)
    ws_master_wo = wb_all.create_sheet(title="MASTER_DATA_WO")
    build_master_data_wo(ws_master_wo)
    ws_master_resp = wb_all.create_sheet(title="MASTER_RESPON_FORM")
    build_respon_form_visit(ws_master_resp, is_master=True)
    build_data_master(wb_all)
    wb_all.save(PATH_ALL_BRANCH)
    print(f"Buku kerja Rekapan All Branch berhasil disimpan di: {PATH_ALL_BRANCH}")
