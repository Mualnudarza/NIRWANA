# Builder script for final revised BPMN 2.0 Collaborative Model
# File: DELIVERABLES/DWP-KNOWLEDGE-BASE/MONITORING-RETENSI-KOLABORATIF.bpmn
#
# Adheres 100% to User's 5 Core Points:
# 1. BP melakukan monitoring (Akses ERP, Analisis Kohort & Irisan BI, Klarifikasi BL, Susun Laporan & RTL)
# 2. BP RTL PCO atau tidak (Exclusive Gateway BP_GW_PCO)
# 3. BP Melaporkan Ke Retensi dan BA (BP_Send_AUL ke AUL_Start dan BP_Send_BA ke BA_Start)
# 4. PCO melaporkan ke BA (PCO_Send_BA ke BA_Catch_PCO)
# 5. BA melaporkan ke Retensi (BA_Send_Retensi ke AUL_Catch_BA)
# Retensi melakukan proyeksi monitoring dari laporan BP dan memfinalisasinya setelah laporan BA tiba.

import xml.etree.ElementTree as ET
import os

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

# ==================== 1. DEFINISI SHAPES (BOUNDS & LABELS) ====================

TOTAL_WIDTH = 3550

# Pools (Participants)
shapes['Participant_AUL'] = {'box': (60, 40, TOTAL_WIDTH, 180), 'is_part': True}
shapes['Participant_BI']  = {'box': (60, 270, TOTAL_WIDTH, 220), 'is_part': True}
shapes['Participant_BP']  = {'box': (60, 540, TOTAL_WIDTH, 460), 'is_part': True}
shapes['Participant_BA']  = {'box': (60, 1050, TOTAL_WIDTH, 220), 'is_part': True}
shapes['Participant_PCO'] = {'box': (60, 1320, TOTAL_WIDTH, 200), 'is_part': True}

# POOL 1: AUL (Tim Retensi / Proyeksi Monitoring Retensi)
shapes['AUL_Start']    = {'box': (1857, 112, 36, 36), 'label': (1815, 155, 120, 27)} # Center X=1875
shapes['AUL_Task1']    = {'box': (1950, 95, 160, 70)} # Telaah Laporan BP & Draf Proyeksi
shapes['AUL_Catch_BA'] = {'box': (2907, 112, 36, 36), 'label': (2865, 155, 120, 27)} # Center X=2925
shapes['AUL_Task2']    = {'box': (3000, 95, 150, 70)} # Sinkronisasi Rekomendasi BA & Finalisasi Proyeksi
shapes['AUL_Task3']    = {'box': (3200, 95, 150, 70)} # Terbitkan Proyeksi & Target HO
shapes['AUL_End']      = {'box': (3400, 112, 36, 36), 'label': (3370, 155, 96, 27)}

# POOL 2: BI (Business Intelligence / Macro Analytics)
shapes['BI_Timer']        = {'box': (160, 362, 36, 36), 'label': (135, 405, 86, 27)}
shapes['BI_Task1']        = {'box': (260, 345, 140, 70)}
shapes['BI_Task2']        = {'box': (460, 345, 140, 70)}
shapes['BI_GW_Irisan']    = {'box': (660, 355, 50, 50), 'label': (625, 315, 120, 27)}
# Upper branch: Tidak ada anomali kohort
shapes['BI_Task_Normal']  = {'box': (760, 280, 140, 60)}
shapes['BI_End_Normal']   = {'box': (940, 292, 36, 36), 'label': (915, 335, 86, 27)}
# Lower branch: Ada anomali kohort (kirim ke BP)
shapes['BI_Send_Anomali'] = {'box': (760, 375, 140, 70)}
shapes['BI_End_Sent']     = {'box': (940, 392, 36, 36), 'label': (915, 435, 86, 27)}

# POOL 3: BP (Business Partner / Core Retention Monitoring & RTL)
shapes['BP_Timer']             = {'box': (160, 697, 36, 36), 'label': (135, 740, 86, 27)}
shapes['BP_Task1']             = {'box': (250, 680, 140, 70)}
shapes['BP_Task2']             = {'box': (440, 680, 140, 70)} # Center X=510
shapes['BP_GW_Deviasi']        = {'box': (630, 690, 50, 50), 'label': (595, 650, 120, 27)}
shapes['BP_Task3']             = {'box': (730, 580, 150, 70)} # Followup BL (upper tier)
shapes['BP_Merge_Klarifikasi'] = {'box': (930, 690, 50, 50), 'label': (895, 650, 120, 27)}
shapes['BP_Task4']             = {'box': (1030, 680, 140, 70)} # Susun Laporan Mingguan
shapes['BP_Task5']             = {'box': (1220, 680, 140, 70)} # Rancang RTL Solutif
shapes['BP_GW_PCO']            = {'box': (1410, 690, 50, 50), 'label': (1375, 650, 120, 27)}
shapes['BP_Send_PCO']          = {'box': (1510, 750, 140, 70)} # Tugaskan Coaching ke PCO (lower tier, Center X=1580)
shapes['BP_Merge_PCO']         = {'box': (1700, 690, 50, 50), 'label': (1665, 650, 120, 27)}
shapes['BP_Send_AUL']          = {'box': (1800, 680, 150, 70)} # Kirim Laporan & RTL ke Retensi (Center X=1875)
shapes['BP_Send_BA']           = {'box': (2000, 680, 150, 70)} # Kirim Laporan & RTL ke BA (Center X=2075)
shapes['BP_End']               = {'box': (2200, 697, 36, 36), 'label': (2175, 740, 86, 27)}

# POOL 4: BA (Branch Auditor / Audit & Rekomendasi Kebijakan)
shapes['BA_Start']     = {'box': (2057, 1142, 36, 36), 'label': (2020, 1185, 110, 27)} # Center X=2075
shapes['BA_GW_CekPCO'] = {'box': (2150, 1135, 50, 50), 'label': (2115, 1095, 120, 27)}
shapes['BA_Catch_PCO'] = {'box': (2250, 1202, 36, 36), 'label': (2215, 1245, 110, 27)} # Center X=2268
shapes['BA_Merge_PCO'] = {'box': (2340, 1135, 50, 50), 'label': (2305, 1095, 120, 27)}
shapes['BA_Task1']     = {'box': (2440, 1125, 150, 70)} # Verifikasi Bukti Fisik Lapangan & Konsolidasi Temuan
shapes['BA_Task2']     = {'box': (2640, 1125, 150, 70)} # Analisis Akar Masalah & Rekomendasi Kebijakan
shapes['BA_Send_Retensi'] = {'box': (2850, 1125, 150, 70)} # Kirim Laporan Audit & Rekomendasi ke Retensi (Center X=2925)
shapes['BA_End']       = {'box': (3050, 1142, 36, 36), 'label': (3020, 1185, 96, 27)}

# POOL 5: PCO (People & Culture / Edukasi & Coaching On-Demand)
shapes['PCO_Start']   = {'box': (1562, 1402, 36, 36), 'label': (1525, 1445, 110, 27)} # Center X=1580
shapes['PCO_Task1']   = {'box': (1650, 1385, 140, 70)}
shapes['PCO_Task2']   = {'box': (1840, 1385, 140, 70)}
shapes['PCO_Task3']   = {'box': (2030, 1385, 140, 70)}
shapes['PCO_Send_BA'] = {'box': (2220, 1385, 150, 70)} # Center X=2295
shapes['PCO_End']     = {'box': (2420, 1402, 36, 36), 'label': (2395, 1445, 86, 27)}

# ==================== 2. DEFINISI EDGES & WAYPOINTS ORTOGONAL ====================

# POOL 1: AUL
edges['F_aul_1'] = [right_center(shapes['AUL_Start']['box']), left_center(shapes['AUL_Task1']['box'])]
edges['F_aul_2'] = [right_center(shapes['AUL_Task1']['box']), left_center(shapes['AUL_Catch_BA']['box'])]
edges['F_aul_3'] = [right_center(shapes['AUL_Catch_BA']['box']), left_center(shapes['AUL_Task2']['box'])]
edges['F_aul_4'] = [right_center(shapes['AUL_Task2']['box']), left_center(shapes['AUL_Task3']['box'])]
edges['F_aul_5'] = [right_center(shapes['AUL_Task3']['box']), left_center(shapes['AUL_End']['box'])]

# POOL 2: BI
edges['F_bi_1']     = [right_center(shapes['BI_Timer']['box']), left_center(shapes['BI_Task1']['box'])]
edges['F_bi_2']     = [right_center(shapes['BI_Task1']['box']), left_center(shapes['BI_Task2']['box'])]
edges['F_bi_3']     = [right_center(shapes['BI_Task2']['box']), left_center(shapes['BI_GW_Irisan']['box'])]
edges['F_bi_ya']    = [(685, 405), (685, 410), (760, 410)]
edges['F_bi_tidak'] = [(685, 355), (685, 310), (760, 310)]
edges['F_bi_4']     = [right_center(shapes['BI_Send_Anomali']['box']), left_center(shapes['BI_End_Sent']['box'])]
edges['F_bi_5']     = [right_center(shapes['BI_Task_Normal']['box']), left_center(shapes['BI_End_Normal']['box'])]

# POOL 3: BP
edges['F_bp_1']       = [right_center(shapes['BP_Timer']['box']), left_center(shapes['BP_Task1']['box'])]
edges['F_bp_2']       = [right_center(shapes['BP_Task1']['box']), left_center(shapes['BP_Task2']['box'])]
edges['F_bp_3']       = [right_center(shapes['BP_Task2']['box']), left_center(shapes['BP_GW_Deviasi']['box'])]
edges['F_bp_dev_ya']  = [(655, 690), (655, 615), (730, 615)] # Ke Followup BL
edges['F_bp_dev_no']  = [(680, 715), (930, 715)]              # Bypass langsung ke merge
edges['F_bp_bl_done'] = [(880, 615), (955, 615), (955, 690)] # Dari Followup BL ke merge
edges['F_bp_m1']      = [right_center(shapes['BP_Merge_Klarifikasi']['box']), left_center(shapes['BP_Task4']['box'])]
edges['F_bp_4']       = [right_center(shapes['BP_Task4']['box']), left_center(shapes['BP_Task5']['box'])]
edges['F_bp_5']       = [right_center(shapes['BP_Task5']['box']), left_center(shapes['BP_GW_PCO']['box'])]
edges['F_bp_pco_ya']  = [(1435, 740), (1435, 785), (1510, 785)] # Ke BP_Send_PCO
edges['F_bp_pco_no']  = [(1435, 690), (1435, 635), (1725, 635), (1725, 690)] # Bypass atas
edges['F_bp_pco_sent']= [(1650, 785), (1725, 785), (1725, 740)] # Dari BP_Send_PCO ke merge
edges['F_bp_m2']      = [right_center(shapes['BP_Merge_PCO']['box']), left_center(shapes['BP_Send_AUL']['box'])]
edges['F_bp_6']       = [right_center(shapes['BP_Send_AUL']['box']), left_center(shapes['BP_Send_BA']['box'])]
edges['F_bp_7']       = [right_center(shapes['BP_Send_BA']['box']), left_center(shapes['BP_End']['box'])]

# POOL 4: BA
edges['F_ba_1']         = [right_center(shapes['BA_Start']['box']), left_center(shapes['BA_GW_CekPCO']['box'])]
edges['F_ba_pco_ya']    = [(2175, 1185), (2175, 1220), (2250, 1220)] # Ke Catch PCO
edges['F_ba_pco_no']    = [(2175, 1135), (2175, 1085), (2365, 1085), (2365, 1135)] # Bypass atas
edges['F_ba_catch_done']= [(2286, 1220), (2365, 1220), (2365, 1185)] # Dari Catch ke merge
edges['F_ba_m1']        = [right_center(shapes['BA_Merge_PCO']['box']), left_center(shapes['BA_Task1']['box'])]
edges['F_ba_2']         = [right_center(shapes['BA_Task1']['box']), left_center(shapes['BA_Task2']['box'])]
edges['F_ba_3']         = [right_center(shapes['BA_Task2']['box']), left_center(shapes['BA_Send_Retensi']['box'])]
edges['F_ba_4']         = [right_center(shapes['BA_Send_Retensi']['box']), left_center(shapes['BA_End']['box'])]

# POOL 5: PCO
edges['F_pco_1'] = [right_center(shapes['PCO_Start']['box']), left_center(shapes['PCO_Task1']['box'])]
edges['F_pco_2'] = [right_center(shapes['PCO_Task1']['box']), left_center(shapes['PCO_Task2']['box'])]
edges['F_pco_3'] = [right_center(shapes['PCO_Task2']['box']), left_center(shapes['PCO_Task3']['box'])]
edges['F_pco_4'] = [right_center(shapes['PCO_Task3']['box']), left_center(shapes['PCO_Send_BA']['box'])]
edges['F_pco_5'] = [right_center(shapes['PCO_Send_BA']['box']), left_center(shapes['PCO_End']['box'])]

# ==================== 3. MESSAGE FLOWS (ANTAR-POOL) ====================

# 1. BI -> BP (Temuan Anomali Terkait Kohort dari BI ke BP_Task2)
edges['MF_BI_BP'] = [(830, 445), (830, 515), (510, 515), (510, 680)]

# 2. BP -> PCO (Mandat RTL Coaching dari BP_Send_PCO ke PCO_Start)
# Exits bottom (1580, 820) -> drops straight through empty space in BA (BA starts at X=2057) -> PCO_Start (1580, 1402)
edges['MF_BP_PCO'] = [(1580, 820), (1580, 1402)]

# 3. BP -> AUL (Laporan Mingguan & RTL dari BP_Send_AUL ke AUL_Start)
# Exits top (1875, 680) -> straight up through Corridor 2 (Y=515) -> empty space in BI (BI ends X=976) -> AUL_Start (1875, 148)
edges['MF_BP_AUL'] = [(1875, 680), (1875, 148)]

# 4. BP -> BA (Laporan Mingguan & RTL dari BP_Send_BA ke BA_Start)
# Exits bottom (2075, 750) -> straight down through Corridor 3 (Y=1025) -> BA_Start (2075, 1142)
edges['MF_BP_BA'] = [(2075, 750), (2075, 1142)]

# 5. PCO -> BA (Laporan Hasil Coaching dari PCO_Send_BA ke BA_Catch_PCO)
# Exits top (2295, 1385) -> up to Corridor 4 (Y=1295) -> left to X=2268 -> up to BA_Catch_PCO (2268, 1238)
edges['MF_PCO_BA'] = [(2295, 1385), (2295, 1295), (2268, 1295), (2268, 1238)]

# 6. BA -> AUL (Laporan Audit & Rekomendasi Kebijakan dari BA_Send_Retensi ke AUL_Catch_BA)
# Exits top (2925, 1125) -> straight up through empty space in BP (BP ends X=2236) and BI (BI ends X=976) -> AUL_Catch_BA (2925, 148)
edges['MF_BA_AUL'] = [(2925, 1125), (2925, 148)]

# ==================== 4. GEOMETRY VALIDATION TESTS ====================

def overlap(r1, r2):
    return not (r1[0] + r1[2] <= r2[0] or r2[0] + r2[2] <= r1[0] or
                r1[1] + r1[3] <= r2[1] or r2[1] + r2[3] <= r1[1])

def line_rect_intersect(p1, p2, rect):
    rx, ry, rw, rh = rect
    if p1[0] == p2[0]: # Vertical line
        x = p1[0]
        if rx < x < rx + rw:
            min_y = min(p1[1], p2[1])
            max_y = max(p1[1], p2[1])
            if max(min_y, ry) < min(max_y, ry + rh):
                return True
    elif p1[1] == p2[1]: # Horizontal line
        y = p1[1]
        if ry < y < ry + rh:
            min_x = min(p1[0], p2[0])
            max_x = max(p1[0], p2[0])
            if max(min_x, rx) < min(max_x, rx + rw):
                return True
    return False

print('Testing Geometric Collisions...')
shape_errs = 0
shape_keys = list(shapes.keys())
for i in range(len(shape_keys)):
    for j in range(i+1, len(shape_keys)):
        k1 = shape_keys[i]
        k2 = shape_keys[j]
        s1 = shapes[k1]
        s2 = shapes[k2]
        if s1.get('is_part') or s2.get('is_part'):
            continue
        if overlap(s1['box'], s2['box']):
            print(f'  [COLLISION] Shape overlap: {k1} and {k2}')
            shape_errs += 1

label_errs = 0
for k, s in shapes.items():
    if s.get('label'):
        for k2, s2 in shapes.items():
            if s2.get('is_part'):
                continue
            if overlap(s['label'], s2['box']):
                print(f'  [COLLISION] Label overlap: {k} label on {k2} shape')
                label_errs += 1

line_errs = 0
for ek, wps in edges.items():
    for i in range(len(wps) - 1):
        seg = (wps[i], wps[i+1])
        for sk, s in shapes.items():
            if s.get('is_part'):
                continue
            rx, ry, rw, rh = s['box']
            inner_rect = (rx + 1, ry + 1, rw - 2, rh - 2)
            if inner_rect[2] > 0 and inner_rect[3] > 0:
                if line_rect_intersect(seg[0], seg[1], inner_rect):
                    print(f'  [COLLISION] Edge {ek} cuts through shape {sk}: seg {seg} vs rect {s["box"]}')
                    line_errs += 1

print(f'Total Shape Overlaps: {shape_errs}')
print(f'Total Label Overlaps: {label_errs}')
print(f'Total Line Intersections: {line_errs}')
assert shape_errs == 0 and label_errs == 0 and line_errs == 0, 'Geometric collisions detected!'
print('ALL GEOMETRIC LAWS SATISFIED (ZERO COLLISION CERTIFIED)!')

# ==================== 5. SINTESIS BPMN 2.0 XML (FLAT & CLEAN) ====================

xml_lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<bpmn:definitions',
    '  xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"',
    '  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI"',
    '  xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"',
    '  xmlns:di="http://www.omg.org/spec/DD/20100524/DI"',
    '  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"',
    '  id="Definitions_Monitoring_Retensi_Kolaboratif_Final"',
    '  targetNamespace="http://bpmn.io/schema/bpmn"',
    '  exporter="Camunda Modeler / MUALNURDARZA Framework"',
    '  exporterVersion="5.20.0">',
    '',
    '  <!-- ==================== PESAN-PESAN LINTAS POOL (MESSAGES) ==================== -->',
    '  <bpmn:message id="Msg_BI_Anomali" name="Catatan Temuan Anomali Kohort dari BI" />',
    '  <bpmn:message id="Msg_BP_PCO" name="Mandat RTL Coaching &amp; Refreshment ke PCO" />',
    '  <bpmn:message id="Msg_BP_AUL" name="Laporan Mingguan Kualitas Retensi &amp; Berkas RTL ke Retensi" />',
    '  <bpmn:message id="Msg_BP_BA" name="Laporan Mingguan Kualitas Retensi &amp; Berkas RTL ke BA" />',
    '  <bpmn:message id="Msg_PCO_BA" name="Laporan Hasil Evaluasi Coaching dari PCO ke BA" />',
    '  <bpmn:message id="Msg_BA_AUL" name="Laporan Hasil Audit &amp; Rekomendasi Kebijakan dari BA ke Retensi" />',
    '',
    '  <!-- ==================== WADAH KOLABORASI MULTI-POOL (LV1) ==================== -->',
    '  <bpmn:collaboration id="Collaboration_Monitoring_Retensi">',
    '    <bpmn:participant id="Participant_AUL" name="Aul (Tim Retensi / Proyeksi Monitoring Retensi)" processRef="Process_AUL" />',
    '    <bpmn:participant id="Participant_BI" name="BI (Business Intelligence / Macro Analytics)" processRef="Process_BI" />',
    '    <bpmn:participant id="Participant_BP" name="BP (Business Partner / Core Monitoring &amp; RTL)" processRef="Process_BP" />',
    '    <bpmn:participant id="Participant_BA" name="BA (Branch Auditor / Audit &amp; Rekomendasi Kebijakan)" processRef="Process_BA" />',
    '    <bpmn:participant id="Participant_PCO" name="PCO (People &amp; Culture / Edukasi &amp; Coaching On-Demand)" processRef="Process_PCO" />',
    '',
    '    <!-- Message Flows -->',
    '    <bpmn:messageFlow id="MF_BI_BP" name="Temuan Anomali BI" sourceRef="BI_Send_Anomali" targetRef="BP_Task2" messageRef="Msg_BI_Anomali" />',
    '    <bpmn:messageFlow id="MF_BP_PCO" name="Mandat RTL Coaching" sourceRef="BP_Send_PCO" targetRef="PCO_Start" messageRef="Msg_BP_PCO" />',
    '    <bpmn:messageFlow id="MF_BP_AUL" name="Laporan BP ke Retensi" sourceRef="BP_Send_AUL" targetRef="AUL_Start" messageRef="Msg_BP_AUL" />',
    '    <bpmn:messageFlow id="MF_BP_BA" name="Laporan BP ke BA" sourceRef="BP_Send_BA" targetRef="BA_Start" messageRef="Msg_BP_BA" />',
    '    <bpmn:messageFlow id="MF_PCO_BA" name="Laporan Coaching ke BA" sourceRef="PCO_Send_BA" targetRef="BA_Catch_PCO" messageRef="Msg_PCO_BA" />',
    '    <bpmn:messageFlow id="MF_BA_AUL" name="Laporan Audit BA ke Retensi" sourceRef="BA_Send_Retensi" targetRef="AUL_Catch_BA" messageRef="Msg_BA_AUL" />',
    '  </bpmn:collaboration>',
    '',
    '  <!-- ==================== PROSES 1: AUL (Tim Retensi - Proyeksi Monitoring Retensi) ==================== -->',
    '  <bpmn:process id="Process_AUL" name="Proyeksi Monitoring Retensi &amp; Sinkronisasi Target HO" isExecutable="false">',
    '    <bpmn:startEvent id="AUL_Start" name="Terima Laporan&#10;Mingguan &amp; RTL BP">',
    '      <bpmn:messageEventDefinition id="MED_AUL_Start" messageRef="Msg_BP_AUL" />',
    '      <bpmn:outgoing>F_aul_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:userTask id="AUL_Task1" name="Telaah Laporan BP &amp; Susun Draf Awal Proyeksi Kohort">',
    '      <bpmn:documentation>RACI: [R: Aul, A: Aul, C: BP, I: -]. Tim Retensi menelaah data tren retensi mingguan dari BP dan menyusun pemodelan draf awal proyeksi performa kohort P1-P4.</bpmn:documentation>',
    '      <bpmn:incoming>F_aul_1</bpmn:incoming>',
    '      <bpmn:outgoing>F_aul_2</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:intermediateCatchEvent id="AUL_Catch_BA" name="Terima Laporan Audit&#10;&amp; Rekomendasi BA">',
    '      <bpmn:messageEventDefinition id="MED_AUL_Catch_BA" messageRef="Msg_BA_AUL" />',
    '      <bpmn:incoming>F_aul_2</bpmn:incoming>',
    '      <bpmn:outgoing>F_aul_3</bpmn:outgoing>',
    '    </bpmn:intermediateCatchEvent>',
    '    <bpmn:userTask id="AUL_Task2" name="Sinkronisasi Rekomendasi BA &amp; Finalisasi Proyeksi Kohort">',
    '      <bpmn:documentation>RACI: [R: Aul, A: Aul, C: BA, I: BI]. Mengintegrasikan temuan kepatuhan dan rekomendasi kebijakan dari BA ke dalam model proyeksi retensi definitif.</bpmn:documentation>',
    '      <bpmn:incoming>F_aul_3</bpmn:incoming>',
    '      <bpmn:outgoing>F_aul_4</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="AUL_Task3" name="Terbitkan Laporan Proyeksi Retensi &amp; Sinkronisasi Target HO">',
    '      <bpmn:documentation>RACI: [R: Aul, A: Aul, C: -, I: All]. Merilis dokumen resmi proyeksi monitoring retensi dan menyinkronkan target performa kohort nasional ke Head Office.</bpmn:documentation>',
    '      <bpmn:incoming>F_aul_4</bpmn:incoming>',
    '      <bpmn:outgoing>F_aul_5</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:endEvent id="AUL_End" name="Proyeksi Retensi&#10;&amp; Target HO Disahkan">',
    '      <bpmn:incoming>F_aul_5</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_aul_1" sourceRef="AUL_Start" targetRef="AUL_Task1" />',
    '    <bpmn:sequenceFlow id="F_aul_2" sourceRef="AUL_Task1" targetRef="AUL_Catch_BA" />',
    '    <bpmn:sequenceFlow id="F_aul_3" sourceRef="AUL_Catch_BA" targetRef="AUL_Task2" />',
    '    <bpmn:sequenceFlow id="F_aul_4" sourceRef="AUL_Task2" targetRef="AUL_Task3" />',
    '    <bpmn:sequenceFlow id="F_aul_5" sourceRef="AUL_Task3" targetRef="AUL_End" />',
    '  </bpmn:process>',
    '',
    '  <!-- ==================== PROSES 2: BI (Macro ERP Analytics) ==================== -->',
    '  <bpmn:process id="Process_BI" name="Analisis Makro ERP &amp; Deteksi Anomali" isExecutable="false">',
    '    <bpmn:startEvent id="BI_Timer" name="Siklus Analisis&#10;Makro ERP">',
    '      <bpmn:timerEventDefinition id="TED_BI" />',
    '      <bpmn:outgoing>F_bi_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:serviceTask id="BI_Task1" name="Ekstraksi &amp; Agregasi Data ERP Lintas Divisi">',
    '      <bpmn:documentation>RACI: [R: BI, A: BI, C: -, I: BP]. Menjalankan automated batch ETL data transaksi dan log ERP nasional secara independen.</bpmn:documentation>',
    '      <bpmn:incoming>F_bi_1</bpmn:incoming>',
    '      <bpmn:outgoing>F_bi_2</bpmn:outgoing>',
    '    </bpmn:serviceTask>',
    '    <bpmn:userTask id="BI_Task2" name="Deteksi Deviasi Statistik &amp; Anomali Kinerja">',
    '      <bpmn:documentation>RACI: [R: BI, A: BI, C: -, I: -]. Melakukan regresi statistik dan deteksi anomaly outlier kinerja operasional bisnis.</bpmn:documentation>',
    '      <bpmn:incoming>F_bi_2</bpmn:incoming>',
    '      <bpmn:outgoing>F_bi_3</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:exclusiveGateway id="BI_GW_Irisan" name="Apakah Ada Temuan&#10;Terkait Kohort / Kualitas?">',
    '      <bpmn:incoming>F_bi_3</bpmn:incoming>',
    '      <bpmn:outgoing>F_bi_ya</bpmn:outgoing>',
    '      <bpmn:outgoing>F_bi_tidak</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:userTask id="BI_Task_Normal" name="Dokumentasikan Analisis Makro Internal">',
    '      <bpmn:documentation>RACI: [R: BI, A: BI, C: -, I: -]. Mengarsipkan hasil analisis makro untuk laporan analitik divisi BI.</bpmn:documentation>',
    '      <bpmn:incoming>F_bi_tidak</bpmn:incoming>',
    '      <bpmn:outgoing>F_bi_5</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:endEvent id="BI_End_Normal" name="Siklus Makro&#10;Selesai">',
    '      <bpmn:incoming>F_bi_5</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sendTask id="BI_Send_Anomali" name="Kirim Temuan Anomali Terkait Kohort ke BP">',
    '      <bpmn:documentation>RACI: [R: BI, A: BI, C: -, I: BP]. Mentransmisikan catatan anomali data sistemik ke BP jika berdampak pada kualitas retensi atau kohort.</bpmn:documentation>',
    '      <bpmn:incoming>F_bi_ya</bpmn:incoming>',
    '      <bpmn:outgoing>F_bi_4</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:endEvent id="BI_End_Sent" name="Temuan Anomali&#10;Terkirim">',
    '      <bpmn:incoming>F_bi_4</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_bi_1" sourceRef="BI_Timer" targetRef="BI_Task1" />',
    '    <bpmn:sequenceFlow id="F_bi_2" sourceRef="BI_Task1" targetRef="BI_Task2" />',
    '    <bpmn:sequenceFlow id="F_bi_3" sourceRef="BI_Task2" targetRef="BI_GW_Irisan" />',
    '    <bpmn:sequenceFlow id="F_bi_ya" name="Ya" sourceRef="BI_GW_Irisan" targetRef="BI_Send_Anomali" />',
    '    <bpmn:sequenceFlow id="F_bi_tidak" name="Tidak" sourceRef="BI_GW_Irisan" targetRef="BI_Task_Normal" />',
    '    <bpmn:sequenceFlow id="F_bi_4" sourceRef="BI_Send_Anomali" targetRef="BI_End_Sent" />',
    '    <bpmn:sequenceFlow id="F_bi_5" sourceRef="BI_Task_Normal" targetRef="BI_End_Normal" />',
    '  </bpmn:process>',
    '',
    '  <!-- ==================== PROSES 3: BP (Core Monitoring & RTL Formulator) ==================== -->',
    '  <bpmn:process id="Process_BP" name="Monitoring Retensi Mingguan, Investigasi BL, &amp; RTL" isExecutable="false">',
    '    <bpmn:startEvent id="BP_Timer" name="Jadwal Mingguan&#10;Monitoring Retensi">',
    '      <bpmn:timerEventDefinition id="TED_BP" />',
    '      <bpmn:outgoing>F_bp_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:userTask id="BP_Task1" name="Akses Langsung ERP &amp; Ekstraksi Data Kohort">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: BA]. BP membuka modul ERP Cohort secara mandiri dan mengunduh data mentah transaksi P1-P4 per cabang.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_1</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_2</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="BP_Task2" name="Analisis Metrik Kohort &amp; Identifikasi Flag Deviasi">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: BI, I: -]. Menganalisis rasio %Kum, pergerakan +Langkah, status isolir, dan mengkorelasikan anomali sistemik dari BI jika ada.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_2</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_3</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:exclusiveGateway id="BP_GW_Deviasi" name="Apakah Ditemukan&#10;Cabang Bermasalah?">',
    '      <bpmn:incoming>F_bp_3</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_dev_ya</bpmn:outgoing>',
    '      <bpmn:outgoing>F_bp_dev_no</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:userTask id="BP_Task3" name="Follow-up &amp; Klarifikasi Masalah ke Branch Leader (BL)">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: BL, I: -]. BP mengonfirmasi dan mengklarifikasi temuan deviasi dengan Branch Leader terkait penyebab drop dan kondisi riil operasional cabang.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_dev_ya</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_bl_done</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:exclusiveGateway id="BP_Merge_Klarifikasi" name="Konvergensi Alur&#10;Klarifikasi">',
    '      <bpmn:incoming>F_bp_dev_no</bpmn:incoming>',
    '      <bpmn:incoming>F_bp_bl_done</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_m1</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:userTask id="BP_Task4" name="Susun Laporan Mingguan Kualitas Retensi">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: BA]. Mengompilasi ringkasan performa cabang, status kohort, dan hasil klarifikasi BL ke laporan mingguan baku.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_m1</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_4</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="BP_Task5" name="Rancang Rencana Tindak Lanjut (RTL) Solutif">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: BA]. Merumuskan rencana tindakan korektif, tenggat waktu, PIC, dan rincian intervensi yang harus dilakukan.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_4</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_5</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:exclusiveGateway id="BP_GW_PCO" name="Apakah RTL Memerlukan&#10;Intervensi Coaching PCO?">',
    '      <bpmn:incoming>F_bp_5</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_pco_ya</bpmn:outgoing>',
    '      <bpmn:outgoing>F_bp_pco_no</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:sendTask id="BP_Send_PCO" name="Tugaskan Pelaksanaan RTL Coaching ke PCO">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: PCO]. Mengirimkan surat tugas dan panduan pelaksanaan RTL edukasi &amp; coaching ke PCO.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_pco_ya</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_pco_sent</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:exclusiveGateway id="BP_Merge_PCO" name="Konvergensi Mandat&#10;Coaching">',
    '      <bpmn:incoming>F_bp_pco_no</bpmn:incoming>',
    '      <bpmn:incoming>F_bp_pco_sent</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_m2</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:sendTask id="BP_Send_AUL" name="Kirim Laporan Mingguan &amp; RTL ke Tim Retensi">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. Menyerahkan bundel laporan mingguan dan dokumen RTL ke Tim Retensi (Aul) untuk penyusunan draf proyeksi awal.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_m2</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_6</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:sendTask id="BP_Send_BA" name="Kirim Laporan Mingguan &amp; RTL ke BA">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: BA]. Menyerahkan berkas temuan audit dan mandat RTL ke BA untuk verifikasi fisik dan audit kepatuhan lapangan.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_6</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_7</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:endEvent id="BP_End" name="Siklus Analisis &amp;&#10;RTL BP Selesai">',
    '      <bpmn:incoming>F_bp_7</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_bp_1" sourceRef="BP_Timer" targetRef="BP_Task1" />',
    '    <bpmn:sequenceFlow id="F_bp_2" sourceRef="BP_Task1" targetRef="BP_Task2" />',
    '    <bpmn:sequenceFlow id="F_bp_3" sourceRef="BP_Task2" targetRef="BP_GW_Deviasi" />',
    '    <bpmn:sequenceFlow id="F_bp_dev_ya" name="Ya" sourceRef="BP_GW_Deviasi" targetRef="BP_Task3" />',
    '    <bpmn:sequenceFlow id="F_bp_dev_no" name="Tidak" sourceRef="BP_GW_Deviasi" targetRef="BP_Merge_Klarifikasi" />',
    '    <bpmn:sequenceFlow id="F_bp_bl_done" sourceRef="BP_Task3" targetRef="BP_Merge_Klarifikasi" />',
    '    <bpmn:sequenceFlow id="F_bp_m1" sourceRef="BP_Merge_Klarifikasi" targetRef="BP_Task4" />',
    '    <bpmn:sequenceFlow id="F_bp_4" sourceRef="BP_Task4" targetRef="BP_Task5" />',
    '    <bpmn:sequenceFlow id="F_bp_5" sourceRef="BP_Task5" targetRef="BP_GW_PCO" />',
    '    <bpmn:sequenceFlow id="F_bp_pco_ya" name="Ya" sourceRef="BP_GW_PCO" targetRef="BP_Send_PCO" />',
    '    <bpmn:sequenceFlow id="F_bp_pco_no" name="Tidak" sourceRef="BP_GW_PCO" targetRef="BP_Merge_PCO" />',
    '    <bpmn:sequenceFlow id="F_bp_pco_sent" sourceRef="BP_Send_PCO" targetRef="BP_Merge_PCO" />',
    '    <bpmn:sequenceFlow id="F_bp_m2" sourceRef="BP_Merge_PCO" targetRef="BP_Send_AUL" />',
    '    <bpmn:sequenceFlow id="F_bp_6" sourceRef="BP_Send_AUL" targetRef="BP_Send_BA" />',
    '    <bpmn:sequenceFlow id="F_bp_7" sourceRef="BP_Send_BA" targetRef="BP_End" />',
    '  </bpmn:process>',
    '',
    '  <!-- ==================== PROSES 4: BA (Audit & Rekomendasi Kebijakan) ==================== -->',
    '  <bpmn:process id="Process_BA" name="Audit Lapangan, Konsolidasi, &amp; Rekomendasi Kebijakan" isExecutable="false">',
    '    <bpmn:startEvent id="BA_Start" name="Terima Laporan&#10;Mingguan &amp; RTL BP">',
    '      <bpmn:messageEventDefinition id="MED_BA_Start" messageRef="Msg_BP_BA" />',
    '      <bpmn:outgoing>F_ba_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:exclusiveGateway id="BA_GW_CekPCO" name="Apakah RTL Melibatkan&#10;Evaluasi PCO?">',
    '      <bpmn:incoming>F_ba_1</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_pco_ya</bpmn:outgoing>',
    '      <bpmn:outgoing>F_ba_pco_no</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:intermediateCatchEvent id="BA_Catch_PCO" name="Terima Laporan Hasil&#10;Coaching dari PCO">',
    '      <bpmn:messageEventDefinition id="MED_BA_Catch_PCO" messageRef="Msg_PCO_BA" />',
    '      <bpmn:incoming>F_ba_pco_ya</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_catch_done</bpmn:outgoing>',
    '    </bpmn:intermediateCatchEvent>',
    '    <bpmn:exclusiveGateway id="BA_Merge_PCO" name="Konvergensi Penerimaan&#10;Laporan PCO">',
    '      <bpmn:incoming>F_ba_pco_no</bpmn:incoming>',
    '      <bpmn:incoming>F_ba_catch_done</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_m1</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:userTask id="BA_Task1" name="Verifikasi Bukti Fisik Lapangan &amp; Konsolidasi Temuan">',
    '      <bpmn:documentation>RACI: [R: BA, A: BA, C: BP, I: Aul]. BA memverifikasi fisik berkas kontrak, bukti pembayaran kasir, dan mengonsolidasi temuan bersama hasil coaching PCO.</bpmn:documentation>',
    '      <bpmn:incoming>F_ba_m1</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_2</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="BA_Task2" name="Analisis Akar Masalah &amp; Rekomendasi Kebijakan">',
    '      <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: BP]. Mengidentifikasi akar penyebab kegagalan retensi cabang dan merumuskan rekomendasi penyesuaian kebijakan penegakan SOP.</bpmn:documentation>',
    '      <bpmn:incoming>F_ba_2</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_3</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:sendTask id="BA_Send_Retensi" name="Kirim Laporan Hasil Audit &amp; Rekomendasi ke Retensi">',
    '      <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: Aul]. Menyerahkan berita acara audit dan rekomendasi kebijakan operasional ke Tim Retensi (Aul) untuk finalisasi proyeksi.</bpmn:documentation>',
    '      <bpmn:incoming>F_ba_3</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_4</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:endEvent id="BA_End" name="Siklus Audit &amp;&#10;Rekomendasi Selesai">',
    '      <bpmn:incoming>F_ba_4</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_ba_1" sourceRef="BA_Start" targetRef="BA_GW_CekPCO" />',
    '    <bpmn:sequenceFlow id="F_ba_pco_ya" name="Ya" sourceRef="BA_GW_CekPCO" targetRef="BA_Catch_PCO" />',
    '    <bpmn:sequenceFlow id="F_ba_pco_no" name="Tidak" sourceRef="BA_GW_CekPCO" targetRef="BA_Merge_PCO" />',
    '    <bpmn:sequenceFlow id="F_ba_catch_done" sourceRef="BA_Catch_PCO" targetRef="BA_Merge_PCO" />',
    '    <bpmn:sequenceFlow id="F_ba_m1" sourceRef="BA_Merge_PCO" targetRef="BA_Task1" />',
    '    <bpmn:sequenceFlow id="F_ba_2" sourceRef="BA_Task1" targetRef="BA_Task2" />',
    '    <bpmn:sequenceFlow id="F_ba_3" sourceRef="BA_Task2" targetRef="BA_Send_Retensi" />',
    '    <bpmn:sequenceFlow id="F_ba_4" sourceRef="BA_Send_Retensi" targetRef="BA_End" />',
    '  </bpmn:process>',
    '',
    '  <!-- ==================== PROSES 5: PCO (Evaluasi Kompetensi & Coaching On-Demand) ==================== -->',
    '  <bpmn:process id="Process_PCO" name="Evaluasi Kompetensi &amp; Coaching SDM On-Demand" isExecutable="false">',
    '    <bpmn:startEvent id="PCO_Start" name="Terima Mandat RTL&#10;Coaching dari BP">',
    '      <bpmn:messageEventDefinition id="MED_PCO_Start" messageRef="Msg_BP_PCO" />',
    '      <bpmn:outgoing>F_pco_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:userTask id="PCO_Task1" name="Identifikasi Kesenjangan Pemahaman &amp; Skill SDM">',
    '      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BA]. Menilai kesenjangan pemahaman staf cabang terhadap skema isolir dan penagihan pelanggan.</bpmn:documentation>',
    '      <bpmn:incoming>F_pco_1</bpmn:incoming>',
    '      <bpmn:outgoing>F_pco_2</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="PCO_Task2" name="Laksanakan Sesi Bimbingan Teknis &amp; Coaching">',
    '      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: -]. Melakukan coaching terarah dan simulasi penanganan komplain pelanggan isolir.</bpmn:documentation>',
    '      <bpmn:incoming>F_pco_2</bpmn:incoming>',
    '      <bpmn:outgoing>F_pco_3</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="PCO_Task3" name="Evaluasi Pemahaman Pasca-Coaching &amp; Budaya">',
    '      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BA]. Mengukur peningkatan skor pemahaman menggunakan lembar observasi dan menyusun laporan evaluasi.</bpmn:documentation>',
    '      <bpmn:incoming>F_pco_3</bpmn:incoming>',
    '      <bpmn:outgoing>F_pco_4</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:sendTask id="PCO_Send_BA" name="Kirim Laporan Hasil Coaching ke BA">',
    '      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BA]. Mengirimkan berkas hasil evaluasi bimbingan teknis ke BA untuk dikonsolidasi dengan audit fisik.</bpmn:documentation>',
    '      <bpmn:incoming>F_pco_4</bpmn:incoming>',
    '      <bpmn:outgoing>F_pco_5</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:endEvent id="PCO_End" name="Pelaksanaan RTL&#10;Coaching Selesai">',
    '      <bpmn:incoming>F_pco_5</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_pco_1" sourceRef="PCO_Start" targetRef="PCO_Task1" />',
    '    <bpmn:sequenceFlow id="F_pco_2" sourceRef="PCO_Task1" targetRef="PCO_Task2" />',
    '    <bpmn:sequenceFlow id="F_pco_3" sourceRef="PCO_Task2" targetRef="PCO_Task3" />',
    '    <bpmn:sequenceFlow id="F_pco_4" sourceRef="PCO_Task3" targetRef="PCO_Send_BA" />',
    '    <bpmn:sequenceFlow id="F_pco_5" sourceRef="PCO_Send_BA" targetRef="PCO_End" />',
    '  </bpmn:process>',
    '',
    '  <!-- ==================== DIAGRAM TATA LETAK GRAFIS (BPMNDI) ==================== -->',
    '  <bpmndi:BPMNDiagram id="BPMNDiagram_1">',
    '    <bpmndi:BPMNPlane id="BPMNPlane_1" bpmnElement="Collaboration_Monitoring_Retensi">'
]

# Tambahkan shapes
for k, s in shapes.items():
    b = s['box']
    xml_lines.append(f'      <bpmndi:BPMNShape id="Shape_{k}" bpmnElement="{k}">')
    xml_lines.append(f'        <dc:Bounds x="{b[0]}" y="{b[1]}" width="{b[2]}" height="{b[3]}" />')
    if s.get('label'):
        lb = s['label']
        xml_lines.append(f'        <bpmndi:BPMNLabel>')
        xml_lines.append(f'          <dc:Bounds x="{lb[0]}" y="{lb[1]}" width="{lb[2]}" height="{lb[3]}" />')
        xml_lines.append(f'        </bpmndi:BPMNLabel>')
    xml_lines.append('      </bpmndi:BPMNShape>')

# Tambahkan edges
for ek, wps in edges.items():
    xml_lines.append(f'      <bpmndi:BPMNEdge id="Edge_{ek}" bpmnElement="{ek}">')
    for wp in wps:
        xml_lines.append(f'        <di:waypoint x="{wp[0]}" y="{wp[1]}" />')
    xml_lines.append('      </bpmndi:BPMNEdge>')

xml_lines.extend([
    '    </bpmndi:BPMNPlane>',
    '  </bpmndi:BPMNDiagram>',
    '</bpmn:definitions>'
])

xml_output = '\n'.join(xml_lines)
target_path = os.path.join('DELIVERABLES', 'DWP-KNOWLEDGE-BASE', 'MONITORING-RETENSI-KOLABORATIF.bpmn')

with open(target_path, 'w', encoding='utf-8') as f:
    f.write(xml_output)

print(f'BPMN XML successfully synthesized to: {target_path}')
print(f'Total size: {len(xml_output)} bytes ({len(xml_lines)} lines)')
