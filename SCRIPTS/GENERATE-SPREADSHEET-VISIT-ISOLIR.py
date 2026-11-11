import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def generate_cohort_visit_spreadsheet():
    target_dir = r"E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\TATA-KELOLA-RETENSI-KOHORT"
    target_file = os.path.join(target_dir, "SPREADSHEET-MONITORING-VISIT-ISOLIR.xlsx")
    os.makedirs(target_dir, exist_ok=True)

    wb = openpyxl.Workbook()
    wb.remove(wb.active)  # Remove default sheet

    # Color Palette - Professional Corporate
    NAVY_DARK = "1B365D"       # Data Awal WO
    SLATE_BLUE = "2E5B88"      # Hasil Visit Terkini (Form)
    TEAL_DARK = "1E6B7B"       # Realisasi Kasir & Status WO
    SECTION_HEADER = "2C3E50"  # Section Headers in Master
    CARD_BG = "F4F7FA"         # KPI Card background
    ZEBRA_BG = "F9FBFD"        # Zebra row
    WHITE = "FFFFFF"
    BORDER_LIGHT = "D0D7DE"
    BORDER_DARK = "8C959F"

    # Status Fills & Fonts
    fill_success = PatternFill(start_color="D1E7DD", end_color="D1E7DD", fill_type="solid")
    font_success = Font(name="Calibri", size=10, bold=True, color="0F5132")
    fill_warning = PatternFill(start_color="FFF3CD", end_color="FFF3CD", fill_type="solid")
    font_warning = Font(name="Calibri", size=10, bold=True, color="664D03")
    fill_danger = PatternFill(start_color="F8D7DA", end_color="F8D7DA", fill_type="solid")
    font_danger = Font(name="Calibri", size=10, bold=True, color="842029")
    fill_info = PatternFill(start_color="CFF4FC", end_color="CFF4FC", fill_type="solid")
    font_info = Font(name="Calibri", size=10, bold=True, color="055160")

    # Typography
    font_title = Font(name="Calibri", size=15, bold=True, color=NAVY_DARK)
    font_subtitle = Font(name="Calibri", size=10, italic=True, color="57606A")
    font_group_hdr = Font(name="Calibri", size=10, bold=True, color=WHITE)
    font_col_hdr = Font(name="Calibri", size=10, bold=True, color=WHITE)
    font_data = Font(name="Calibri", size=10, color="24292F")
    font_data_bold = Font(name="Calibri", size=10, bold=True, color="24292F")
    font_card_title = Font(name="Calibri", size=9, bold=True, color="57606A")
    font_card_val = Font(name="Calibri", size=16, bold=True, color=NAVY_DARK)

    # Alignments
    align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_left = Alignment(horizontal="left", vertical="center", wrap_text=True)
    align_right = Alignment(horizontal="right", vertical="center")

    # Borders
    thin_border = Border(
        left=Side(style="thin", color=BORDER_LIGHT),
        right=Side(style="thin", color=BORDER_LIGHT),
        top=Side(style="thin", color=BORDER_LIGHT),
        bottom=Side(style="thin", color=BORDER_LIGHT)
    )

    # =========================================================================
    # SHEET 1: MONITORING_CABANG (Action Tracker Cabang & Work Order)
    # =========================================================================
    ws1 = wb.create_sheet(title="MONITORING_CABANG")
    ws1.views.sheetView[0].showGridLines = True

    # 1. Judul & Subtitle
    ws1["A1"] = "MONITORING WORK ORDER VISIT ISOLIR (KOHORT P1-P4)"
    ws1["A1"].font = font_title
    ws1["A2"] = "Sistem Pengendalian Churn & Action Tracker Kunjungan Cabang - Terintegrasi Google Form Lapangan"
    ws1["A2"].font = font_subtitle

    # 2. Ringkasan Cepat di Atas (Baris 3-5)
    kpi_cards = [
        ("B", "D", "TOTAL PELANGGAN ISOLIR", '=COUNTA(C9:C30)'),
        ("F", "H", "SUDAH DIKUNJUNGI", '=COUNTIF(K9:K30, "Sudah Dikunjungi")'),
        ("J", "L", "BERHASIL DISELAMATKAN", '=COUNTIF(U9:U30, "CLOSED (Terselamatkan)")'),
        ("N", "P", "MENUNGGU PROSES / OPEN", '=COUNTIF(U9:U30, "OPEN")')
    ]
    for start_col, end_col, title, formula in kpi_cards:
        ws1.merge_cells(f"{start_col}3:{end_col}3")
        cell_t = ws1[f"{start_col}3"]
        cell_t.value = title
        cell_t.font = font_card_title
        cell_t.alignment = align_center

        ws1.merge_cells(f"{start_col}4:{end_col}5")
        cell_v = ws1[f"{start_col}4"]
        cell_v.value = formula
        cell_v.font = font_card_val
        cell_v.alignment = align_center

        s_idx = openpyxl.utils.column_index_from_string(start_col)
        e_idx = openpyxl.utils.column_index_from_string(end_col)
        for r in range(3, 6):
            for c in range(s_idx, e_idx + 1):
                cell = ws1.cell(row=r, column=c)
                cell.fill = PatternFill(start_color=CARD_BG, end_color=CARD_BG, fill_type="solid")
                cell.border = thin_border

    # 3. Baris Header Grup (Baris 7)
    group_headers_1 = [
        ("A", "J", "1. DATA AWAL WO DARI BILLING CABANG (8 Data Pokok)", NAVY_DARK),
        ("K", "R", "2. STATUS & HASIL VISIT TERKINI (Otomatis dari Form)", SLATE_BLUE),
        ("S", "U", "3. STATUS PEMBAYARAN & CLOSING WO (Cabang)", TEAL_DARK)
    ]
    for start_c, end_c, text, bg in group_headers_1:
        ws1.merge_cells(f"{start_c}7:{end_c}7")
        cell = ws1[f"{start_c}7"]
        cell.value = text
        cell.font = font_group_hdr
        cell.alignment = align_center
        s_idx = openpyxl.utils.column_index_from_string(start_c)
        e_idx = openpyxl.utils.column_index_from_string(end_c)
        for c in range(s_idx, e_idx + 1):
            ws1.cell(row=7, column=c).fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
            ws1.cell(row=7, column=c).border = thin_border

    # 4. Baris Header Kolom (Baris 8)
    headers_1 = [
        ("No", NAVY_DARK),
        ("Tanggal Create WO", NAVY_DARK),
        ("PPPoE (ID Pelanggan)", NAVY_DARK),
        ("Nama Pelanggan", NAVY_DARK),
        ("No. WhatsApp / HP", NAVY_DARK),
        ("Titik Koordinat / Alamat", NAVY_DARK),
        ("Paket Internet", NAVY_DARK),
        ("Harga Paket", NAVY_DARK),
        ("Payment Ke-", NAVY_DARK),
        ("AE Closing (Pemilik)", NAVY_DARK),
        ("Status Visit", SLATE_BLUE),
        ("Tgl Visit Terakhir", SLATE_BLUE),
        ("AE Pelaksana Visit", SLATE_BLUE),
        ("Validasi Fisik", SLATE_BLUE),
        ("Pain Point Utama", SLATE_BLUE),
        ("Kelompok Detail Kendala", SLATE_BLUE),
        ("Kategori Upaya", SLATE_BLUE),
        ("Rencana Tgl Bayar", SLATE_BLUE),
        ("Status Bayar Kasir", TEAL_DARK),
        ("Tindak Lanjut Cabang", TEAL_DARK),
        ("Status Akhir WO", TEAL_DARK)
    ]
    for c_idx, (hdr_text, bg) in enumerate(headers_1, start=1):
        cell = ws1.cell(row=8, column=c_idx, value=hdr_text)
        cell.font = font_col_hdr
        cell.alignment = align_center
        cell.fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
        cell.border = thin_border

    # 5. Data Baris & Formula XLOOKUP Sheet 1 (Baris 9 - 15)
    rows_data_1 = [
        [
            1, "15/11/2026", "griya-mlg-00124", "Mamat Santoso", "0812-3456-7890", "Jl. Mawar No. 14, Kepanjen (-8.1342, 112.5712)", "50 Mbps", 385000, "P2", "Budi Santoso",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$C$5:$C$50, C9)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=IFERROR(XLOOKUP(C9, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$A$5:$A$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C9, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$B$5:$B$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C9, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$G$5:$G$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C9, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$N$5:$N$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C9, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$O$5:$O$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C9, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$P$5:$P$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C9, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$Q$5:$Q$50, "-", 0, -1), "-")',
            "Lunas (Paket Disesuaikan)", "Paket resmi diubah ke 20 Mbps Rp150.000 di billing.", "CLOSED (Terselamatkan)"
        ],
        [
            2, "15/11/2026", "griya-mlg-00188", "Bu Siti Rahayu", "0813-9876-5432", "Perum Asri C-4, Singosari (-7.8921, 112.6654)", "30 Mbps", 275000, "P3", "Dimas Wahyu",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$C$5:$C$50, C10)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=IFERROR(XLOOKUP(C10, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$A$5:$A$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C10, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$B$5:$B$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C10, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$G$5:$G$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C10, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$N$5:$N$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C10, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$O$5:$O$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C10, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$P$5:$P$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C10, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$Q$5:$Q$50, "-", 0, -1), "-")',
            "Menunggu Pembayaran", "Menunggu tanggal gajian Bu Siti (tgl 25).", "OPEN"
        ],
        [
            3, "16/11/2026", "griya-mlg-00205", "Pak Hendro", "0821-4567-8912", "Jl. Raya Lawang No. 88 (-7.8341, 112.6987)", "20 Mbps", 165000, "P2", "Budi Santoso",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$C$5:$C$50, C11)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=IFERROR(XLOOKUP(C11, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$A$5:$A$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C11, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$B$5:$B$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C11, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$G$5:$G$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C11, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$N$5:$N$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C11, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$O$5:$O$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C11, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$P$5:$P$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C11, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$Q$5:$Q$50, "-", 0, -1), "-")',
            "Lunas (Aktif Kembali)", "Teknisi ganti dropcore, pelanggan langsung melunasi.", "CLOSED (Terselamatkan)"
        ],
        [
            4, "16/11/2026", "griya-mlg-00098", "Bu Ratna Sari", "0857-1234-9988", "Jl. Ijen No. 45, Klojen (-7.9732, 112.6241)", "30 Mbps", 275000, "P4", "Rian (Resign) -> Dimas",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$C$5:$C$50, C12)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=IFERROR(XLOOKUP(C12, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$A$5:$A$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C12, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$B$5:$B$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C12, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$G$5:$G$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C12, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$N$5:$N$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C12, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$O$5:$O$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C12, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$P$5:$P$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C12, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$Q$5:$Q$50, "-", 0, -1), "-")',
            "Batal Bayar (Terminate)", "Rumah dikontrakkan kosong. Modem ditarik ke gudang.", "CLOSED (Terminate)"
        ],
        [
            5, "17/11/2026", "griya-mlg-00310", "Pak Eko Prasetyo", "0818-0987-1122", "Jl. Sulfat Agung No. 10 (-7.9542, 112.6510)", "Paket 100K", 110000, "P2", "Dimas Wahyu",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$C$5:$C$50, C13)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=IFERROR(XLOOKUP(C13, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$A$5:$A$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C13, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$B$5:$B$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C13, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$G$5:$G$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C13, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$N$5:$N$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C13, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$O$5:$O$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C13, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$P$5:$P$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C13, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$Q$5:$Q$50, "-", 0, -1), "-")',
            "Lunas (Aktif Kembali)", "Dipandu cara transfer VA m-banking oleh AE di tempat.", "CLOSED (Terselamatkan)"
        ],
        [
            6, "17/11/2026", "griya-mlg-00155", "Bu Fitri Handayani", "0856-7788-9900", "Jl. MT Haryono No. 5 (-7.9488, 112.6123)", "50 Mbps", 385000, "P3", "Budi Santoso",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$C$5:$C$50, C14)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=IFERROR(XLOOKUP(C14, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$A$5:$A$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C14, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$B$5:$B$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C14, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$G$5:$G$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C14, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$N$5:$N$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C14, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$O$5:$O$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C14, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$P$5:$P$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C14, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$Q$5:$Q$50, "-", 0, -1), "-")',
            "Belum Bayar", "Rumah kosong (dinas Surabaya), tengok ulang Jumat depan.", "OPEN"
        ],
        [
            7, "18/11/2026", "griya-mlg-00401", "Pak Joko Susilo", "0819-2233-4455", "Jl. Danau Toba G-8, Sawojajar (-7.9811, 112.6622)", "30 Mbps", 275000, "P2", "Budi Santoso",
            '=IF(COUNTIF(RESPON_FORM_VISIT!$C$5:$C$50, C15)>0, "Sudah Dikunjungi", "Belum Dikunjungi")',
            '=IFERROR(XLOOKUP(C15, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$A$5:$A$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C15, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$B$5:$B$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C15, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$G$5:$G$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C15, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$N$5:$N$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C15, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$O$5:$O$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C15, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$P$5:$P$50, "-", 0, -1), "-")',
            '=IFERROR(XLOOKUP(C15, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$Q$5:$Q$50, "-", 0, -1), "-")',
            "Belum Bayar", "Baru diterbitkan hari ini, menunggu jadwal jalan AE Budi.", "OPEN"
        ]
    ]

    for r_idx, row in enumerate(rows_data_1, start=9):
        bg = WHITE if r_idx % 2 == 1 else ZEBRA_BG
        row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
        for c_idx, val in enumerate(row, start=1):
            cell = ws1.cell(row=r_idx, column=c_idx, value=val)
            cell.font = font_data
            cell.border = thin_border
            cell.fill = row_fill

            # Alignment formatting
            if c_idx in [1, 2, 3, 9, 11, 12, 13, 14, 17, 18]:
                cell.alignment = align_center
            elif c_idx == 8:
                cell.alignment = align_right
                cell.number_format = '#,##0'
            elif c_idx == 21: # Status Akhir WO
                cell.alignment = align_center
                status_str = str(val).strip()
                if "Terselamatkan" in status_str:
                    cell.fill = fill_success
                    cell.font = font_success
                elif "OPEN" in status_str:
                    cell.fill = fill_warning
                    cell.font = font_warning
                elif "Terminate" in status_str:
                    cell.fill = fill_danger
                    cell.font = font_danger
            else:
                cell.alignment = align_left

    # Tambahkan baris kosong siap pakai (Baris 16 - 22)
    for r_idx in range(16, 23):
        bg = WHITE if r_idx % 2 == 1 else ZEBRA_BG
        row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
        for c_idx in range(1, 22):
            cell = ws1.cell(row=r_idx, column=c_idx)
            cell.border = thin_border
            cell.fill = row_fill
            if c_idx == 1:
                cell.value = r_idx - 8
                cell.alignment = align_center
                cell.font = font_data
            elif c_idx == 11:
                cell.value = f'=IF(C{r_idx}="","",IF(COUNTIF(RESPON_FORM_VISIT!$C$5:$C$50, C{r_idx})>0, "Sudah Dikunjungi", "Belum Dikunjungi"))'
                cell.alignment = align_center
                cell.font = font_data
            elif c_idx == 12:
                cell.value = f'=IF(C{r_idx}="","",IFERROR(XLOOKUP(C{r_idx}, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$A$5:$A$50, "-", 0, -1), "-"))'
                cell.alignment = align_center
                cell.font = font_data
            elif c_idx == 13:
                cell.value = f'=IF(C{r_idx}="","",IFERROR(XLOOKUP(C{r_idx}, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$B$5:$B$50, "-", 0, -1), "-"))'
                cell.alignment = align_center
                cell.font = font_data
            elif c_idx == 14:
                cell.value = f'=IF(C{r_idx}="","",IFERROR(XLOOKUP(C{r_idx}, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$G$5:$G$50, "-", 0, -1), "-"))'
                cell.alignment = align_center
                cell.font = font_data
            elif c_idx == 15:
                cell.value = f'=IF(C{r_idx}="","",IFERROR(XLOOKUP(C{r_idx}, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$N$5:$N$50, "-", 0, -1), "-"))'
                cell.alignment = align_left
                cell.font = font_data
            elif c_idx == 16:
                cell.value = f'=IF(C{r_idx}="","",IFERROR(XLOOKUP(C{r_idx}, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$O$5:$O$50, "-", 0, -1), "-"))'
                cell.alignment = align_left
                cell.font = font_data
            elif c_idx == 17:
                cell.value = f'=IF(C{r_idx}="","",IFERROR(XLOOKUP(C{r_idx}, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$P$5:$P$50, "-", 0, -1), "-"))'
                cell.alignment = align_center
                cell.font = font_data
            elif c_idx == 18:
                cell.value = f'=IF(C{r_idx}="","",IFERROR(XLOOKUP(C{r_idx}, RESPON_FORM_VISIT!$C$5:$C$50, RESPON_FORM_VISIT!$Q$5:$Q$50, "-", 0, -1), "-"))'
                cell.alignment = align_center
                cell.font = font_data

    # Lebar kolom Sheet 1
    col_widths_1 = {
        "A": 5, "B": 14, "C": 18, "D": 20, "E": 16, "F": 32, "G": 14, "H": 14, "I": 12, "J": 20,
        "K": 16, "L": 18, "M": 16, "N": 26, "O": 18, "P": 36, "Q": 16, "R": 15, "S": 22, "T": 36, "U": 22
    }
    for col, width in col_widths_1.items():
        ws1.column_dimensions[col].width = width

    ws1.row_dimensions[1].height = 24
    ws1.row_dimensions[2].height = 18
    ws1.row_dimensions[7].height = 22
    ws1.row_dimensions[8].height = 28
    for r in range(9, 23):
        ws1.row_dimensions[r].height = 30

    # =========================================================================
    # SHEET 2: RESPON_FORM_VISIT (Log Kiriman Formulir Google Form dari Ponsel AE)
    # =========================================================================
    ws2 = wb.create_sheet(title="RESPON_FORM_VISIT")
    ws2.views.sheetView[0].showGridLines = True

    ws2["A1"] = "LOG RESPON FORMULIR VISIT ISOLIR LAPANGAN"
    ws2["A1"].font = font_title
    ws2["A2"] = "Rekaman Otomatis Kiriman Google Form / Modul Mobile AE Lapangan (Sumber Data Otomatis Sheet 1)"
    ws2["A2"].font = font_subtitle

    headers_2 = [
        "Timestamp", "Nama AE Pelaksana", "PPPoE (Token Pelanggan)", "Nama Pelanggan", "Urutan Visit Hari Ini",
        "Bukti Foto Modem", "Validasi GPS Lokasi", "[T1] Kondisi Layanan", "[T2] Kendala Layanan",
        "[T3] Identifikasi Kepuasan", "[T4] Konfirmasi Kelanjutan", "[T5] Kendala Pembayaran",
        "Catatan / Solusi Visit", "Kategori Pain Point", "Kelompok Detail Kendala", "Kategori Upaya", "Rencana Tanggal Bayar"
    ]
    for c_idx, hdr_text in enumerate(headers_2, start=1):
        cell = ws2.cell(row=4, column=c_idx, value=hdr_text)
        cell.font = font_col_hdr
        cell.alignment = align_center
        cell.fill = PatternFill(start_color=SLATE_BLUE, end_color=SLATE_BLUE, fill_type="solid")
        cell.border = thin_border

    rows_data_2 = [
        [
            "17/11/2026 09:30:15", "Budi Santoso", "griya-mlg-00124", "Mamat Santoso", "Visit Pertama Hari Ini",
            "Terunggah (foto_modem_124.jpg)", "Valid (-8.1341, 112.5714)", "Lancar", "Tidak Ada", "Terlalu Mahal",
            "Masih Pikir-pikir", "Keberatan Nominal",
            "Kena PHK 2 bln lalu, merasa paket 385rb terlalu mahal. Sepakat downgrade resmi ke paket 20 Mbps (Rp150.000).",
            "Financial", "Penghasilan terganggu (nganggur/usaha sepi)", "Bisa diupayakan", "22/11/2026"
        ],
        [
            "17/11/2026 11:15:40", "Dimas Wahyu", "griya-mlg-00188", "Bu Siti Rahayu", "Visit Pertama Hari Ini",
            "Terunggah (foto_modem_188.jpg)", "Valid (-7.8920, 112.6655)", "Lancar", "Tidak Ada", "Puas & Sesuai",
            "Ya, Tetap Lanjut", "Menunggu Gajian",
            "Kaget tagihan maju, uang belanja belum gajian. Dijelaskan sistem pascabayar +30 hari aktif penuh saat bayar.",
            "Waktu", "Tanggal jatuh tempo tidak sesuai", "Bisa diupayakan", "25/11/2026"
        ],
        [
            "18/11/2026 10:05:22", "Budi Santoso", "griya-mlg-00205", "Pak Hendro", "Visit Pertama Hari Ini",
            "Terunggah (foto_modem_205.jpg)", "Valid (-7.8340, 112.6989)", "Kadang Gangguan", "Internet Lemot", "Kurang Cepat",
            "Ya, Tetap Lanjut", "Tidak Ada",
            "Mengeluh lemot di malam hari. Cek kabel dropcore bengkok di tiang. Dibuatkan tiket darurat perbaikan hari ini.",
            "Gangguan", "Sering putus/trouble/error", "Bisa diupayakan", "20/11/2026"
        ],
        [
            "18/11/2026 13:40:11", "Dimas Wahyu", "griya-mlg-00098", "Bu Ratna Sari", "Visit Lanjutan (2, 3, dst)",
            "Terunggah (foto_modem_098.jpg)", "Valid (-7.9733, 112.6240)", "-", "-", "-",
            "Berniat Berhenti", "-",
            "Pindah tugas kerja ke Jakarta, rumah mau dikontrakkan kosong. Ditutup resmi, modem & adaptor diserahterimakan.",
            "Pindah", "Pindah rumah/kontrakan/ruko", "Sulit diupayakan", "-"
        ],
        [
            "19/11/2026 09:50:33", "Dimas Wahyu", "griya-mlg-00310", "Pak Eko Prasetyo", "Visit Pertama Hari Ini",
            "Terunggah (foto_modem_310.jpg)", "Valid (-7.9543, 112.6511)", "Lancar", "Tidak Ada", "Puas & Sesuai",
            "Ya, Tetap Lanjut", "Saluran Bayar Eror",
            "Tidak paham cara bayar virtual account m-banking baru. Dipandu langsung di tempat via m-banking nasabah.",
            "Pembayaran", "Tanya metode/cara bayar", "Akan lanjut", "19/11/2026"
        ],
        [
            "20/11/2026 14:10:05", "Budi Santoso", "griya-mlg-00155", "Bu Fitri Handayani", "Visit Lanjutan (2, 3, dst)",
            "Terunggah (foto_rumah_155.jpg)", "Valid (-7.9487, 112.6124)", "-", "-", "-",
            "Masih Pikir-pikir", "-",
            "Pagar gembok terkunci. Tetangga info sedang dinas di Surabaya. Titip pesan via WhatsApp untuk tengok ulang Jumat depan.",
            "Waktu", "Di luar kota/pulang kampung", "Akan lanjut", "-"
        ]
    ]

    for r_idx, row in enumerate(rows_data_2, start=5):
        bg = WHITE if r_idx % 2 == 1 else ZEBRA_BG
        row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
        for c_idx, val in enumerate(row, start=1):
            cell = ws2.cell(row=r_idx, column=c_idx, value=val)
            cell.font = font_data
            cell.border = thin_border
            cell.fill = row_fill

            if c_idx in [1, 3, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 17]:
                cell.alignment = align_center
            else:
                cell.alignment = align_left

    # Lebar kolom Sheet 2
    col_widths_2 = {
        "A": 20, "B": 18, "C": 18, "D": 20, "E": 22, "F": 26, "G": 24, "H": 18, "I": 20,
        "J": 20, "K": 20, "L": 20, "M": 40, "N": 18, "O": 36, "P": 18, "Q": 16
    }
    for col, width in col_widths_2.items():
        ws2.column_dimensions[col].width = width

    ws2.row_dimensions[1].height = 24
    ws2.row_dimensions[2].height = 18
    ws2.row_dimensions[4].height = 28
    for r in range(5, 12):
        ws2.row_dimensions[r].height = 30

    # =========================================================================
    # SHEET 3: DATA_MASTER (Taksonomi 10 Pain Point, Kelompok Detail, & Paket)
    # =========================================================================
    ws3 = wb.create_sheet(title="DATA_MASTER")
    ws3.views.sheetView[0].showGridLines = True

    ws3["A1"] = "KAMUS TAKSONOMI PAIN POINT & DATA MASTER RETENSI"
    ws3["A1"].font = font_title
    ws3["A2"] = "Standar Pengelompokan Kendala Pelanggan, Kategori Upaya, dan Solusi Lapangan GriyaNet"
    ws3["A2"].font = font_subtitle

    # Tabel 1: Taksonomi 10 Pain Point (Cols A - D)
    ws3.merge_cells("A4:D4")
    ws3["A4"] = "TAKSONOMI RESMI PAIN POINT PELANGGAN ISOLIR"
    ws3["A4"].font = font_group_hdr
    ws3["A4"].alignment = align_center
    for c in range(1, 5):
        ws3.cell(row=4, column=c).fill = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
        ws3.cell(row=4, column=c).border = thin_border

    headers_m1 = ["Kategori Pain Point", "Kelompok Detail Kendala", "Kategori Upaya", "Panduan Solusi Konsultatif AE"]
    for c_idx, h_text in enumerate(headers_m1, start=1):
        cell = ws3.cell(row=5, column=c_idx, value=h_text)
        cell.font = font_col_hdr
        cell.alignment = align_center
        cell.fill = PatternFill(start_color=SLATE_BLUE, end_color=SLATE_BLUE, fill_type="solid")
        cell.border = thin_border

    taxonomy_data = [
        ("Financial", "Belum ada uang/dana (tanpa penjelasan)", "Akan lanjut", "Edukasi tidak ada denda dan aktif 30 hari penuh ke depan."),
        ("Financial", "Menunggu gaji/penghasilan", "Akan lanjut", "Selaraskan tanggal pembayaran dengan tanggal gajian."),
        ("Financial", "Dana terpakai untuk kebutuhan lain", "Akan lanjut", "Pahami prioritas keluarga, tawarkan tanggal komitmen."),
        ("Financial", "Penghasilan terganggu (nganggur/usaha sepi)", "Bisa diupayakan", "Solusi resmi: Tawarkan downgrade ke 20 Mbps Rp150.000."),
        ("Tidak Ada Kendala", "Sudah tentukan tanggal bayar/akan bayar", "Akan lanjut", "Konfirmasi nominal dan kirim nomor VA pembayaran resmi."),
        ("Tidak Ada Kendala", "Puas dengan layanan", "Akan lanjut", "Apresiasi pelanggan, ingatkan pembayaran via m-banking."),
        ("Tidak Ada Kendala", "Ingin berhenti tanpa alasan layanan", "Bisa diupayakan", "Eksplorasi kebutuhan riil, sesuaikan paket dengan pemakaian."),
        ("Tidak Ada Kendala", "Tetap lanjut", "Akan lanjut", "Proses aktivasi segera setelah bukti pembayaran masuk."),
        ("Waktu", "Di luar kota/pulang kampung", "Akan lanjut", "Bayar saat kembali tanpa kehilangan hari masa aktif."),
        ("Waktu", "Rumah kosong/jarang di rumah", "Bisa diupayakan", "Tawarkan paket hemat sesuai frekuensi pemakaian."),
        ("Waktu", "Minta kelonggaran/telat sementara", "Akan lanjut", "Catat tanggal janji bayar agar tidak ditagih berulang."),
        ("Waktu", "Tanggal jatuh tempo tidak sesuai", "Bisa diupayakan", "Edukasi mekanisme pascabayar +30 hari sejak bayar."),
        ("Pindah", "Pindah rumah/kontrakan/ruko", "Sulit diupayakan", "Tawarkan relokasi jaringan jika masih dalam coverage area."),
        ("Pindah", "Sudah pasang baru di alamat baru", "Sulit diupayakan", "Amankan perangkat modem & adaptor, tutup akun rapi."),
        ("Pindah", "Pindah di luar area layanan", "Sulit diupayakan", "Penutupan administrasi resmi tanpa meninggalkan denda."),
        ("Pindah", "Modem/alat belum ditarik", "Sulit diupayakan", "Buat berita acara serah terima penarikan modem."),
        ("Lainnya", "Rumah renovasi/kosong", "Bisa diupayakan", "Jadwalkan ulang visit saat renovasi selesai."),
        ("Lainnya", "Sengaja tidak bayar/alasan pribadi", "Akan lanjut", "Pendekatan personal oleh AE closing untuk komunikasi."),
        ("Lainnya", "Permintaan teknis (modem/kabel/tiang)", "Bisa diupayakan", "Terbitkan tiket teknisi relokasi tiang/kabel."),
        ("Lainnya", "Sakit/rumah sakit/melahirkan", "Akan lanjut", "Tunjukkan simpati kemanusiaan, berikan tenggang waktu."),
        ("Lainnya", "Keluarga meninggal/berduka", "Akan lanjut", "Sampaikan belasungkawa, jadwalkan kembali 1-2 pekan."),
        ("Lainnya", "Lupa bayar", "Akan lanjut", "Pandu pembayaran langsung di tempat via m-banking."),
        ("Lainnya", "Dugaan penipuan/dana dibawa kabur", "Bisa diupayakan", "Investigasi internal BM, lindungi hak pelanggan."),
        ("Lainnya", "Komplain akses mati karena isolir", "Bisa diupayakan", "Jelaskan alur billing santun, pandu aktivasi instan."),
        ("Lainnya", "Ingin terminate tanpa penjelasan", "Bisa diupayakan", "Dengarkan masukan, beri opsi alternatif sebelum cabut."),
        ("Lainnya", "Data anomali/tidak pernah pasang", "Belum dinilai", "Lapor ke admin sistem untuk pembersihan data anomali."),
        ("Pembayaran", "Minta nomor/ID pembayaran", "Akan lanjut", "Kirim kartu digital dan nomor VA via WhatsApp."),
        ("Pembayaran", "Tanya tanggal jatuh tempo/cara aktif", "Akan lanjut", "Edukasi siklus 30 hari dan simpan nomor call center."),
        ("Pembayaran", "Kendala channel bayar (Indomaret eror)", "Bisa diupayakan", "Tawarkan alternatif QRIS, GoPay, OVO, atau transfer bank."),
        ("Pembayaran", "Tanya metode/cara bayar", "Akan lanjut", "Berikan buku saku / infografis panduan bayar praktis."),
        ("Pembayaran", "Salah bayar/beda ID/dana tidak masuk", "Bisa diupayakan", "Bantu kumpulkan bukti transfer untuk rekonsiliasi kasir."),
        ("Gangguan", "Sering putus/trouble/error", "Bisa diupayakan", "Terbitkan tiket darurat perbaikan dropcore hari ini."),
        ("Gangguan", "Gangguan belum ditangani", "Bisa diupayakan", "Eskalasi ke BM dan SPV Maintenance jadi prioritas."),
        ("Gangguan", "Kebutuhan perangkat (UPS/router)", "Bisa diupayakan", "Rekomendasi penambahan router atau pemindahan posisi."),
        ("Kecepatan", "Lemot/lag/tidak stabil", "Bisa diupayakan", "Cek redaman optik dan bersihkan konektor modem."),
        ("Kecepatan", "Paket kurang untuk jumlah perangkat", "Bisa diupayakan", "Tawarkan upgrade proporsional untuk keluarga."),
        ("Kecepatan", "Speed tidak sesuai paket", "Bisa diupayakan", "Uji kecepatan LAN dan sesuaikan konfigurasi profil OLT."),
        ("Perubahan Kebutuhan", "Downgrade/minta paket lebih ringan", "Bisa diupayakan", "Solusi resmi: Turunkan paket hemat tanpa denda."),
        ("Perubahan Kebutuhan", "Jarang dipakai", "Bisa diupayakan", "Edukasi kegunaan CCTV/Smart TV atau paket terhemat."),
        ("Perubahan Kebutuhan", "Upgrade/ganti paket baru", "Akan lanjut", "Bantu pendaftaran profil kecepatan baru yang stabil."),
        ("Provider lain", "Sudah pasang/ganti provider lain", "Sulit diupayakan", "Catat alasan beralih untuk evaluasi, tarik modem rapi."),
        ("Provider lain", "Pindah karena gangguan", "Sulit diupayakan", "Sampaikan permohonan maaf cabang, catat titik ODP."),
        ("Provider lain", "Cari speed lebih besar", "Bisa diupayakan", "Presentasikan paket kecepatan tinggi terbaru GriyaNet.")
    ]

    for r_idx, row in enumerate(taxonomy_data, start=6):
        bg = WHITE if r_idx % 2 == 1 else ZEBRA_BG
        row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
        for c_idx, val in enumerate(row, start=1):
            cell = ws3.cell(row=r_idx, column=c_idx, value=val)
            cell.font = font_data
            cell.border = thin_border
            cell.fill = row_fill
            if c_idx in [1, 3]:
                cell.alignment = align_center
            else:
                cell.alignment = align_left

    # Tabel 2: Katalog Paket Layanan GriyaNet (Cols F - H)
    ws3.merge_cells("F4:H4")
    ws3["F4"] = "KATALOG PAKET LAYANAN GRIYANET"
    ws3["F4"].font = font_group_hdr
    ws3["F4"].alignment = align_center
    for c in range(6, 9):
        ws3.cell(row=4, column=c).fill = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
        ws3.cell(row=4, column=c).border = thin_border

    headers_m2 = ["Nama Paket", "Kecepatan", "Tarif Bulanan (Rp)"]
    for c_idx, h_text in enumerate(headers_m2, start=6):
        cell = ws3.cell(row=5, column=c_idx, value=h_text)
        cell.font = font_col_hdr
        cell.alignment = align_center
        cell.fill = PatternFill(start_color=SLATE_BLUE, end_color=SLATE_BLUE, fill_type="solid")
        cell.border = thin_border

    paket_data = [
        ("Paket 100K", "10 Mbps", 110000),
        ("Griya Hemat 20", "20 Mbps", 150000),
        ("Griya Reguler 20", "20 Mbps", 165000),
        ("Griya Keluarga 30", "30 Mbps", 275000),
        ("Griya Bisnis 50", "50 Mbps", 385000),
        ("Griya Ultimate 100", "100 Mbps", 550000)
    ]
    for r_idx, row in enumerate(paket_data, start=6):
        bg = WHITE if r_idx % 2 == 1 else ZEBRA_BG
        row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
        for c_idx, val in enumerate(row, start=6):
            cell = ws3.cell(row=r_idx, column=c_idx, value=val)
            cell.font = font_data
            cell.border = thin_border
            cell.fill = row_fill
            if c_idx in [6, 7]:
                cell.alignment = align_center
            else:
                cell.alignment = align_right
                cell.number_format = '#,##0'

    # Tabel 3: Status Akhir WO & Ketentuan Closing (Cols J - L)
    ws3.merge_cells("J4:L4")
    ws3["J4"] = "KETENTUAN STATUS WORK ORDER"
    ws3["J4"].font = font_group_hdr
    ws3["J4"].alignment = align_center
    for c in range(10, 13):
        ws3.cell(row=4, column=c).fill = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
        ws3.cell(row=4, column=c).border = thin_border

    headers_m3 = ["Status Akhir WO", "Kondisi Pelanggan", "Tindakan Penutupan"]
    for c_idx, h_text in enumerate(headers_m3, start=10):
        cell = ws3.cell(row=5, column=c_idx, value=h_text)
        cell.font = font_col_hdr
        cell.alignment = align_center
        cell.fill = PatternFill(start_color=SLATE_BLUE, end_color=SLATE_BLUE, fill_type="solid")
        cell.border = thin_border

    status_wo_data = [
        ("OPEN", "Pelanggan masih Isolir", "WO tetap aktif sampai ada kepastian bayar/cabut."),
        ("CLOSED (Terselamatkan)", "Pelanggan berubah Aktif", "Lunas bayar penuh atau resmi downgrade paket."),
        ("CLOSED (Terminate)", "Pelanggan resmi Terminate", "Perangkat modem ditarik rapi ke gudang cabang.")
    ]
    for r_idx, row in enumerate(status_wo_data, start=6):
        bg = WHITE if r_idx % 2 == 1 else ZEBRA_BG
        row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
        for c_idx, val in enumerate(row, start=10):
            cell = ws3.cell(row=r_idx, column=c_idx, value=val)
            cell.font = font_data
            cell.border = thin_border
            cell.fill = row_fill
            if c_idx == 10:
                cell.alignment = align_center
                if "Terselamatkan" in str(val):
                    cell.fill = fill_success
                    cell.font = font_success
                elif "OPEN" in str(val):
                    cell.fill = fill_warning
                    cell.font = font_warning
                elif "Terminate" in str(val):
                    cell.fill = fill_danger
                    cell.font = font_danger
            else:
                cell.alignment = align_left

    # Lebar kolom Sheet 3
    col_widths_3 = {
        "A": 22, "B": 38, "C": 18, "D": 45, "E": 5,
        "F": 22, "G": 16, "H": 20, "I": 5,
        "J": 24, "K": 26, "L": 38
    }
    for col, width in col_widths_3.items():
        ws3.column_dimensions[col].width = width

    ws3.row_dimensions[1].height = 24
    ws3.row_dimensions[2].height = 18
    ws3.row_dimensions[4].height = 22
    ws3.row_dimensions[5].height = 26
    for r in range(6, 49):
        ws3.row_dimensions[r].height = 24

    wb.save(target_file)
    print(f"Spreadsheet berhasil dibuat dan disimpan di: {target_file}")

if __name__ == "__main__":
    generate_cohort_visit_spreadsheet()
