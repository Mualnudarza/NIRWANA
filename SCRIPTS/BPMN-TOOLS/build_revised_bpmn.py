# Verification script for revised 5-pool collaborative BPMN geometry
shapes = {}

# Pools
shapes['Participant_AUL'] = {'box': (0, 0, 4800, 180), 'is_part': True}
shapes['Participant_BI']  = {'box': (0, 240, 4800, 300), 'is_part': True}
shapes['Participant_BP']  = {'box': (0, 600, 4800, 760), 'is_part': True}
shapes['Participant_BA']  = {'box': (0, 1420, 4800, 360), 'is_part': True}
shapes['Participant_PCO'] = {'box': (0, 1840, 4800, 360), 'is_part': True}

# ==================== POOL 2: BI (Macro ERP Analytics) ====================
shapes['BI_Timer'] = {'box': (80, 372, 36, 36), 'label': (50, 415, 96, 40)}
shapes['BI_SP_Macro'] = {'box': (170, 290, 500, 200), 'is_sub': True}
shapes['BIm_s'] = {'box': (195, 372, 36, 36)}
shapes['BIm_t1'] = {'box': (260, 355, 120, 70)}
shapes['BIm_t2'] = {'box': (410, 355, 120, 70)}
shapes['BIm_e'] = {'box': (560, 372, 36, 36)}

shapes['BI_GW_Irisan'] = {'box': (720, 365, 50, 50), 'label': (690, 330, 110, 27)}
shapes['BI_Send_Anomali'] = {'box': (820, 355, 130, 70)}
shapes['BI_End_Normal'] = {'box': (820, 452, 36, 36), 'label': (800, 495, 80, 27)}
shapes['BI_End_Sent'] = {'box': (1000, 372, 36, 36), 'label': (980, 415, 80, 27)}

# ==================== POOL 3: BP (Core Weekly Monitoring & Reporting) ====================
shapes['BP_Timer'] = {'box': (80, 722, 36, 36), 'label': (50, 765, 96, 40)}

shapes['BP_SP1'] = {'box': (170, 640, 620, 200), 'is_sub': True}
shapes['P1_s'] = {'box': (195, 722, 36, 36)}
shapes['P1_t1'] = {'box': (260, 705, 120, 70)}
shapes['P1_t2'] = {'box': (410, 705, 120, 70)}
shapes['P1_t3'] = {'box': (560, 705, 120, 70)}
shapes['P1_e'] = {'box': (710, 722, 36, 36)}

shapes['Ann_BP_ERP'] = {'box': (170, 860, 280, 65)}
shapes['Ann_BP_Visit'] = {'box': (480, 860, 280, 65)}

shapes['BP_Catch_BI'] = {'box': (867, 630, 36, 36), 'label': (840, 670, 90, 40)}
shapes['BP_Tinjau_BI'] = {'box': (940, 613, 120, 70)}

shapes['BP_SP2'] = {'box': (1100, 640, 600, 200), 'is_sub': True}
shapes['P2_s'] = {'box': (1125, 722, 36, 36)}
shapes['P2_t1'] = {'box': (1190, 705, 120, 70)}
shapes['P2_t2'] = {'box': (1340, 705, 120, 70)}
shapes['P2_t3'] = {'box': (1490, 705, 120, 70)}
shapes['P2_e'] = {'box': (1640, 722, 36, 36)}

shapes['BP_Esc_Drop'] = {'box': (1232, 822, 36, 36), 'label': (1210, 865, 80, 27)}
shapes['BP_Send_Esc'] = {'box': (1190, 915, 120, 70)}
shapes['BP_End_Esc'] = {'box': (1350, 932, 36, 36), 'label': (1330, 975, 80, 27)}

shapes['BP_GW_Isi'] = {'box': (1750, 715, 50, 50), 'label': (1720, 675, 110, 35)}
shapes['BP_Split_Insidental'] = {'box': (1860, 715, 50, 50), 'label': (1830, 675, 110, 27)}

# PCO branch in BP (lower tier: y=800..870)
shapes['BP_Send_PCO'] = {'box': (1950, 800, 120, 70)}
shapes['BP_Catch_PCO'] = {'box': (2100, 817, 36, 36), 'label': (2075, 860, 86, 27)}

# BA branch in BP (upper tier: y=680..750)
shapes['BP_Send_BA'] = {'box': (2180, 680, 120, 70)}
shapes['BP_Catch_BA'] = {'box': (2330, 697, 36, 36), 'label': (2305, 660, 86, 27)}

shapes['BP_Join_Insidental'] = {'box': (2420, 715, 50, 50)}
shapes['BP_Merge_Alur'] = {'box': (2510, 715, 50, 50)}

# BP SP3: Kompilasi Laporan Mingguan & RTL
shapes['BP_SP3'] = {'box': (2600, 640, 650, 200), 'is_sub': True}
shapes['P3_s'] = {'box': (2625, 722, 36, 36)}
shapes['P3_t1'] = {'box': (2690, 705, 130, 70)}
shapes['P3_t2'] = {'box': (2850, 705, 130, 70)}
shapes['P3_t3'] = {'box': (3010, 705, 130, 70)}
shapes['P3_e'] = {'box': (3170, 722, 36, 36)}

shapes['BP_Send_Laporan'] = {'box': (3300, 705, 130, 70)}
shapes['BP_Catch_Aul'] = {'box': (3480, 722, 36, 36), 'label': (3455, 765, 86, 27)}
shapes['BP_Update_Reg'] = {'box': (3570, 705, 120, 70)}
shapes['BP_End'] = {'box': (3740, 722, 36, 36), 'label': (3720, 765, 80, 27)}

# ==================== POOL 4: BA (Investigasi On-Demand) ====================
shapes['BA_Start'] = {'box': (2222, 1512, 36, 36), 'label': (2195, 1555, 90, 40)}
shapes['BA_SP_Inv'] = {'box': (2300, 1450, 500, 160), 'is_sub': True}
shapes['BA_s'] = {'box': (2325, 1512, 36, 36)}
shapes['BA_t1'] = {'box': (2380, 1495, 110, 70)}
shapes['BA_t2'] = {'box': (2510, 1495, 110, 70)}
shapes['BA_t3'] = {'box': (2640, 1495, 110, 70)}
shapes['BA_e'] = {'box': (2765, 1512, 36, 36)}

shapes['BA_Send_Hasil'] = {'box': (2850, 1495, 120, 70)}
shapes['BA_End'] = {'box': (3020, 1512, 36, 36), 'label': (3000, 1555, 80, 27)}

# ==================== POOL 5: PCO (Evaluasi Kompetensi On-Demand) ====================
shapes['PCO_Start'] = {'box': (1992, 1932, 36, 36), 'label': (1965, 1975, 90, 40)}
shapes['PCO_SP_Eval'] = {'box': (2080, 1870, 500, 160), 'is_sub': True}
shapes['PCO_s'] = {'box': (2105, 1932, 36, 36)}
shapes['PCO_t1'] = {'box': (2160, 1915, 110, 70)}
shapes['PCO_t2'] = {'box': (2290, 1915, 110, 70)}
shapes['PCO_t3'] = {'box': (2420, 1915, 110, 70)}
shapes['PCO_e'] = {'box': (2545, 1932, 36, 36)}

shapes['PCO_Send_Hasil'] = {'box': (2630, 1915, 120, 70)}
shapes['PCO_End'] = {'box': (2800, 1932, 36, 36), 'label': (2780, 1975, 80, 27)}

# ==================== POOL 1: AUL (Review Eksekutif) ====================
shapes['AUL_Start'] = {'box': (3347, 72, 36, 36), 'label': (3320, 25, 90, 40)}
shapes['AUL_Catch_BA'] = {'box': (3450, 72, 36, 36), 'label': (3425, 115, 86, 40)}
shapes['AUL_Review'] = {'box': (3530, 55, 120, 70)}
shapes['AUL_Putusan'] = {'box': (3680, 55, 120, 70)}
shapes['AUL_Send_Putusan'] = {'box': (3830, 55, 120, 70)}
shapes['AUL_End'] = {'box': (3990, 72, 36, 36), 'label': (3970, 115, 80, 27)}

# Edges
edges = {}
edges['F_bi_1'] = [(116, 390), (170, 390)]
edges['F_bim_1'] = [(231, 390), (260, 390)]
edges['F_bim_2'] = [(380, 390), (410, 390)]
edges['F_bim_3'] = [(530, 390), (560, 390)]
edges['F_bi_2'] = [(670, 390), (720, 390)]
edges['F_bi_ya'] = [(770, 390), (820, 390)]
edges['F_bi_tidak'] = [(745, 415), (745, 470), (820, 470)]
edges['F_bi_3'] = [(950, 390), (1000, 390)]

edges['F_bp_1'] = [(116, 740), (170, 740)]
edges['F_p1_1'] = [(231, 740), (260, 740)]
edges['F_p1_2'] = [(380, 740), (410, 740)]
edges['F_p1_3'] = [(530, 740), (560, 740)]
edges['F_p1_4'] = [(680, 740), (710, 740)]
edges['F_bp_2'] = [(790, 740), (1100, 740)]
edges['F_bp_bi_1'] = [(903, 648), (940, 648)]
edges['F_bp_bi_2'] = [(1060, 648), (1080, 648), (1080, 740), (1100, 740)]

edges['F_p2_1'] = [(1161, 740), (1190, 740)]
edges['F_p2_2'] = [(1310, 740), (1340, 740)]
edges['F_p2_3'] = [(1460, 740), (1490, 740)]
edges['F_p2_4'] = [(1610, 740), (1640, 740)]
edges['F_bp_3'] = [(1700, 740), (1750, 740)]
edges['F_esc_1'] = [(1250, 858), (1250, 915)]
edges['F_esc_2'] = [(1310, 950), (1350, 950)]

# Gateway logic
edges['F_bp_isi_ya'] = [(1800, 740), (1860, 740)]
edges['F_bp_isi_tidak'] = [(1775, 765), (1775, 870), (2535, 870), (2535, 765)]

# PCO branch (down to y=835)
edges['F_bp_split_pco'] = [(1885, 765), (1885, 835), (1950, 835)]
edges['F_bp_to_cpco'] = [(2070, 835), (2100, 835)]
edges['F_bp_j_pco'] = [(2136, 835), (2445, 835), (2445, 765)]

# BA branch (up to y=715, straight to 2180)
edges['F_bp_split_ba'] = [(1885, 715), (1885, 715), (2180, 715)]
edges['F_bp_to_cba'] = [(2300, 715), (2330, 715)]
edges['F_bp_j_ba'] = [(2366, 715), (2420, 715)]

edges['F_bp_merge'] = [(2470, 740), (2510, 740)]
edges['F_bp_to_sp3'] = [(2560, 740), (2600, 740)]

edges['F_p3_1'] = [(2661, 740), (2690, 740)]
edges['F_p3_2'] = [(2820, 740), (2850, 740)]
edges['F_p3_3'] = [(2980, 740), (3010, 740)]
edges['F_p3_4'] = [(3140, 740), (3170, 740)]
edges['F_bp_to_send'] = [(3250, 740), (3300, 740)]
edges['F_bp_to_caul'] = [(3430, 740), (3480, 740)]
edges['F_bp_to_upd'] = [(3516, 740), (3570, 740)]
edges['F_bp_to_end'] = [(3690, 740), (3740, 740)]

# BA edges
edges['F_ba_1'] = [(2258, 1530), (2300, 1530)]
edges['F_ba_t1'] = [(2361, 1530), (2380, 1530)]
edges['F_ba_t2'] = [(2490, 1530), (2510, 1530)]
edges['F_ba_t3'] = [(2620, 1530), (2640, 1530)]
edges['F_ba_t4'] = [(2750, 1530), (2765, 1530)]
edges['F_ba_2'] = [(2800, 1530), (2850, 1530)]
edges['F_ba_3'] = [(2970, 1530), (3020, 1530)]

# PCO edges
edges['F_pco_1'] = [(2028, 1950), (2080, 1950)]
edges['F_pco_t1'] = [(2141, 1950), (2160, 1950)]
edges['F_pco_t2'] = [(2270, 1950), (2290, 1950)]
edges['F_pco_t3'] = [(2400, 1950), (2420, 1950)]
edges['F_pco_t4'] = [(2530, 1950), (2545, 1950)]
edges['F_pco_2'] = [(2580, 1950), (2630, 1950)]
edges['F_pco_3'] = [(2750, 1950), (2800, 1950)]

# AUL edges
edges['F_aul_1'] = [(3383, 90), (3450, 90)]
edges['F_aul_2'] = [(3486, 90), (3530, 90)]
edges['F_aul_3'] = [(3650, 90), (3680, 90)]
edges['F_aul_4'] = [(3800, 90), (3830, 90)]
edges['F_aul_5'] = [(3950, 90), (3990, 90)]

# Message flows
# 1. BI to BP
edges['MF_BI_BP'] = [(885, 425), (885, 630)]
# 2. BP to PCO: BP_Send_PCO center (2010, 870) straight down to PCO_Start (2010, 1932)
edges['MF_BP_PCO'] = [(2010, 870), (2010, 1932)]
# 3. BP to BA: BP_Send_BA center (2240, 750) straight down to BA_Start (2240, 1512)
edges['MF_BP_BA'] = [(2240, 750), (2240, 1512)]
# 4. BA to BP: from BA_Send_Hasil (2910, 1495) -> corridor 3-4 (y=1390) -> (2348, 1390) -> BP_Catch_BA (2348, 733)
edges['MF_BA_BP'] = [(2910, 1495), (2910, 1390), (2348, 1390), (2348, 733)]
# 5. PCO to BP: from PCO_Send_Hasil (2690, 1915) -> corridor 4-5 (y=1810) -> (3100, 1810) -> (3100, 1390) -> (2118, 1390) -> BP_Catch_PCO (2118, 853)
edges['MF_PCO_BP'] = [(2690, 1915), (2690, 1810), (3100, 1810), (3100, 1390), (2118, 1390), (2118, 853)]
# 6. BP to AUL: BP_Send_Laporan center (3365, 705) -> corridor 1-2 (y=210) -> AUL_Start (3365, 108)
edges['MF_BP_AUL'] = [(3365, 705), (3365, 210), (3365, 108)]
# 7. BA to AUL: from (2930, 1495) -> expressway (x=4420) -> corridor 1-2 (y=210) -> AUL_Catch_BA (3468, 210), (3468, 108)
edges['MF_BA_AUL'] = [(2930, 1495), (2930, 1390), (4420, 1390), (4420, 210), (3468, 210), (3468, 108)]
# 8. AUL to BP: from AUL_Send_Putusan (3890, 125) -> corridor 2-3 (y=570) -> BP_Catch_Aul (3498, 570), (3498, 722)
edges['MF_AUL_BP'] = [(3890, 125), (3890, 570), (3498, 570), (3498, 722)]

def overlap(b1, b2):
    x1, y1, w1, h1 = b1
    x2, y2, w2, h2 = b2
    return not (x1 + w1 <= x2 or x2 + w2 <= x1 or y1 + h1 <= y2 or y2 + h2 <= y1)

def line_rect_intersect(p1, p2, rect):
    rx, ry, rw, rh = rect
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2:
        x = x1
        ymin, ymax = min(y1, y2), max(y1, y2)
        if rx < x < rx + rw:
            if not (ymax <= ry or ymin >= ry + rh):
                return True
    if y1 == y2:
        y = y1
        xmin, xmax = min(x1, x2), max(x1, x2)
        if ry < y < ry + rh:
            if not (xmax <= rx or xmin >= rx + rw):
                return True
    return False

print('=== 1. CHECKING SHAPE OVERLAPS ===')
shape_keys = list(shapes.keys())
shape_errs = 0
for i in range(len(shape_keys)):
    for j in range(i+1, len(shape_keys)):
        k1 = shape_keys[i]
        k2 = shape_keys[j]
        s1 = shapes[k1]
        s2 = shapes[k2]
        if s1.get('is_part') or s2.get('is_part') or s1.get('is_sub') or s2.get('is_sub'):
            continue
        if overlap(s1['box'], s2['box']):
            print(f'Shape overlap: {k1} {s1["box"]} with {k2} {s2["box"]}')
            shape_errs += 1
if shape_errs == 0:
    print('PASS 1: Zero shape overlaps!')

print('=== 2. CHECKING LABEL OVERLAPS ===')
label_errs = 0
for k, s in shapes.items():
    if s.get('label'):
        for k2, s2 in shapes.items():
            if s2.get('is_part') or s2.get('is_sub'):
                continue
            if overlap(s['label'], s2['box']):
                print(f'Label of {k} {s["label"]} overlaps with {k2} {s2["box"]}')
                label_errs += 1
if label_errs == 0:
    print('PASS 2: Zero label-shape overlaps!')

print('=== 3. CHECKING LINE CUTTING THROUGH SHAPES ===')
line_errs = 0
for ek, wps in edges.items():
    for i in range(len(wps) - 1):
        seg = (wps[i], wps[i+1])
        for sk, s in shapes.items():
            if s.get('is_part') or s.get('is_sub'):
                continue
            rx, ry, rw, rh = s['box']
            inner_rect = (rx + 1, ry + 1, rw - 2, rh - 2)
            if inner_rect[2] > 0 and inner_rect[3] > 0:
                if line_rect_intersect(seg[0], seg[1], inner_rect):
                    print(f'Edge {ek} segment {seg} cuts through shape {sk} {s["box"]}')
                    line_errs += 1
if line_errs == 0:
    print('PASS 3: Zero unwanted line-shape intersections!')


# Script to generate DELIVERABLES/DWP-KNOWLEDGE-BASE/MONITORING-RETENSI-KOLABORATIF.bpmn
# Based on geometrically validated coordinates in verify_revised.py

import os

xml_header = '''<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions
  xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI"
  xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
  xmlns:di="http://www.omg.org/spec/DD/20100524/DI"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  id="Definitions_Monitoring_Retensi_Kolaboratif_V2"
  targetNamespace="http://bpmn.io/schema/bpmn"
  exporter="Camunda Modeler / MUALNURDARZA Framework"
  exporterVersion="5.20.0">

  <!-- ==================== PESAN-PESAN LINTAS POOL (MESSAGES) ==================== -->
  <bpmn:message id="Msg_BI_Anomali" name="Temuan Anomali Terkait Kohort dari BI" />
  <bpmn:message id="Msg_BP_BA" name="Surat Tugas Investigasi Lapangan BA" />
  <bpmn:message id="Msg_BP_PCO" name="Surat Tugas Evaluasi Kompetensi &amp; Coaching PCO" />
  <bpmn:message id="Msg_BA_BP" name="Laporan Hasil Investigasi Lapangan BA" />
  <bpmn:message id="Msg_PCO_BP" name="Laporan Hasil Evaluasi Kompetensi PCO" />
  <bpmn:message id="Msg_BP_Laporan" name="Dokumen Laporan Mingguan Retensi &amp; RTL" />
  <bpmn:message id="Msg_BA_AUL" name="Tembusan Hasil Investigasi ke Pimpinan" />
  <bpmn:message id="Msg_AUL_Putusan" name="Arahan &amp; Keputusan Kebijakan Retensi Pimpinan" />
  <bpmn:message id="Msg_Esc_Darurat" name="Notifikasi Eskalasi Darurat Drop Ekstrem" />

  <!-- ==================== WADAH KOLABORASI MULTI-POOL (LV1) ==================== -->
  <bpmn:collaboration id="Collaboration_Monitoring_Retensi">
    <bpmn:participant id="Participant_AUL" name="Aul (Pimpinan / Pengambil Kebijakan)" processRef="Process_AUL" />
    <bpmn:participant id="Participant_BI" name="BI (Business Intelligence / Macro Analytics)" processRef="Process_BI" />
    <bpmn:participant id="Participant_BP" name="BP (Business Partner / Core Monitoring &amp; Reporting)" processRef="Process_BP" />
    <bpmn:participant id="Participant_BA" name="BA (Branch Auditor / Investigasi On-Demand)" processRef="Process_BA" />
    <bpmn:participant id="Participant_PCO" name="PCO (People &amp; Culture / Evaluasi Kompetensi On-Demand)" processRef="Process_PCO" />

    <!-- Message Flows -->
    <bpmn:messageFlow id="MF_BI_BP" name="Temuan Anomali BI" sourceRef="BI_Send_Anomali" targetRef="BP_Catch_BI" messageRef="Msg_BI_Anomali" />
    <bpmn:messageFlow id="MF_BP_PCO" name="Instruksi Evaluasi PCO" sourceRef="BP_Send_PCO" targetRef="PCO_Start" messageRef="Msg_BP_PCO" />
    <bpmn:messageFlow id="MF_BP_BA" name="Instruksi Investigasi BA" sourceRef="BP_Send_BA" targetRef="BA_Start" messageRef="Msg_BP_BA" />
    <bpmn:messageFlow id="MF_BA_BP" name="Laporan Investigasi BA" sourceRef="BA_Send_Hasil" targetRef="BP_Catch_BA" messageRef="Msg_BA_BP" />
    <bpmn:messageFlow id="MF_PCO_BP" name="Laporan Evaluasi PCO" sourceRef="PCO_Send_Hasil" targetRef="BP_Catch_PCO" messageRef="Msg_PCO_BP" />
    <bpmn:messageFlow id="MF_BP_AUL" name="Laporan Mingguan Retensi" sourceRef="BP_Send_Laporan" targetRef="AUL_Start" messageRef="Msg_BP_Laporan" />
    <bpmn:messageFlow id="MF_BA_AUL" name="Tembusan Investigasi ke Aul" sourceRef="BA_Send_Hasil" targetRef="AUL_Catch_BA" messageRef="Msg_BA_AUL" />
    <bpmn:messageFlow id="MF_AUL_BP" name="Arahan Kebijakan Pimpinan" sourceRef="AUL_Send_Putusan" targetRef="BP_Catch_Aul" messageRef="Msg_AUL_Putusan" />
  </bpmn:collaboration>

  <!-- ==================== PROSES 1: BI (Macro ERP Analytics) ==================== -->
  <bpmn:process id="Process_BI" name="Analisis Makro ERP &amp; Deteksi Anomali" isExecutable="false">
    <bpmn:startEvent id="BI_Timer" name="Siklus Analisis&#10;Makro ERP">
      <bpmn:timerEventDefinition id="TED_BI" />
      <bpmn:outgoing>F_bi_1</bpmn:outgoing>
    </bpmn:startEvent>

    <bpmn:subProcess id="BI_SP_Macro" name="1. Pengolahan &amp; Pemodelan Data Makro ERP" isExpanded="true">
      <bpmn:documentation>Tahap 1 BI: Analisis makro ERP independen lintas unit bisnis untuk mendeteksi deviasi sistemik.</bpmn:documentation>
      <bpmn:startEvent id="BIm_s" name="Mulai Analisis">
        <bpmn:outgoing>F_bim_1</bpmn:outgoing>
      </bpmn:startEvent>
      <bpmn:serviceTask id="BIm_t1" name="1.1 Ekstraksi &amp; Agregasi Data ERP Lintas Divisi">
        <bpmn:documentation>RACI: [R: BI, A: BI, C: -, I: BP]. Menjalankan automated batch ETL pada data transaksi dan log ERP nasional.</bpmn:documentation>
        <bpmn:incoming>F_bim_1</bpmn:incoming>
        <bpmn:outgoing>F_bim_2</bpmn:outgoing>
      </bpmn:serviceTask>
      <bpmn:userTask id="BIm_t2" name="1.2 Deteksi Deviasi &amp; Korelasi Multivariat">
        <bpmn:documentation>RACI: [R: BI, A: BI, C: -, I: -]. Melakukan regresi statistik dan deteksi anomaly outlier kinerja operasional.</bpmn:documentation>
        <bpmn:incoming>F_bim_2</bpmn:incoming>
        <bpmn:outgoing>F_bim_3</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:endEvent id="BIm_e" name="Selesai Analisis">
        <bpmn:incoming>F_bim_3</bpmn:incoming>
      </bpmn:endEvent>
      <bpmn:sequenceFlow id="F_bim_1" sourceRef="BIm_s" targetRef="BIm_t1" />
      <bpmn:sequenceFlow id="F_bim_2" sourceRef="BIm_t1" targetRef="BIm_t2" />
      <bpmn:sequenceFlow id="F_bim_3" sourceRef="BIm_t2" targetRef="BIm_e" />
    </bpmn:subProcess>

    <bpmn:exclusiveGateway id="BI_GW_Irisan" name="Apakah Ada Temuan&#10;Terkait Kohort / Kualitas?">
      <bpmn:incoming>F_bi_2</bpmn:incoming>
      <bpmn:outgoing>F_bi_ya</bpmn:outgoing>
      <bpmn:outgoing>F_bi_tidak</bpmn:outgoing>
    </bpmn:exclusiveGateway>

    <bpmn:sendTask id="BI_Send_Anomali" name="Kirim Temuan Anomali Terkait Kohort ke BP">
      <bpmn:documentation>RACI: [R: BI, A: BI, C: -, I: BP]. Mentransmisikan notifikasi anomali data jika berdampak pada retensi atau kohort.</bpmn:documentation>
      <bpmn:incoming>F_bi_ya</bpmn:incoming>
      <bpmn:outgoing>F_bi_3</bpmn:outgoing>
    </bpmn:sendTask>

    <bpmn:endEvent id="BI_End_Normal" name="Siklus Selesai&#10;Normal">
      <bpmn:incoming>F_bi_tidak</bpmn:incoming>
    </bpmn:endEvent>

    <bpmn:endEvent id="BI_End_Sent" name="Temuan Anomali&#10;Terkirim">
      <bpmn:incoming>F_bi_3</bpmn:incoming>
    </bpmn:endEvent>

    <bpmn:sequenceFlow id="F_bi_1" sourceRef="BI_Timer" targetRef="BI_SP_Macro" />
    <bpmn:sequenceFlow id="F_bi_2" sourceRef="BI_SP_Macro" targetRef="BI_GW_Irisan" />
    <bpmn:sequenceFlow id="F_bi_ya" name="Ya" sourceRef="BI_GW_Irisan" targetRef="BI_Send_Anomali" />
    <bpmn:sequenceFlow id="F_bi_tidak" name="Tidak" sourceRef="BI_GW_Irisan" targetRef="BI_End_Normal" />
    <bpmn:sequenceFlow id="F_bi_3" sourceRef="BI_Send_Anomali" targetRef="BI_End_Sent" />
  </bpmn:process>

  <!-- ==================== PROSES 2: BP (Core Weekly Monitoring & Reporting) ==================== -->
  <bpmn:process id="Process_BP" name="Monitoring Retensi Mingguan &amp; Pelaporan" isExecutable="false">
    <bpmn:startEvent id="BP_Timer" name="Jadwal Mingguan&#10;Audit Kohort">
      <bpmn:timerEventDefinition id="TED_BP" />
      <bpmn:outgoing>F_bp_1</bpmn:outgoing>
    </bpmn:startEvent>

    <bpmn:subProcess id="BP_SP1" name="1. Akses Langsung ERP &amp; Validasi Data Kohort" isExpanded="true">
      <bpmn:documentation>Tahap 1 BP: BP mengakses modul ERP Cohort secara langsung, memverifikasi konsistensi data, dan mencocokkan log kunjungan.</bpmn:documentation>
      <bpmn:startEvent id="P1_s" name="Mulai Validasi">
        <bpmn:outgoing>F_p1_1</bpmn:outgoing>
      </bpmn:startEvent>
      <bpmn:userTask id="P1_t1" name="1.1 Login &amp; Ekstraksi Modul Kohort ERP">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. BP membuka sesi kerja ERP dan mengunduh data mentah kohort mingguan per cabang.</bpmn:documentation>
        <bpmn:incoming>F_p1_1</bpmn:incoming>
        <bpmn:outgoing>F_p1_2</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="P1_t2" name="1.2 Validasi Kelengkapan &amp; Integritas Data">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: -]. Memeriksa kelengkapan input data aktivitas, jadwal, dan pencapaian retensi.</bpmn:documentation>
        <bpmn:incoming>F_p1_2</bpmn:incoming>
        <bpmn:outgoing>F_p1_3</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="P1_t3" name="1.3 Rekapitulasi Metrik Retensi Mingguan">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: -]. Menghitung rasio retensi mingguan dan memetakan tren per cabang.</bpmn:documentation>
        <bpmn:incoming>F_p1_3</bpmn:incoming>
        <bpmn:outgoing>F_p1_4</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:endEvent id="P1_e" name="Validasi Selesai">
        <bpmn:incoming>F_p1_4</bpmn:incoming>
      </bpmn:endEvent>
      <bpmn:sequenceFlow id="F_p1_1" sourceRef="P1_s" targetRef="P1_t1" />
      <bpmn:sequenceFlow id="F_p1_2" sourceRef="P1_t1" targetRef="P1_t2" />
      <bpmn:sequenceFlow id="F_p1_3" sourceRef="P1_t2" targetRef="P1_t3" />
      <bpmn:sequenceFlow id="F_p1_4" sourceRef="P1_t3" targetRef="P1_e" />
    </bpmn:subProcess>

    <!-- Jalur Penerimaan Temuan Insidental BI -->
    <bpmn:intermediateCatchEvent id="BP_Catch_BI" name="Terima Notifikasi&#10;Anomali BI">
      <bpmn:messageEventDefinition id="MED_BP_BI" messageRef="Msg_BI_Anomali" />
      <bpmn:outgoing>F_bp_bi_1</bpmn:outgoing>
    </bpmn:intermediateCatchEvent>
    <bpmn:userTask id="BP_Tinjau_BI" name="Tinjau &amp; Korelasikan Temuan BI">
      <bpmn:documentation>RACI: [R: BP, A: BP, C: BI, I: -]. Menganalisis korelasi anomali sistemik dari BI terhadap metrik kohort.</bpmn:documentation>
      <bpmn:incoming>F_bp_bi_1</bpmn:incoming>
      <bpmn:outgoing>F_bp_bi_2</bpmn:outgoing>
    </bpmn:userTask>

    <bpmn:subProcess id="BP_SP2" name="2. Triage Deviasi &amp; Pengujian Ambang Batas" isExpanded="true">
      <bpmn:documentation>Tahap 2 BP: Pengujian ambang batas deviasi retensi, identifikasi cabang kritis, dan penentuan intervensi.</bpmn:documentation>
      <bpmn:startEvent id="P2_s" name="Mulai Triage">
        <bpmn:outgoing>F_p2_1</bpmn:outgoing>
      </bpmn:startEvent>
      <bpmn:userTask id="P2_t1" name="2.1 Uji Ambang Batas Toleransi Deviasi">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: -]. Membandingkan drop retensi terhadap SLA (threshold deviasi normal vs abnormal).</bpmn:documentation>
        <bpmn:incoming>F_p2_1</bpmn:incoming>
        <bpmn:outgoing>F_p2_2</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="P2_t2" name="2.2 Klasifikasi Akar Masalah &amp; Pola Deviasi">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: -]. Mengelompokkan deviasi ke kategori operasional (BA) atau kompetensi SDM (PCO).</bpmn:documentation>
        <bpmn:incoming>F_p2_2</bpmn:incoming>
        <bpmn:outgoing>F_p2_3</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="P2_t3" name="2.3 Rumuskan Rekomendasi Mitigasi Awal">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. Merumuskan draf tindakan pencegahan dan penugasan insidental.</bpmn:documentation>
        <bpmn:incoming>F_p2_3</bpmn:incoming>
        <bpmn:outgoing>F_p2_4</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:endEvent id="P2_e" name="Triage Selesai">
        <bpmn:incoming>F_p2_4</bpmn:incoming>
      </bpmn:endEvent>
      <bpmn:sequenceFlow id="F_p2_1" sourceRef="P2_s" targetRef="P2_t1" />
      <bpmn:sequenceFlow id="F_p2_2" sourceRef="P2_t1" targetRef="P2_t2" />
      <bpmn:sequenceFlow id="F_p2_3" sourceRef="P2_t2" targetRef="P2_t3" />
      <bpmn:sequenceFlow id="F_p2_4" sourceRef="P2_t3" targetRef="P2_e" />
    </bpmn:subProcess>

    <!-- Boundary Escalation Event -->
    <bpmn:boundaryEvent id="BP_Esc_Drop" name="Drop Ekstrem&#10;&gt; 20%" cancelActivity="false" attachedToRef="BP_SP2">
      <bpmn:escalationEventDefinition id="EED_BP" />
      <bpmn:outgoing>F_esc_1</bpmn:outgoing>
    </bpmn:boundaryEvent>
    <bpmn:sendTask id="BP_Send_Esc" name="Eskalasi Darurat via Saluran Cepat">
      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. Mengirimkan alert eskalasi instan ke pimpinan tertinggi saat retensi anjlok ekstrem.</bpmn:documentation>
      <bpmn:incoming>F_esc_1</bpmn:incoming>
      <bpmn:outgoing>F_esc_2</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:endEvent id="BP_End_Esc" name="Eskalasi&#10;Terkirim">
      <bpmn:incoming>F_esc_2</bpmn:incoming>
    </bpmn:endEvent>

    <!-- Gateway Insidental -->
    <bpmn:exclusiveGateway id="BP_GW_Isi" name="Apakah Perlu Penugasan&#10;Insidental BA / PCO?">
      <bpmn:incoming>F_bp_3</bpmn:incoming>
      <bpmn:outgoing>F_bp_isi_ya</bpmn:outgoing>
      <bpmn:outgoing>F_bp_isi_tidak</bpmn:outgoing>
    </bpmn:exclusiveGateway>

    <bpmn:parallelGateway id="BP_Split_Insidental" name="Dispatch Penugasan&#10;Insidental">
      <bpmn:incoming>F_bp_isi_ya</bpmn:incoming>
      <bpmn:outgoing>F_bp_split_pco</bpmn:outgoing>
      <bpmn:outgoing>F_bp_split_ba</bpmn:outgoing>
    </bpmn:parallelGateway>

    <!-- Jalur PCO (Lower Tier) -->
    <bpmn:sendTask id="BP_Send_PCO" name="Tugaskan Evaluasi Kompetensi ke PCO">
      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: PCO]. Mengirimkan surat penugasan coaching dan evaluasi skill staf cabang.</bpmn:documentation>
      <bpmn:incoming>F_bp_split_pco</bpmn:incoming>
      <bpmn:outgoing>F_bp_to_cpco</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:intermediateCatchEvent id="BP_Catch_PCO" name="Terima Laporan&#10;Evaluasi PCO">
      <bpmn:messageEventDefinition id="MED_PCO" messageRef="Msg_PCO_BP" />
      <bpmn:incoming>F_bp_to_cpco</bpmn:incoming>
      <bpmn:outgoing>F_bp_j_pco</bpmn:outgoing>
    </bpmn:intermediateCatchEvent>

    <!-- Jalur BA (Upper Tier) -->
    <bpmn:sendTask id="BP_Send_BA" name="Tugaskan Investigasi Lapangan ke BA">
      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: BA]. Mengirimkan surat perintah investigasi kepatuhan operasional ke BA.</bpmn:documentation>
      <bpmn:incoming>F_bp_split_ba</bpmn:incoming>
      <bpmn:outgoing>F_bp_to_cba</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:intermediateCatchEvent id="BP_Catch_BA" name="Terima Laporan&#10;Investigasi BA">
      <bpmn:messageEventDefinition id="MED_BA" messageRef="Msg_BA_BP" />
      <bpmn:incoming>F_bp_to_cba</bpmn:incoming>
      <bpmn:outgoing>F_bp_j_ba</bpmn:outgoing>
    </bpmn:intermediateCatchEvent>

    <bpmn:parallelGateway id="BP_Join_Insidental" name="Konsolidasi Hasil&#10;Insidental">
      <bpmn:incoming>F_bp_j_ba</bpmn:incoming>
      <bpmn:incoming>F_bp_j_pco</bpmn:incoming>
      <bpmn:outgoing>F_bp_merge</bpmn:outgoing>
    </bpmn:parallelGateway>

    <bpmn:exclusiveGateway id="BP_Merge_Alur" name="Konvergensi Alur&#10;Pelaporan">
      <bpmn:incoming>F_bp_merge</bpmn:incoming>
      <bpmn:incoming>F_bp_isi_tidak</bpmn:incoming>
      <bpmn:outgoing>F_bp_to_sp3</bpmn:outgoing>
    </bpmn:exclusiveGateway>

    <!-- Sub-Process 3: Pengisian Laporan Mingguan & RTL oleh BP -->
    <bpmn:subProcess id="BP_SP3" name="3. Pengisian Laporan Mingguan &amp; Rencana Tindak Lanjut" isExpanded="true">
      <bpmn:documentation>Tahap 3 BP: BP bertanggung jawab penuh mengisi dan mengompilasi laporan mingguan retensi serta RTL terintegrasi.</bpmn:documentation>
      <bpmn:startEvent id="P3_s" name="Mulai Kompilasi">
        <bpmn:outgoing>F_p3_1</bpmn:outgoing>
      </bpmn:startEvent>
      <bpmn:userTask id="P3_t1" name="3.1 Konsolidasi Seluruh Temuan &amp; Analisis">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: BA/PCO, I: -]. Memadukan temuan audit lapangan, coaching, dan metrik kohort ERP.</bpmn:documentation>
        <bpmn:incoming>F_p3_1</bpmn:incoming>
        <bpmn:outgoing>F_p3_2</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="P3_t2" name="3.2 Penyusunan Rencana Tindak Lanjut (RTL)">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: -]. Merancang target perbaikan, penanggung jawab cabang, dan milestone perbaikan.</bpmn:documentation>
        <bpmn:incoming>F_p3_2</bpmn:incoming>
        <bpmn:outgoing>F_p3_3</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="P3_t3" name="3.3 Finalisasi Dokumen Laporan Mingguan">
        <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. Mengunci berkas laporan resmi dan menyiapkan berkas presentasi eksekutif.</bpmn:documentation>
        <bpmn:incoming>F_p3_3</bpmn:incoming>
        <bpmn:outgoing>F_p3_4</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:endEvent id="P3_e" name="Laporan Siap">
        <bpmn:incoming>F_p3_4</bpmn:incoming>
      </bpmn:endEvent>
      <bpmn:sequenceFlow id="F_p3_1" sourceRef="P3_s" targetRef="P3_t1" />
      <bpmn:sequenceFlow id="F_p3_2" sourceRef="P3_t1" targetRef="P3_t2" />
      <bpmn:sequenceFlow id="F_p3_3" sourceRef="P3_t2" targetRef="P3_t3" />
      <bpmn:sequenceFlow id="F_p3_4" sourceRef="P3_t3" targetRef="P3_e" />
    </bpmn:subProcess>

    <bpmn:sendTask id="BP_Send_Laporan" name="Kirim Laporan Mingguan ke Aul">
      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: Aul]. Mengirimkan bundel laporan mingguan lengkap dengan RTL ke Pimpinan Aul.</bpmn:documentation>
      <bpmn:incoming>F_bp_to_send</bpmn:incoming>
      <bpmn:outgoing>F_bp_to_caul</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:intermediateCatchEvent id="BP_Catch_Aul" name="Terima Arahan&#10;&amp; Putusan Aul">
      <bpmn:messageEventDefinition id="MED_BP_AUL" messageRef="Msg_AUL_Putusan" />
      <bpmn:incoming>F_bp_to_caul</bpmn:incoming>
      <bpmn:outgoing>F_bp_to_upd</bpmn:outgoing>
    </bpmn:intermediateCatchEvent>
    <bpmn:userTask id="BP_Update_Reg" name="Perbarui Register Risiko &amp; Log RTL">
      <bpmn:documentation>RACI: [R: BP, A: BP, C: -, I: All]. Mencatat keputusan pimpinan ke register risiko dan mendistribusikan mandat eksekusi.</bpmn:documentation>
      <bpmn:incoming>F_bp_to_upd</bpmn:incoming>
      <bpmn:outgoing>F_bp_to_end</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:endEvent id="BP_End" name="Siklus Mingguan&#10;Selesai">
      <bpmn:incoming>F_bp_to_end</bpmn:incoming>
    </bpmn:endEvent>

    <!-- Sequence Flows BP Utama -->
    <bpmn:sequenceFlow id="F_bp_1" sourceRef="BP_Timer" targetRef="BP_SP1" />
    <bpmn:sequenceFlow id="F_bp_2" sourceRef="BP_SP1" targetRef="BP_SP2" />
    <bpmn:sequenceFlow id="F_bp_bi_1" sourceRef="BP_Catch_BI" targetRef="BP_Tinjau_BI" />
    <bpmn:sequenceFlow id="F_bp_bi_2" sourceRef="BP_Tinjau_BI" targetRef="BP_SP2" />
    <bpmn:sequenceFlow id="F_esc_1" sourceRef="BP_Esc_Drop" targetRef="BP_Send_Esc" />
    <bpmn:sequenceFlow id="F_esc_2" sourceRef="BP_Send_Esc" targetRef="BP_End_Esc" />
    <bpmn:sequenceFlow id="F_bp_3" sourceRef="BP_SP2" targetRef="BP_GW_Isi" />
    <bpmn:sequenceFlow id="F_bp_isi_ya" name="Ya" sourceRef="BP_GW_Isi" targetRef="BP_Split_Insidental" />
    <bpmn:sequenceFlow id="F_bp_isi_tidak" name="Tidak" sourceRef="BP_GW_Isi" targetRef="BP_Merge_Alur" />
    <bpmn:sequenceFlow id="F_bp_split_pco" name="Evaluasi SDM" sourceRef="BP_Split_Insidental" targetRef="BP_Send_PCO" />
    <bpmn:sequenceFlow id="F_bp_split_ba" name="Audit Cabang" sourceRef="BP_Split_Insidental" targetRef="BP_Send_BA" />
    <bpmn:sequenceFlow id="F_bp_to_cpco" sourceRef="BP_Send_PCO" targetRef="BP_Catch_PCO" />
    <bpmn:sequenceFlow id="F_bp_to_cba" sourceRef="BP_Send_BA" targetRef="BP_Catch_BA" />
    <bpmn:sequenceFlow id="F_bp_j_pco" sourceRef="BP_Catch_PCO" targetRef="BP_Join_Insidental" />
    <bpmn:sequenceFlow id="F_bp_j_ba" sourceRef="BP_Catch_BA" targetRef="BP_Join_Insidental" />
    <bpmn:sequenceFlow id="F_bp_merge" sourceRef="BP_Join_Insidental" targetRef="BP_Merge_Alur" />
    <bpmn:sequenceFlow id="F_bp_to_sp3" sourceRef="BP_Merge_Alur" targetRef="BP_SP3" />
    <bpmn:sequenceFlow id="F_bp_to_send" sourceRef="BP_SP3" targetRef="BP_Send_Laporan" />
    <bpmn:sequenceFlow id="F_bp_to_caul" sourceRef="BP_Send_Laporan" targetRef="BP_Catch_Aul" />
    <bpmn:sequenceFlow id="F_bp_to_upd" sourceRef="BP_Catch_Aul" targetRef="BP_Update_Reg" />
    <bpmn:sequenceFlow id="F_bp_to_end" sourceRef="BP_Update_Reg" targetRef="BP_End" />
  </bpmn:process>

  <!-- ==================== PROSES 3: BA (Investigasi Lapangan On-Demand) ==================== -->
  <bpmn:process id="Process_BA" name="Investigasi Lapangan &amp; Audit Kepatuhan" isExecutable="false">
    <bpmn:startEvent id="BA_Start" name="Terima Instruksi&#10;Investigasi BP">
      <bpmn:messageEventDefinition id="MED_BA_Start" messageRef="Msg_BP_BA" />
      <bpmn:outgoing>F_ba_1</bpmn:outgoing>
    </bpmn:startEvent>

    <bpmn:subProcess id="BA_SP_Inv" name="1. Investigasi Lapangan &amp; Audit Kepatuhan Cabang" isExpanded="true">
      <bpmn:documentation>Tahap 1 BA: Investigasi insidental berbasis sampel cabang deviasi untuk memverifikasi kepatuhan SOP.</bpmn:documentation>
      <bpmn:startEvent id="BA_s" name="Mulai Investigasi">
        <bpmn:outgoing>F_ba_t1</bpmn:outgoing>
      </bpmn:startEvent>
      <bpmn:userTask id="BA_t1" name="1.1 Verifikasi Bukti Fisik Lapangan">
        <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: BP]. Memeriksa dokumen hardcopy kontrak, log kunjungan fisik, dan sistem kasir.</bpmn:documentation>
        <bpmn:incoming>F_ba_t1</bpmn:incoming>
        <bpmn:outgoing>F_ba_t2</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="BA_t2" name="1.2 Wawancara Staf &amp; Observasi Proses">
        <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: -]. Melakukan wawancara langsung kepada staf unit dan observasi alur kerja.</bpmn:documentation>
        <bpmn:incoming>F_ba_t2</bpmn:incoming>
        <bpmn:outgoing>F_ba_t3</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="BA_t3" name="1.3 Analisis Kepatuhan Prosedur &amp; GAP">
        <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: BP]. Menentukan akar ketidakpatuhan SOP dan merumuskan berita acara temuan.</bpmn:documentation>
        <bpmn:incoming>F_ba_t3</bpmn:incoming>
        <bpmn:outgoing>F_ba_t4</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:endEvent id="BA_e" name="Investigasi Selesai">
        <bpmn:incoming>F_ba_t4</bpmn:incoming>
      </bpmn:endEvent>
      <bpmn:sequenceFlow id="F_ba_t1" sourceRef="BA_s" targetRef="BA_t1" />
      <bpmn:sequenceFlow id="F_ba_t2" sourceRef="BA_t1" targetRef="BA_t2" />
      <bpmn:sequenceFlow id="F_ba_t3" sourceRef="BA_t2" targetRef="BA_t3" />
      <bpmn:sequenceFlow id="F_ba_t4" sourceRef="BA_t3" targetRef="BA_e" />
    </bpmn:subProcess>

    <bpmn:sendTask id="BA_Send_Hasil" name="Kirim Laporan Investigasi ke BP &amp; Aul">
      <bpmn:documentation>RACI: [R: BA, A: BA, C: -, I: BP/Aul]. Menyerahkan berita acara audit resmi ke BP dan tembusan ke Pimpinan.</bpmn:documentation>
      <bpmn:incoming>F_ba_2</bpmn:incoming>
      <bpmn:outgoing>F_ba_3</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:endEvent id="BA_End" name="Penugasan&#10;Selesai">
      <bpmn:incoming>F_ba_3</bpmn:incoming>
    </bpmn:endEvent>

    <bpmn:sequenceFlow id="F_ba_1" sourceRef="BA_Start" targetRef="BA_SP_Inv" />
    <bpmn:sequenceFlow id="F_ba_2" sourceRef="BA_SP_Inv" targetRef="BA_Send_Hasil" />
    <bpmn:sequenceFlow id="F_ba_3" sourceRef="BA_Send_Hasil" targetRef="BA_End" />
  </bpmn:process>

  <!-- ==================== PROSES 4: PCO (Evaluasi Kompetensi On-Demand) ==================== -->
  <bpmn:process id="Process_PCO" name="Evaluasi Kompetensi &amp; Coaching SDM" isExecutable="false">
    <bpmn:startEvent id="PCO_Start" name="Terima Instruksi&#10;Evaluasi BP">
      <bpmn:messageEventDefinition id="MED_PCO_Start" messageRef="Msg_BP_PCO" />
      <bpmn:outgoing>F_pco_1</bpmn:outgoing>
    </bpmn:startEvent>

    <bpmn:subProcess id="PCO_SP_Eval" name="1. Evaluasi Kompetensi &amp; Coaching Karyawan" isExpanded="true">
      <bpmn:documentation>Tahap 1 PCO: Intervensi insidental pengembangan SDM cabang untuk memulihkan retensi.</bpmn:documentation>
      <bpmn:startEvent id="PCO_s" name="Mulai Evaluasi">
        <bpmn:outgoing>F_pco_t1</bpmn:outgoing>
      </bpmn:startEvent>
      <bpmn:userTask id="PCO_t1" name="1.1 Evaluasi Kesenjangan Kompetensi">
        <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BP]. Menilai skill gap staf penanggung jawab retensi cabang.</bpmn:documentation>
        <bpmn:incoming>F_pco_t1</bpmn:incoming>
        <bpmn:outgoing>F_pco_t2</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="PCO_t2" name="1.2 Pelaksanaan Sesi Coaching Terarah">
        <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: -]. Melakukan bimbingan teknis intervensi retensi dan penanganan komplain.</bpmn:documentation>
        <bpmn:incoming>F_pco_t2</bpmn:incoming>
        <bpmn:outgoing>F_pco_t3</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:userTask id="PCO_t3" name="1.3 Penyusunan Program Retensi Karyawan">
        <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BP]. Merumuskan rencana retensi talenta kunci dan penguatan budaya mutu.</bpmn:documentation>
        <bpmn:incoming>F_pco_t3</bpmn:incoming>
        <bpmn:outgoing>F_pco_t4</bpmn:outgoing>
      </bpmn:userTask>
      <bpmn:endEvent id="PCO_e" name="Evaluasi Selesai">
        <bpmn:incoming>F_pco_t4</bpmn:incoming>
      </bpmn:endEvent>
      <bpmn:sequenceFlow id="F_pco_t1" sourceRef="PCO_s" targetRef="PCO_t1" />
      <bpmn:sequenceFlow id="F_pco_t2" sourceRef="PCO_t1" targetRef="PCO_t2" />
      <bpmn:sequenceFlow id="F_pco_t3" sourceRef="PCO_t2" targetRef="PCO_t3" />
      <bpmn:sequenceFlow id="F_pco_t4" sourceRef="PCO_t3" targetRef="PCO_e" />
    </bpmn:subProcess>

    <bpmn:sendTask id="PCO_Send_Hasil" name="Kirim Laporan Evaluasi ke BP">
      <bpmn:documentation>RACI: [R: PCO, A: PCO, C: -, I: BP]. Menyerahkan berkas evaluasi kompetensi dan rekomendasi people development.</bpmn:documentation>
      <bpmn:incoming>F_pco_2</bpmn:incoming>
      <bpmn:outgoing>F_pco_3</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:endEvent id="PCO_End" name="Penugasan&#10;Selesai">
      <bpmn:incoming>F_pco_3</bpmn:incoming>
    </bpmn:endEvent>

    <bpmn:sequenceFlow id="F_pco_1" sourceRef="PCO_Start" targetRef="PCO_SP_Eval" />
    <bpmn:sequenceFlow id="F_pco_2" sourceRef="PCO_SP_Eval" targetRef="PCO_Send_Hasil" />
    <bpmn:sequenceFlow id="F_pco_3" sourceRef="PCO_Send_Hasil" targetRef="PCO_End" />
  </bpmn:process>

  <!-- ==================== PROSES 5: AUL (Review Eksekutif & Putusan) ==================== -->
  <bpmn:process id="Process_AUL" name="Tata Kelola Eksekutif &amp; Pengambilan Kebijakan" isExecutable="false">
    <bpmn:startEvent id="AUL_Start" name="Terima Laporan&#10;Mingguan Retensi">
      <bpmn:messageEventDefinition id="MED_AUL_Start" messageRef="Msg_BP_Laporan" />
      <bpmn:outgoing>F_aul_1</bpmn:outgoing>
    </bpmn:startEvent>

    <bpmn:intermediateCatchEvent id="AUL_Catch_BA" name="Terima Tembusan&#10;Temuan BA">
      <bpmn:messageEventDefinition id="MED_AUL_BA" messageRef="Msg_BA_AUL" />
      <bpmn:incoming>F_aul_1</bpmn:incoming>
      <bpmn:outgoing>F_aul_2</bpmn:outgoing>
    </bpmn:intermediateCatchEvent>

    <bpmn:userTask id="AUL_Review" name="Review Komprehensif Laporan &amp; Temuan">
      <bpmn:documentation>RACI: [R: Aul, A: Aul, C: BP/BA/PCO, I: -]. Memeriksa data metrik kohort, temuan investigasi, dan usulan RTL.</bpmn:documentation>
      <bpmn:incoming>F_aul_2</bpmn:incoming>
      <bpmn:outgoing>F_aul_3</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:userTask id="AUL_Putusan" name="Tetapkan Keputusan Kebijakan &amp; RTL">
      <bpmn:documentation>RACI: [R: Aul, A: Aul, C: -, I: All]. Memberikan pengesahan alokasi anggaran mitigasi dan instruksi khusus pimpinan.</bpmn:documentation>
      <bpmn:incoming>F_aul_3</bpmn:incoming>
      <bpmn:outgoing>F_aul_4</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:sendTask id="AUL_Send_Putusan" name="Kirim Arahan Kebijakan ke BP">
      <bpmn:documentation>RACI: [R: Aul, A: Aul, C: -, I: BP]. Menyalurkan mandat resmi arahan kebijakan kepada BP untuk dipantau pelaksanaannya.</bpmn:documentation>
      <bpmn:incoming>F_aul_4</bpmn:incoming>
      <bpmn:outgoing>F_aul_5</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:endEvent id="AUL_End" name="Siklus Review&#10;Selesai">
      <bpmn:incoming>F_aul_5</bpmn:incoming>
    </bpmn:endEvent>

    <bpmn:sequenceFlow id="F_aul_1" sourceRef="AUL_Start" targetRef="AUL_Catch_BA" />
    <bpmn:sequenceFlow id="F_aul_2" sourceRef="AUL_Catch_BA" targetRef="AUL_Review" />
    <bpmn:sequenceFlow id="F_aul_3" sourceRef="AUL_Review" targetRef="AUL_Putusan" />
    <bpmn:sequenceFlow id="F_aul_4" sourceRef="AUL_Putusan" targetRef="AUL_Send_Putusan" />
    <bpmn:sequenceFlow id="F_aul_5" sourceRef="AUL_Send_Putusan" targetRef="AUL_End" />
  </bpmn:process>

  <!-- ==================== TATA LETAK GRAFIS RESMI (BPMNDI) ==================== -->
  <bpmndi:BPMNDiagram id="BPMNDiagram_Monitoring_Retensi">
    <bpmndi:BPMNPlane id="BPMNPlane_Monitoring_Retensi" bpmnElement="Collaboration_Monitoring_Retensi">
'''

# Helper to generate shape XML
shape_xml_parts = []
for k, s in shapes.items():
    x, y, w, h = s['box']
    part = f'''      <bpmndi:BPMNShape id="{k}_di" bpmnElement="{k}">
        <dc:Bounds x="{x}" y="{y}" width="{w}" height="{h}" />'''
    if s.get('label'):
        lx, ly, lw, lh = s['label']
        part += f'''
        <bpmndi:BPMNLabel>
          <dc:Bounds x="{lx}" y="{ly}" width="{lw}" height="{lh}" />
        </bpmndi:BPMNLabel>'''
    part += '\n      </bpmndi:BPMNShape>'
    shape_xml_parts.append(part)

edge_xml_parts = []
for ek, wps in edges.items():
    part = f'''      <bpmndi:BPMNEdge id="{ek}_di" bpmnElement="{ek}">'''
    for pt in wps:
        part += f'''
        <di:waypoint x="{pt[0]}" y="{pt[1]}" />'''
    part += '\n      </bpmndi:BPMNEdge>'
    edge_xml_parts.append(part)

xml_footer = '''
    </bpmndi:BPMNPlane>
  </bpmndi:BPMNDiagram>
</bpmn:definitions>
'''

full_xml = xml_header + '\n'.join(shape_xml_parts) + '\n' + '\n'.join(edge_xml_parts) + xml_footer

out_path = os.path.join('DELIVERABLES', 'DWP-KNOWLEDGE-BASE', 'MONITORING-RETENSI-KOLABORATIF.bpmn')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(full_xml)

print(f'Successfully built {out_path} ({len(full_xml)} bytes)!')
