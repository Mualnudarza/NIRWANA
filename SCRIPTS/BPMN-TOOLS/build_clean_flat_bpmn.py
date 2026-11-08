# Builder script for clean, flat, non-nested BPMN 2.0 Collaborative Model
# File: DELIVERABLES/DWP-KNOWLEDGE-BASE/MONITORING-RETENSI-KOLABORATIF.bpmn
# Adheres 100% to User instructions:
# 1. No nested sub-processes opening tabs (flat, direct tasks on pool canvas)
# 2. All notations fully connected (no deadlocks, no floating catch events)
# 3. Aul is Retention Team (Tim Retensi), not Decision Maker (DM)
# 4. Chronological flow: BP analyzes cohort -> follow-up BL -> compiles report -> formulates RTL -> reports to BA/PCO for execution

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

# Pools (Participants)
shapes['Participant_AUL'] = {'box': (60, 40, 3200, 180), 'is_part': True}
shapes['Participant_BI']  = {'box': (60, 270, 3200, 220), 'is_part': True}
shapes['Participant_BP']  = {'box': (60, 540, 3200, 460), 'is_part': True}
shapes['Participant_BA']  = {'box': (60, 1050, 3200, 200), 'is_part': True}
shapes['Participant_PCO'] = {'box': (60, 1300, 3200, 200), 'is_part': True}

# POOL 1: AUL (Tim Retensi - Review & Sinkronisasi)
shapes['AUL_Start']  = {'box': (1532, 112, 36, 36), 'label': (1490, 155, 120, 27)}
shapes['AUL_Review'] = {'box': (1640, 95, 150, 70)}
shapes['AUL_Arsip']  = {'box': (1850, 95, 150, 70)}
shapes['AUL_End']    = {'box': (2060, 112, 36, 36), 'label': (2035, 155, 86, 27)}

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
shapes['BP_Task2']             = {'box': (440, 680, 140, 70)}
shapes['BP_GW_Deviasi']        = {'box': (630, 690, 50, 50), 'label': (595, 650, 120, 27)}
shapes['BP_Task3']             = {'box': (730, 580, 150, 70)} # Followup BL (upper tier)
shapes['BP_Merge_Klarifikasi'] = {'box': (930, 690, 50, 50), 'label': (895, 650, 120, 27)}
shapes['BP_Task4']             = {'box': (1030, 680, 140, 70)} # Susun Laporan Mingguan
shapes['BP_Task5']             = {'box': (1220, 680, 140, 70)} # Rancang RTL
shapes['BP_Send_Laporan']      = {'box': (1410, 680, 140, 70)} # Kirim Laporan & RTL ke Aul
shapes['BP_GW_RTL']            = {'box': (1600, 690, 50, 50), 'label': (1565, 650, 120, 27)}
shapes['BP_Split_RTL']         = {'box': (1710, 690, 50, 50), 'label': (1675, 650, 120, 27)}

# Jalur PCO (Lower Tier: y=750..820)
shapes['BP_Send_PCO']          = {'box': (1820, 750, 130, 70)}
shapes['BP_Catch_PCO']         = {'box': (2010, 767, 36, 36), 'label': (1985, 810, 86, 27)}

# Jalur BA (Upper Tier: y=610..680)
shapes['BP_Send_BA']           = {'box': (2110, 610, 130, 70)}
shapes['BP_Catch_BA']          = {'box': (2300, 627, 36, 36), 'label': (2275, 590, 86, 27)}

shapes['BP_Join_RTL']          = {'box': (2430, 690, 50, 50), 'label': (2395, 650, 120, 27)}
shapes['BP_Merge_RTL']         = {'box': (2540, 690, 50, 50), 'label': (2505, 650, 120, 27)}
shapes['BP_Task6']             = {'box': (2650, 680, 140, 70)} # Perbarui Issue Register & Tutup Kasus
shapes['BP_End']               = {'box': (2850, 697, 36, 36), 'label': (2825, 740, 86, 27)}

# POOL 4: BA (Branch Auditor / Investigasi Lapangan On-Demand)
shapes['BA_Start'] = {'box': (2157, 1132, 36, 36), 'label': (2125, 1175, 100, 27)}
shapes['BA_Task1'] = {'box': (2250, 1115, 140, 70)}
shapes['BA_Task2'] = {'box': (2440, 1115, 140, 70)}
shapes['BA_Task3'] = {'box': (2630, 1115, 140, 70)}
shapes['BA_Send']  = {'box': (2820, 1115, 140, 70)}
shapes['BA_End']   = {'box': (3020, 1132, 36, 36), 'label': (2995, 1175, 86, 27)}

# POOL 5: PCO (People & Culture / Edukasi & Coaching On-Demand)
shapes['PCO_Start'] = {'box': (1867, 1382, 36, 36), 'label': (1835, 1425, 100, 27)}
shapes['PCO_Task1'] = {'box': (1960, 1365, 140, 70)}
shapes['PCO_Task2'] = {'box': (2150, 1365, 140, 70)}
shapes['PCO_Task3'] = {'box': (2340, 1365, 140, 70)}
shapes['PCO_Send']  = {'box': (2530, 1365, 140, 70)}
shapes['PCO_End']   = {'box': (2730, 1382, 36, 36), 'label': (2705, 1425, 86, 27)}

# ==================== 2. DEFINISI EDGES & WAYPOINTS ORTOGONAL ====================

# POOL 1: AUL
edges['F_aul_1'] = [right_center(shapes['AUL_Start']['box']), left_center(shapes['AUL_Review']['box'])]
edges['F_aul_2'] = [right_center(shapes['AUL_Review']['box']), left_center(shapes['AUL_Arsip']['box'])]
edges['F_aul_3'] = [right_center(shapes['AUL_Arsip']['box']), left_center(shapes['AUL_End']['box'])]

# POOL 2: BI
edges['F_bi_1']     = [right_center(shapes['BI_Timer']['box']), left_center(shapes['BI_Task1']['box'])]
edges['F_bi_2']     = [right_center(shapes['BI_Task1']['box']), left_center(shapes['BI_Task2']['box'])]
edges['F_bi_3']     = [right_center(shapes['BI_Task2']['box']), left_center(shapes['BI_GW_Irisan']['box'])]
edges['F_bi_ya']    = [(685, 405), (685, 410), (760, 410)]
edges['F_bi_tidak'] = [(685, 355), (685, 310), (760, 310)]
edges['F_bi_4']     = [right_center(shapes['BI_Send_Anomali']['box']), left_center(shapes['BI_End_Sent']['box'])]
edges['F_bi_5']     = [right_center(shapes['BI_Task_Normal']['box']), left_center(shapes['BI_End_Normal']['box'])]

# POOL 3: BP
edges['F_bp_1']        = [right_center(shapes['BP_Timer']['box']), left_center(shapes['BP_Task1']['box'])]
edges['F_bp_2']        = [right_center(shapes['BP_Task1']['box']), left_center(shapes['BP_Task2']['box'])]
edges['F_bp_3']        = [right_center(shapes['BP_Task2']['box']), left_center(shapes['BP_GW_Deviasi']['box'])]
edges['F_bp_dev_ya']   = [(655, 690), (655, 615), (730, 615)] # Ke Task 3 Followup BL
edges['F_bp_dev_no']   = [(680, 715), (930, 715)]              # Bypass langsung ke merge
edges['F_bp_bl_done']  = [(880, 615), (955, 615), (955, 690)] # Dari Task 3 ke merge
edges['F_bp_m1']       = [right_center(shapes['BP_Merge_Klarifikasi']['box']), left_center(shapes['BP_Task4']['box'])]
edges['F_bp_4']        = [right_center(shapes['BP_Task4']['box']), left_center(shapes['BP_Task5']['box'])]
edges['F_bp_5']        = [right_center(shapes['BP_Task5']['box']), left_center(shapes['BP_Send_Laporan']['box'])]
edges['F_bp_6']        = [right_center(shapes['BP_Send_Laporan']['box']), left_center(shapes['BP_GW_RTL']['box'])]
edges['F_bp_rtl_ya']   = [right_center(shapes['BP_GW_RTL']['box']), left_center(shapes['BP_Split_RTL']['box'])]
edges['F_bp_rtl_no']   = [(1625, 740), (1625, 870), (2565, 870), (2565, 740)] # Bypass bawah
edges['F_bp_split_pco']= [(1735, 740), (1735, 785), (1820, 785)]
edges['F_bp_split_ba'] = [(1735, 690), (1735, 645), (2110, 645)]
edges['F_bp_to_cpco']  = [right_center(shapes['BP_Send_PCO']['box']), left_center(shapes['BP_Catch_PCO']['box'])]
edges['F_bp_to_cba']   = [right_center(shapes['BP_Send_BA']['box']), left_center(shapes['BP_Catch_BA']['box'])]
edges['F_bp_j_pco']    = [(2046, 785), (2455, 785), (2455, 740)]
edges['F_bp_j_ba']     = [(2336, 645), (2455, 645), (2455, 690)]
edges['F_bp_m2']       = [right_center(shapes['BP_Join_RTL']['box']), left_center(shapes['BP_Merge_RTL']['box'])]
edges['F_bp_7']        = [right_center(shapes['BP_Merge_RTL']['box']), left_center(shapes['BP_Task6']['box'])]
edges['F_bp_8']        = [right_center(shapes['BP_Task6']['box']), left_center(shapes['BP_End']['box'])]

# POOL 4: BA
edges['F_ba_1'] = [right_center(shapes['BA_Start']['box']), left_center(shapes['BA_Task1']['box'])]
edges['F_ba_2'] = [right_center(shapes['BA_Task1']['box']), left_center(shapes['BA_Task2']['box'])]
edges['F_ba_3'] = [right_center(shapes['BA_Task2']['box']), left_center(shapes['BA_Task3']['box'])]
edges['F_ba_4'] = [right_center(shapes['BA_Task3']['box']), left_center(shapes['BA_Send']['box'])]
edges['F_ba_5'] = [right_center(shapes['BA_Send']['box']), left_center(shapes['BA_End']['box'])]

# POOL 5: PCO
edges['F_pco_1'] = [right_center(shapes['PCO_Start']['box']), left_center(shapes['PCO_Task1']['box'])]
edges['F_pco_2'] = [right_center(shapes['PCO_Task1']['box']), left_center(shapes['PCO_Task2']['box'])]
edges['F_pco_3'] = [right_center(shapes['PCO_Task2']['box']), left_center(shapes['PCO_Task3']['box'])]
edges['F_pco_4'] = [right_center(shapes['PCO_Task3']['box']), left_center(shapes['PCO_Send']['box'])]
edges['F_pco_5'] = [right_center(shapes['PCO_Send']['box']), left_center(shapes['PCO_End']['box'])]

# ==================== 3. MESSAGE FLOWS (ANTAR-POOL) ====================

# 1. BI -> BP (Temuan Anomali Terkait Kohort dari BI ke BP_Task2)
edges['MF_BI_BP'] = [(830, 445), (830, 515), (510, 515), (510, 680)]

# 2. BP -> Aul (Kirim Laporan Mingguan & RTL ke Tim Retensi Aul)
edges['MF_BP_AUL'] = [(1480, 680), (1480, 515), (1550, 515), (1550, 148)]

# 3. BP -> BA (Instruksi RTL Investigasi ke BA)
edges['MF_BP_BA'] = [(2175, 680), (2175, 1132)]

# 4. BP -> PCO (Instruksi RTL Coaching ke PCO)
edges['MF_BP_PCO'] = [(1885, 820), (1885, 1382)]

# 5. BA -> BP (Laporan Hasil Investigasi BA ke BP_Catch_BA)
edges['MF_BA_BP'] = [(2890, 1115), (2890, 1025), (2318, 1025), (2318, 663)]

# 6. PCO -> BP (Laporan Hasil Coaching PCO ke BP_Catch_PCO)
edges['MF_PCO_BP'] = [(2600, 1365), (2600, 1275), (1850, 1275), (1850, 1025), (2028, 1025), (2028, 803)]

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
    '  id="Definitions_Monitoring_Retensi_Kolaboratif_V3"',
    '  targetNamespace="http://bpmn.io/schema/bpmn"',
    '  exporter="Camunda Modeler / MUALNURDARZA Framework"',
    '  exporterVersion="5.20.0">',
    '',
    '  <!-- ==================== PESAN-PESAN LINTAS POOL (MESSAGES) ==================== -->',
    '  <bpmn:message id="Msg_BI_Anomali" name="Catatan Temuan Anomali Kohort dari BI" />',
    '  <bpmn:message id="Msg_BP_AUL" name="Laporan Mingguan Kualitas Retensi &amp; RTL" />',
    '  <bpmn:message id="Msg_BP_BA" name="Mandat RTL Investigasi Lapangan ke BA" />',
    '  <bpmn:message id="Msg_BP_PCO" name="Mandat RTL Coaching &amp; Refreshment ke PCO" />',
    '  <bpmn:message id="Msg_BA_BP" name="Laporan Hasil Investigasi Lapangan BA" />',
    '  <bpmn:message id="Msg_PCO_BP" name="Laporan Hasil Evaluasi Coaching PCO" />',
    '',
    '  <!-- ==================== WADAH KOLABORASI MULTI-POOL (LV1) ==================== -->',
    '  <bpmn:collaboration id="Collaboration_Monitoring_Retensi">',
    '    <bpmn:participant id="Participant_AUL" name="Aul (Tim Retensi)" processRef="Process_AUL" />',
    '    <bpmn:participant id="Participant_BI" name="BI (Business Intelligence / Macro Analytics)" processRef="Process_BI" />',
    '    <bpmn:participant id="Participant_BP" name="BP (Business Partner / Core Monitoring &amp; RTL)" processRef="Process_BP" />',
    '    <bpmn:participant id="Participant_BA" name="BA (Branch Auditor / Investigasi Lapangan On-Demand)" processRef="Process_BA" />',
    '    <bpmn:participant id="Participant_PCO" name="PCO (People &amp; Culture / Edukasi &amp; Coaching On-Demand)" processRef="Process_PCO" />',
    '',
    '    <!-- Message Flows -->',
    '    <bpmn:messageFlow id="MF_BI_BP" name="Temuan Anomali BI" sourceRef="BI_Send_Anomali" targetRef="BP_Task2" messageRef="Msg_BI_Anomali" />',
    '    <bpmn:messageFlow id="MF_BP_AUL" name="Laporan Mingguan &amp; RTL" sourceRef="BP_Send_Laporan" targetRef="AUL_Start" messageRef="Msg_BP_AUL" />',
    '    <bpmn:messageFlow id="MF_BP_BA" name="Mandat RTL Investigasi" sourceRef="BP_Send_BA" targetRef="BA_Start" messageRef="Msg_BP_BA" />',
    '    <bpmn:messageFlow id="MF_BP_PCO" name="Mandat RTL Coaching" sourceRef="BP_Send_PCO" targetRef="PCO_Start" messageRef="Msg_BP_PCO" />',
    '    <bpmn:messageFlow id="MF_BA_BP" name="Laporan Hasil Investigasi" sourceRef="BA_Send" targetRef="BP_Catch_BA" messageRef="Msg_BA_BP" />',
    '    <bpmn:messageFlow id="MF_PCO_BP" name="Laporan Hasil Coaching" sourceRef="PCO_Send" targetRef="BP_Catch_PCO" messageRef="Msg_PCO_BP" />',
    '  </bpmn:collaboration>',
    '',
    '  <!-- ==================== PROSES 1: AUL (Tim Retensi - Review & Sinkronisasi) ==================== -->',
    '  <bpmn:process id="Process_AUL" name="Tata Kelola &amp; Sinkronisasi Program Retensi" isExecutable="false">',
    '    <bpmn:startEvent id="AUL_Start" name="Terima Laporan&#10;Mingguan Retensi &amp; RTL">',
    '      <bpmn:messageEventDefinition id="MED_AUL_Start" messageRef="Msg_BP_AUL" />',
    '      <bpmn:outgoing>F_aul_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:userTask id="AUL_Review" name="Review Laporan &amp; Sinkronisasi Program Retensi">',
    '      <bpmn:documentation>RACI: [R: Aul, A: Aul, C: BP, I: -]. Tim Retensi mereview tren perbaikan kohort mingguan, mengevaluasi RTL yang disusun BP, dan memastikan sinkronisasi target retensi HO.</bpmn:documentation>',
    '      <bpmn:incoming>F_aul_1</bpmn:incoming>',
    '      <bpmn:outgoing>F_aul_2</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="AUL_Arsip" name="Dokumentasikan Log Capaian &amp; Register Program">',
    '      <bpmn:documentation>RACI: [R: Aul, A: Aul, C: -, I: BP]. Memperbarui master register program retensi dan mendokumentasikan rekapitulasi progres mingguan.</bpmn:documentation>',
    '      <bpmn:incoming>F_aul_2</bpmn:incoming>',
    '      <bpmn:outgoing>F_aul_3</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:endEvent id="AUL_End" name="Siklus Review&#10;Selesai">',
    '      <bpmn:incoming>F_aul_3</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_aul_1" sourceRef="AUL_Start" targetRef="AUL_Review" />',
    '    <bpmn:sequenceFlow id="F_aul_2" sourceRef="AUL_Review" targetRef="AUL_Arsip" />',
    '    <bpmn:sequenceFlow id="F_aul_3" sourceRef="AUL_Arsip" targetRef="AUL_End" />',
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
    '  <!-- ==================== PROSES 3: BP (Core Monitoring & RTL Coordinator) ==================== -->',
    '  <bpmn:process id="Process_BP" name="Monitoring Retensi Mingguan, Investigasi BL, &amp; RTL" isExecutable="false">',
    '    <bpmn:startEvent id="BP_Timer" name="Jadwal Mingguan&#10;Monitoring Retensi">',
    '      <bpmn:timerEventDefinition id="TED_BP" />',
    '      <bpmn:outgoing>F_bp_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:userTask id="BP_Task1" name="Akses Langsung ERP &amp; Ekstraksi Data Kohort">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. BP membuka modul ERP Cohort secara mandiri dan mengunduh data mentah transaksi P1-P4 per cabang.</bpmn:documentation>',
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
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. Mengompilasi ringkasan performa cabang, status kohort, dan hasil klarifikasi BL ke laporan mingguan baku.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_m1</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_4</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="BP_Task5" name="Rancang Rencana Tindak Lanjut (RTL) Solutif">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. Merumuskan rencana tindakan korektif, tenggat waktu, PIC, dan rincian intervensi yang harus dilakukan.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_4</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_5</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:sendTask id="BP_Send_Laporan" name="Kirim Laporan Mingguan &amp; RTL ke Tim Retensi (Aul)">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. Menyerahkan bundel laporan mingguan dan dokumen RTL ke Tim Retensi (Aul) untuk sinkronisasi.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_5</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_6</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:exclusiveGateway id="BP_GW_RTL" name="Apakah RTL Memerlukan&#10;Tindakan BA / PCO?">',
    '      <bpmn:incoming>F_bp_6</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_rtl_ya</bpmn:outgoing>',
    '      <bpmn:outgoing>F_bp_rtl_no</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:parallelGateway id="BP_Split_RTL" name="Distribusikan Tugas&#10;Pelaksanaan RTL">',
    '      <bpmn:incoming>F_bp_rtl_ya</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_split_ba</bpmn:outgoing>',
    '      <bpmn:outgoing>F_bp_split_pco</bpmn:outgoing>',
    '    </bpmn:parallelGateway>',
    '    <bpmn:sendTask id="BP_Send_BA" name="Tugaskan Pelaksanaan RTL Investigasi ke BA">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: BA]. Mengirimkan surat tugas dan panduan pelaksanaan RTL investigasi lapangan ke BA.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_split_ba</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_to_cba</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:intermediateCatchEvent id="BP_Catch_BA" name="Terima Laporan&#10;Hasil Investigasi BA">',
    '      <bpmn:messageEventDefinition id="MED_BP_BA" messageRef="Msg_BA_BP" />',
    '      <bpmn:incoming>F_bp_to_cba</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_j_ba</bpmn:outgoing>',
    '    </bpmn:intermediateCatchEvent>',
    '    <bpmn:sendTask id="BP_Send_PCO" name="Tugaskan Pelaksanaan RTL Coaching ke PCO">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: PCO]. Mengirimkan surat tugas dan panduan pelaksanaan RTL edukasi &amp; coaching ke PCO.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_split_pco</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_to_cpco</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:intermediateCatchEvent id="BP_Catch_PCO" name="Terima Laporan&#10;Hasil Coaching PCO">',
    '      <bpmn:messageEventDefinition id="MED_BP_PCO" messageRef="Msg_PCO_BP" />',
    '      <bpmn:incoming>F_bp_to_cpco</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_j_pco</bpmn:outgoing>',
    '    </bpmn:intermediateCatchEvent>',
    '    <bpmn:parallelGateway id="BP_Join_RTL" name="Konsolidasi Hasil&#10;Pelaksanaan RTL">',
    '      <bpmn:incoming>F_bp_j_ba</bpmn:incoming>',
    '      <bpmn:incoming>F_bp_j_pco</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_m2</bpmn:outgoing>',
    '    </bpmn:parallelGateway>',
    '    <bpmn:exclusiveGateway id="BP_Merge_RTL" name="Konvergensi Hasil&#10;Pelaksanaan RTL">',
    '      <bpmn:incoming>F_bp_rtl_no</bpmn:incoming>',
    '      <bpmn:incoming>F_bp_m2</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_7</bpmn:outgoing>',
    '    </bpmn:exclusiveGateway>',
    '    <bpmn:userTask id="BP_Task6" name="Perbarui Issue Register &amp; Tutup Kasus Mingguan">',
    '      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: All]. Mencatat status akhir penyelesaian RTL ke issue register dan menutup siklus audit mingguan.</bpmn:documentation>',
    '      <bpmn:incoming>F_bp_7</bpmn:incoming>',
    '      <bpmn:outgoing>F_bp_8</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:endEvent id="BP_End" name="Siklus Monitoring&#10;&amp; RTL Selesai">',
    '      <bpmn:incoming>F_bp_8</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_bp_1" sourceRef="BP_Timer" targetRef="BP_Task1" />',
    '    <bpmn:sequenceFlow id="F_bp_2" sourceRef="BP_Task1" targetRef="BP_Task2" />',
    '    <bpmn:sequenceFlow id="F_bp_3" sourceRef="BP_Task2" targetRef="BP_GW_Deviasi" />',
    '    <bpmn:sequenceFlow id="F_bp_dev_ya" name="Ya" sourceRef="BP_GW_Deviasi" targetRef="BP_Task3" />',
    '    <bpmn:sequenceFlow id="F_bp_dev_no" name="Tidak" sourceRef="BP_GW_Deviasi" targetRef="BP_Merge_Klarifikasi" />',
    '    <bpmn:sequenceFlow id="F_bp_bl_done" sourceRef="BP_Task3" targetRef="BP_Merge_Klarifikasi" />',
    '    <bpmn:sequenceFlow id="F_bp_m1" sourceRef="BP_Merge_Klarifikasi" targetRef="BP_Task4" />',
    '    <bpmn:sequenceFlow id="F_bp_4" sourceRef="BP_Task4" targetRef="BP_Task5" />',
    '    <bpmn:sequenceFlow id="F_bp_5" sourceRef="BP_Task5" targetRef="BP_Send_Laporan" />',
    '    <bpmn:sequenceFlow id="F_bp_6" sourceRef="BP_Send_Laporan" targetRef="BP_GW_RTL" />',
    '    <bpmn:sequenceFlow id="F_bp_rtl_ya" name="Ya" sourceRef="BP_GW_RTL" targetRef="BP_Split_RTL" />',
    '    <bpmn:sequenceFlow id="F_bp_rtl_no" name="Tidak" sourceRef="BP_GW_RTL" targetRef="BP_Merge_RTL" />',
    '    <bpmn:sequenceFlow id="F_bp_split_ba" name="Investigasi Proses" sourceRef="BP_Split_RTL" targetRef="BP_Send_BA" />',
    '    <bpmn:sequenceFlow id="F_bp_split_pco" name="Coaching SDM" sourceRef="BP_Split_RTL" targetRef="BP_Send_PCO" />',
    '    <bpmn:sequenceFlow id="F_bp_to_cba" sourceRef="BP_Send_BA" targetRef="BP_Catch_BA" />',
    '    <bpmn:sequenceFlow id="F_bp_to_cpco" sourceRef="BP_Send_PCO" targetRef="BP_Catch_PCO" />',
    '    <bpmn:sequenceFlow id="F_bp_j_ba" sourceRef="BP_Catch_BA" targetRef="BP_Join_RTL" />',
    '    <bpmn:sequenceFlow id="F_bp_j_pco" sourceRef="BP_Catch_PCO" targetRef="BP_Join_RTL" />',
    '    <bpmn:sequenceFlow id="F_bp_m2" sourceRef="BP_Join_RTL" targetRef="BP_Merge_RTL" />',
    '    <bpmn:sequenceFlow id="F_bp_7" sourceRef="BP_Merge_RTL" targetRef="BP_Task6" />',
    '    <bpmn:sequenceFlow id="F_bp_8" sourceRef="BP_Task6" targetRef="BP_End" />',
    '  </bpmn:process>',
    '',
    '  <!-- ==================== PROSES 4: BA (Investigasi Lapangan On-Demand) ==================== -->',
    '  <bpmn:process id="Process_BA" name="Investigasi Lapangan &amp; Audit Kepatuhan On-Demand" isExecutable="false">',
    '    <bpmn:startEvent id="BA_Start" name="Terima Mandat RTL&#10;Investigasi dari BP">',
    '      <bpmn:messageEventDefinition id="MED_BA_Start" messageRef="Msg_BP_BA" />',
    '      <bpmn:outgoing>F_ba_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:userTask id="BA_Task1" name="Verifikasi Bukti Fisik Kontrak &amp; Log Sistem">',
    '      <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: BP]. Memeriksa berkas fisik langganan, bukti pembayaran kasir, dan log kunjungan fisik teknisi/sales.</bpmn:documentation>',
    '      <bpmn:incoming>F_ba_1</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_2</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="BA_Task2" name="Wawancara Staf Cabang &amp; Observasi Kepatuhan">',
    '      <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: -]. Mewawancarai Account Executive dan Supervisor terkait ketidakpatuhan SOP visit dan janji promo di luar ketentuan.</bpmn:documentation>',
    '      <bpmn:incoming>F_ba_2</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_3</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="BA_Task3" name="Analisis Akar Masalah &amp; Rekomendasi Investigasi">',
    '      <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: BP]. Mengidentifikasi akar penyebab anomali proses dan menyusun berita acara hasil pemeriksaan.</bpmn:documentation>',
    '      <bpmn:incoming>F_ba_3</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_4</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:sendTask id="BA_Send" name="Kirim Laporan Hasil Investigasi ke BP">',
    '      <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: BP]. Menyerahkan berita acara hasil investigasi lapangan kepada BP.</bpmn:documentation>',
    '      <bpmn:incoming>F_ba_4</bpmn:incoming>',
    '      <bpmn:outgoing>F_ba_5</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:endEvent id="BA_End" name="Pelaksanaan RTL&#10;Investigasi Selesai">',
    '      <bpmn:incoming>F_ba_5</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_ba_1" sourceRef="BA_Start" targetRef="BA_Task1" />',
    '    <bpmn:sequenceFlow id="F_ba_2" sourceRef="BA_Task1" targetRef="BA_Task2" />',
    '    <bpmn:sequenceFlow id="F_ba_3" sourceRef="BA_Task2" targetRef="BA_Task3" />',
    '    <bpmn:sequenceFlow id="F_ba_4" sourceRef="BA_Task3" targetRef="BA_Send" />',
    '    <bpmn:sequenceFlow id="F_ba_5" sourceRef="BA_Send" targetRef="BA_End" />',
    '  </bpmn:process>',
    '',
    '  <!-- ==================== PROSES 5: PCO (Evaluasi Kompetensi & Coaching On-Demand) ==================== -->',
    '  <bpmn:process id="Process_PCO" name="Evaluasi Kompetensi &amp; Coaching SDM On-Demand" isExecutable="false">',
    '    <bpmn:startEvent id="PCO_Start" name="Terima Mandat RTL&#10;Coaching dari BP">',
    '      <bpmn:messageEventDefinition id="MED_PCO_Start" messageRef="Msg_BP_PCO" />',
    '      <bpmn:outgoing>F_pco_1</bpmn:outgoing>',
    '    </bpmn:startEvent>',
    '    <bpmn:userTask id="PCO_Task1" name="Identifikasi Kesenjangan Pemahaman &amp; Skill SDM">',
    '      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BP]. Menilai kesenjangan pemahaman staf cabang terhadap skema isolir dan penagihan pelanggan.</bpmn:documentation>',
    '      <bpmn:incoming>F_pco_1</bpmn:incoming>',
    '      <bpmn:outgoing>F_pco_2</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="PCO_Task2" name="Laksanakan Sesi Bimbingan Teknis &amp; Coaching">',
    '      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: -]. Melakukan coaching terarah dan simulasi penanganan komplain pelanggan isolir.</bpmn:documentation>',
    '      <bpmn:incoming>F_pco_2</bpmn:incoming>',
    '      <bpmn:outgoing>F_pco_3</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:userTask id="PCO_Task3" name="Evaluasi Pemahaman Pasca-Coaching &amp; Budaya">',
    '      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BP]. Mengukur peningkatan skor pemahaman menggunakan lembar observasi dan menyusun rencana penguatan budaya mutu.</bpmn:documentation>',
    '      <bpmn:incoming>F_pco_3</bpmn:incoming>',
    '      <bpmn:outgoing>F_pco_4</bpmn:outgoing>',
    '    </bpmn:userTask>',
    '    <bpmn:sendTask id="PCO_Send" name="Kirim Laporan Hasil Coaching ke BP">',
    '      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BP]. Mengirimkan laporan hasil bimbingan teknis dan evaluasi pemahaman staf ke BP.</bpmn:documentation>',
    '      <bpmn:incoming>F_pco_4</bpmn:incoming>',
    '      <bpmn:outgoing>F_pco_5</bpmn:outgoing>',
    '    </bpmn:sendTask>',
    '    <bpmn:endEvent id="PCO_End" name="Pelaksanaan RTL&#10;Coaching Selesai">',
    '      <bpmn:incoming>F_pco_5</bpmn:incoming>',
    '    </bpmn:endEvent>',
    '    <bpmn:sequenceFlow id="F_pco_1" sourceRef="PCO_Start" targetRef="PCO_Task1" />',
    '    <bpmn:sequenceFlow id="F_pco_2" sourceRef="PCO_Task1" targetRef="PCO_Task2" />',
    '    <bpmn:sequenceFlow id="F_pco_3" sourceRef="PCO_Task2" targetRef="PCO_Task3" />',
    '    <bpmn:sequenceFlow id="F_pco_4" sourceRef="PCO_Task3" targetRef="PCO_Send" />',
    '    <bpmn:sequenceFlow id="F_pco_5" sourceRef="PCO_Send" targetRef="PCO_End" />',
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
