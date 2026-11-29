import csv
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.workbook.defined_name import DefinedName

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "RESOURCE" / "DATASET" / "20261117_035413.csv"
OUT = ROOT / "DELIVERABLES" / "EVALUASI-KUALITAS-NICE" / "DASHBOARD-MINGGUAN-NICE.xlsx"
BLUE, TEAL, PALE, WHITE, GRAY, BORDER = "17365D", "1F6E78", "EEF3F8", "FFFFFF", "667085", "D0D5DD"
SIDE = Side(style="thin", color=BORDER)
BORDER_ALL = Border(left=SIDE, right=SIDE, top=SIDE, bottom=SIDE)

with SRC.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    raw = list(reader)
    required = {"work_order_id", "completed_at", "hasil_akhir", "branch_name", "nama_teknisi", "rule_name", "assessment_name"}
    missing = required - set(reader.fieldnames or [])
    if missing:
        raise ValueError(f"Kolom wajib hilang: {sorted(missing)}")

# Normalize row-detail records into WO-level facts. One abnormal result makes its WO abnormal.
meta = {}
rules_by_wo = defaultdict(set)
for row in raw:
    wo = (row.get("work_order_id") or "").strip()
    if not wo:
        continue
    m = meta.setdefault(wo, {"dates": [], "branches": [], "techs": [], "statuses": [], "assessments": []})
    value = (row.get("completed_at") or "").strip()
    if value:
        try:
            m["dates"].append(datetime.fromisoformat(value))
        except ValueError:
            pass
    for source, target in (("branch_name", "branches"), ("nama_teknisi", "techs"), ("hasil_akhir", "statuses"), ("assessment_name", "assessments")):
        v = (row.get(source) or "").strip()
        if v:
            m[target].append(v)
    rule = (row.get("rule_name") or "").strip()
    if rule:
        rules_by_wo[wo].add(rule)


def mode(values):
    return Counter(values).most_common(1)[0][0] if values else ""

facts = []
for wo, m in sorted(meta.items(), key=lambda item: item[0].casefold()):
    statuses = {s.casefold() for s in m["statuses"]}
    status = "Abnormal" if "abnormal" in statuses else "Normal" if "normal" in statuses else "Belum tervalidasi"
    facts.append([wo, min(m["dates"]) if m["dates"] else None, mode(m["branches"]), mode(m["techs"]), status, mode(m["assessments"])])

rules = sorted({r for rs in rules_by_wo.values() for r in rs}, key=str.casefold)
point_facts = []
for wo, dt, branch, tech, status, assessment in facts:
    if status not in ("Normal", "Abnormal"):
        continue
    # Explicitly carry the WO-level outcome to all 24 rule rows as instructed by user.
    for rule in rules:
        point_facts.append([wo, dt, branch, tech, rule, status, assessment])

valid_dates = [x[1] for x in facts if x[1]]
if not valid_dates:
    raise ValueError("Tidak ada completed_at valid")
date_min, date_max = min(valid_dates).date(), max(valid_dates).date()
branches = sorted({x[2] for x in facts if x[2]}, key=str.casefold)
techs = sorted({x[3] for x in facts if x[3]}, key=str.casefold)

wb = Workbook()
dash = wb.active
dash.title = "Dashboard"
ws_wo = wb.create_sheet("Data WO")
ws_point = wb.create_sheet("Data Poin")
ws_list = wb.create_sheet("Daftar Filter")


def title(ws, text, end_col):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=end_col)
    c = ws.cell(1, 1, text)
    c.fill = PatternFill("solid", fgColor=BLUE)
    c.font = Font(name="Arial", size=16, bold=True, color=WHITE)
    ws.row_dimensions[1].height = 30


def header(ws, row, col, values):
    for j, value in enumerate(values, col):
        c = ws.cell(row, j, value)
        c.fill = PatternFill("solid", fgColor=TEAL)
        c.font = Font(name="Arial", bold=True, color=WHITE)
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = BORDER_ALL
    ws.row_dimensions[row].height = 32


def table(ws, name, ref):
    t = Table(displayName=name, ref=ref)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(t)

# Facts, exactly one row per WO.
title(ws_wo, "DATA WO UNIK — STATUS AGREGAT", 6)
ws_wo.merge_cells("A2:F2")
ws_wo["A2"] = "Aturan pengguna: satu saja rule/hasil abnormal menjadikan seluruh WO Abnormal; bila semua rule normal maka WO Normal."
ws_wo["A2"].font = Font(name="Arial", italic=True, color=GRAY)
header(ws_wo, 4, 1, ["work_order_id", "completed_at", "branch_name", "nama_teknisi", "Status WO", "assessment_name"])
for x in facts:
    ws_wo.append(x)
    ws_wo.cell(ws_wo.max_row, 2).number_format = "dd-mmm-yyyy hh:mm"
last_wo = 4 + len(facts)
table(ws_wo, "T_DataWO", f"A4:F{last_wo}")

# WO × rule: each unique pair, WO status repeated as instructed, not an independent rule result.
title(ws_point, "DATA WO × RULE — STATUS WO DIWARISKAN", 7)
ws_point.merge_cells("A2:G2")
ws_point["A2"] = "Satu record per WO dan rule_name. Status mengikuti agregat WO. Antar-rule dapat tumpang tindih dan bukan atribusi kausal."
ws_point["A2"].font = Font(name="Arial", italic=True, color=GRAY)
header(ws_point, 4, 1, ["work_order_id", "completed_at", "branch_name", "nama_teknisi", "rule_name", "Status WO diwariskan", "assessment_name"])
for x in point_facts:
    ws_point.append(x)
    ws_point.cell(ws_point.max_row, 2).number_format = "dd-mmm-yyyy hh:mm"
last_point = 4 + len(point_facts)
table(ws_point, "T_DataPoin", f"A4:G{last_point}")

# Dropdown source lists; each list includes All.
ws_list["A1"] = "Cabang"
ws_list["B1"] = "Teknisi"
ws_list["C1"] = "Rule"
for c in range(1, 4):
    ws_list.cell(1, c).fill = PatternFill("solid", fgColor=TEAL)
    ws_list.cell(1, c).font = Font(name="Arial", bold=True, color=WHITE)
    ws_list.cell(1, c).border = BORDER_ALL
for i, value in enumerate(["Semua"] + branches, 2): ws_list.cell(i, 1, value)
for i, value in enumerate(["Semua"] + techs, 2): ws_list.cell(i, 2, value)
for i, value in enumerate(["Semua"] + rules, 2): ws_list.cell(i, 3, value)
last_branch, last_tech, last_rule = len(branches) + 2, len(techs) + 2, len(rules) + 2
wb.defined_names.add(DefinedName("BranchOptions", attr_text=f"'Daftar Filter'!$A$2:$A${last_branch}"))
wb.defined_names.add(DefinedName("TechnicianOptions", attr_text=f"'Daftar Filter'!$B$2:$B${last_tech}"))
wb.defined_names.add(DefinedName("RuleOptions", attr_text=f"'Daftar Filter'!$C$2:$C${last_rule}"))

# Dashboard filters.
title(dash, "DASHBOARD ANALISIS MINGGUAN NICE", 18)
dash.merge_cells("A2:R2")
dash["A2"] = f"Sumber {SRC.name} | Periode {date_min:%d %b %Y}–{date_max:%d %b %Y} | Grain dasar: work_order_id unik."
dash["A2"].font = Font(name="Arial", italic=True, size=10, color=GRAY)
header(dash, 4, 1, ["Filter", "Nilai", "", "", "Filter", "Nilai", "", "", "Filter", "Nilai", "", "", "Filter", "Nilai"])
for cell, val in {"A5":"Tanggal mulai", "B5":date_min, "E5":"Tanggal akhir", "F5":date_max, "I5":"Cabang", "J5":"Semua", "M5":"Teknisi", "N5":"Semua", "A6":"Rule / poin", "B6":"Semua"}.items():
    dash[cell] = val
    dash[cell].border = BORDER_ALL
    dash[cell].font = Font(name="Arial", size=10)
for cell in ("B5", "F5"):
    dash[cell].number_format = "dd-mmm-yyyy"
for cell in ("B5", "F5", "J5", "N5", "B6"):
    dash[cell].fill = PatternFill("solid", fgColor="FFF2CC")
    dash[cell].font = Font(name="Arial", size=10, color="0000FF")
for name, cell in (("BranchOptions", "J5"), ("TechnicianOptions", "N5"), ("RuleOptions", "B6")):
    dv = DataValidation(type="list", formula1=f"={name}", allow_blank=False)
    dv.error = "Pilih nilai yang tersedia di daftar."
    dash.add_data_validation(dv)
    dv.add(dash[cell])

# Spreadsheet formula ranges.
D = lambda col, end: f"'Data WO'!${col}$5:${col}${end}"
P = lambda col, end: f"'Data Poin'!${col}$5:${col}${end}"

def count(range_status, range_date, range_branch, range_tech, status, rule_based=False, week_cell=None):
    terms = [f'{range_date},">="&$B$5', f'{range_date},"<"&($F$5+1)', f'{range_branch},IF($J$5="Semua","*",$J$5)', f'{range_tech},IF($N$5="Semua","*",$N$5)']
    if week_cell:
        terms += [f'{range_date},">="&{week_cell}', f'{range_date},"<"&({week_cell}+7)']
    if status:
        terms += [f'{range_status},"{status}"']
    if rule_based:
        terms += [f'{P("E",last_point)},$B$6']
    return "COUNTIFS(" + ",".join(terms) + ")"

wo_valid = f"COUNTIFS({D('B',last_wo)},\">=\"&$B$5,{D('B',last_wo)},\"<\"&($F$5+1),{D('C',last_wo)},IF($J$5=\"Semua\",\"*\",$J$5),{D('D',last_wo)},IF($N$5=\"Semua\",\"*\",$N$5),{D('E',last_wo)},\"Normal\")+COUNTIFS({D('B',last_wo)},\">=\"&$B$5,{D('B',last_wo)},\"<\"&($F$5+1),{D('C',last_wo)},IF($J$5=\"Semua\",\"*\",$J$5),{D('D',last_wo)},IF($N$5=\"Semua\",\"*\",$N$5),{D('E',last_wo)},\"Abnormal\")"
point_valid = f"COUNTIFS({P('B',last_point)},\">=\"&$B$5,{P('B',last_point)},\"<\"&($F$5+1),{P('C',last_point)},IF($J$5=\"Semua\",\"*\",$J$5),{P('D',last_point)},IF($N$5=\"Semua\",\"*\",$N$5),{P('E',last_point)},$B$6,{P('F',last_point)},\"Normal\")+COUNTIFS({P('B',last_point)},\">=\"&$B$5,{P('B',last_point)},\"<\"&($F$5+1),{P('C',last_point)},IF($J$5=\"Semua\",\"*\",$J$5),{P('D',last_point)},IF($N$5=\"Semua\",\"*\",$N$5),{P('E',last_point)},$B$6,{P('F',last_point)},\"Abnormal\")"

def metric_formula(status=None, week_cell=None):
    use_point = '$B$6<>"Semua"'
    w = count(D("E",last_wo),D("B",last_wo),D("C",last_wo),D("D",last_wo),status,False,week_cell)
    p = count(P("F",last_point),P("B",last_point),P("C",last_point),P("D",last_point),status,True,week_cell)
    if status is None:
        w = f"COUNTIFS({D('B',last_wo)},\">=\"&$B$5,{D('B',last_wo)},\"<\"&($F$5+1),{D('C',last_wo)},IF($J$5=\"Semua\",\"*\",$J$5),{D('D',last_wo)},IF($N$5=\"Semua\",\"*\",$N$5),{D('E',last_wo)},\"Normal\")+COUNTIFS({D('B',last_wo)},\">=\"&$B$5,{D('B',last_wo)},\"<\"&($F$5+1),{D('C',last_wo)},IF($J$5=\"Semua\",\"*\",$J$5),{D('D',last_wo)},IF($N$5=\"Semua\",\"*\",$N$5),{D('E',last_wo)},\"Abnormal\")"
        p = point_valid
    return f"=IF({use_point},{p},{w})"

header(dash, 8, 1, ["KPI", "Nilai", "Definisi", "", "KPI", "Nilai", "Definisi", "", "KPI", "Nilai", "Definisi"])
for col, label, status, definition in [(1,"WO tervalidasi",None,"WO unik Normal + Abnormal; status kosong dikecualikan."),(5,"WO Normal","Normal","Hitung unik pada grain terpilih."),(9,"WO Abnormal","Abnormal","Satu hasil abnormal membuat seluruh WO abnormal.")]:
    dash.cell(9,col,label); dash.cell(9,col+1,metric_formula(status))
    dash.merge_cells(start_row=9,start_column=col+2,end_row=9,end_column=col+3)
    dash.cell(9,col+2,definition)
    for c in range(col,col+4):
        dash.cell(9,c).fill=PatternFill("solid",fgColor=PALE);dash.cell(9,c).border=BORDER_ALL;dash.cell(9,c).font=Font(name="Arial",size=10,bold=(c==col));dash.cell(9,c).alignment=Alignment(wrap_text=True,vertical="center")
dash["A10"]="% Abnormal";dash["B10"]="=IFERROR(J9/B9,0)";dash["B10"].number_format="0.0%"
dash.merge_cells("C10:D10");dash["C10"]="Abnormal ÷ tervalidasi."
dash["E10"]="Rule aktif";dash["F10"]='=IF(B6="Semua",24,1)';dash.merge_cells("G10:H10");dash["G10"]="Jika filter rule dipilih, hitungan berubah ke WO-rule unik."

# Weekly Monday-to-Sunday trend; partial first/last weeks are noted.
header(dash,13,1,["Minggu mulai","WO tervalidasi","WO Normal","WO Abnormal"])
first_monday=date_min-timedelta(days=date_min.weekday());last_monday=date_max-timedelta(days=date_max.weekday());weeks=[];cur=first_monday
while cur<=last_monday: weeks.append(cur);cur+=timedelta(days=7)
for r, monday in enumerate(weeks,14):
    dash.cell(r,1,datetime.combine(monday,datetime.min.time()));dash.cell(r,1).number_format='"Wk "ww yyyy'
    dash.cell(r,2,metric_formula(None,f"$A{r}"));dash.cell(r,3,metric_formula("Normal",f"$A{r}"));dash.cell(r,4,metric_formula("Abnormal",f"$A{r}"))
trend_end=13+len(weeks)

# Rule, technician, and branch breakdown tables.
header(dash,13,6,["Rule / poin","WO Normal","WO Abnormal","WO tervalidasi"])
for r, rule in enumerate(rules,14):
    dash.cell(r,6,rule)
    for col,status in ((7,"Normal"),(8,"Abnormal")):
        dash.cell(r,col,f'=COUNTIFS({P("E",last_point)},$F{r},{P("B",last_point)},">="&$B$5,{P("B",last_point)},"<"&($F$5+1),{P("C",last_point)},IF($J$5="Semua","*",$J$5),{P("D",last_point)},IF($N$5="Semua","*",$N$5),{P("F",last_point)},"{status}")')
    dash.cell(r,9,f"=G{r}+H{r}")
rule_end=13+len(rules)
header(dash,13,11,["Teknisi","Cabang","WO Normal","WO Abnormal"])
for r, tech in enumerate(techs,14):
    dash.cell(r,11,tech)
    dash.cell(r,12,f'=IFERROR(INDEX({D("C",last_wo)},MATCH(K{r},{D("D",last_wo)},0)),"")')
    for col,status in ((13,"Normal"),(14,"Abnormal")):
        plain=f'COUNTIFS({D("D",last_wo)},$K{r},{D("B",last_wo)},">="&$B$5,{D("B",last_wo)},"<"&($F$5+1),{D("C",last_wo)},IF($J$5="Semua","*",$J$5),{D("E",last_wo)},"{status}")'
        by_rule=f'COUNTIFS({P("D",last_point)},$K{r},{P("B",last_point)},">="&$B$5,{P("B",last_point)},"<"&($F$5+1),{P("C",last_point)},IF($J$5="Semua","*",$J$5),{P("E",last_point)},$B$6,{P("F",last_point)},"{status}")'
        dash.cell(r,col,f'=IF($B$6="Semua",{plain},{by_rule})')
tech_end=13+len(techs)
header(dash,13,16,["Cabang","WO Normal","WO Abnormal","WO tervalidasi"])
for r, branch in enumerate(branches,14):
    dash.cell(r,16,branch)
    for col,status in ((17,"Normal"),(18,"Abnormal")):
        plain=f'COUNTIFS({D("C",last_wo)},$P{r},{D("B",last_wo)},">="&$B$5,{D("B",last_wo)},"<"&($F$5+1),{D("D",last_wo)},IF($N$5="Semua","*",$N$5),{D("E",last_wo)},"{status}")'
        by_rule=f'COUNTIFS({P("C",last_point)},$P{r},{P("B",last_point)},">="&$B$5,{P("B",last_point)},"<"&($F$5+1),{P("D",last_point)},IF($N$5="Semua","*",$N$5),{P("E",last_point)},$B$6,{P("F",last_point)},"{status}")'
        dash.cell(r,col,f'=IF($B$6="Semua",{plain},{by_rule})')
    dash.cell(r,19,f"=Q{r}+R{r}")
branch_end=13+len(branches)

# Explanatory methodology.
notes_row=max(trend_end,rule_end,tech_end,branch_end)+3
header(dash,notes_row,1,["Catatan metodologi","Keterangan"])
notes=[
("Agregasi status", "Sesuai instruksi: bila satu saja dari 24 rule pada WO abnormal, seluruh WO dinyatakan Abnormal; hanya bila seluruh rule normal, WO dinyatakan Normal. Status disimpan sebagai satu fakta per work_order_id."),
("Poin / rule", "Tabel rule mengulang status WO ke setiap rule_name yang tercatat pada WO. WO dapat tampil pada banyak rule; angka antar-rule tumpang tindih dan bukan bukti rule penyebab abnormal."),
("Filter rule", "Filter rule membatasi dashboard ke pasangan WO-rule unik untuk rule terpilih. Tanpa filter rule, KPI dan tabel teknisi/cabang memakai WO unik."),
("Periode minggu", "Minggu dimulai Senin. Minggu awal/akhir pada rentang sumber dapat parsial dan tidak sebanding langsung."),
("WO tanpa status", "WO tanpa hasil_akhir Normal/Abnormal dikecualikan dari KPI tervalidasi, normal, abnormal."),
("Sumber", f"{SRC.name}; completed_at, work_order_id, branch_name, nama_teknisi, hasil_akhir, rule_name."),
]
for r,(name,desc) in enumerate(notes,notes_row+1):
    dash.cell(r,1,name);dash.merge_cells(start_row=r,start_column=2,end_row=r,end_column=9);dash.cell(r,2,desc)
    dash.cell(r,1).fill=PatternFill("solid",fgColor=PALE);dash.cell(r,1).font=Font(name="Arial",bold=True,size=10);dash.cell(r,2).font=Font(name="Arial",size=10);dash.cell(r,2).alignment=Alignment(wrap_text=True,vertical="top")
    for c in dash[r][:9]:c.border=BORDER_ALL
    dash.row_dimensions[r].height=34

# Charts placed below dashboard tables and methodology to avoid obscuring cells.
chart_row=notes_row+len(notes)+4
line=LineChart();line.title="Tren mingguan WO tervalidasi, Normal, Abnormal";line.y_axis.title="WO unik";line.x_axis.title="Minggu mulai";line.height=7.5;line.width=15
line.add_data(Reference(dash,min_col=2,max_col=4,min_row=13,max_row=trend_end),titles_from_data=True);line.set_categories(Reference(dash,min_col=1,min_row=14,max_row=trend_end));line.legend.position="b";line.roundedCorners=False;line.x_axis.delete=False;line.y_axis.delete=False
if line.legend:line.legend.overlay=False
if line.title:line.title.overlay=False
dash.add_chart(line,f"A{chart_row}")
bar=BarChart();bar.type="bar";bar.style=10;bar.title="WO Abnormal per rule (status WO diwariskan)";bar.y_axis.title="Rule";bar.x_axis.title="WO unik per rule";bar.height=11;bar.width=17
bar.add_data(Reference(dash,min_col=8,min_row=13,max_row=rule_end),titles_from_data=True);bar.set_categories(Reference(dash,min_col=6,min_row=14,max_row=rule_end));bar.legend=None;bar.roundedCorners=False;bar.x_axis.delete=False;bar.y_axis.delete=False
if bar.title:bar.title.overlay=False
dash.add_chart(bar,f"I{chart_row}")

dash["J5"].comment=Comment("Filter cabang dari dropdown.","ANALIS")
dash["N5"].comment=Comment("Filter teknisi dari dropdown.","ANALIS")
dash["B6"].comment=Comment("Pilih rule_name tertentu atau Semua.","ANALIS")
dash["F14"].comment=Comment("Status Normal/Abnormal diwarisi dari hasil_akhir WO sesuai arahan pengguna.","ANALIS")

for ws in wb.worksheets:
    ws.sheet_view.showGridLines=False
    ws.sheet_view.zoomScale=80 if ws is dash else 90
    ws.freeze_panes="A13" if ws is dash else "A5" if ws in (ws_wo,ws_point) else "A2"
    ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None:
                c.font=Font(name="Arial",size=c.font.sz or 10,bold=c.font.bold,italic=c.font.italic,color=c.font.color)
                if c.row>=13 and ws is dash:
                    c.border=BORDER_ALL;c.alignment=Alignment(vertical="center",wrap_text=True)
for col,width in {"A":24,"B":18,"C":12,"D":12,"E":18,"F":42,"G":15,"H":15,"I":16,"J":20,"K":26,"L":24,"M":15,"N":15,"O":4,"P":24,"Q":16,"R":16,"S":18}.items():dash.column_dimensions[col].width=width
for ws,widths in [(ws_wo,{"A":22,"B":22,"C":24,"D":26,"E":22,"F":28}),(ws_point,{"A":22,"B":22,"C":24,"D":26,"E":48,"F":26,"G":28}),(ws_list,{"A":26,"B":28,"C":48})]:
    for col,width in widths.items():ws.column_dimensions[col].width=width
wb.calculation.fullCalcOnLoad=True;wb.calculation.forceFullCalc=True;wb.calculation.calcMode="auto"
OUT.parent.mkdir(parents=True,exist_ok=True);wb.save(OUT)
print(f"saved={OUT}; rows={len(raw)}; wo={len(facts)}; valid_wo={sum(x[4] in ('Normal','Abnormal') for x in facts)}; point_pairs={len(point_facts)}; rules={len(rules)}; techs={len(techs)}; branches={len(branches)}; date={date_min}..{date_max}")
