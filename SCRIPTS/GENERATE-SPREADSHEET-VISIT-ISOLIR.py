import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

def create_retention_spreadsheet():
    target_dir = r"E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\TATA-KELOLA-RETENSI-KOHORT"
    target_file = os.path.join(target_dir, "SPREADSHEET-MONITORING-VISIT-ISOLIR.xlsx")
    os.makedirs(target_dir, exist_ok=True)

    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    # Styles
    font_family = "Calibri"
    font_title = Font(name=font_family, size=15, bold=True, color="1E293B")
    font_subtitle = Font(name=font_family, size=10, italic=True, color="64748B")
    font_section = Font(name=font_family, size=11, bold=True, color="0F172A")
    font_header = Font(name=font_family, size=10, bold=True, color="FFFFFF")
    font_data = Font(name=font_family, size=10, color="000000")
    font_bold = Font(name=font_family, size=10, bold=True, color="000000")
    font_kpi_num = Font(name=font_family, size=18, bold=True, color="1E3A8A")
    font_kpi_label = Font(name=font_family, size=9, bold=True, color="475569")

    # Fills
    fill_header_navy = PatternFill(start_color="1E3A8A", end_color="1E3A8A", fill_type="solid")
    fill_header_slate = PatternFill(start_color="334155", end_color="334155", fill_type="solid")
    fill_header_teal = PatternFill(start_color="0F766E", end_color="0F766E", fill_type="solid")
    fill_header_indigo = PatternFill(start_color="4338CA", end_color="4338CA", fill_type="solid")
    fill_card = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
    fill_zebra = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
    fill_success = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
    fill_warning = PatternFill(start_color="FEF9C3", end_color="FEF9C3", fill_type="solid")
    fill_danger = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid")

    # Borders
    thin_border_side = Side(border_style="thin", color="CBD5E1")
    border_cell = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
    border_card = Border(
        left=Side(border_style="medium", color="94A3B8"),
        right=Side(border_style="medium", color="94A3B8"),
        top=Side(border_style="medium", color="94A3B8"),
        bottom=Side(border_style="medium", color="94A3B8")
    )

    # Alignments
    align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_left = Alignment(horizontal="left", vertical="center", wrap_text=True)
    align_right = Alignment(horizontal="right", vertical="center")
    align_header = Alignment(horizontal="center", vertical="center", wrap_text=True)

    # ==========================================
    # SHEET 5: DATA MASTER (Created first for lookups)
    # ==========================================
    ws_master = wb.create_sheet(title="DATA_MASTER")
    ws_master.views.sheetView[0].showGridLines = True

    ws_master["A1"] = "DATA MASTER & REFERENSI DROP-DOWN"
    ws_master["A1"].font = font_title
    ws_master["A2"] = "Tabel acuan terstandarisasi untuk validasi input cabang dan formulir visit."
    ws_master["A2"].font = font_subtitle

    master_tables = {
        "A": {
            "title": "DAFTAR AE CABANG",
            "headers": ["NAMA_AE", "STATUS_AE"],
            "data": [
                ["Budi Santoso", "Aktif"],
                ["Dimas Wahyu", "Aktif"],
                ["Ahmad Fauzi", "Aktif"],
                ["Rian Hidayat", "Resign"],
                ["Siti Aminah", "Aktif"],
                ["Doni Pratama", "Mutasi"]
            ]
        },
        "D": {
            "title": "KATALOG PAKET RESMI",
            "headers": ["NAMA_PAKET", "TARIF_BULANAN"],
            "data": [
                ["Special 100K", 110000],
                ["Family 20 Mbps", 165000],
                ["Family 30 Mbps", 275000],
                ["Gamer 50 Mbps", 385000],
                ["Business 100 Mbps", 660000]
            ]
        },
        "G": {
            "title": "KONDISI RIIL PELANGGAN",
            "headers": ["KATEGORI_KONDISI"],
            "data": [
                ["Siklus Tagihan Maju / Beda Tanggal Gajian"],
                ["Keberatan Biaya Langganan / Daya Beli Turun (PHK)"],
                ["Kualitas Koneksi Bermasalah (Sering Lambat / RTO)"],
                ["Lupa Bayar / Butuh Bantuan Panduan Bayar"],
                ["Keluarga Memutuskan Berhenti Total"],
                ["Pelanggan Pindah Domisili / Rumah Disewakan"],
                ["Rumah Kosong / Penghuni di Luar Kota"]
            ]
        },
        "J": {
            "title": "OPSI SOLUSI RETENSI RESMI",
            "headers": ["SOLUSI_RETENSI"],
            "data": [
                ["Edukasi Siklus Aktif 30 Hari & Janji Bayar Gajian"],
                ["Penawaran Downgrade Paket Resmi"],
                ["Penerbitan Tiket Perbaikan Teknis Jaringan"],
                ["Bantuan Pembayaran Langsung di Tempat"],
                ["Penutupan Layanan Baik-Baik (Amankan Modem)"],
                ["Penjadwalan Kunjungan Ulang"]
            ]
        }
    }

    for start_col, tinfo in master_tables.items():
        col_idx = openpyxl.utils.column_index_from_string(start_col)
        ws_master.cell(row=4, column=col_idx, value=tinfo["title"]).font = font_section

        # Headers
        for h_idx, h_text in enumerate(tinfo["headers"]):
            c = ws_master.cell(row=5, column=col_idx + h_idx, value=h_text)
            c.font = font_header
            c.fill = fill_header_slate
            c.alignment = align_center
            c.border = border_cell

        # Rows
        for r_idx, row_data in enumerate(tinfo["data"]):
            for c_idx, val in enumerate(row_data):
                c = ws_master.cell(row=6 + r_idx, column=col_idx + c_idx, value=val)
                c.font = font_data
                c.border = border_cell
                if isinstance(val, (int, float)):
                    c.number_format = '"Rp"#,##0'
                    c.alignment = align_right
                else:
                    c.alignment = align_left

    # ==========================================
    # SHEET 1: PENUGASAN_WO
    # ==========================================
    ws_wo = wb.create_sheet(title="PENUGASAN_WO")
    ws_wo.views.sheetView[0].showGridLines = True

    ws_wo["A1"] = "DAFTAR PENUGASAN WORK ORDER (WO) VISIT ISOLIR P2-P4"
    ws_wo["A1"].font = font_title
    ws_wo["A2"] = "Dikelola oleh Branch Manager setiap pagi. Berbasis Akuntabilitas Closingan AE (Pelanggan Belum 4 Bulan Langganan)."
    ws_wo["A2"].font = font_subtitle

    wo_headers = [
        "ID_WO", "TANGGAL_CREATE_WO", "TARGET_BATAS_SLA", "PPPOE_ID",
        "NAMA_PELANGGAN", "NOMOR_HP", "ALAMAT_PASANG", "PAKET_SAAT_INI",
        "HARGA_TAGIHAN", "PAYMENT_KE", "TANGGAL_ISOLIR_PERTAMA",
        "AE_CLOSING", "STATUS_AE_CLOSING", "AE_KONSULTAN_VISIT"
    ]

    for col_idx, h_name in enumerate(wo_headers, 1):
        c = ws_wo.cell(row=4, column=col_idx, value=h_name)
        c.font = font_header
        c.fill = fill_header_navy
        c.alignment = align_header
        c.border = border_cell

    sample_wo = [
        ["WO-MLG-2611-0001", "2026-11-14", "mamat_kpj01", "Mamat Santoso", "081234567890", "Jl. Mawar No. 14, Kepanjen", "Gamer 50 Mbps", 385000, "P2", "2026-11-10", "Budi Santoso", "Aktif", "Budi Santoso"],
        ["WO-MLG-2611-0002", "2026-11-14", "siti_sng02", "Siti Rahayu", "081398765432", "Perum Asri C-4, Singosari", "Family 30 Mbps", 275000, "P2", "2026-11-10", "Dimas Wahyu", "Aktif", "Dimas Wahyu"],
        ["WO-MLG-2611-0003", "2026-11-14", "hendro_lwg03", "Hendro Wijaya", "082145678912", "Jl. Raya Lawang No. 88", "Family 20 Mbps", 165000, "P3", "2026-11-10", "Budi Santoso", "Aktif", "Budi Santoso"],
        ["WO-MLG-2611-0004", "2026-11-14", "ratna_klj04", "Ratna Sari", "085712349988", "Jl. Ijen No. 45, Klojen", "Family 30 Mbps", 275000, "P2", "2026-11-10", "Rian Hidayat", "Resign", "Dimas Wahyu"],
        ["WO-MLG-2611-0005", "2026-11-15", "eko_blm05", "Eko Prasetyo", "081809871122", "Jl. Sulfat Agung No. 10", "Special 100K", 110000, "P2", "2026-11-11", "Dimas Wahyu", "Aktif", "Dimas Wahyu"],
        ["WO-MLG-2611-0006", "2026-11-15", "anwar_skn06", "Anwar Sadat", "081233445566", "Jl. Danau Toba No. 12, Sawojajar", "Family 30 Mbps", 275000, "P2", "2026-11-11", "Ahmad Fauzi", "Aktif", "Ahmad Fauzi"],
        ["WO-MLG-2611-0007", "2026-11-15", "fitri_dno07", "Fitri Handayani", "085677889900", "Jl. MT Haryono No. 5, Dinoyo", "Gamer 50 Mbps", 385000, "P4", "2026-11-11", "Budi Santoso", "Aktif", "Budi Santoso"],
        ["WO-MLG-2611-0008", "2026-11-16", "joko_bmb08", "Joko Susilo", "081911223344", "Jl. Candi Mendut No. 7", "Family 20 Mbps", 165000, "P2", "2026-11-12", "Rian Hidayat", "Resign", "Ahmad Fauzi"],
        ["WO-MLG-2611-0009", "2026-11-16", "maya_kpj09", "Maya Indah", "081299887766", "Jl. Penarukan No. 3, Kepanjen", "Special 100K", 110000, "P2", "2026-11-12", "Budi Santoso", "Aktif", "Budi Santoso"],
        ["WO-MLG-2611-0010", "2026-11-16", "agus_sng10", "Agus Budiman", "082233445577", "Perum Griya Utama B-2, Singosari", "Family 30 Mbps", 275000, "P3", "2026-11-12", "Dimas Wahyu", "Aktif", "Dimas Wahyu"]
    ]

    for idx, r_data in enumerate(sample_wo, 5):
        ws_wo.cell(row=idx, column=1, value=r_data[0]).alignment = align_center # ID_WO
        ws_wo.cell(row=idx, column=2, value=r_data[1]).alignment = align_center # TGL_CREATE
        # Formula TARGET_BATAS_SLA = B{idx} + 7
        cell_sla = ws_wo.cell(row=idx, column=3, value=f"=B{idx}+7")
        cell_sla.alignment = align_center
        cell_sla.number_format = "YYYY-MM-DD"

        ws_wo.cell(row=idx, column=4, value=r_data[2]).alignment = align_left # PPPOE
        ws_wo.cell(row=idx, column=5, value=r_data[3]).alignment = align_left # NAMA
        ws_wo.cell(row=idx, column=6, value=r_data[4]).alignment = align_center # HP
        ws_wo.cell(row=idx, column=7, value=r_data[5]).alignment = align_left # ALAMAT
        ws_wo.cell(row=idx, column=8, value=r_data[6]).alignment = align_left # PAKET

        cell_price = ws_wo.cell(row=idx, column=9, value=r_data[7]) # HARGA
        cell_price.alignment = align_right
        cell_price.number_format = '"Rp"#,##0'

        ws_wo.cell(row=idx, column=10, value=r_data[8]).alignment = align_center # PAY_KE
        ws_wo.cell(row=idx, column=11, value=r_data[9]).alignment = align_center # TGL_ISOLIR
        ws_wo.cell(row=idx, column=12, value=r_data[10]).alignment = align_left # AE_CLOSING
        ws_wo.cell(row=idx, column=13, value=r_data[11]).alignment = align_center # STATUS_AE
        ws_wo.cell(row=idx, column=14, value=r_data[12]).alignment = align_left # AE_VISIT

        for col_idx in range(1, 15):
            c = ws_wo.cell(row=idx, column=col_idx)
            c.font = font_data
            c.border = border_cell
            if idx % 2 == 0:
                c.fill = fill_zebra

    # ==========================================
    # SHEET 2: RESPON_FORM_VISIT
    # ==========================================
    ws_resp = wb.create_sheet(title="RESPON_FORM_VISIT")
    ws_resp.views.sheetView[0].showGridLines = True

    ws_resp["A1"] = "DATABASE HASIL FORMULIR KONSULTASI RETENSI LAPANGAN"
    ws_resp["A1"].font = font_title
    ws_resp["A2"] = "Menampung kiriman respon Google Form dari Account Executive saat kunjungan di rumah pelanggan."
    ws_resp["A2"].font = font_subtitle

    resp_headers = [
        "TIMESTAMP", "ID_WO", "NAMA_AE", "TANGGAL_VISIT", "STATUS_PERTEMUAN",
        "KONDISI_RIIL_PELANGGAN", "SOLUSI_DISEPAKATI", "TARGET_TGL_BAYAR",
        "PAKET_HASIL_SOLUSI", "CATATAN_KONSULTASI", "KOORDINAT_GPS", "LINK_FOTO_MODEM"
    ]

    for col_idx, h_name in enumerate(resp_headers, 1):
        c = ws_resp.cell(row=4, column=col_idx, value=h_name)
        c.font = font_header
        c.fill = fill_header_teal
        c.alignment = align_header
        c.border = border_cell

    sample_resp = [
        ["2026-11-17 10:30", "WO-MLG-2611-0001", "Budi Santoso", "2026-11-17", "Bertemu Langsung", "Keberatan Biaya Langganan / Daya Beli Turun (PHK)", "Penawaran Downgrade Paket Resmi", "2026-11-22", "Family 20 Mbps", "Pak Mamat terdampak PHK. Setuju ganti paket lebih hemat 20 Mbps agar internet tetap jalan. Siap bayar tgl 22 saat ada dana.", "-8.1341, 112.5711", "https://drive.google.com/file/d/modem001/view"],
        ["2026-11-17 11:45", "WO-MLG-2611-0002", "Dimas Wahyu", "2026-11-17", "Bertemu Langsung", "Siklus Tagihan Maju / Beda Tanggal Gajian", "Edukasi Siklus Aktif 30 Hari & Janji Bayar Gajian", "2026-11-25", "Family 30 Mbps", "Bu Siti kaget tanggal jatuh tempo maju. Dijelaskan sistem +30 hari aktif penuh dari tanggal bayar. Sepakat bayar tgl 25 pas gajian.", "-7.8920, 112.6653", "https://drive.google.com/file/d/modem002/view"],
        ["2026-11-18 09:15", "WO-MLG-2611-0003", "Budi Santoso", "2026-11-18", "Bertemu Langsung", "Kualitas Koneksi Bermasalah (Sering Lambat / RTO)", "Penerbitan Tiket Perbaikan Teknis Jaringan", "2026-11-20", "Family 20 Mbps", "Pak Hendro mengeluh redaman tinggi. Sudah diterbitkan tiket prioritas teknisi. Janji bayar setelah perbaikan kabel optik.", "-7.8344, 112.6985", "https://drive.google.com/file/d/modem003/view"],
        ["2026-11-18 14:20", "WO-MLG-2611-0004", "Dimas Wahyu", "2026-11-18", "Bertemu Langsung", "Pelanggan Pindah Domisili / Rumah Disewakan", "Penutupan Layanan Baik-Baik (Amankan Modem)", "", "-", "Handover dari Rian. Bu Ratna sekeluarga pindah tugas ke Jakarta. Layanan ditutup baik-baik, modem ONT & adaptor sudah diamankan.", "-7.9731, 112.6240", "https://drive.google.com/file/d/modem004/view"],
        ["2026-11-19 13:00", "WO-MLG-2611-0005", "Dimas Wahyu", "2026-11-19", "Bertemu Langsung", "Lupa Bayar / Butuh Bantuan Panduan Bayar", "Bantuan Pembayaran Langsung di Tempat", "2026-11-19", "Special 100K", "Pak Eko tidak paham cara transfer virtual account. Dipandu lewat m-banking langsung lunas di tempat. Internet langsung aktif.", "-7.9510, 112.6488", "https://drive.google.com/file/d/modem005/view"],
        ["2026-11-19 15:30", "WO-MLG-2611-0006", "Ahmad Fauzi", "2026-11-19", "Bertemu Langsung", "Keberatan Biaya Langganan / Daya Beli Turun (PHK)", "Penawaran Downgrade Paket Resmi", "2026-11-24", "Special 100K", "Pak Anwar merasa paket 30 Mbps terlalu mahal. Ditawarkan downgrade resmi ke paket 100K. Pelanggan setuju dan bayar tgl 24.", "-7.9822, 112.6510", "https://drive.google.com/file/d/modem006/view"],
        ["2026-11-20 10:00", "WO-MLG-2611-0007", "Budi Santoso", "2026-11-20", "Tidak Bertemu", "Rumah Kosong / Penghuni di Luar Kota", "Penjadwalan Kunjungan Ulang", "2026-11-27", "Gamer 50 Mbps", "Rumah kosong pintu terkunci gembok. Info tetangga Bu Fitri sedang dinas di Surabaya sampai Jumat depan. Dijadwalkan kunjungan ulang.", "-7.9455, 112.6102", "https://drive.google.com/file/d/modem007/view"],
        ["2026-11-20 14:00", "WO-MLG-2611-0008", "Ahmad Fauzi", "2026-11-20", "Bertemu Langsung", "Siklus Tagihan Maju / Beda Tanggal Gajian", "Edukasi Siklus Aktif 30 Hari & Janji Bayar Gajian", "2026-11-25", "Family 20 Mbps", "Handover dari Rian. Pak Joko dijelaskan skema aktif 30 hari penuh dari pembayaran. Bersedia melunasi tanggal 25 saat gajian.", "-7.9612, 112.6345", "https://drive.google.com/file/d/modem008/view"]
    ]

    for idx, r_data in enumerate(sample_resp, 5):
        for col_idx, val in enumerate(r_data, 1):
            c = ws_resp.cell(row=idx, column=col_idx, value=val)
            c.font = font_data
            c.border = border_cell
            if col_idx in [1, 2, 4, 5, 8]:
                c.alignment = align_center
            else:
                c.alignment = align_left
            if idx % 2 == 0:
                c.fill = fill_zebra

    # ==========================================
    # SHEET 3: REKONSILIASI_MONITORING
    # ==========================================
    ws_rekon = wb.create_sheet(title="REKONSILIASI_MONITORING")
    ws_rekon.views.sheetView[0].showGridLines = True

    ws_rekon["A1"] = "LEMBAR REKONSILIASI & MONITORING RETENSI PASCA-WO"
    ws_rekon["A1"].font = font_title
    ws_rekon["A2"] = "Menghubungkan data penugasan administratif dengan respon lapangan dan realisasi pembayaran sistem billing ERP."
    ws_rekon["A2"].font = font_subtitle

    rekon_headers = [
        "ID_WO", "TANGGAL_CREATE_WO", "NAMA_PELANGGAN", "PAKET_AWAL",
        "HARGA_AWAL", "AE_CLOSING", "AE_VISIT", "TANGGAL_VISIT",
        "STATUS_PERTEMUAN", "KONDISI_RIIL", "SOLUSI_DISEPAKATI",
        "TARGET_TGL_BAYAR", "PAKET_HASIL_SOLUSI", "HARI_VISIT",
        "STATUS_SLA", "STATUS_ERP", "EVALUASI_RETENSI", "REVENUE_TERSELAMATKAN"
    ]

    for col_idx, h_name in enumerate(rekon_headers, 1):
        c = ws_rekon.cell(row=4, column=col_idx, value=h_name)
        c.font = font_header
        c.fill = fill_header_indigo
        c.alignment = align_header
        c.border = border_cell

    # We map 10 rows matching PENUGASAN_WO
    # Status ERP simulate realistic status
    erp_statuses = [
        "Paket Diubah (Downgrade)", # 1 Mamat
        "Masih Isolir (Pending)",    # 2 Siti
        "Bayar Pasca-WO (Lunas)",   # 3 Hendro
        "Terminasi (Cabut)",        # 4 Ratna
        "Bayar Pasca-WO (Lunas)",   # 5 Eko
        "Paket Diubah (Downgrade)", # 6 Anwar
        "Masih Isolir (Pending)",    # 7 Fitri
        "Masih Isolir (Pending)",    # 8 Joko
        "Belum Dikunjungi",         # 9 Maya
        "Belum Dikunjungi"          # 10 Agus
    ]

    for r_idx in range(5, 15):
        # A: ID_WO
        ws_rekon.cell(row=r_idx, column=1, value=f"=PENUGASAN_WO!A{r_idx}").alignment = align_center
        # B: TANGGAL_CREATE_WO
        cell_b = ws_rekon.cell(row=r_idx, column=2, value=f"=PENUGASAN_WO!B{r_idx}")
        cell_b.alignment = align_center
        cell_b.number_format = "YYYY-MM-DD"
        # C: NAMA_PELANGGAN
        ws_rekon.cell(row=r_idx, column=3, value=f"=PENUGASAN_WO!E{r_idx}").alignment = align_left
        # D: PAKET_AWAL
        ws_rekon.cell(row=r_idx, column=4, value=f"=PENUGASAN_WO!H{r_idx}").alignment = align_left
        # E: HARGA_AWAL
        cell_e = ws_rekon.cell(row=r_idx, column=5, value=f"=PENUGASAN_WO!I{r_idx}")
        cell_e.alignment = align_right
        cell_e.number_format = '"Rp"#,##0'
        # F: AE_CLOSING
        ws_rekon.cell(row=r_idx, column=6, value=f"=PENUGASAN_WO!L{r_idx}").alignment = align_left
        # G: AE_VISIT
        ws_rekon.cell(row=r_idx, column=7, value=f"=PENUGASAN_WO!N{r_idx}").alignment = align_left

        # H: TANGGAL_VISIT (XLOOKUP or VLOOKUP)
        # Using IFERROR with VLOOKUP for universal compatibility across Excel & Google Sheets
        cell_h = ws_rekon.cell(row=r_idx, column=8, value=f'=IFERROR(VLOOKUP(A{r_idx}; RESPON_FORM_VISIT!B$5:L$50; 3; FALSE); "-")')
        cell_h.alignment = align_center
        cell_h.number_format = "YYYY-MM-DD"

        # I: STATUS_PERTEMUAN
        ws_rekon.cell(row=r_idx, column=9, value=f'=IFERROR(VLOOKUP(A{r_idx}; RESPON_FORM_VISIT!B$5:L$50; 4; FALSE); "Belum Dikunjungi")').alignment = align_center

        # J: KONDISI_RIIL
        ws_rekon.cell(row=r_idx, column=10, value=f'=IFERROR(VLOOKUP(A{r_idx}; RESPON_FORM_VISIT!B$5:L$50; 5; FALSE); "-")').alignment = align_left

        # K: SOLUSI_DISEPAKATI
        ws_rekon.cell(row=r_idx, column=11, value=f'=IFERROR(VLOOKUP(A{r_idx}; RESPON_FORM_VISIT!B$5:L$50; 6; FALSE); "-")').alignment = align_left

        # L: TARGET_TGL_BAYAR
        cell_l = ws_rekon.cell(row=r_idx, column=12, value=f'=IFERROR(VLOOKUP(A{r_idx}; RESPON_FORM_VISIT!B$5:L$50; 7; FALSE); "-")')
        cell_l.alignment = align_center
        cell_l.number_format = "YYYY-MM-DD"

        # M: PAKET_HASIL_SOLUSI
        ws_rekon.cell(row=r_idx, column=13, value=f'=IFERROR(VLOOKUP(A{r_idx}; RESPON_FORM_VISIT!B$5:L$50; 8; FALSE); "-")').alignment = align_left

        # N: HARI_VISIT = IF(H{r_idx}="-"; TODAY()-B{r_idx}; H{r_idx}-B{r_idx})
        cell_n = ws_rekon.cell(row=r_idx, column=14, value=f'=IF(H{r_idx}="-"; TODAY()-B{r_idx}; H{r_idx}-B{r_idx})')
        cell_n.alignment = align_center
        cell_n.number_format = '0" Hari"'

        # O: STATUS_SLA
        cell_o = ws_rekon.cell(row=r_idx, column=15, value=f'=IF(H{r_idx}="-"; IF(N{r_idx}>7; "OVERDUE"; "IN PROGRESS"); IF(N{r_idx}<=7; "TAAT SLA (<= H+7)"; "LEWAT SLA"))')
        cell_o.alignment = align_center

        # P: STATUS_ERP
        erp_stat = erp_statuses[r_idx - 5]
        cell_p = ws_rekon.cell(row=r_idx, column=16, value=erp_stat)
        cell_p.alignment = align_center

        # Q: EVALUASI_RETENSI
        cell_q = ws_rekon.cell(row=r_idx, column=17, value=f'=IF(OR(P{r_idx}="Bayar Pasca-WO (Lunas)"; P{r_idx}="Paket Diubah (Downgrade)"); "Retensi Berhasil"; IF(P{r_idx}="Terminasi (Cabut)"; "Retensi Gagal (Churn)"; IF(P{r_idx}="Masih Isolir (Pending)"; "Dalam Masa Tenggang Solusi"; "Pending Kunjungan")))')
        cell_q.alignment = align_center

        # R: REVENUE_TERSELAMATKAN
        cell_r = ws_rekon.cell(row=r_idx, column=18, value=f'=IF(Q{r_idx}="Retensi Berhasil"; IF(P{r_idx}="Paket Diubah (Downgrade)"; IF(M{r_idx}="Special 100K"; 110000; 165000); E{r_idx}); 0)')
        cell_r.alignment = align_right
        cell_r.number_format = '"Rp"#,##0'

        for c_idx in range(1, 19):
            c = ws_rekon.cell(row=r_idx, column=c_idx)
            c.font = font_data
            c.border = border_cell
            if r_idx % 2 == 0:
                c.fill = fill_zebra

    # ==========================================
    # SHEET 4: DASHBOARD_EKSEKUTIF
    # ==========================================
    ws_dash = wb.create_sheet(title="DASHBOARD_EKSEKUTIF", index=0)
    ws_dash.views.sheetView[0].showGridLines = True

    ws_dash["A1"] = "DASHBOARD EKSEKUTIF MONITORING KONSULTASI RETENSI KOHORT"
    ws_dash["A1"].font = font_title
    ws_dash["A2"] = "Pusat Kendali Branch Manager dan HRBP: Evaluasi Keberhasilan Penyelamatan Pelanggan & Kualitas Akuisisi AE Closing."
    ws_dash["A2"].font = font_subtitle

    # KPI Summary Cards (Row 4 to 6)
    kpis = [
        {"col": "B", "title": "TOTAL WO PENUGASAN", "formula": "=COUNTA(REKONSILIASI_MONITORING!A5:A14)", "format": "0"},
        {"col": "E", "title": "KUNJUNGAN SELESAI (VISIT)", "formula": '=COUNTIF(REKONSILIASI_MONITORING!I5:I14; "<>Belum Dikunjungi")', "format": "0"},
        {"col": "H", "title": "KEPATUHAN SLA KUNJUNGAN", "formula": '=COUNTIF(REKONSILIASI_MONITORING!O5:O14; "TAAT SLA*") / E5', "format": "0.0%"},
        {"col": "K", "title": "RETENSI BERHASIL (SAVED)", "formula": '=COUNTIF(REKONSILIASI_MONITORING!Q5:Q14; "Retensi Berhasil")', "format": "0"},
        {"col": "N", "title": "SUCCESS RATIO RETENSI", "formula": '=K5 / B5', "format": "0.0%"},
        {"col": "Q", "title": "REVENUE TERSELAMATKAN", "formula": '=SUM(REKONSILIASI_MONITORING!R5:R14)', "format": '"Rp"#,##0'}
    ]

    for k in kpis:
        c_letter = k["col"]
        c_idx = openpyxl.utils.column_index_from_string(c_letter)

        # Merge 2 columns for card
        ws_dash.merge_cells(start_row=4, start_column=c_idx, end_row=4, end_column=c_idx+1)
        ws_dash.merge_cells(start_row=5, start_column=c_idx, end_row=6, end_column=c_idx+1)

        c_title = ws_dash.cell(row=4, column=c_idx, value=k["title"])
        c_title.font = font_kpi_label
        c_title.fill = fill_card
        c_title.alignment = align_center

        c_val = ws_dash.cell(row=5, column=c_idx, value=k["formula"])
        c_val.font = font_kpi_num
        c_val.fill = fill_card
        c_val.alignment = align_center
        c_val.number_format = k["format"]

        # Apply borders to card cells
        for r in range(4, 7):
            for c_i in range(c_idx, c_idx + 2):
                ws_dash.cell(row=r, column=c_i).border = border_card

    # Section 1: Tabel Performa per AE Closing
    ws_dash["B9"] = "1. REKAPITULASI KINERJA KONSULTASI & RETENSI PER AE CLOSING"
    ws_dash["B9"].font = font_section

    ae_headers = [
        "NAMA AE CLOSING", "STATUS AE", "TOTAL WO CLOSING", "KUNJUNGAN SELESAI",
        "RETENSI BERHASIL", "SUDAH LUNAS", "DOWNGRADE RESMI", "RETENSI GAGAL",
        "SUCCESS RATIO (%)", "TOTAL REVENUE SAVED"
    ]

    for idx, h_name in enumerate(ae_headers, 2):
        c = ws_dash.cell(row=11, column=idx, value=h_name)
        c.font = font_header
        c.fill = fill_header_slate
        c.alignment = align_header
        c.border = border_cell

    ae_list = [
        ["Budi Santoso", "Aktif"],
        ["Dimas Wahyu", "Aktif"],
        ["Ahmad Fauzi", "Aktif"],
        ["Rian Hidayat (Resign)", "Handover"]
    ]

    for r_offset, ae_info in enumerate(ae_list, 12):
        ae_name = ae_info[0]
        match_name = "Rian Hidayat" if "Rian" in ae_name else ae_name

        ws_dash.cell(row=r_offset, column=2, value=ae_name).alignment = align_left
        ws_dash.cell(row=r_offset, column=3, value=ae_info[1]).alignment = align_center

        # Total WO Closing
        c_wo = ws_dash.cell(row=r_offset, column=4, value=f'=COUNTIF(REKONSILIASI_MONITORING!$F$5:$F$14; "*{match_name}*")')
        c_wo.alignment = align_center

        # Kunjungan Selesai
        c_visit = ws_dash.cell(row=r_offset, column=5, value=f'=COUNTIFS(REKONSILIASI_MONITORING!$F$5:$F$14; "*{match_name}*"; REKONSILIASI_MONITORING!$I$5:$I$14; "<>Belum Dikunjungi")')
        c_visit.alignment = align_center

        # Retensi Berhasil
        c_saved = ws_dash.cell(row=r_offset, column=6, value=f'=COUNTIFS(REKONSILIASI_MONITORING!$F$5:$F$14; "*{match_name}*"; REKONSILIASI_MONITORING!$Q$5:$Q$14; "Retensi Berhasil")')
        c_saved.alignment = align_center

        # Sudah Lunas
        c_lunas = ws_dash.cell(row=r_offset, column=7, value=f'=COUNTIFS(REKONSILIASI_MONITORING!$F$5:$F$14; "*{match_name}*"; REKONSILIASI_MONITORING!$P$5:$P$14; "Bayar Pasca-WO*")')
        c_lunas.alignment = align_center

        # Downgrade Resmi
        c_down = ws_dash.cell(row=r_offset, column=8, value=f'=COUNTIFS(REKONSILIASI_MONITORING!$F$5:$F$14; "*{match_name}*"; REKONSILIASI_MONITORING!$P$5:$P$14; "Paket Diubah*")')
        c_down.alignment = align_center

        # Retensi Gagal
        c_churn = ws_dash.cell(row=r_offset, column=9, value=f'=COUNTIFS(REKONSILIASI_MONITORING!$F$5:$F$14; "*{match_name}*"; REKONSILIASI_MONITORING!$Q$5:$Q$14; "Retensi Gagal*")')
        c_churn.alignment = align_center

        # Success Ratio (%)
        c_ratio = ws_dash.cell(row=r_offset, column=10, value=f'=IF(D{r_offset}>0; F{r_offset}/D{r_offset}; 0)')
        c_ratio.alignment = align_right
        c_ratio.number_format = "0.0%"

        # Revenue Saved
        c_rev = ws_dash.cell(row=r_offset, column=11, value=f'=SUMIFS(REKONSILIASI_MONITORING!$R$5:$R$14; REKONSILIASI_MONITORING!$F$5:$F$14; "*{match_name}*")')
        c_rev.alignment = align_right
        c_rev.number_format = '"Rp"#,##0'

        for c_idx in range(2, 12):
            cell = ws_dash.cell(row=r_offset, column=c_idx)
            cell.font = font_data
            cell.border = border_cell
            if r_offset % 2 == 0:
                cell.fill = fill_zebra

    # Total Row for AE Table
    tot_row = 16
    ws_dash.cell(row=tot_row, column=2, value="TOTAL CABANG").font = font_bold
    ws_dash.cell(row=tot_row, column=3, value="-").alignment = align_center
    ws_dash.cell(row=tot_row, column=4, value="=SUM(D12:D15)").alignment = align_center
    ws_dash.cell(row=tot_row, column=5, value="=SUM(E12:E15)").alignment = align_center
    ws_dash.cell(row=tot_row, column=6, value="=SUM(F12:F15)").alignment = align_center
    ws_dash.cell(row=tot_row, column=7, value="=SUM(G12:G15)").alignment = align_center
    ws_dash.cell(row=tot_row, column=8, value="=SUM(H12:H15)").alignment = align_center
    ws_dash.cell(row=tot_row, column=9, value="=SUM(I12:I15)").alignment = align_center

    cell_tot_ratio = ws_dash.cell(row=tot_row, column=10, value="=IF(D16>0; F16/D16; 0)")
    cell_tot_ratio.alignment = align_right
    cell_tot_ratio.number_format = "0.0%"

    cell_tot_rev = ws_dash.cell(row=tot_row, column=11, value="=SUM(K12:K15)")
    cell_tot_rev.alignment = align_right
    cell_tot_rev.number_format = '"Rp"#,##0'

    for c_idx in range(2, 12):
        c = ws_dash.cell(row=tot_row, column=c_idx)
        c.font = font_bold
        c.fill = fill_card
        c.border = border_cell

    # Section 2: Sebaran Temuan Kondisi Riil Pelanggan
    ws_dash["B19"] = "2. SEBARAN TEMUAN KONDISI RIIL PELANGGAN DI LAPANGAN"
    ws_dash["B19"].font = font_section

    cond_headers = ["KONDISI RIIL / AKAR MASALAH PELANGGAN", "JUMLAH KASUS", "PERSENTASE (%)", "SOLUSI DOMINAN YG BERHASIL"]
    for idx, h_name in enumerate(cond_headers, 2):
        c = ws_dash.cell(row=20, column=idx, value=h_name)
        c.font = font_header
        c.fill = fill_header_slate
        c.alignment = align_header
        c.border = border_cell

    cond_data = [
        ["Keberatan Biaya Langganan / Daya Beli Turun (PHK)", '=COUNTIF(REKONSILIASI_MONITORING!$J$5:$J$14; "*PHK*")', "Penawaran Downgrade Paket Resmi"],
        ["Siklus Tagihan Maju / Beda Tanggal Gajian", '=COUNTIF(REKONSILIASI_MONITORING!$J$5:$J$14; "*Siklus*")', "Edukasi Siklus Aktif 30 Hari & Janji Bayar"],
        ["Kualitas Koneksi Bermasalah (Sering Lambat / RTO)", '=COUNTIF(REKONSILIASI_MONITORING!$J$5:$J$14; "*Kualitas*")', "Penerbitan Tiket Perbaikan Teknis"],
        ["Lupa Bayar / Butuh Bantuan Panduan Bayar", '=COUNTIF(REKONSILIASI_MONITORING!$J$5:$J$14; "*Lupa*")', "Bantuan Pembayaran Langsung di Tempat"],
        ["Pelanggan Pindah Domisili / Rumah Disewakan", '=COUNTIF(REKONSILIASI_MONITORING!$J$5:$J$14; "*Pindah*")', "Penutupan Layanan Baik-Baik (Amankan Modem)"],
        ["Rumah Kosong / Penghuni di Luar Kota", '=COUNTIF(REKONSILIASI_MONITORING!$J$5:$J$14; "*Kosong*")', "Penjadwalan Kunjungan Ulang"]
    ]

    for r_idx, c_info in enumerate(cond_data, 21):
        ws_dash.cell(row=r_idx, column=2, value=c_info[0]).alignment = align_left

        c_count = ws_dash.cell(row=r_idx, column=3, value=c_info[1])
        c_count.alignment = align_center

        c_pct = ws_dash.cell(row=r_idx, column=4, value=f'=IF($E$5>0; C{r_idx}/$E$5; 0)')
        c_pct.alignment = align_right
        c_pct.number_format = "0.0%"

        ws_dash.cell(row=r_idx, column=5, value=c_info[2]).alignment = align_left

        for col_idx in range(2, 6):
            cell = ws_dash.cell(row=r_idx, column=col_idx)
            cell.font = font_data
            cell.border = border_cell
            if r_idx % 2 == 0:
                cell.fill = fill_zebra

    # Auto-adjust column widths for all sheets
    for sheet in wb.worksheets:
        for col in sheet.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                # Ignore title rows and merged headers in length calculation
                if cell.row in [1, 2, 4, 5, 6] and sheet.title == "DASHBOARD_EKSEKUTIF":
                    continue
                if cell.value:
                    val_str = str(cell.value)
                    if not val_str.startswith("="):
                        max_len = max(max_len, len(val_str))
                    else:
                        max_len = max(max_len, 14)
            sheet.column_dimensions[col_letter].width = max(max_len + 4, 12)

    # Special adjustments for dashboard
    if "DASHBOARD_EKSEKUTIF" in wb.sheetnames:
        ws_dash.column_dimensions["A"].width = 4
        ws_dash.column_dimensions["B"].width = 38
        ws_dash.column_dimensions["C"].width = 16
        ws_dash.column_dimensions["D"].width = 18
        ws_dash.column_dimensions["E"].width = 20
        ws_dash.column_dimensions["F"].width = 18
        ws_dash.column_dimensions["G"].width = 18
        ws_dash.column_dimensions["H"].width = 18
        ws_dash.column_dimensions["I"].width = 18
        ws_dash.column_dimensions["J"].width = 20
        ws_dash.column_dimensions["K"].width = 22

    wb.save(target_file)
    print(f"Spreadsheet successfully created at: {target_file}")

if __name__ == "__main__":
    create_retention_spreadsheet()
