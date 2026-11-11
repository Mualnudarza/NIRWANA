import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

def generate_bpmn_katalis():
    target_dir = r"E:\WORKSPACE\MUALNURDARZA\DELIVERABLES\TATA-KELOLA-RETENSI-KOHORT"
    target_file = os.path.join(target_dir, "ALUR-PENGISIAN-DATA-VISIT-ISOLIR.bpmn")
    os.makedirs(target_dir, exist_ok=True)

    # XML Namespaces strictly adhering to Retensi.bpmn (KATALIS standard)
    NS_BPMN = "http://www.omg.org/spec/BPMN/20100524/MODEL"
    NS_BPMNDI = "http://www.omg.org/spec/BPMN/20100524/DI"
    NS_DC = "http://www.omg.org/spec/DD/20100524/DC"
    NS_DI = "http://www.omg.org/spec/DD/20100524/DI"
    NS_XSI = "http://www.w3.org/2001/XMLSchema-instance"
    NS_KATALIS = "http://katalis.mualnudarza.io/schema/bpmn"

    ET.register_namespace("bpmn", NS_BPMN)
    ET.register_namespace("bpmndi", NS_BPMNDI)
    ET.register_namespace("dc", NS_DC)
    ET.register_namespace("di", NS_DI)
    ET.register_namespace("xsi", NS_XSI)
    ET.register_namespace("katalis", NS_KATALIS)

    # Root Definitions
    definitions = ET.Element(f"{{{NS_BPMN}}}definitions", {
        "id": "Definitions_Alur_Pengisian_Data_Visit_Isolir",
        "targetNamespace": "http://bpmn.io/schema/bpmn",
        "exporter": "KATALIS (Kumpulan Alat, Template, Analisis, dan Instrumen Sistematis)",
        "exporterVersion": "1.0.0"
    })

    # Global Messages for Inter-Pool Message Flows
    messages = [
        ("Msg_Admin_BM_Pengajuan", "Pengajuan Daftar Nominasi Pelanggan Isolir P1-P4 untuk WO Visit"),
        ("Msg_BM_AE_Distribusi", "Distribusi Penugasan WO Visit dan Token PPPoE ke AE Lapangan"),
        ("Msg_AE_Admin_Respon", "Notifikasi Pengiriman Respon Google Form Visit Isolir dari Lapangan"),
        ("Msg_Admin_BM_Rekomendasi", "Berkas Rekapitulasi Tindak Lanjut dan Rekomendasi Penutupan Status WO")
    ]
    for msg_id, msg_name in messages:
        ET.SubElement(definitions, f"{{{NS_BPMN}}}message", {
            "id": msg_id,
            "name": msg_name
        })

    # Collaboration
    collaboration = ET.SubElement(definitions, f"{{{NS_BPMN}}}collaboration", {
        "id": "Collaboration_Alur_Pengisian_Data"
    })

    # 3 Participants (Pools)
    # y=40..340 (BM, h=300), y=380..640 (Admin, h=260), y=680..940 (AE, h=260)
    participants = [
        ("Participant_BM", "Branch Manager (BM) (Pengawasan, Otorisasi Solusi, & Evaluasi Closing WO)", "Process_BM", 60, 40, 4050, 300),
        ("Participant_Admin", "Admin Cabang / Kasir (Penyiapan Data WO, Pemantauan Respon, & Kasir)", "Process_Admin", 60, 380, 4050, 260),
        ("Participant_AE", "Account Executive (AE) Lapangan (Validasi Fisik & Percakapan Konsultatif)", "Process_AE", 60, 680, 4050, 260)
    ]
    for p_id, p_name, p_proc, px, py, pw, ph in participants:
        ET.SubElement(collaboration, f"{{{NS_BPMN}}}participant", {
            "id": p_id,
            "name": p_name,
            "processRef": p_proc
        })

    # Registries for BPMNDI
    shapes = {}          # id -> {x, y, w, h, is_pool, is_gateway, label: {x,y,w,h}}
    edges = []           # {id, source, target, waypoints, label: {x,y,w,h}}
    text_annotations = [] # {id, text, x, y, w, h, source_ref, assoc_id, assoc_waypoints}

    # Register Pools
    for p_id, p_name, p_proc, px, py, pw, ph in participants:
        shapes[p_id] = {"x": px, "y": py, "w": pw, "h": ph, "is_pool": True}

    # Processes dictionary
    processes = {}
    for p_id, p_name, p_proc, px, py, pw, ph in participants:
        proc = ET.SubElement(definitions, f"{{{NS_BPMN}}}process", {
            "id": p_proc,
            "name": p_name,
            "isExecutable": "false"
        })
        processes[p_proc] = proc

    # Helper: Add Flow Node
    def add_node(proc_id, node_id, tag, name, x, y, w, h, doc=None, event_def=None, event_attr=None, label_box=None):
        proc = processes[proc_id]
        attribs = {"id": node_id}
        if name:
            attribs["name"] = name
        node = ET.SubElement(proc, f"{{{NS_BPMN}}}{tag}", attribs)
        if doc:
            doc_elem = ET.SubElement(node, f"{{{NS_BPMN}}}documentation")
            doc_elem.text = doc
        if event_def:
            attr = event_attr or {}
            ET.SubElement(node, f"{{{NS_BPMN}}}{event_def}", attr)

        shapes[node_id] = {
            "x": x, "y": y, "w": w, "h": h,
            "elem": node, "tag": tag, "proc": proc_id,
            "is_gateway": "Gateway" in tag,
            "label_box": label_box
        }
        return node

    # Helper: Add Sequence Flow
    def add_sequence_flow(proc_id, flow_id, source_id, target_id, name=None, waypoints=None, label_box=None):
        proc = processes[proc_id]
        attribs = {"id": flow_id, "sourceRef": source_id, "targetRef": target_id}
        if name:
            attribs["name"] = name
        flow = ET.SubElement(proc, f"{{{NS_BPMN}}}sequenceFlow", attribs)

        ET.SubElement(shapes[source_id]["elem"], f"{{{NS_BPMN}}}outgoing").text = flow_id
        ET.SubElement(shapes[target_id]["elem"], f"{{{NS_BPMN}}}incoming").text = flow_id

        if not waypoints:
            s = shapes[source_id]
            t = shapes[target_id]
            sx = s["x"] + s["w"]
            sy = s["y"] + s["h"] // 2
            tx = t["x"]
            ty = t["y"] + t["h"] // 2
            if sy == ty:
                waypoints = [(sx, sy), (tx, ty)]
            else:
                mid_x = (sx + tx) // 2
                waypoints = [(sx, sy), (mid_x, sy), (mid_x, ty), (tx, ty)]

        edges.append({
            "id": f"Edge_{flow_id}",
            "bpmnElement": flow_id,
            "waypoints": waypoints,
            "label_box": label_box
        })
        return flow

    # Helper: Add Text Annotation & Association (placed in Collaboration)
    def add_annotation(annot_id, text, x, y, w, h, source_node_id, assoc_id, assoc_waypoints):
        annot = ET.SubElement(collaboration, f"{{{NS_BPMN}}}textAnnotation", {"id": annot_id})
        text_elem = ET.SubElement(annot, f"{{{NS_BPMN}}}text")
        text_elem.text = text

        ET.SubElement(collaboration, f"{{{NS_BPMN}}}association", {
            "id": assoc_id,
            "associationDirection": "None",
            "sourceRef": source_node_id,
            "targetRef": annot_id
        })

        text_annotations.append({
            "id": annot_id,
            "x": x, "y": y, "w": w, "h": h,
            "assoc_id": assoc_id,
            "assoc_waypoints": assoc_waypoints
        })

    # Helper: Add Message Flow
    def add_message_flow(flow_id, source_id, target_id, message_id, waypoints):
        ET.SubElement(collaboration, f"{{{NS_BPMN}}}messageFlow", {
            "id": flow_id,
            "sourceRef": source_id,
            "targetRef": target_id,
            "messageRef": message_id
        })
        edges.append({
            "id": f"{flow_id}_di",
            "bpmnElement": flow_id,
            "waypoints": waypoints,
            "label_box": None
        })

    # =========================================================================
    # 1. PROCESS ADMIN CABANG / KASIR (Pool: Participant_Admin, y=380..640)
    # Center y = 500
    # =========================================================================
    add_node("Process_Admin", "Admin_Start", "startEvent",
             "Mulai Siklus Penarikan Data Isolir P1-P4",
             160, 482, 36, 36,
             doc="RACI: [R: Admin, A: BM, C: Kasir, I: -]. Penarikan data isolir rutin harian/mingguan dari ERP billing.",
             event_def="timerEventDefinition",
             event_attr={"id": "TED_Admin_Start"},
             label_box={"x": 130, "y": 525, "w": 96, "h": 27})

    add_node("Process_Admin", "Admin_Task_TarikData", "serviceTask",
             "Tarik Data Pelanggan Isolir P1-P4 dari Billing ERP",
             250, 465, 150, 70,
             doc="RACI: [R: Admin, A: BM, C: -, I: -]. Mengunduh data pelanggan isolir 1-4 bulan terakhir dari database billing.")

    add_node("Process_Admin", "Admin_Task_InputSheet", "userTask",
             "Input 8 Kolom Data Awal ke Sheet MONITORING_CABANG",
             440, 465, 150, 70,
             doc="RACI: [R: Admin, A: BM, C: -, I: -]. Memasukkan PPPoE, Nama, No HP, Paket, Harga, Koordinat, Payment ke-n, dan Tanggal WO.")

    add_node("Process_Admin", "Admin_GW_Kelayakan", "exclusiveGateway",
             "Apakah Memenuhi Kriteria Visit P1-P4?",
             630, 475, 50, 50)
    add_annotation("TextAnnotation_Admin_GW1", "Apakah Pelanggan\nMemenuhi Kriteria Visit?",
                   470, 405, 150, 43, "Admin_GW_Kelayakan", "Association_Admin_GW1",
                   [(655, 475), (655, 426), (620, 426)])

    add_node("Process_Admin", "Admin_Task_NonVisit", "userTask",
             "Arsipkan ke Penagihan Rutin Kasir / Non-Visit",
             730, 400, 150, 60,
             doc="RACI: [R: Admin, A: BM, C: Kasir, I: -]. Pelanggan di luar kriteria isolir awal dialihkan ke penagihan rutin meja kasir.")

    add_node("Process_Admin", "Admin_End_NonVisit", "endEvent",
             "Selesai (Non-Visit)",
             920, 412, 36, 36,
             label_box={"x": 895, "y": 455, "w": 86, "h": 27})

    # Center x = 840 for straight vertical MessageFlow to BM_Start_TerimaWO
    add_node("Process_Admin", "Admin_Send_PengajuanWO", "sendTask",
             "Ajukan Daftar Nominasi WO Visit Isolir ke BM",
             765, 475, 150, 70,
             doc="RACI: [R: Admin, A: BM, C: -, I: BM]. Menyerahkan usulan nominasi WO visit isolir kohort kepada BM.")

    # Catch Respon from AE (Center x = 2835 matching AE_Send_SubmitForm)
    add_node("Process_Admin", "Admin_Catch_ResponAE", "intermediateCatchEvent",
             "Terima Respon Form dari Google Sheet",
             2817, 482, 36, 36,
             doc="RACI: [R: Admin, A: BM, C: AE, I: -]. Menerima update otomatis data visit pelanggan pada lembar RESPON_FORM_VISIT.",
             event_def="messageEventDefinition",
             event_attr={"id": "MED_Admin_Catch", "messageRef": "Msg_AE_Admin_Respon"},
             label_box={"x": 2785, "y": 525, "w": 100, "h": 27})
    add_annotation("TextAnnotation_Admin_Catch", "Terima Respon Form AE\nvia Otomasi XLOOKUP",
                   2740, 410, 190, 43, "Admin_Catch_ResponAE", "Association_Admin_Catch",
                   [(2835, 482), (2835, 453)])

    add_node("Process_Admin", "Admin_Task_AutoXlookup", "serviceTask",
             "Otomasi XLOOKUP Sinkronisasi ke Action Tracker",
             2900, 465, 150, 70,
             doc="RACI: [R: Sistem/Admin, A: BM, C: -, I: -]. Rumus otomatis menarik status visit, pain point, dan tanggal komitmen bayar.")

    add_node("Process_Admin", "Admin_Task_ValidasiKasir", "userTask",
             "Validasi Bukti Kunjungan & Verifikasi Kasir",
             3090, 465, 150, 70,
             doc="RACI: [R: Admin, A: BM, C: Kasir, I: -]. Memeriksa foto modem, koordinat GPS, dan status pembayaran di loket kasir / billing.")

    # Center x = 3345 matching BM_Catch_Rekomendasi
    add_node("Process_Admin", "Admin_Send_RekomendasiClosing", "sendTask",
             "Kirim Rekap Tindak Lanjut & Rekomendasi ke BM",
             3270, 465, 150, 70,
             doc="RACI: [R: Admin, A: BM, C: -, I: BM]. Menyerahkan berkas verifikasi dan rekomendasi penutupan status WO kepada BM.")

    add_node("Process_Admin", "Admin_End", "endEvent",
             "Selesai Administrasi & Kasir Cabang",
             3460, 482, 36, 36,
             label_box={"x": 3430, "y": 525, "w": 96, "h": 27})

    # Admin Sequence Flows
    add_sequence_flow("Process_Admin", "F_admin_1", "Admin_Start", "Admin_Task_TarikData")
    add_sequence_flow("Process_Admin", "F_admin_2", "Admin_Task_TarikData", "Admin_Task_InputSheet")
    add_sequence_flow("Process_Admin", "F_admin_3", "Admin_Task_InputSheet", "Admin_GW_Kelayakan")
    add_sequence_flow("Process_Admin", "F_admin_tidak", "Admin_GW_Kelayakan", "Admin_Task_NonVisit",
                      name="Tidak Layak",
                      waypoints=[(655, 475), (655, 430), (730, 430)],
                      label_box={"x": 662, "y": 440, "w": 65, "h": 14})
    add_sequence_flow("Process_Admin", "F_admin_end_nv", "Admin_Task_NonVisit", "Admin_End_NonVisit")
    add_sequence_flow("Process_Admin", "F_admin_ya", "Admin_GW_Kelayakan", "Admin_Send_PengajuanWO",
                      name="Layak Visit",
                      waypoints=[(680, 500), (722, 500), (722, 510), (765, 510)],
                      label_box={"x": 688, "y": 482, "w": 60, "h": 14})
    # Long wait flow: clean horizontal line across middle pool
    add_sequence_flow("Process_Admin", "F_admin_wait", "Admin_Send_PengajuanWO", "Admin_Catch_ResponAE",
                      waypoints=[(915, 510), (915, 500), (2817, 500)])
    add_sequence_flow("Process_Admin", "F_admin_4", "Admin_Catch_ResponAE", "Admin_Task_AutoXlookup")
    add_sequence_flow("Process_Admin", "F_admin_5", "Admin_Task_AutoXlookup", "Admin_Task_ValidasiKasir")
    add_sequence_flow("Process_Admin", "F_admin_6", "Admin_Task_ValidasiKasir", "Admin_Send_RekomendasiClosing")
    add_sequence_flow("Process_Admin", "F_admin_7", "Admin_Send_RekomendasiClosing", "Admin_End")

    # =========================================================================
    # 2. PROCESS BRANCH MANAGER (Pool: Participant_BM, y=40..340)
    # Center y = 160
    # =========================================================================
    # Center x = 840 matching Admin_Send_PengajuanWO
    add_node("Process_BM", "BM_Start_TerimaWO", "startEvent",
             "Terima Pengajuan Daftar WO dari Admin Cabang",
             822, 142, 36, 36,
             doc="RACI: [R: BM, A: BM, C: Admin, I: -]. BM menerima usulan daftar pelanggan isolir untuk diterbitkan WO visit.",
             event_def="messageEventDefinition",
             event_attr={"id": "MED_BM_Start", "messageRef": "Msg_Admin_BM_Pengajuan"},
             label_box={"x": 790, "y": 185, "w": 100, "h": 27})
    add_annotation("TextAnnotation_BM_Start", "Terima Pengajuan Daftar\nWO dari Admin Cabang",
                   740, 80, 170, 43, "BM_Start_TerimaWO", "Association_BM_Start",
                   [(840, 142), (825, 123)])

    add_node("Process_BM", "BM_Task_VerifikasiAE", "userTask",
             "Verifikasi Riwayat Closing & Status Keaktifan AE",
             910, 125, 150, 70,
             doc="RACI: [R: BM, A: BM, C: Admin, I: -]. Memeriksa data AE penutup awal dan status kepegawaian aktif di cabang.")

    add_node("Process_BM", "BM_GW_CekStatusAE", "exclusiveGateway",
             "Apakah AE Closing Awal Masih Aktif di Cabang?",
             1110, 135, 50, 50)
    add_annotation("TextAnnotation_BM_GW1", "Apakah AE Closing Awal\nMasih Aktif di Cabang?",
                   940, 65, 160, 43, "BM_GW_CekStatusAE", "Association_BM_GW1",
                   [(1135, 135), (1135, 86), (1100, 86)])

    add_node("Process_BM", "BM_Task_AssignAsli", "userTask",
             "Tetapkan Penugasan WO ke AE Closing Asli",
             1210, 65, 150, 70,
             doc="RACI: [R: BM, A: BM, C: -, I: AE]. Menugaskan AE yang closing awal untuk menjaga akuntabilitas kohort P1-P4.")

    add_node("Process_BM", "BM_Task_HandoverAE", "userTask",
             "Handover Penugasan WO ke AE Area Terdekat",
             1210, 185, 150, 70,
             doc="RACI: [R: BM, A: BM, C: -, I: AE]. Mengalihkan penugasan ke AE terdekat jika AE closing awal telah resign / mutasi.")

    add_node("Process_BM", "BM_GW_MergeAssign", "exclusiveGateway",
             "Konvergensi Penugasan AE Lapangan",
             1410, 135, 50, 50)
    add_annotation("TextAnnotation_BM_Merge1", "Konvergensi Penugasan\nAE Lapangan",
                   1440, 65, 150, 43, "BM_GW_MergeAssign", "Association_BM_Merge1",
                   [(1435, 135), (1435, 86), (1440, 86)])

    add_node("Process_BM", "BM_Task_Otorisasi", "userTask",
             "Otorisasi Status WO Menjadi ASSIGNED di Sheet",
             1500, 125, 150, 70,
             doc="RACI: [R: BM, A: BM, C: Admin, I: AE]. Menyetujui alokasi penugasan dan mengunci status WO.")

    # Center x = 1765 matching AE_Start_TerimaWO
    add_node("Process_BM", "BM_Send_DistribusiWO", "sendTask",
             "Distribusikan Penugasan WO & Token PPPoE ke AE",
             1690, 125, 150, 70,
             doc="RACI: [R: BM, A: BM, C: -, I: AE]. Menyerahkan token PPPoE, nama pelanggan, dan instruksi visit ke ponsel AE.")

    # Catch Rekomendasi from Admin (Center x = 3345 matching Admin_Send_RekomendasiClosing)
    add_node("Process_BM", "BM_Catch_Rekomendasi", "intermediateCatchEvent",
             "Terima Rekomendasi Closing Admin",
             3327, 142, 36, 36,
             doc="RACI: [R: BM, A: BM, C: Admin, I: -]. Menerima rekap verifikasi lapangan dan usulan penutupan status WO.",
             event_def="messageEventDefinition",
             event_attr={"id": "MED_BM_Catch", "messageRef": "Msg_Admin_BM_Rekomendasi"},
             label_box={"x": 3295, "y": 185, "w": 100, "h": 27})
    add_annotation("TextAnnotation_BM_Catch", "Terima Berkas Tindak Lanjut\n& Rekomendasi Admin",
                   3250, 80, 190, 43, "BM_Catch_Rekomendasi", "Association_BM_Catch",
                   [(3345, 142), (3345, 123)])

    add_node("Process_BM", "BM_GW_EvaluasiClosing", "exclusiveGateway",
             "Evaluasi Kondisi Penutupan Work Order?",
             3420, 135, 50, 50)
    add_annotation("TextAnnotation_BM_GW2", "Evaluasi Kondisi Penutupan\nWork Order?",
                   3330, 215, 150, 43, "BM_GW_EvaluasiClosing", "Association_BM_GW2",
                   [(3445, 185), (3445, 236), (3480, 236)])

    add_node("Process_BM", "BM_Task_CloseTerselamatkan", "userTask",
             "Update Status WO: CLOSED (Terselamatkan)",
             3520, 65, 150, 70,
             doc="RACI: [R: BM, A: BM, C: Admin, I: Retensi]. Pelanggan membayar tagihan atau downgrade aktif. WO resmi ditutup sukses.")

    add_node("Process_BM", "BM_Task_KeepOpen", "userTask",
             "Pertahankan Status WO: OPEN (Follow-Up Ulang)",
             3520, 145, 150, 70,
             doc="RACI: [R: BM, A: BM, C: AE, I: -]. Pelanggan meminta kelonggaran tanggal bayar. WO tetap aktif dipantau.")

    add_node("Process_BM", "BM_Task_CloseTerminate", "userTask",
             "Update Status WO: CLOSED (Terminate)",
             3520, 225, 150, 70,
             doc="RACI: [R: BM, A: BM, C: Admin, I: Retensi]. Pelanggan berhenti dan modem kembali ke gudang cabang.")

    add_node("Process_BM", "BM_GW_MergeClosing", "exclusiveGateway",
             "Konvergensi Status Akhir Work Order",
             3720, 135, 50, 50)
    add_annotation("TextAnnotation_BM_Merge2", "Konvergensi Status\nAkhir Work Order",
                   3670, 70, 150, 43, "BM_GW_MergeClosing", "Association_BM_Merge2",
                   [(3745, 135), (3745, 113)])

    add_node("Process_BM", "BM_Task_ArsipKinerja", "userTask",
             "Arsipkan Laporan Retensi & Evaluasi Kinerja AE",
             3810, 125, 150, 70,
             doc="RACI: [R: BM, A: BM, C: BP, I: Aul]. Merekap pencapaian penyelamatan kohort dan evaluasi efektivitas visit AE.")

    add_node("Process_BM", "BM_End", "endEvent",
             "Selesai Evaluasi & Rekonsiliasi WO",
             4000, 142, 36, 36,
             label_box={"x": 3970, "y": 185, "w": 96, "h": 27})

    # BM Sequence Flows
    add_sequence_flow("Process_BM", "F_bm_1", "BM_Start_TerimaWO", "BM_Task_VerifikasiAE")
    add_sequence_flow("Process_BM", "F_bm_2", "BM_Task_VerifikasiAE", "BM_GW_CekStatusAE")
    add_sequence_flow("Process_BM", "F_bm_aktif", "BM_GW_CekStatusAE", "BM_Task_AssignAsli",
                      name="AE Aktif",
                      waypoints=[(1135, 135), (1135, 100), (1210, 100)],
                      label_box={"x": 1145, "y": 105, "w": 50, "h": 14})
    add_sequence_flow("Process_BM", "F_bm_resign", "BM_GW_CekStatusAE", "BM_Task_HandoverAE",
                      name="AE Resign / Mutasi",
                      waypoints=[(1135, 185), (1135, 220), (1210, 220)],
                      label_box={"x": 1140, "y": 195, "w": 90, "h": 14})
    add_sequence_flow("Process_BM", "F_bm_m1", "BM_Task_AssignAsli", "BM_GW_MergeAssign",
                      waypoints=[(1360, 100), (1435, 100), (1435, 135)])
    add_sequence_flow("Process_BM", "F_bm_m2", "BM_Task_HandoverAE", "BM_GW_MergeAssign",
                      waypoints=[(1360, 220), (1435, 220), (1435, 185)])
    add_sequence_flow("Process_BM", "F_bm_3", "BM_GW_MergeAssign", "BM_Task_Otorisasi")
    add_sequence_flow("Process_BM", "F_bm_4", "BM_Task_Otorisasi", "BM_Send_DistribusiWO")
    # Long wait flow: clean horizontal line across top pool
    add_sequence_flow("Process_BM", "F_bm_wait", "BM_Send_DistribusiWO", "BM_Catch_Rekomendasi",
                      waypoints=[(1840, 160), (3327, 160)])
    add_sequence_flow("Process_BM", "F_bm_5", "BM_Catch_Rekomendasi", "BM_GW_EvaluasiClosing")
    add_sequence_flow("Process_BM", "F_bm_close_sukses", "BM_GW_EvaluasiClosing", "BM_Task_CloseTerselamatkan",
                      name="Lunas / Downgrade",
                      waypoints=[(3445, 135), (3445, 100), (3520, 100)],
                      label_box={"x": 3448, "y": 105, "w": 65, "h": 14})
    add_sequence_flow("Process_BM", "F_bm_open", "BM_GW_EvaluasiClosing", "BM_Task_KeepOpen",
                      name="Janji Bayar",
                      waypoints=[(3470, 160), (3495, 160), (3495, 180), (3520, 180)],
                      label_box={"x": 3465, "y": 162, "w": 55, "h": 14})
    add_sequence_flow("Process_BM", "F_bm_close_term", "BM_GW_EvaluasiClosing", "BM_Task_CloseTerminate",
                      name="Terminate",
                      waypoints=[(3445, 185), (3445, 260), (3520, 260)],
                      label_box={"x": 3448, "y": 235, "w": 55, "h": 14})
    add_sequence_flow("Process_BM", "F_bm_m_close1", "BM_Task_CloseTerselamatkan", "BM_GW_MergeClosing",
                      waypoints=[(3670, 100), (3745, 100), (3745, 135)])
    add_sequence_flow("Process_BM", "F_bm_m_close2", "BM_Task_KeepOpen", "BM_GW_MergeClosing",
                      waypoints=[(3670, 180), (3720, 180), (3720, 160)])
    add_sequence_flow("Process_BM", "F_bm_m_close3", "BM_Task_CloseTerminate", "BM_GW_MergeClosing",
                      waypoints=[(3670, 260), (3745, 260), (3745, 185)])
    add_sequence_flow("Process_BM", "F_bm_6", "BM_GW_MergeClosing", "BM_Task_ArsipKinerja")
    add_sequence_flow("Process_BM", "F_bm_7", "BM_Task_ArsipKinerja", "BM_End")

    # =========================================================================
    # 3. PROCESS AE LAPANGAN (Pool: Participant_AE, y=680..940)
    # Center y = 800
    # =========================================================================
    # Center x = 1765 matching BM_Send_DistribusiWO
    add_node("Process_AE", "AE_Start_TerimaWO", "startEvent",
             "Terima Penugasan WO & Token PPPoE",
             1747, 782, 36, 36,
             doc="RACI: [R: AE, A: BM, C: -, I: -]. AE menerima mandat kunjungan dan token PPPoE dari BM melalui ponsel.",
             event_def="messageEventDefinition",
             event_attr={"id": "MED_AE_Start", "messageRef": "Msg_BM_AE_Distribusi"},
             label_box={"x": 1715, "y": 825, "w": 100, "h": 27})
    add_annotation("TextAnnotation_AE_Start", "Terima Penugasan WO\n& Token PPPoE dari BM",
                   1670, 710, 190, 43, "AE_Start_TerimaWO", "Association_AE_Start",
                   [(1765, 782), (1765, 753)])

    add_node("Process_AE", "AE_Task_BukaForm", "userTask",
             "Buka Google Form & Masukkan Token PPPoE",
             1830, 765, 150, 70,
             doc="RACI: [R: AE, A: BM, C: -, I: -]. Membuka form di ponsel dan memasukkan ID PPPoE serta nama pelanggan.")

    add_node("Process_AE", "AE_Task_ValidasiFisik", "userTask",
             "Validasi Fisik: Upload Foto Modem & GPS",
             2020, 765, 150, 70,
             doc="RACI: [R: AE, A: BM, C: -, I: -]. Memotret modem menyala di rumah pelanggan dan mengambil koordinat GPS.")

    add_node("Process_AE", "AE_GW_UrutanVisit", "exclusiveGateway",
             "Apakah Kunjungan Pertama Hari Ini (Kalender)?",
             2210, 775, 50, 50)
    add_annotation("TextAnnotation_AE_GW1", "Apakah Kunjungan Pertama\nHari Ini (Kalender)?",
                   2050, 705, 150, 43, "AE_GW_UrutanVisit", "Association_AE_GW1",
                   [(2235, 775), (2235, 726), (2200, 726)])

    add_node("Process_AE", "AE_Task_7Topik", "userTask",
             "Jalankan 7 Topik Percakapan Konsultatif Empatik",
             2300, 700, 150, 70,
             doc="RACI: [R: AE, A: BM, C: -, I: -]. Menanyakan kondisi layanan, kendala, kepuasan, komitmen kelanjutan, kendala bayar, dll.")

    add_node("Process_AE", "AE_Task_CatatanRingkas", "userTask",
             "Isi Catatan Lapangan Ringkas (Textarea Bebas)",
             2300, 830, 150, 70,
             doc="RACI: [R: AE, A: BM, C: -, I: -]. Mencatat hasil komunikasi, perkembangan janji bayar, atau kondisi terkini.")

    add_node("Process_AE", "AE_GW_MergeVisit", "exclusiveGateway",
             "Konvergensi Isian Form Visit Lapangan",
             2490, 775, 50, 50)
    add_annotation("TextAnnotation_AE_Merge1", "Konvergensi Isian Form\nVisit Lapangan",
                   2510, 705, 150, 43, "AE_GW_MergeVisit", "Association_AE_Merge1",
                   [(2515, 775), (2515, 748)])

    add_node("Process_AE", "AE_Task_Klasifikasi", "userTask",
             "Klasifikasi 10 Pain Point & Catat Janji Bayar",
             2580, 765, 150, 70,
             doc="RACI: [R: AE, A: BM, C: -, I: -]. Memetakan akar masalah (Financial/Gangguan/dll) dan tanggal komitmen bayar.")

    # Center x = 2835 matching Admin_Catch_ResponAE
    add_node("Process_AE", "AE_Send_SubmitForm", "sendTask",
             "Submit Google Form (Kirim Data ke Spreadsheet)",
             2760, 765, 150, 70,
             doc="RACI: [R: AE, A: BM, C: Admin, I: BM]. Mengirim respon form secara real-time ke sheet RESPON_FORM_VISIT.")

    add_node("Process_AE", "AE_End", "endEvent",
             "Selesai Pelaksanaan Kunjungan Lapangan",
             2950, 782, 36, 36,
             label_box={"x": 2920, "y": 825, "w": 96, "h": 27})

    # AE Sequence Flows
    add_sequence_flow("Process_AE", "F_ae_1", "AE_Start_TerimaWO", "AE_Task_BukaForm")
    add_sequence_flow("Process_AE", "F_ae_2", "AE_Task_BukaForm", "AE_Task_ValidasiFisik")
    add_sequence_flow("Process_AE", "F_ae_3", "AE_Task_ValidasiFisik", "AE_GW_UrutanVisit")
    add_sequence_flow("Process_AE", "F_ae_visit1", "AE_GW_UrutanVisit", "AE_Task_7Topik",
                      name="Visit Pertama",
                      waypoints=[(2235, 775), (2235, 735), (2300, 735)],
                      label_box={"x": 2240, "y": 740, "w": 65, "h": 14})
    add_sequence_flow("Process_AE", "F_ae_visit_lanjut", "AE_GW_UrutanVisit", "AE_Task_CatatanRingkas",
                      name="Visit Lanjutan",
                      waypoints=[(2235, 825), (2235, 865), (2300, 865)],
                      label_box={"x": 2240, "y": 840, "w": 65, "h": 14})
    add_sequence_flow("Process_AE", "F_ae_m1", "AE_Task_7Topik", "AE_GW_MergeVisit",
                      waypoints=[(2450, 735), (2515, 735), (2515, 775)])
    add_sequence_flow("Process_AE", "F_ae_m2", "AE_Task_CatatanRingkas", "AE_GW_MergeVisit",
                      waypoints=[(2450, 865), (2515, 865), (2515, 825)])
    add_sequence_flow("Process_AE", "F_ae_4", "AE_GW_MergeVisit", "AE_Task_Klasifikasi")
    add_sequence_flow("Process_AE", "F_ae_5", "AE_Task_Klasifikasi", "AE_Send_SubmitForm")
    add_sequence_flow("Process_AE", "F_ae_6", "AE_Send_SubmitForm", "AE_End")

    # =========================================================================
    # 4. MESSAGE FLOWS (Inter-Pool Collaboration)
    # Strictly vertical lines matching source & target Center X
    # =========================================================================
    # MF 1: Admin -> BM (Straight UP at x=840)
    add_message_flow("Flow_Admin_BM_Pengajuan", "Admin_Send_PengajuanWO", "BM_Start_TerimaWO",
                     "Msg_Admin_BM_Pengajuan",
                     [(840, 475), (840, 178)])

    # MF 2: BM -> AE (Straight DOWN at x=1765)
    add_message_flow("Flow_BM_AE_Distribusi", "BM_Send_DistribusiWO", "AE_Start_TerimaWO",
                     "Msg_BM_AE_Distribusi",
                     [(1765, 195), (1765, 782)])

    # MF 3: AE -> Admin (Straight UP at x=2835)
    add_message_flow("Flow_AE_Admin_Respon", "AE_Send_SubmitForm", "Admin_Catch_ResponAE",
                     "Msg_AE_Admin_Respon",
                     [(2835, 765), (2835, 518)])

    # MF 4: Admin -> BM (Straight UP at x=3345)
    add_message_flow("Flow_Admin_BM_Rekomendasi", "Admin_Send_RekomendasiClosing", "BM_Catch_Rekomendasi",
                     "Msg_Admin_BM_Rekomendasi",
                     [(3345, 465), (3345, 178)])

    # =========================================================================
    # 5. BPMNDI DIAGRAM & PLANE
    # =========================================================================
    diagram = ET.SubElement(definitions, f"{{{NS_BPMNDI}}}BPMNDiagram", {
        "id": "BPMNDiagram_Alur_Pengisian_Data_Final"
    })
    plane = ET.SubElement(diagram, f"{{{NS_BPMNDI}}}BPMNPlane", {
        "id": "BPMNPlane_Alur_Pengisian_Data_Final",
        "bpmnElement": "Collaboration_Alur_Pengisian_Data"
    })

    # Render Participants (Pools) first
    for p_id, p_name, p_proc, px, py, pw, ph in participants:
        shape = ET.SubElement(plane, f"{{{NS_BPMNDI}}}BPMNShape", {
            "id": f"Shape_{p_id}",
            "bpmnElement": p_id,
            "isHorizontal": "true"
        })
        ET.SubElement(shape, f"{{{NS_DC}}}Bounds", {
            "x": str(px),
            "y": str(py),
            "width": str(pw),
            "height": str(ph)
        })

    # Render Flow Nodes Shapes
    for node_id, data in shapes.items():
        if data.get("is_pool"):
            continue
        attribs = {
            "id": f"Shape_{node_id}",
            "bpmnElement": node_id
        }
        if data.get("is_gateway"):
            attribs["isMarkerVisible"] = "true"
        shape = ET.SubElement(plane, f"{{{NS_BPMNDI}}}BPMNShape", attribs)
        ET.SubElement(shape, f"{{{NS_DC}}}Bounds", {
            "x": str(data["x"]),
            "y": str(data["y"]),
            "width": str(data["w"]),
            "height": str(data["h"])
        })
        if data.get("label_box"):
            lb = data["label_box"]
            lbl = ET.SubElement(shape, f"{{{NS_BPMNDI}}}BPMNLabel")
            ET.SubElement(lbl, f"{{{NS_DC}}}Bounds", {
                "x": str(lb["x"]),
                "y": str(lb["y"]),
                "width": str(lb["w"]),
                "height": str(lb["h"])
            })

    # Render Text Annotations
    for ta in text_annotations:
        shape = ET.SubElement(plane, f"{{{NS_BPMNDI}}}BPMNShape", {
            "id": f"{ta['id']}_di",
            "bpmnElement": ta["id"]
        })
        ET.SubElement(shape, f"{{{NS_DC}}}Bounds", {
            "x": str(ta["x"]),
            "y": str(ta["y"]),
            "width": str(ta["w"]),
            "height": str(ta["h"])
        })

    # Render Edges (Sequence Flows & Message Flows)
    for edge_data in edges:
        edge = ET.SubElement(plane, f"{{{NS_BPMNDI}}}BPMNEdge", {
            "id": edge_data["id"],
            "bpmnElement": edge_data["bpmnElement"]
        })
        for wx, wy in edge_data["waypoints"]:
            ET.SubElement(edge, f"{{{NS_DI}}}waypoint", {
                "x": str(wx),
                "y": str(wy)
            })
        if edge_data.get("label_box"):
            lb = edge_data["label_box"]
            lbl = ET.SubElement(edge, f"{{{NS_BPMNDI}}}BPMNLabel")
            ET.SubElement(lbl, f"{{{NS_DC}}}Bounds", {
                "x": str(lb["x"]),
                "y": str(lb["y"]),
                "width": str(lb["w"]),
                "height": str(lb["h"])
            })

    # Render Associations
    for ta in text_annotations:
        assoc = ET.SubElement(plane, f"{{{NS_BPMNDI}}}BPMNEdge", {
            "id": f"{ta['assoc_id']}_di",
            "bpmnElement": ta["assoc_id"]
        })
        for wx, wy in ta["assoc_waypoints"]:
            ET.SubElement(assoc, f"{{{NS_DI}}}waypoint", {
                "x": str(wx),
                "y": str(wy)
            })

    # Generate XML with minidom pretty-print
    raw_xml = ET.tostring(definitions, encoding="utf-8")
    parsed = minidom.parseString(raw_xml)
    pretty_xml = parsed.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")

    clean_lines = [line for line in pretty_xml.splitlines() if line.strip()]
    final_xml = "\n".join(clean_lines)

    with open(target_file, "w", encoding="utf-8") as f:
        f.write(final_xml)

    print(f"BPMN Model successfully generated: {target_file}")
    print(f"Total Participants: {len(participants)}")
    print(f"Total Flow Nodes: {len(shapes) - len(participants)}")
    print(f"Total Text Annotations: {len(text_annotations)}")
    print(f"Total Sequence/Message Edges: {len(edges)}")

if __name__ == "__main__":
    generate_bpmn_katalis()
