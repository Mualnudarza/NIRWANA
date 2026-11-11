import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

TARGET_DIR = r"E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\TEMPORARY"
os.makedirs(TARGET_DIR, exist_ok=True)
PATH_OUTPUT = os.path.join(TARGET_DIR, "TEMPLATE-SPREADSHEET-VISIT-AE.xlsx")

# Palet Warna Korporat Dasaria / Vengeance Light Alignment
NAVY_TITLE = "0F172A"
SUBTITLE_BG = "F1F5F9"
SUBTITLE_TEXT = "334155"
NAVY_HEADER = "1E293B"
WHITE_TEXT = "FFFFFF"
ZEBRA_FILL = "F8FAFC"

GRP_ERP = "1E3A8A"          # Deep Blue
GRP_VISIT = "0F766E"        # Teal
GRP_CLOSING = "B45309"      # Amber/Bronze

CARD_BLUE_BG = "EFF6FF"
CARD_BLUE_BORDER = "3B82F6"
CARD_TEAL_BG = "F0FDFA"
CARD_TEAL_BORDER = "14B8A6"
CARD_GREEN_BG = "F0FDF4"
CARD_GREEN_BORDER = "22C55E"
CARD_AMBER_BG = "FFFBEB"
CARD_AMBER_BORDER = "F59E0B"

thin_border_side = Side(style="thin", color="CBD5E1")
border_all_thin = Border(
    left=thin_border_side,
    right=thin_border_side,
    top=thin_border_side,
    bottom=thin_border_side,
)
border_header_group = Border(
    left=thin_border_side,
    right=thin_border_side,
    top=thin_border_side,
    bottom=Side(style="medium", color="FFFFFF"),
)

font_title = Font(name="Calibri", size=13, bold=True, color=WHITE_TEXT)
font_subtitle = Font(name="Calibri", size=9.5, italic=True, color=SUBTITLE_TEXT)
font_group_header = Font(name="Calibri", size=10.5, bold=True, color=WHITE_TEXT)
font_col_header = Font(name="Calibri", size=10, bold=True, color=WHITE_TEXT)
font_data = Font(name="Calibri", size=10, color="0F172A")
font_data_bold = Font(name="Calibri", size=10, bold=True, color="0F172A")

align_left = Alignment(horizontal="left", vertical="center")
align_center = Alignment(horizontal="center", vertical="center")
align_right = Alignment(horizontal="right", vertical="center")
align_header = Alignment(horizontal="center", vertical="center", wrap_text=True)

fill_title = PatternFill(start_color=NAVY_TITLE, end_color=NAVY_TITLE, fill_type="solid")
fill_subtitle = PatternFill(start_color=SUBTITLE_BG, end_color=SUBTITLE_BG, fill_type="solid")
fill_header = PatternFill(start_color=NAVY_HEADER, end_color=NAVY_HEADER, fill_type="solid")
fill_zebra_even = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
fill_zebra_odd = PatternFill(start_color=ZEBRA_FILL, end_color=ZEBRA_FILL, fill_type="solid")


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


def build_monitoring_cabang(ws):
    ws.title = "MONITORING_CABANG"
    ws.views.sheetView[0].showGridLines = True
    max_col = 23

    apply_title_block(
        ws,
        "MONITORING WORK ORDER VISIT ISOLIR - VISIT-AE GRIYANET (KOHORT P1-P4)",
        "Template Kosong Tanpa Data WO Dummy. Isi mulai baris 10 (kolom A-K & W). Dropdown dikendalikan dari sheet MASTER_DROPDOWN.",
        max_col,
    )

    # Baris 4-6: KPI Summary Cards (menggunakan rumus dinamis baris 10..2000)
    cards = [
        ("TOTAL PELANGGAN ISOLIR", "=COUNTA(D10:D2000)", 2, 4, CARD_BLUE_BG, CARD_BLUE_BORDER),
        ("SUDAH DIKUNJUNGI", '=COUNTIF(L10:L2000, "Sudah Dikunjungi")', 6, 8, CARD_TEAL_BG, CARD_TEAL_BORDER),
        ("BERHASIL DISELAMATKAN", '=COUNTIF(W10:W2000, "CLOSED (Terselamatkan)")', 10, 12, CARD_GREEN_BG, CARD_GREEN_BORDER),
        ("MENUNGGU PROSES / OPEN", '=COUNTIF(W10:W2000, "OPEN")', 14, 16, CARD_AMBER_BG, CARD_AMBER_BORDER),
    ]
    for label, formula, start_c, end_c, bg_color, border_color in cards:
        ws.merge_cells(start_row=4, start_column=start_c, end_row=4, end_column=end_c)
        ws.merge_cells(start_row=5, start_column=start_c, end_row=6, end_column=end_c)
        c_lbl = ws.cell(row=4, column=start_c, value=label)
        c_lbl.font = Font(name="Calibri", size=9, bold=True, color="475569")
        c_lbl.alignment = align_center

        c_val = ws.cell(row=5, column=start_c, value=formula)
        c_val.font = Font(name="Calibri", size=16, bold=True, color=NAVY_TITLE)
        c_val.alignment = align_center
        c_val.number_format = "#,##0"

        card_fill = PatternFill(start_color=bg_color, end_color=bg_color, fill_type="solid")
        card_border = Border(
            left=Side(style="medium", color=border_color),
            right=Side(style="medium", color=border_color),
            top=Side(style="medium", color=border_color),
            bottom=Side(style="medium", color=border_color),
        )
        for r in range(4, 7):
            for c in range(start_c, end_c + 1):
                ws.cell(row=r, column=c).fill = card_fill
                ws.cell(row=r, column=c).border = card_border

    # Legenda Status Operasional (Col 19-23, Row 4-6)
    ws.merge_cells("S4:W4")
    c_leg = ws.cell(row=4, column=19, value="LEGENDA STATUS WORK ORDER")
    c_leg.font = Font(name="Calibri", size=9, bold=True, color="334155")
    c_leg.alignment = align_center
    for c in range(19, 24):
        ws.cell(row=4, column=c).fill = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
        ws.cell(row=4, column=c).border = border_all_thin

    legends = [
        (5, 19, 20, "CLOSED (Terselamatkan)", "15803D", "F0FDF4"),
        (5, 21, 23, "CLOSED (Terminate)", "475569", "F8FAFC"),
        (6, 19, 20, "OPEN", "B45309", "FFFBEB"),
        (6, 21, 23, "SCHEDULED (Visit Ulang)", "4338CA", "EEF2FF"),
    ]
    for r, sc, ec, txt, f_col, b_col in legends:
        ws.merge_cells(start_row=r, start_column=sc, end_row=r, end_column=ec)
        cl = ws.cell(row=r, column=sc, value=txt)
        cl.font = Font(name="Calibri", size=8.5, bold=True, color=f_col)
        cl.alignment = align_center
        for c in range(sc, ec + 1):
            ws.cell(row=r, column=c).fill = PatternFill(start_color=b_col, end_color=b_col, fill_type="solid")
            ws.cell(row=r, column=c).border = border_all_thin

    # Baris 8: Header Kelompok Kolom
    ws.row_dimensions[8].height = 24
    groups = [
        (1, 11, "1. DATA AWAL WORK ORDER DARI BILLING CABANG (DIISI ADMIN / BM)", GRP_ERP),
        (12, 20, "2. STATUS & HASIL VISIT TERKINI (OTOMATIS DARI LOG RESPON TERAKHIR)", GRP_VISIT),
        (21, 23, "3. STATUS PEMBAYARAN & CLOSING WO (VALIDASI CABANG / API)", GRP_CLOSING),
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

    # Baris 9: Header Kolom
    headers = [
        ("No", 6),                                  # A (1)
        ("Cabang", 15),                             # B (2)
        ("Tanggal Create WO", 17),                  # C (3)
        ("PPPoE (ID Pelanggan)", 22),               # D (4)
        ("Nama Pelanggan", 22),                     # E (5)
        ("No. WhatsApp / HP", 17),                  # F (6)
        ("Titik Koordinat / Alamat", 32),           # G (7)
        ("Paket Internet", 16),                     # H (8)
        ("Harga Paket", 15),                        # I (9)
        ("Payment Ke-", 13),                        # J (10)
        ("AE Closing (Pemilik)", 20),               # K (11)
        ("Status Visit", 18),                       # L (12)
        ("Jumlah Visit", 13),                       # M (13)
        ("Tgl Visit Terakhir", 19),                 # N (14)
        ("AE Pelaksana Visit", 20),                 # O (15)
        ("Validasi GPS Lokasi", 24),                # P (16)
        ("Pain Point Utama", 19),                   # Q (17)
        ("Kelompok Detail Kendala", 30),            # R (18)
        ("Kategori Upaya", 24),                     # S (19)
        ("Rencana Tgl Bayar", 18),                  # T (20)
        ("Status Bayar Kasir", 24),                 # U (21)
        ("Tindak Lanjut Cabang", 30),               # V (22)
        ("Status Akhir WO", 24),                    # W (23)
    ]
    ws.row_dimensions[9].height = 28
    for col_idx, (h_name, width) in enumerate(headers, 1):
        cell = ws.cell(row=9, column=col_idx, value=h_name)
        cell.font = font_col_header
        cell.fill = fill_header
        cell.alignment = align_header
        cell.border = border_all_thin
        ws.column_dimensions[get_column_letter(col_idx)].width = max(width, len(h_name) + 3)

    # Baris 10..209: 200 baris template KOSONG (0 data dummy WO),
    # Kolom L..T diisi rumus guarded =IF(D{r}="", "", ...) agar aktif seketika saat PPPoE diisi.
    for row_idx in range(10, 210):
        ws.row_dimensions[row_idx].height = 20
        row_fill = fill_zebra_even if row_idx % 2 == 0 else fill_zebra_odd

        formulas = {
            12: f'=IF(D{row_idx}="", "", IF(COUNTIF(RESPON_FORM_VISIT!$D$5:$D$2000, D{row_idx})>0, "Sudah Dikunjungi", "Belum Dikunjungi"))',
            13: f'=IF(D{row_idx}="", "", COUNTIF(RESPON_FORM_VISIT!$D$5:$D$2000, D{row_idx}))',
            14: f'=IF(D{row_idx}="", "", IFERROR(_xlfn.XLOOKUP(D{row_idx}, RESPON_FORM_VISIT!$D$5:$D$2000, RESPON_FORM_VISIT!$A$5:$A$2000, "-", 0, -1), "-"))',
            15: f'=IF(D{row_idx}="", "", IFERROR(_xlfn.XLOOKUP(D{row_idx}, RESPON_FORM_VISIT!$D$5:$D$2000, RESPON_FORM_VISIT!$C$5:$C$2000, "-", 0, -1), "-"))',
            16: f'=IF(D{row_idx}="", "", IFERROR(_xlfn.XLOOKUP(D{row_idx}, RESPON_FORM_VISIT!$D$5:$D$2000, RESPON_FORM_VISIT!$H$5:$H$2000, "-", 0, -1), "-"))',
            17: f'=IF(D{row_idx}="", "", IFERROR(_xlfn.XLOOKUP(D{row_idx}, RESPON_FORM_VISIT!$D$5:$D$2000, RESPON_FORM_VISIT!$Q$5:$Q$2000, "-", 0, -1), "-"))',
            18: f'=IF(D{row_idx}="", "", IFERROR(_xlfn.XLOOKUP(D{row_idx}, RESPON_FORM_VISIT!$D$5:$D$2000, RESPON_FORM_VISIT!$R$5:$R$2000, "-", 0, -1), "-"))',
            19: f'=IF(D{row_idx}="", "", IFERROR(_xlfn.XLOOKUP(D{row_idx}, RESPON_FORM_VISIT!$D$5:$D$2000, RESPON_FORM_VISIT!$S$5:$S$2000, "-", 0, -1), "-"))',
            20: f'=IF(D{row_idx}="", "", IFERROR(_xlfn.XLOOKUP(D{row_idx}, RESPON_FORM_VISIT!$D$5:$D$2000, RESPON_FORM_VISIT!$T$5:$T$2000, "-", 0, -1), "-"))',
        }

        for col_idx in range(1, max_col + 1):
            val = formulas.get(col_idx, None)
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            cell.font = font_data_bold if col_idx in (12, 23) else font_data
            cell.fill = row_fill
            cell.border = border_all_thin

            if col_idx in (1, 2, 3, 10, 12, 13, 14, 16, 20, 23):
                cell.alignment = align_center
            elif col_idx == 9:
                cell.alignment = align_right
                cell.number_format = '"Rp"#,##0'
            else:
                cell.alignment = align_left

    # Data Validation Terpusat Merujuk Sheet MASTER_DROPDOWN (100% Dinamis dari Spreadsheet)
    validations = [
        ("B10:B2000", "=MASTER_DROPDOWN!$A$6:$A$100", "information", "Pilih Cabang dari daftar MASTER_DROPDOWN."),
        ("H10:H2000", "=MASTER_DROPDOWN!$B$6:$B$100", "information", "Pilih Paket Internet dari daftar MASTER_DROPDOWN."),
        ("J10:J2000", "=MASTER_DROPDOWN!$C$6:$C$50", "warning", "Pilih siklus kohort Payment (P1-P4)."),
        ("K10:K2000", "=MASTER_DROPDOWN!$R$6:$R$200", "information", "Opsional: Isi daftar AE di MASTER_DROPDOWN kolom R untuk pilihan cepat."),
        ("U10:U2000", "=MASTER_DROPDOWN!$D$6:$D$100", "information", "Pilih Status Bayar Kasir dari MASTER_DROPDOWN."),
        ("W10:W2000", "=MASTER_DROPDOWN!$E$6:$E$50", "warning", "Pilih Status Akhir WO dari MASTER_DROPDOWN."),
    ]
    for sqref, formula_ref, err_style, prompt_txt in validations:
        dv = DataValidation(
            type="list",
            formula1=formula_ref,
            allow_blank=True,
            errorStyle=err_style,
            showDropDown=False,
        )
        dv.prompt = prompt_txt
        ws.add_data_validation(dv)
        dv.add(sqref)

    # Conditional Formatting pada Kolom W (Status Akhir WO)
    cf_rules = [
        ('"CLOSED (Terselamatkan)"', "DCFCE7", "166534"),
        ('"CLOSED (Terminate)"', "F1F5F9", "475569"),
        ('"OPEN"', "FEF9C3", "854D0E"),
        ('"SCHEDULED (Visit Ulang)"', "EEF2FF", "3730A3"),
    ]
    for target_val, bg_hex, fg_hex in cf_rules:
        ws.conditional_formatting.add(
            "W10:W2000",
            CellIsRule(
                operator="equal",
                formula=[target_val],
                fill=PatternFill(start_color=bg_hex, end_color=bg_hex, fill_type="solid"),
                font=Font(name="Calibri", size=10, bold=True, color=fg_hex),
            ),
        )

    ws.freeze_panes = "E10"


def build_respon_form_visit(ws):
    ws.views.sheetView[0].showGridLines = True
    max_col = 20

    apply_title_block(
        ws,
        "LOG RESPON KUNJUNGAN VISIT ISOLIR AE (VISIT-AE WEB APP)",
        "Log Kosong Tanpa Data Dummy. Baris terisi otomatis oleh endpoint doPost() Apps Script saat AE mengirim laporan dari Web App.",
        max_col,
    )

    # Urutan 20 kolom ini IDENTIK 100% dengan XLOOKUP di MONITORING_CABANG dan doPost() di API-VISIT-ISOLIR.gs
    headers = [
        ("Timestamp", 20),                                  # A (1)
        ("Cabang", 15),                                     # B (2)
        ("Nama AE Pelaksana", 20),                          # C (3)
        ("PPPoE (Token Pelanggan)", 22),                    # D (4)
        ("Nama Pelanggan", 22),                             # E (5)
        ("Urutan Visit Hari Ini", 24),                      # F (6)
        ("Bukti Foto Visit (URL Drive)", 32),               # G (7)
        ("Validasi GPS Lokasi", 26),                        # H (8)
        ("[T1] Kondisi Layanan & Silaturahmi", 28),         # I (9)
        ("[T2] Mekanisme Tagihan (+30 Hari)", 28),          # J (10)
        ("[T3] Kondisi Finansial Pelanggan", 26),           # K (11)
        ("[T4] Kualitas Layanan & Komplain", 28),           # L (12)
        ("[T5] Penawaran Provider Lain", 26),               # M (13)
        ("[T6] Kesesuaian Paket & Solusi", 28),             # N (14)
        ("[T7] Komitmen Pembayaran", 26),                   # O (15)
        ("Catatan Tambahan AE", 34),                        # P (16)
        ("Kategori Pain Point", 20),                        # Q (17)
        ("Kelompok Detail Kendala", 32),                    # R (18)
        ("Kategori Upaya Penyelamatan", 30),                # S (19)
        ("Rencana Tanggal Bayar", 18),                      # T (20)
    ]

    ws.row_dimensions[4].height = 30
    for col_idx, (h_name, width) in enumerate(headers, 1):
        cell = ws.cell(row=4, column=col_idx, value=h_name)
        cell.font = font_col_header
        cell.fill = fill_header
        cell.alignment = align_header
        cell.border = border_all_thin
        ws.column_dimensions[get_column_letter(col_idx)].width = max(width, len(h_name) + 3)

    # Pastikan tidak ada baris data sama sekali (baris 5+ kosong total)
    ws.freeze_panes = "E5"


def build_master_dropdown(ws):
    ws.views.sheetView[0].showGridLines = True
    max_col = 18

    apply_title_block(
        ws,
        "MASTER DROPDOWN SPREADSHEET & FORMULIR WEB APP VISIT-AE",
        "Sumber Tunggal Pilihan Dropdown. Tambah, ubah, atau hapus teks mulai baris 6 untuk memperbarui dropdown Spreadsheet dan Web App secara langsung.",
        max_col,
    )

    group_headers = [
        (1, 5, "1. DROPDOWN SHEET MONITORING_CABANG", GRP_ERP),
        (6, 13, "2. DROPDOWN FORMULIR VISIT-AE (URUTAN & 7 TOPIK SILATURAHMI)", GRP_VISIT),
        (14, 18, "3. UPAYA, TAKSONOMI KENDALA (BERPASANGAN), & OPSIONAL AE", GRP_CLOSING),
    ]
    ws.row_dimensions[4].height = 24
    for sc, ec, txt, col in group_headers:
        ws.merge_cells(start_row=4, start_column=sc, end_row=4, end_column=ec)
        c = ws.cell(row=4, column=sc, value=txt)
        c.font = font_group_header
        c.alignment = align_header
        fill_grp = PatternFill(start_color=col, end_color=col, fill_type="solid")
        for ci in range(sc, ec + 1):
            ws.cell(row=4, column=ci).fill = fill_grp
            ws.cell(row=4, column=ci).border = border_header_group

    col_defs = [
        ("CABANG", 16),                                     # A (1)
        ("PAKET_INTERNET", 18),                             # B (2)
        ("PAYMENT_KE", 14),                                 # C (3)
        ("STATUS_BAYAR_KASIR", 26),                         # D (4)
        ("STATUS_AKHIR_WO", 25),                            # E (5)
        ("URUTAN_VISIT", 30),                               # F (6)
        ("TOPIK_1_SILATURAHMI", 32),                        # G (7)
        ("TOPIK_2_TAGIHAN", 32),                            # H (8)
        ("TOPIK_3_FINANSIAL", 30),                          # I (9)
        ("TOPIK_4_KUALITAS", 30),                           # J (10)
        ("TOPIK_5_KOMPETITOR", 30),                         # K (11)
        ("TOPIK_6_PAKET", 30),                              # L (12)
        ("TOPIK_7_KOMITMEN", 30),                           # M (13)
        ("KATEGORI_UPAYA", 34),                             # N (14)
        ("TARGET_STATUS_WO", 25),                           # O (15)
        ("KATEGORI_PAIN_POINT", 22),                        # P (16)
        ("KELOMPOK_DETAIL_KENDALA", 40),                    # Q (17)
        ("DAFTAR_AE_OPSIONAL", 26),                         # R (18)
    ]
    ws.row_dimensions[5].height = 28
    for ci, (cname, cwidth) in enumerate(col_defs, 1):
        cell = ws.cell(row=5, column=ci, value=cname)
        cell.font = font_col_header
        cell.fill = fill_header
        cell.alignment = align_header
        cell.border = border_all_thin
        ws.column_dimensions[get_column_letter(ci)].width = max(cwidth, len(cname) + 4)

    columns_data = {
        1: [
            "Malang",
            "Batu",
            "Pasuruan",
            "Blitar",
            "Kediri",
            "Jember",
            "Madiun",
            "Probolinggo",
        ],
        2: [
            "10 Mbps",
            "20 Mbps",
            "30 Mbps",
            "50 Mbps",
            "100 Mbps",
            "Paket 100K",
            "Paket Spesial",
        ],
        3: ["P1", "P2", "P3", "P4"],
        4: [
            "Menunggu Pembayaran",
            "Lunas (Aktif Kembali)",
            "Lunas (Paket Disesuaikan)",
            "Batal Bayar (Terminate)",
            "Cicilan Disetujui",
        ],
        5: [
            "OPEN",
            "CLOSED (Terselamatkan)",
            "CLOSED (Terminate)",
            "SCHEDULED (Visit Ulang)",
        ],
        6: [
            "Visit 1 (Kunjungan Pertama)",
            "Visit 2 (Kunjungan Ulang / Follow-up)",
            "Re-visit (Janji Bayar Ulang)",
        ],
        7: [
            "Respon Positif: Ramah & terbuka",
            "Respon Netral: Menerima kedatangan",
            "Respon Defensif: Menolak diajak diskusi",
            "Rumah Kosong / Tidak Bertemu",
        ],
        8: [
            "Paham: Mengetahui sistem +30 hari",
            "Belum Paham: Perlu edukasi siklus bayar",
            "Keberatan dengan jatuh tempo saat ini",
        ],
        9: [
            "Ada Alokasi: Dana tersedia / segera cair",
            "Menunggu Gajian / Pencairan Dana",
            "Kendala Berat: PHK / Usaha sepi",
        ],
        10: [
            "Bagus: Tidak ada gangguan koneksi",
            "Kadang Gangguan: Butuh pengecekan",
            "Sering Putus / Router Bermasalah",
        ],
        11: [
            "Setia: Tidak ada tawaran kompetitor",
            "Tergoda: Ada tawaran provider lain",
            "Sudah Terpasang Provider Lain",
        ],
        12: [
            "Sesuai: Pertahankan paket berjalan",
            "Solusi: Usulan downgrade paket hemat",
            "Solusi: Usulan upgrade kecepatan",
            "Solusi: Cuti berlangganan sementara",
        ],
        13: [
            "Komitmen: Bersedia melunasi tagihan",
            "Masih Pikir-pikir / Negosiasi",
            "Menolak: Meminta pemutusan layanan",
        ],
        14: [
            "Akan lanjut, bayar lunas",
            "Akan lanjut, penyesuaian/penurunan paket",
            "Perlu perbaikan kendala teknis dahulu",
            "Sulit ditemui / rumah kosong",
            "Minta putus layanan",
        ],
        15: [
            "CLOSED (Terselamatkan)",
            "CLOSED (Terselamatkan)",
            "OPEN",
            "SCHEDULED (Visit Ulang)",
            "CLOSED (Terminate)",
        ],
        # Kolom 16 & 17: Taksonomi 10 Pain Point & Detail Kendala berpasangan per baris
        16: [
            "Financial",
            "Financial",
            "Financial",
            "Financial",
            "Tidak Ada Kendala",
            "Tidak Ada Kendala",
            "Tidak Ada Kendala",
            "Tidak Ada Kendala",
            "Waktu",
            "Waktu",
            "Waktu",
            "Waktu",
            "Pindah",
            "Pindah",
            "Pindah",
            "Pindah",
            "Lainnya",
            "Lainnya",
            "Lainnya",
            "Lainnya",
            "Lainnya",
            "Lainnya",
            "Pembayaran",
            "Pembayaran",
            "Pembayaran",
            "Pembayaran",
            "Pembayaran",
            "Gangguan",
            "Gangguan",
            "Gangguan",
            "Kecepatan",
            "Kecepatan",
            "Kecepatan",
            "Perubahan Kebutuhan",
            "Perubahan Kebutuhan",
            "Perubahan Kebutuhan",
            "Provider lain",
            "Provider lain",
            "Provider lain",
        ],
        17: [
            "Belum ada uang/dana (tanpa penjelasan)",
            "Menunggu gaji/penghasilan",
            "Dana terpakai untuk kebutuhan lain",
            "Penghasilan terganggu (nganggur/usaha sepi)",
            "Sudah tentukan tanggal bayar/akan bayar",
            "Puas dengan layanan",
            "Ingin berhenti tanpa alasan layanan",
            "Tetap lanjut",
            "Di luar kota/pulang kampung",
            "Rumah kosong/jarang di rumah",
            "Minta kelonggaran/telat sementara",
            "Tanggal jatuh tempo tidak sesuai",
            "Pindah rumah/kontrakan/ruko",
            "Sudah pasang baru di alamat baru",
            "Pindah di luar area layanan",
            "Modem/alat belum ditarik",
            "Rumah renovasi/kosong",
            "Sengaja tidak bayar/alasan pribadi",
            "Permintaan teknis (modem/kabel/tiang)",
            "Sakit/rumah sakit/melahirkan",
            "Keluarga meninggal/berduka",
            "Lupa bayar",
            "Minta nomor/ID pembayaran",
            "Tanya tanggal/jatuh tempo/cara aktif",
            "Kendala channel bayar (Indomaret/Alfa/m-banking)",
            "Tanya metode/cara bayar",
            "Salah bayar/beda ID/dana tidak masuk",
            "Sering putus/trouble/error",
            "Gangguan belum ditangani",
            "Kebutuhan perangkat (UPS/router)",
            "Lemot/lag/tidak stabil",
            "Paket kurang untuk jumlah perangkat",
            "Speed tidak sesuai paket",
            "Downgrade/minta paket lebih ringan",
            "Jarang dipakai",
            "Upgrade/ganti paket baru",
            "Sudah pasang/ganti provider lain",
            "Pindah karena gangguan",
            "Cari speed lebih besar",
        ],
        # Kolom 18 (R): DAFTAR_AE_OPSIONAL dibiarkan kosong sesuai mandat zero data AE
        18: [],
    }

    max_rows = max(len(vals) for vals in columns_data.values())
    for r_offset in range(max_rows):
        row_idx = 6 + r_offset
        ws.row_dimensions[row_idx].height = 20
        row_fill = fill_zebra_even if row_idx % 2 == 0 else fill_zebra_odd
        for c_idx in range(1, max_col + 1):
            items = columns_data.get(c_idx, [])
            val = items[r_offset] if r_offset < len(items) else None
            cell = ws.cell(row=row_idx, column=c_idx, value=val)
            cell.font = font_data_bold if c_idx in (5, 15) and val else font_data
            cell.fill = row_fill
            cell.border = border_all_thin
            cell.alignment = align_center if c_idx in (3, 5, 15) else align_left

    # Validasi TARGET_STATUS_WO (Kolom O) agar selalu memilih status valid di Kolom E
    dv_target_status = DataValidation(
        type="list",
        formula1="=MASTER_DROPDOWN!$E$6:$E$50",
        allow_blank=True,
        errorStyle="warning",
        showDropDown=False,
    )
    ws.add_data_validation(dv_target_status)
    dv_target_status.add("O6:O100")

    ws.freeze_panes = "A6"


def main():
    wb = openpyxl.Workbook()
    ws_monitoring = wb.active
    build_monitoring_cabang(ws_monitoring)

    ws_respon = wb.create_sheet(title="RESPON_FORM_VISIT")
    build_respon_form_visit(ws_respon)

    ws_dropdown = wb.create_sheet(title="MASTER_DROPDOWN")
    build_master_dropdown(ws_dropdown)

    wb.save(PATH_OUTPUT)
    print(f"BERHASIL: {PATH_OUTPUT}")


if __name__ == "__main__":
    main()
