import csv
import sys
from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, DoughnutChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.comments import Comment

SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2])
POINTS = ["ODP Terkunci dan Terputar Rapat", "ODP terklik dan tertutup rapat"]
BLUE = "17365D"
TEAL = "1F6E78"
LIGHT = "D9EAF2"
PALE = "EEF3F8"
WHITE = "FFFFFF"
GRAY = "667085"
BORDER = "D0D5DD"
ORANGE = "FCE4D6"
GREEN = "E2F0D9"
YELLOW = "FFF2CC"

with SRC.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    headers = reader.fieldnames or []
required = {"work_order_id", "rule_name", "hasil_akhir", "branch_name", "nama_teknisi", "assessment_name"}
missing = required - set(headers)
if missing:
    raise ValueError(f"Kolom wajib tidak ada: {sorted(missing)}")

# Keep only minimum fields needed for this analysis; never export customer credentials/names.
wo_meta = {}
wo_points = defaultdict(set)
wo_abnormal = defaultdict(bool)
raw_audit = []
tech_wo_totals = defaultdict(set)
tech_wo_other_abnormal = defaultdict(set)
tech_wo_points = defaultdict(lambda: [set(), set()])
for idx, r in enumerate(rows, start=2):
    wo = (r.get("work_order_id") or "").strip()
    tech = (r.get("nama_teknisi") or "").strip()
    branch = (r.get("branch_name") or "").strip()
    rule = (r.get("rule_name") or "").strip()
    outcome = (r.get("hasil_akhir") or "").strip()
    if wo:
        # Preserve first nonblank owner, and detect inconsistent ownership below.
        if wo not in wo_meta:
            wo_meta[wo] = {"technicians": set(), "branches": set(), "abnormal": False, "other_abnormal": False}
        if tech:
            wo_meta[wo]["technicians"].add(tech)
        if branch:
            wo_meta[wo]["branches"].add(branch)
        if outcome.casefold() == "abnormal":
            wo_meta[wo]["abnormal"] = True
            if rule in POINTS:
                wo_points[wo].add(rule)
            else:
                wo_meta[wo]["other_abnormal"] = True
        if tech:
            tech_wo_totals[tech].add(wo)
            if outcome.casefold() == "abnormal":
                if rule in POINTS:
                    tech_wo_points[tech][POINTS.index(rule)].add(wo)
                else:
                    tech_wo_other_abnormal[tech].add(wo)
    if rule in POINTS:
        raw_audit.append([idx, wo, branch, tech, rule, outcome, int(outcome.casefold() == "abnormal")])

# Per-technician and overall abnormal WO sets; a WO with any abnormal result counts once.
tech_wo_abnormal = defaultdict(set)
for wo, meta in wo_meta.items():
    for tech in meta["technicians"]:
        if meta["abnormal"]:
            tech_wo_abnormal[tech].add(wo)
tech_wo_both = defaultdict(set)
for wo, point_set in wo_points.items():
    if all(point in point_set for point in POINTS):
        for tech in wo_meta[wo]["technicians"]:
            tech_wo_both[tech].add(wo)

# Define canonical owners only where the source assigns exactly one technician and branch.
wo_rows = []
ambiguous = []
for wo in sorted(wo_meta, key=lambda x: (not x.isdigit(), int(x) if x.isdigit() else x)):
    meta = wo_meta[wo]
    if len(meta["technicians"]) != 1 or len(meta["branches"]) != 1:
        ambiguous.append([wo, ", ".join(sorted(meta["branches"])), ", ".join(sorted(meta["technicians"])), "Ownership tidak tunggal; dikecualikan dari ringkasan berkelompok"])
        continue
    branch = next(iter(meta["branches"]))
    tech = next(iter(meta["technicians"]))
    p1 = int(POINTS[0] in wo_points[wo])
    p2 = int(POINTS[1] in wo_points[wo])
    overall_abnormal = int(meta["abnormal"])
    other_abnormal = int(meta["other_abnormal"])
    both_points = int(bool(p1 and p2))
    wo_rows.append([wo, branch, tech, p1, p2, int(bool(p1 or p2)), overall_abnormal, other_abnormal, both_points])
# Populate total unique WO count by technician based on all source WOs.

technicians = sorted({r[2] for r in wo_rows}, key=str.casefold)
branches = sorted({r[1] for r in wo_rows}, key=str.casefold)

wb = Workbook()
wb.remove(wb.active)
ws_dash = wb.create_sheet("Dashboard")
ws_tech = wb.create_sheet("Teknisi")
ws_branch = wb.create_sheet("Cabang")
ws_rules = wb.create_sheet("Aturan")
ws_data = wb.create_sheet("Data WO Unik")
ws_audit = wb.create_sheet("Audit Poin")

thin = Side(style="thin", color=BORDER)
all_border = Border(left=thin, right=thin, top=thin, bottom=thin)

def title(ws, text, end_col):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=end_col)
    c = ws.cell(1, 1, text)
    c.fill = PatternFill("solid", fgColor=BLUE)
    c.font = Font(name="Arial", size=15, bold=True, color=WHITE)
    c.alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 28

def header_row(ws, row, start_col, labels):
    for j, label in enumerate(labels, start_col):
        c = ws.cell(row, j, label)
        c.fill = PatternFill("solid", fgColor=TEAL)
        c.font = Font(name="Arial", bold=True, color=WHITE)
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = all_border
    ws.row_dimensions[row].height = 32

def finish_sheet(ws, widths, freeze="A3", autofilter=None):
    ws.freeze_panes = freeze
    for col, width in widths.items():
        ws.column_dimensions[col].width = width
    ws.sheet_view.showGridLines = False
    if autofilter:
        ws.auto_filter.ref = autofilter

# Rules and assumptions, including exact user-provided cutoffs and formulas.
title(ws_rules, "ATURAN PROFILING TEKNISI & CABANG", 7)
ws_rules.append([])
header_row(ws_rules, 3, 1, ["Kategori", "Definisi/ambang", "Dasar hitung", "Intervensi", "PIC", "Keluaran", "Sumber/catatan"])
rules = [
    ["Poin 1", POINTS[0], "WO unik dengan rule_name persis sama dan hasil_akhir=Abnormal", "Dihitung sekali per WO", "Data mentah CSV", "Jumlah per teknisi/cabang", "Nama rule dari data; hasil_akhir berlaku pada level WO"],
    ["Poin 2", POINTS[1], "WO unik dengan rule_name persis sama dan hasil_akhir=Abnormal", "Dihitung sekali per WO", "Data mentah CSV", "Jumlah per teknisi/cabang", "Nama rule dari data; hasil_akhir berlaku pada level WO"],
    ["Kasus OR", "WO unik yang memiliki minimal satu dari dua poin abnormal", "Satu WO yang gagal kedua poin tetap dihitung satu kasus OR", "Klasifikasi A-D dan peringkat cabang menggunakan angka ini", "Formula workbook", "Sheet Teknisi", "Sesuai konfirmasi pengguna"],
    ["Kasus AND", "WO unik yang memiliki kedua poin abnormal aktif", "P1 dan P2 harus aktif pada WO yang sama", "Ditampilkan terpisah, bukan dasar kelompok", "Formula workbook", "Sheet Teknisi", "Sesuai permintaan pengguna"],
    ["WO abnormal poin lain", "WO abnormal yang memiliki setidaknya satu rule abnormal selain dua poin pilihan", "Setiap WO dihitung satu kali per teknisi", "Ditampilkan terpisah dari OR dua poin", "Formula workbook", "Sheet Teknisi", "Sumber hasil_akhir=Abnormal dan rule_name lain"],
    ["Total WO teknisi", "WO unik yang memiliki hasil_akhir Normal atau Abnormal", "Dideduplikasi dengan work_order_id", "Pembagi konteks beban kerja", "Formula workbook", "Sheet Teknisi", "WO tanpa teknisi atau pemetaan kepemilikan ambigu tidak diatribusikan"] ,
    ["Peringkat teknisi", "Urutan menurun total kasus OR di cabang", "Peringkat sama untuk nilai yang sama", "Menentukan urutan kasus tertinggi", "Formula workbook", "Sheet Teknisi", "Peringkat kompetisi dengan ties"] ,
    ["Kelompok A", ">=5 kasus", "Total WO unik kasus OR per teknisi", "Coaching 1-on-1 & komitmen tertulis", "Branch Leader (BL) didampingi CUNI", "Sheet Target Teknisi, Berita Acara Komitmen, eliminasi kelalaian individual", "Ambang dari pengguna"],
    ["Kelompok B", "2-4 kasus", "Total WO unik kasus OR per teknisi", "Briefing & pengingat tools", "Branch Leader (BL) didampingi CUNI", "Pembinaan terarah", "Ambang dari pengguna"],
    ["Kelompok C", "1 kasus", "Total WO unik kasus OR per teknisi", "Briefing & pengingat tools", "Branch Leader (BL) didampingi CUNI", "Pengingat dan evaluasi", "Ambang dari pengguna"],
    ["Kelompok D", "0 kasus / taat SOP", "Total WO unik kasus OR per teknisi", "Tandem mentor", "Branch Leader (BL) didampingi CUNI", "Apresiasi/pendampingan mentor", "Ambang dan tindakan dari pengguna"],
    ["Kelompok A", ">=5 kasus", "Total WO unik kasus gabungan per teknisi", "Coaching 1-on-1 & komitmen tertulis", "Branch Leader (BL) didampingi CUNI", "Sheet Target Teknisi, Berita Acara Komitmen, eliminasi kelalaian individual", "Ambang dari pengguna"],
    ["Kelompok B", "2-4 kasus", "Total WO unik kasus gabungan per teknisi", "Briefing & pengingat tools", "Branch Leader (BL) didampingi CUNI", "Pembinaan terarah", "Ambang dari pengguna"],
    ["Kelompok C", "1 kasus", "Total WO unik kasus gabungan per teknisi", "Briefing & pengingat tools", "Branch Leader (BL) didampingi CUNI", "Pengingat dan evaluasi", "Ambang dari pengguna"],
    ["Kelompok D", "0 kasus / taat SOP", "Total WO unik kasus gabungan per teknisi", "Tandem mentor", "Branch Leader (BL) didampingi CUNI", "Apresiasi/pendampingan mentor", "Ambang dan tindakan dari pengguna"],
    ["Pola Bersih", "0% teknisi masuk A/B/C dan 100% masuk D", "Denominator seluruh teknisi pada cabang", "Apresiasi/reward", "Kepala Cabang & CUNI", "Standarisasi rutinitas cabang", "Aturan dari pengguna; prioritas klasifikasi pertama"],
    ["Pola Menyebar", ">=50% teknisi masuk A/B", "Denominator seluruh teknisi pada cabang", "Eskalasi skala cabang: briefing harian wajib, ceklis kunci, sidak tiang", "Kepala Cabang & CUNI", "Laporan sidak mingguan & pengawasan manajerial", "Aturan dari pengguna; diprioritaskan setelah Bersih"],
    ["Pola Rendah", "<=8% teknisi masuk B/C", "Denominator seluruh teknisi pada cabang", "Evaluasi kesalahan periode tersebut bersama CUNI", "Kepala Cabang & CUNI", "Analisis penyebab PSB abnormal", "Aturan dari pengguna; diprioritaskan setelah Menyebar"],
    ["Pola Terpusat", "<=25% teknisi masuk A/B/C", "Denominator seluruh teknisi pada cabang", "Intervensi personil (Rumpun 1)", "Kepala Cabang & CUNI", "Pembinaan personil", "Aturan dari pengguna; diprioritaskan setelah Rendah"],
    ["Pola lainnya", "Tidak memenuhi kondisi di atas", "Denominator seluruh teknisi pada cabang", "Perlu tinjauan bersama CUNI", "Kepala Cabang & CUNI", "Validasi skala intervensi", "Kondisi fallback agar tidak memaksakan label"],
]
for row in rules:
    ws_rules.append(row)
header_row(ws_rules, 21, 1, ["Catatan metodologi", "Keterangan"])
notes = [
    ["Makna hasil_akhir", "hasil_akhir=Abnormal digunakan persis sesuai konfirmasi pengguna. Nilai ini merupakan status WO keseluruhan dan pada sumber berulang di banyak baris; penghitungan dideduplikasi berdasarkan work_order_id per poin."],
    ["Keterbatasan kausalitas", "Kegagalan dua rule diprofilkan berdampingan. Jangan menyimpulkan masing-masing rule secara kausal menyebabkan status abnormal hanya dari hasil_akhir."],
    ["Kualitas data", f"CSV dibaca: {len(rows):,} baris. WO unik: {len(wo_meta):,}. WO dengan pemilik teknisi/cabang tidak tunggal: {len(ambiguous):,}; dikecualikan dari sheet ringkasan agar tidak salah atribusi."],
    ["Privasi", "Kolom pppoe_secret dan customer_name tidak dimasukkan ke workbook."],
    ["Aturan pola cabang", "Klasifikasi deterministik mengikuti prioritas yang dipilih: Bersih > Menyebar > Rendah > Terpusat. Syarat yang tumpang tindih hanya menghasilkan label prioritas tertinggi. Fallback: Perlu tinjauan."],
]
for row in notes:
    ws_rules.append(row)
for row in ws_rules.iter_rows(min_row=4, max_row=20, min_col=1, max_col=7):
    for c in row:
        c.border = all_border
        c.alignment = Alignment(vertical="top", wrap_text=True)
        c.font = Font(name="Arial", size=10)
for row in ws_rules.iter_rows(min_row=22, max_row=21+len(notes), min_col=1, max_col=2):
    for c in row:
        c.border = all_border
        c.alignment = Alignment(vertical="top", wrap_text=True)
        c.font = Font(name="Arial", size=10)
ws_rules.column_dimensions["A"].width = 24
for col in "BCDEFG": ws_rules.column_dimensions[col].width = 36
ws_rules.freeze_panes = "A4"
ws_rules.sheet_view.showGridLines = False

# Deduplicated work-order table.
title(ws_data, "DATA WO UNIK UNTUK DUA POIN ABNORMAL", 9)
ws_data["A2"] = "Satu baris per WO; poin aktif jika rule_name cocok persis dan hasil_akhir=Abnormal. OR=P1 atau P2; AND=keduanya."
ws_data.merge_cells("A2:I2")
ws_data["A2"].font = Font(name="Arial", italic=True, color=GRAY)
header_row(ws_data, 4, 1, ["work_order_id", "branch_name", "nama_teknisi", "Poin 1 abnormal (0/1)", "Poin 2 abnormal (0/1)", "OR: salah satu poin aktif", "WO abnormal keseluruhan", "Abnormal pada poin lain (0/1)", "AND: kedua poin aktif"])
for i, row in enumerate(wo_rows, start=5):
    ws_data.append(row)
last_data = 4 + len(wo_rows)
tab = Table(displayName="T_WO_Unik", ref=f"A4:I{last_data}")
tab.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True, showColumnStripes=False)
ws_data.add_table(tab)
finish_sheet(ws_data, {"A":17,"B":24,"C":25,"D":23,"E":23,"F":25,"G":23,"H":22,"I":22}, freeze="A5", autofilter=f"A4:I{last_data}")

# Technician summary, formula-driven against the deduplicated WO table.
title(ws_tech, "PROFILING ABNORMALITAS PER TEKNISI", 10)
ws_tech["A2"] = "OR = minimal satu poin aktif. AND = kedua poin aktif pada WO yang sama. Poin lain = WO abnormal tetapi bukan karena dua rule ini."
ws_tech.merge_cells("A2:J2")
ws_tech["A2"].font = Font(name="Arial", italic=True, color=GRAY)
tech_headers = ["Nama teknisi", "Nama cabang", "Total WO teknisi (normal + abnormal)", "Total WO abnormal (poin lain)", "Total WO abnormal dua poin (OR)", "Abnormal Poin 1", "Abnormal Poin 2", "Abnormal dua poin (AND)", "Kelompok teknisi", "Peringkat abnormal di cabang (OR)"]
header_row(ws_tech, 4, 1, tech_headers)
for r_idx, tech in enumerate(technicians, start=5):
    ws_tech.cell(r_idx,1,tech)
    bs=sorted({r[1] for r in wo_rows if r[2]==tech})
    ws_tech.cell(r_idx,2,bs[0] if len(bs)==1 else "Multi-cabang; tinjau")
    ws_tech.cell(r_idx,3,f'=COUNTIF(\'Data WO Unik\'!$C$5:$C${last_data},$A{r_idx})')
    ws_tech.cell(r_idx,4,f'=SUMIFS(\'Data WO Unik\'!$H$5:$H${last_data},\'Data WO Unik\'!$C$5:$C${last_data},$A{r_idx})')
    ws_tech.cell(r_idx,5,f'=SUMIFS(\'Data WO Unik\'!$F$5:$F${last_data},\'Data WO Unik\'!$C$5:$C${last_data},$A{r_idx})')
    ws_tech.cell(r_idx,6,f'=SUMIFS(\'Data WO Unik\'!$D$5:$D${last_data},\'Data WO Unik\'!$C$5:$C${last_data},$A{r_idx})')
    ws_tech.cell(r_idx,7,f'=SUMIFS(\'Data WO Unik\'!$E$5:$E${last_data},\'Data WO Unik\'!$C$5:$C${last_data},$A{r_idx})')
    ws_tech.cell(r_idx,8,f'=SUMIFS(\'Data WO Unik\'!$I$5:$I${last_data},\'Data WO Unik\'!$C$5:$C${last_data},$A{r_idx})')
    ws_tech.cell(r_idx,9,f'=IF(E{r_idx}>=5,"Kelompok A",IF(E{r_idx}>=2,"Kelompok B",IF(E{r_idx}=1,"Kelompok C","Kelompok D")))')
    ws_tech.cell(r_idx,10,f'=RANK(E{r_idx},$E$5:$E${4+len(technicians)},0)')
    for c in ws_tech[r_idx][:10]:
        c.border=all_border; c.alignment=Alignment(vertical="top",wrap_text=True); c.font=Font(name="Arial",size=10)
last_tech=4+len(technicians)
tab=Table(displayName="T_Teknisi",ref=f"A4:J{last_tech}")
tab.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2",showRowStripes=True,showColumnStripes=False)
ws_tech.add_table(tab)
finish_sheet(ws_tech,{"A":25,"B":24,"C":26,"D":25,"E":27,"F":19,"G":19,"H":25,"I":21,"J":29},freeze="A5",autofilter=f"A4:J{last_tech}")
# Explicitly note tie ranks and score basis.
ws_tech["J4"].comment=Comment("Peringkat menurun berdasarkan jumlah WO abnormal OR dari dua poin. Teknisi dengan nilai sama memiliki peringkat yang sama.","ANALIS")
ws_tech["D4"].comment=Comment("WO abnormal keseluruhan dikurangi WO abnormal OR dari dua poin; setiap WO dihitung satu kali.","ANALIS")
ws_tech["E4"].comment=Comment("OR: WO abnormal jika poin 1 atau poin 2 atau keduanya aktif; dihitung unik per WO.","ANALIS")
ws_tech["H4"].comment=Comment("AND: hanya WO ketika kedua poin abnormal aktif pada WO yang sama.","ANALIS")
ws_tech["C4"].comment=Comment("Total WO unik per teknisi, baik hasil_akhir Normal maupun Abnormal.","ANALIS")
ws_tech["F4"].comment=Comment("Rule name poin 1 cocok persis dan hasil_akhir=Abnormal.","ANALIS")
ws_tech["G4"].comment=Comment("Rule name poin 2 cocok persis dan hasil_akhir=Abnormal.","ANALIS")
ws_tech["I4"].comment=Comment("Kelompok ditentukan dari total WO abnormal OR: A >=5, B 2–4, C 1, D 0.","ANALIS")
ws_tech["B4"].comment=Comment("Satu cabang per teknisi berdasarkan pemetaan WO pada data. Jika teknisi muncul lintas cabang, perlu tinjauan.","ANALIS")
ws_tech["A4"].comment=Comment("Nama teknisi sesuai data sumber nama_teknisi.","ANALIS")
ws_tech.conditional_formatting.add(f"I5:I{last_tech}", __import__('openpyxl').formatting.rule.CellIsRule(operator="equal", formula=['\"Kelompok A\"'], fill=PatternFill("solid", fgColor=ORANGE)))
ws_tech.conditional_formatting.add(f"I5:I{last_tech}", __import__('openpyxl').formatting.rule.CellIsRule(operator="equal", formula=['\"Kelompok D\"'], fill=PatternFill("solid", fgColor=GREEN)))
# rank compares within branch, while respecting each row's branch.
for r_idx in range(5,last_tech+1):
    ws_tech.cell(r_idx,10,f'=1+COUNTIFS($B$5:$B${last_tech},$B{r_idx},$E$5:$E${last_tech},">"&E{r_idx})')
    ws_tech.cell(r_idx,10).comment=Comment("Peringkat menurun dalam cabang berdasarkan jumlah WO abnormal OR; nilai sama berbagi peringkat.","ANALIS")
# Peringkat dengan jumlah kasus OR sama berbagi peringkat.

# Branch rollup.
title(ws_branch, "PROFILING POLA ABNORMALITAS PER CABANG", 12)
ws_branch["A2"]="Persentase menggunakan seluruh teknisi unik yang terdaftar pada cabang dalam WO unik yang lolos validasi kepemilikan."
ws_branch.merge_cells("A2:L2")
ws_branch["A2"].font=Font(name="Arial",italic=True,color=GRAY)
branch_headers=["Cabang","Jumlah teknisi","Poin 1 WO","Poin 2 WO","Total kasus WO unik","Teknisi A","Teknisi B","Teknisi C","Teknisi D","% A/B","% A/B/C","Pola cabang"]
header_row(ws_branch,4,1,branch_headers)
for r_idx, branch in enumerate(branches,start=5):
    ws_branch.cell(r_idx,1,branch)
    ws_branch.cell(r_idx,2,f'=COUNTIF(\'Data WO Unik\'!$B$5:$B${last_data},$A{r_idx})')
    ws_branch.cell(r_idx,3,f'=SUMIFS(\'Data WO Unik\'!$D$5:$D${last_data},\'Data WO Unik\'!$B$5:$B${last_data},$A{r_idx})')
    ws_branch.cell(r_idx,4,f'=SUMIFS(\'Data WO Unik\'!$E$5:$E${last_data},\'Data WO Unik\'!$B$5:$B${last_data},$A{r_idx})')
    ws_branch.cell(r_idx,5,f'=SUMIFS(\'Data WO Unik\'!$F$5:$F${last_data},\'Data WO Unik\'!$B$5:$B${last_data},$A{r_idx})')
    for col, group in [(6,"A"),(7,"B"),(8,"C"),(9,"D")]:
        ws_branch.cell(r_idx,col,f'=COUNTIFS(Teknisi!$B$5:$B${last_tech},$A{r_idx},Teknisi!$I$5:$I${last_tech},"Kelompok {group}")')
    ws_branch.cell(r_idx,10,f'=IFERROR((F{r_idx}+G{r_idx})/B{r_idx},0)')
    ws_branch.cell(r_idx,11,f'=IFERROR((F{r_idx}+G{r_idx}+H{r_idx})/B{r_idx},0)')
    ws_branch.cell(r_idx,12,f'=IF(B{r_idx}=0,"Perlu tinjauan",IF(K{r_idx}=0,"Pola Bersih",IF(J{r_idx}>=50%,"Pola Menyebar",IF((G{r_idx}+H{r_idx})/B{r_idx}<=8%,"Pola Rendah",IF(K{r_idx}<=25%,"Pola Terpusat","Perlu tinjauan")))))')
    for c in ws_branch[r_idx][:12]:
        c.border=all_border;c.alignment=Alignment(vertical="top",wrap_text=True);c.font=Font(name="Arial",size=10)
    for col in [10,11]: ws_branch.cell(r_idx,col).number_format="0.0%"
last_branch=4+len(branches)
tab=Table(displayName="T_Cabang",ref=f"A4:L{last_branch}")
tab.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2",showRowStripes=True,showColumnStripes=False)
ws_branch.add_table(tab)
finish_sheet(ws_branch,{"A":24,"B":17,"C":16,"D":16,"E":20,"F":12,"G":12,"H":12,"I":12,"J":14,"K":14,"L":24},freeze="A5",autofilter=f"A4:L{last_branch}")

# Audit evidence: raw row-level matches for the exact two point names only.
title(ws_audit,"AUDIT BARIS RULE DUA POIN ODP",7)
ws_audit["A2"]="Baris ini mempertahankan jejak ke nomor baris CSV sumber; filter dapat membedakan Abnormal/Normal. Kolom sensitif tidak disertakan."
ws_audit.merge_cells("A2:G2"); ws_audit["A2"].font=Font(name="Arial",italic=True,color=GRAY)
header_row(ws_audit,4,1,["Baris CSV sumber","work_order_id","branch_name","nama_teknisi","rule_name","hasil_akhir","Dihitung abnormal (1/0)"])
for row in raw_audit: ws_audit.append(row)
last_audit=4+len(raw_audit)
if last_audit>=4:
    tab=Table(displayName="T_AuditPoin",ref=f"A4:G{last_audit}")
    tab.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2",showRowStripes=True,showColumnStripes=False)
    ws_audit.add_table(tab)
finish_sheet(ws_audit,{"A":18,"B":17,"C":24,"D":24,"E":42,"F":18,"G":23},freeze="A5",autofilter=f"A4:G{last_audit}")

if ambiguous:
    ws_audit.cell(1,9,"WO Dikecualikan: kepemilikan teknisi/cabang ambigu")
    ws_audit.cell(1,9).font=Font(name="Arial",bold=True,color=BLUE)
    header_row(ws_audit,2,9,["work_order_id","branch teramati","teknisi teramati","alasan"])
    for i,row in enumerate(ambiguous,start=3):
        for j,v in enumerate(row,start=9):
            c=ws_audit.cell(i,j,v);c.border=all_border;c.font=Font(name="Arial",size=10);c.alignment=Alignment(wrap_text=True,vertical="top")
    for col,width in {"I":18,"J":26,"K":30,"L":58}.items(): ws_audit.column_dimensions[col].width=width

# Dashboard summary cells/formulas and charts.
title(ws_dash,"DASHBOARD ABNORMALITAS ODP",8)
ws_dash["A2"]="Profiling kasus berdasarkan dua rule ODP yang dipilih; hitungan WO unik dan klasifikasi gabungan."
ws_dash.merge_cells("A2:H2");ws_dash["A2"].font=Font(name="Arial",italic=True,color=GRAY)
header_row(ws_dash,4,1,["Indikator","Nilai","Keterangan"])
metrics=[
    ("WO unik dianalisis",f"=COUNTA('Data WO Unik'!$A$5:$A${last_data})","WO dengan teknisi dan cabang yang konsisten"),
    ("WO abnormal Poin 1",f"=SUM('Data WO Unik'!$D$5:$D${last_data})",POINTS[0]),
    ("WO abnormal Poin 2",f"=SUM('Data WO Unik'!$E$5:$E${last_data})",POINTS[1]),
    ("WO unik abnormal gabungan",f"=SUM('Data WO Unik'!$F$5:$F${last_data})","WO kedua poin dihitung satu kali"),
    ("Teknisi Kelompok A",f'=COUNTIF(Teknisi!$F$5:$F${last_tech},"A")',">=5 kasus gabungan"),
    ("Teknisi Kelompok B",f'=COUNTIF(Teknisi!$F$5:$F${last_tech},"B")',"2–4 kasus gabungan"),
    ("Teknisi Kelompok C",f'=COUNTIF(Teknisi!$F$5:$F${last_tech},"C")',"1 kasus gabungan"),
    ("Teknisi Kelompok D",f'=COUNTIF(Teknisi!$F$5:$F${last_tech},"D")',"0 kasus gabungan"),
]
for i,(label,formula,desc) in enumerate(metrics,start=5):
    ws_dash.cell(i,1,label);ws_dash.cell(i,2,formula);ws_dash.cell(i,3,desc)
    for c in ws_dash[i][:3]:c.border=all_border;c.font=Font(name="Arial",size=10);c.alignment=Alignment(wrap_text=True,vertical="center")
    ws_dash.cell(i,1).fill=PatternFill("solid",fgColor=PALE)
# Technician group helper table
header_row(ws_dash,15,1,["Kelompok","Jumlah teknisi"])
for i,g in enumerate(["A","B","C","D"],start=16):
    ws_dash.cell(i,1,g);ws_dash.cell(i,2,f'=COUNTIF(Teknisi!$F$5:$F${last_tech},A{i})')
# Point count helper
header_row(ws_dash,15,4,["Poin abnormal","WO unik"])
for i,(name,col) in enumerate([(POINTS[0],"D"),(POINTS[1],"E")],start=16):
    ws_dash.cell(i,4,name);ws_dash.cell(i,5,f"=SUM('Data WO Unik'!${col}$5:${col}${last_data})")

chart1=BarChart();chart1.type="bar";chart1.style=10;chart1.title="Jumlah teknisi per kelompok";chart1.y_axis.title="Kelompok";chart1.x_axis.title="Jumlah teknisi";chart1.height=7;chart1.width=12
chart1.add_data(Reference(ws_dash,min_col=2,min_row=15,max_row=19),titles_from_data=True);chart1.set_categories(Reference(ws_dash,min_col=1,min_row=16,max_row=19));chart1.legend=None;chart1.roundedCorners=False
if chart1.x_axis: chart1.x_axis.delete=False
if chart1.y_axis: chart1.y_axis.delete=False
ws_dash.add_chart(chart1,"A22")
chart2=BarChart();chart2.type="col";chart2.style=11;chart2.title="WO abnormal per poin ODP";chart2.y_axis.title="WO unik";chart2.x_axis.title="Poin";chart2.height=7;chart2.width=14
chart2.add_data(Reference(ws_dash,min_col=5,min_row=15,max_row=17),titles_from_data=True);chart2.set_categories(Reference(ws_dash,min_col=4,min_row=16,max_row=17));chart2.legend=None;chart2.roundedCorners=False
if chart2.x_axis: chart2.x_axis.delete=False
if chart2.y_axis: chart2.y_axis.delete=False
ws_dash.add_chart(chart2,"E22")
header_row(ws_dash,15,7,["Pola cabang","Jumlah cabang"])
for i,pattern in enumerate(["Pola Bersih","Pola Menyebar","Pola Rendah","Pola Terpusat","Perlu tinjauan"],start=16):
    ws_dash.cell(i,7,pattern);ws_dash.cell(i,8,f'=COUNTIF(Cabang!$L$5:$L${last_branch},G{i})')
chart3=BarChart();chart3.type="bar";chart3.style=12;chart3.title="Jumlah cabang per pola";chart3.y_axis.title="Pola";chart3.x_axis.title="Jumlah cabang";chart3.height=8;chart3.width=12
chart3.add_data(Reference(ws_dash,min_col=8,min_row=15,max_row=20),titles_from_data=True);chart3.set_categories(Reference(ws_dash,min_col=7,min_row=16,max_row=20));chart3.legend=None;chart3.roundedCorners=False
if chart3.x_axis: chart3.x_axis.delete=False
if chart3.y_axis: chart3.y_axis.delete=False
ws_dash.add_chart(chart3,"A38")
ws_dash.column_dimensions["A"].width=34;ws_dash.column_dimensions["B"].width=18;ws_dash.column_dimensions["C"].width=46
ws_dash.column_dimensions["D"].width=42;ws_dash.column_dimensions["E"].width=18;ws_dash.column_dimensions["G"].width=25;ws_dash.column_dimensions["H"].width=18
ws_dash.freeze_panes="A4";ws_dash.sheet_view.showGridLines=False

# Consistent font across all used cells; document key formula interpretation.
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None and c.font.name != "Arial":
                c.font = c.font.copy(name="Arial")
    ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.page_setup.fitToWidth=1
    ws.page_setup.fitToHeight=0
    ws.sheet_view.zoomScale=90

ws_data["D4"].comment=Comment("1 jika ada baris rule_name persis sama dengan poin 1 dan hasil_akhir=Abnormal; selain itu 0. Dideduplikasi per work_order_id.","ANALIS")
ws_data["E4"].comment=Comment("1 jika ada baris rule_name persis sama dengan poin 2 dan hasil_akhir=Abnormal; selain itu 0. Dideduplikasi per work_order_id.","ANALIS")
ws_data["F4"].comment=Comment("1 jika poin 1 atau poin 2 abnormal. Satu WO yang memenuhi keduanya hanya dihitung satu kasus gabungan.","ANALIS")
wb.calculation.fullCalcOnLoad=True
wb.calculation.forceFullCalc=True
wb.calculation.calcMode="auto"
OUT.parent.mkdir(parents=True,exist_ok=True)
wb.save(OUT)
print(f"saved={OUT}; csv_rows={len(rows)}; unique_wo={len(wo_meta)}; aggregated_wo={len(wo_rows)}; tech={len(technicians)}; branches={len(branches)}; ambiguous={len(ambiguous)}; audit_point_rows={len(raw_audit)}")
