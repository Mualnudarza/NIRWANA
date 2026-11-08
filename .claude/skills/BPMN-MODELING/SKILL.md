---
name: BPMN-MODELING
description: Pemodelan proses bisnis dan SOP menggunakan notasi resmi OMG BPMN 2.0 (Level 0 Single-Pool vs Level 1 Multi-Pool Kolaboratif) dengan tata letak geometris bebas tabrakan (zero-collision layout), arsitektur siap simulasi token (Camunda Modeler bpmn-js-token-simulation anti-stoppage), dan audit mutu BEF4LLM. Hasilkan file .bpmn (XML valid bpmndi) anti-deadlock yang dapat dibuka dan disimulasikan di Camunda Modeler, bpmn.io, atau draw.io. Gunakan ketika pengguna meminta diagram alur proses, SOP visual, atau pemodelan kolaborasi multi-peran.
---

# PANDUAN OPERASIONAL SKILL BPMN-MODELING

Modul ini memandu agen VISUALISATOR (Direktorat IV) dalam memproduksi diagram proses bisnis berbasis spesifikasi resmi OMG BPMN 2.0 (ISO/IEC 19510) dan memandu agen AUDITOR (Direktorat III) dalam memvalidasi mutunya berbasis kerangka kerja BEF4LLM. Luaran utama adalah berkas `.bpmn` XML yang valid, bebas dari cacat logika deadlock, memiliki tata letak geometris nol tabrakan (*zero-collision layout*), siap disimulasikan tanpa titik henti (*token simulation-ready*), dan dapat langsung dibuka di Camunda Modeler, bpmn.io, atau draw.io.

---

## 1. Lima Pilar Standar BPMN Berkualitas

1. **Rapi (Neat Geometry)**: Zero overlaps pada bentuk, teks label, dan garis alur. Lintasan alur ortogonal tidak memotong kotak aktivitas lain.
2. **Konsisten (Consistent Standards)**: Dimensi elemen standar, penamaan baku `[Kata Kerja Aktif] + [Objek Spesifik]`, dan pencatatan wewenang RACI lengkap di `<bpmn:documentation>`.
3. **Jelas Notasinya (Rich BPMN 2.0 Semantics & Flat Canvas Architecture)**: Pemanfaatan Task khusus (Service, User, Send, Receive), Intermediate Events (Message, Timer), arsitektur kanvas datar (*flat*) tanpa sub-proses bersarang yang membuka tab baru di Camunda Modeler, serta kepatuhan mutlak ketiadaan simpul menggantung (*zero disconnected notations*).
4. **Adaptif Kompleksitas (Adaptive Pool Complexity)**: Pemisahan atau penggabungan pool disesuaikan dengan arsitektur **Level 0 (LV0)** untuk proses internal linier sederhana atau **Level 1 (LV1)** untuk kolaborasi strategis multi-entitas asinkron.
5. **Siap Disimulasikan (Token Simulation-Ready Architecture & Anti-Stoppage Design)**: Diagram 100% bebas dari titik henti mati (*passive dead-ends*), pemblokiran token (*unclickable choke points*), maupun kebuntuan penggabungan paralel (*starving parallel joins*) saat diuji menggunakan mesin eksekusi token (seperti `bpmn-js-token-simulation` pada Camunda Modeler). Menjamin setiap token yang diproduksi dari Start Event dapat mengalir mulus hingga End Event melalui interaksi klik yang teruji dan deterministik.

---

## 2. Alur Kerja Standar 7 Tahap (Wajib Berurutan)

```text
[1] Klarifikasi Scope & Penentuan Tingkat Kompleksitas (LV0 vs LV1)
    - LV0: 1 Pool tunggal dengan attached lanes (alur operasional internal linier).
    - LV1: Multi-Pool otonom kolaboratif (lintas entitas mandiri dengan pertukaran pesan asinkron).

[2] Susun Narasi Langkah & Matriks RACI
    Petakan langkah kerja dalam format kronologis:
    [Peran] -> [Aktivitas] -> [Kondisi/Gateway] -> [Keluaran Terukur]
    Pastikan setiap aktivitas memiliki catatan matriks RACI lengkap.

[3] Pemilihan Elemen, Flat Task Sequencing, & Desain Kesiapan Simulasi (Anti-Deadlock)
    Gunakan alur tugas sekuensial datar (flat canvas) tanpa sub-proses drilldown.
    Terapkan arsitektur Single-Start Pool per entitas, konversi penangkapan pesan menjadi
    task interaktif (User/Receive Task), simetri gerbang (split/join balance),
    dan pembatas siklus loop iterasi (counter guardrails).

[4] Sintesis XML .bpmn & Penerapan 5 Hukum Geometri Bebas Tabrakan
    Hitung koordinat geometris bpmndi: horizontal staggering, inter-pool buffer corridors (50-70px),
    pemisahan vertikal catch events, dan expressway tol untuk alur jarak jauh.

[5] Gerbang Audit Mandiri BEF4LLM, Verifikasi Geometri, & Uji Simulasi Token
    Jalankan verifikasi 4 dimensi: Validitas XSD (Q_val), 17 Aturan Sintaksis (Q_syn),
    Uji Geometri Nol Tabrakan & Uji Simulasi Token Dinamis Zero-Stoppage (Q_prag),
    serta Ketertelusuran Semantik RACI (Q_sem).

[6] Sajikan Preview Swimlane ASCII di Chat Cowork
    Tampilkan diagram swimlane teks ASCII di jendela obrolan untuk verifikasi visual pengguna
    sebelum berkas fisik ditulis ke penyimpanan.

[7] Penulisan Berkas & Serah Terima Deliverable
    Simpan berkas fisik ke DELIVERABLES/<NAMA-PROYEK>/<NAMA-PROSES>.bpmn
    (atau DELIVERABLES/TEMPORARY/<NAMA-PROSES>.bpmn jika folder proyek belum ditentukan).
    Serahkan ke agen AUDITOR untuk pencatatan jaminan mutu rilis.
```

---

## 3. Taksonomi Level Arsitektur: LV0 vs LV1

```text
+----------------------------------------------------------------------------------------------------+
|                                    MATRIKS KLASIFIKASI MODEL BPMN                                  |
+------------------------------+----------------------------------+----------------------------------+
| Kriteria Evaluasi            | Level 0 (LV0: Sederhana/Tunggal) | Level 1 (LV1: Kolaboratif/Maju)  |
+------------------------------+----------------------------------+----------------------------------+
| Struktur Wadah               | 1 Pool Tunggal dengan Lanes      | Multi-Pool Otonom (Collaboration)|
| Hubungan Antar-Peran         | Internal satu divisi / alur sepi | Lintas fungsi independen/eksternal|
| Alur Penghubung Antar-Peran  | bpmn:sequenceFlow menyeberang lane| bpmn:messageFlow (asinkron)      |
| Isolasi Sequence Flow        | Berbagi alur dalam 1 proses      | Terisolasi 100% di dalam pool    |
| Granularitas Aktivitas       | Rata-rata 10-15 Task sekuensial  | 20-40+ Task dengan Sub-Process   |
| Karakteristik Logika         | Linier, Gateway XOR sederhana    | Paralel AND, Boundary Escalation |
| Contoh Kasus Penggunaan      | SOP Pengajuan Cuti, Approval SPK | Monitoring Retensi, Audit Mutu HO|
+------------------------------+----------------------------------+----------------------------------+
```

### 3.1 Kaidah Arsitektur Level 0 (LV0)
- Menggunakan 1 `bpmn:participant` dan 1 `bpmn:process`.
- Tanggung jawab dibagi dengan `bpmn:laneSet` dan `bpmn:lane` yang saling menempel.
- Alur antar-lane menggunakan `bpmn:sequenceFlow`. Dilarang menggunakan `bpmn:messageFlow` di dalam pool tunggal.

### 3.2 Kaidah Arsitektur Level 1 (LV1)
- Menggunakan wadah utama `bpmn:collaboration`.
- Setiap aktor/entitas otonom dimodelkan sebagai Pool mandiri (`bpmn:participant`) dengan `bpmn:process` terpisah.
- **Hukum Isolasi Mutlak**:
  - `bpmn:sequenceFlow` **hanya berlaku di dalam pool yang sama** dan dilarang keras menyeberang batas pool.
  - `bpmn:messageFlow` **hanya menghubungkan antar-pool berbeda** untuk pertukaran data/dokumen secara asinkron.
  - **Arsitektur Flat Kanvas**: Rangkaian aktivitas di dalam pool dimodelkan secara sekuensial datar (*flat task chain*), meniadakan pembungkus sub-proses yang membuka tab baru di Camunda Modeler untuk menjamin transparansi visual end-to-end.
  - **Pencegahan Kebuntuan Asinkron**: Setiap penangkapan pesan kondisional dilindungi gerbang bypass eksklusif.

---

## 4. Lima Hukum Geometri Tata Letak Bebas Tabrakan (Zero-Collision Laws)

Patuhi lima hukum geometris berikut agar diagram tidak mengalami garis tumpang tindih atau memotong kotak aktivitas:

### 4.1 Hukum 1: Horizontal Staggering pada Task Dispatch Paralel
Jika sebuah gateway atau aktivitas mendistribusikan penugasan ke beberapa pool berbeda secara paralel, **dilarang menumpuk Send Task secara vertikal pada koordinat X yang sama**.
- Geser posisi X minimal 120-160px untuk masing-masing Send Task.
- Hal ini memberikan ruang vertikal bebas bagi garis *Message Flow* meluncur ke pool bawah tanpa menembus kotak task lain.

### 4.2 Hukum 2: Dedicated Inter-Pool Routing Corridors (Buffer 50-70px)
Sediakan ruang penyangga horizontal selebar 50 hingga 70 piksel di antara pool yang bertetangga (contoh: y=210, y=630, y=1370, y=1810).
- Seluruh segmen horizontal dari `bpmn:messageFlow` wajib melintas di dalam koridor ini.
- Garis alur pesan dilarang memotong interior aktivitas atau sub-process pada pool lain.

### 4.3 Hukum 3: Pemisahan Vertikal Simetris pada Catch Events
Ketika dua *Intermediate Catch Event* menangkap balasan dari pool bawahan dan alurnya menyatu ke *Parallel Join Gateway*:
- Posisikan Catch Event A di jalur atas (`y_gateway - 65px`) dan Catch Event B di jalur bawah (`y_gateway + 45px`).
- Keduanya memasuki gateway join secara simetris dari sisi atas dan bawah tanpa saling bertabrakan.

### 4.4 Hukum 4: Boundary Extension & Titik Pangkal Sub-Process
- Kotak `<bpmn:subProcess isExpanded="true">` wajib menyediakan margin minimal 45-50px dari *End Event* internal ke batas kanan sub-process.
- `bpmn:sequenceFlow` yang menghubungkan sub-process ke aktivitas luar **wajib berpangkal dari garis batas terluar sub-process**, bukan dari *End Event* internal.
- Boundary event ditempatkan di tepi border sub-process dengan orientasi keluar.

### 4.5 Hukum 5: Expressway Routing Corridor untuk Alur Jarak Jauh
Jika aktivitas di pool terbawah harus mengirimkan dokumen ke pool teratas (misal: BA/PCO ke Aul) melompati pool-pool padat:
- Arahkan alur secara horizontal menuju sisi kanan kanvas (area kosong, misal x=4420).
- Naikkan alur tegak lurus di jalur ekspres vertikal tersebut, lalu belokkan ke koridor pool tujuan.

---

## 5. Katalog Elemen & Standar Dimensi Geometri

```text
+------------------------+-----------+------------+------------------------------------+
| Elemen BPMN            | Lebar (w) | Tinggi (h) | Posisi Label Default               |
+------------------------+-----------+------------+------------------------------------+
| Pool (Participant)     | 4000-4800 | 180 - 680  | Header vertikal kiri               |
| Sub-Process (Expanded) | 480 - 820 | 160 - 310  | Header teks kiri atas internal     |
| User / Service Task    | 110 - 130 | 70         | Tengah interior kotak              |
| Send / Receive Task    | 120       | 70         | Tengah interior kotak              |
| Gateway (Semua Jenis)  | 50        | 50         | Di atas / di bawah belah ketupat   |
| Start / End Event      | 36        | 36         | Di bawah lingkaran (y + 45px)      |
| Intermediate Catch     | 36        | 36         | Di atas / di bawah (margin 15px)   |
| Boundary Event         | 36        | 36         | Menempel di border sub-process     |
| Text Annotation        | 250 - 320 | 65 - 80    | Menghadap task asosiasi            |
+------------------------+-----------+------------+------------------------------------+
```

---

## 6. Template Kanonikal LV1 Multi-Pool Kolaboratif

```xml
<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions
  xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"
  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI"
  xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"
  xmlns:di="http://www.omg.org/spec/DD/20100524/DI"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  id="Definitions_Kolaboratif_LV1"
  targetNamespace="http://bpmn.io/schema/bpmn"
  exporter="Camunda Modeler / MUALNURDARZA Framework"
  exporterVersion="5.20.0">

  <!-- Deklarasi Pesan -->
  <bpmn:message id="Msg_Permintaan" name="Message_Permintaan" />
  <bpmn:message id="Msg_Laporan" name="Message_Laporan" />

  <!-- Wadah Kolaborasi Multi-Pool -->
  <bpmn:collaboration id="Collaboration_1">
    <bpmn:participant id="Participant_EntitasA" name="Entitas Pengarah (A)" processRef="Process_A" />
    <bpmn:participant id="Participant_EntitasB" name="Entitas Pelaksana (B)" processRef="Process_B" />
    <bpmn:messageFlow id="MF_1" name="Dokumen Permintaan" sourceRef="A_Send" targetRef="B_Start" messageRef="Msg_Permintaan" />
    <bpmn:messageFlow id="MF_2" name="Dokumen Laporan" sourceRef="B_Send" targetRef="A_Catch" messageRef="Msg_Laporan" />
  </bpmn:collaboration>

  <!-- PROSES ENTITAS A -->
  <bpmn:process id="Process_A" isExecutable="false">
    <bpmn:startEvent id="A_Start" name="Kebutuhan Muncul">
      <bpmn:outgoing>F_a1</bpmn:outgoing>
    </bpmn:startEvent>
    <bpmn:sendTask id="A_Send" name="Kirim Penugasan ke Pelaksana B">
      <bpmn:documentation>RACI: [R: RoleA, A: RoleA, C: -, I: RoleB]. Menerbitkan surat penugasan.</bpmn:documentation>
      <bpmn:incoming>F_a1</bpmn:incoming>
      <bpmn:outgoing>F_a2</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:intermediateCatchEvent id="A_Catch" name="Terima Laporan Hasil">
      <bpmn:messageEventDefinition id="MED_A" messageRef="Msg_Laporan" />
      <bpmn:incoming>F_a2</bpmn:incoming>
      <bpmn:outgoing>F_a3</bpmn:outgoing>
    </bpmn:intermediateCatchEvent>
    <bpmn:userTask id="A_Review" name="Review &amp; Putuskan Kebijakan">
      <bpmn:documentation>RACI: [R: RoleA, A: RoleA, C: RoleB, I: -]. Melakukan evaluasi berkas.</bpmn:documentation>
      <bpmn:incoming>F_a3</bpmn:incoming>
      <bpmn:outgoing>F_a4</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:endEvent id="A_End" name="Siklus Selesai">
      <bpmn:incoming>F_a4</bpmn:incoming>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="F_a1" sourceRef="A_Start" targetRef="A_Send" />
    <bpmn:sequenceFlow id="F_a2" sourceRef="A_Send" targetRef="A_Catch" />
    <bpmn:sequenceFlow id="F_a3" sourceRef="A_Catch" targetRef="A_Review" />
    <bpmn:sequenceFlow id="F_a4" sourceRef="A_Review" targetRef="A_End" />
  </bpmn:process>

  <!-- PROSES ENTITAS B (FLAT TASK CHAIN) -->
  <bpmn:process id="Process_B" isExecutable="false">
    <bpmn:startEvent id="B_Start" name="Terima Penugasan">
      <bpmn:messageEventDefinition id="MED_B" messageRef="Msg_Permintaan" />
      <bpmn:outgoing>F_b1</bpmn:outgoing>
    </bpmn:startEvent>
    <bpmn:userTask id="B_Task1" name="Verifikasi Bukti Fisik Lapangan">
      <bpmn:documentation>RACI: [R: RoleB, A: RoleB, C: -, I: RoleA]. Memeriksa berkas fisik dan data log transaksi.</bpmn:documentation>
      <bpmn:incoming>F_b1</bpmn:incoming>
      <bpmn:outgoing>F_b2</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:userTask id="B_Task2" name="Analisis Akar Masalah &amp; Rekomendasi Solusi">
      <bpmn:documentation>RACI: [R: RoleB, A: RoleB, C: -, I: RoleA]. Merumuskan akar penyebab deviasi dan tindakan korektif.</bpmn:documentation>
      <bpmn:incoming>F_b2</bpmn:incoming>
      <bpmn:outgoing>F_b3</bpmn:outgoing>
    </bpmn:userTask>
    <bpmn:sendTask id="B_Send" name="Kirim Dokumen Laporan Hasil ke Pengarah A">
      <bpmn:documentation>RACI: [R: RoleB, A: RoleB, C: -, I: RoleA]. Mengirimkan berkas resmi hasil investigasi.</bpmn:documentation>
      <bpmn:incoming>F_b3</bpmn:incoming>
      <bpmn:outgoing>F_b4</bpmn:outgoing>
    </bpmn:sendTask>
    <bpmn:endEvent id="B_End" name="Tugas Selesai">
      <bpmn:incoming>F_b4</bpmn:incoming>
    </bpmn:endEvent>
    <bpmn:sequenceFlow id="F_b1" sourceRef="B_Start" targetRef="B_Task1" />
    <bpmn:sequenceFlow id="F_b2" sourceRef="B_Task1" targetRef="B_Task2" />
    <bpmn:sequenceFlow id="F_b3" sourceRef="B_Task2" targetRef="B_Send" />
    <bpmn:sequenceFlow id="F_b4" sourceRef="B_Send" targetRef="B_End" />
  </bpmn:process>

  <!-- DIAGRAM TATA LETAK GRAFIS (BPMNDI) -->
  <bpmndi:BPMNDiagram id="BPMNDiagram_1">
    <bpmndi:BPMNPlane id="BPMNPlane_1" bpmnElement="Collaboration_1">
      <!-- Bentuk Shape dan Waypoint Edge ortogonal mengikuti Bagian 4 & 5 -->
    </bpmndi:BPMNPlane>
  </bpmndi:BPMNDiagram>
</bpmn:definitions>
```

---

## 7. Aturan Desain Anti-Deadlock, Keseimbangan Gateway, & Kesiapan Simulasi Token (Simulation-Ready Laws)

1. **Simetri Paralel (AND-AND)**: Divergensi AND Split wajib ditutup konvergensi AND Join yang seimbang. Dilarang menutup AND Split dengan XOR Join.
2. **Simetri Eksklusif (XOR-XOR)**: Divergensi XOR Split yang bertemu kembali wajib ditutup melalui XOR Join. Dilarang menutup XOR Split dengan AND Join.
3. **Pencegahan Token Starvation (Konsolidasi Status)**: Seluruh cabang pada AND Split wajib mengalirkan token ke AND Join (gunakan pola *Konsolidasi Status* jika ada cabang gagal). Dilarang terminasi prematur pada cabang paralel kecuali menggunakan *Terminate End Event*.
4. **Pencegahan Uncontrolled Merge**: Konvergensi 2+ sequence flow menuju satu task wajib melalui XOR Join eksplisit.
5. **Hukum Bypass Kondisional pada Catch Events**: Ketika pool hilir menunggu pesan dari pool eksternal yang pemicunya bersyarat (kondisional), pasang Exclusive Gateway evaluasi sebelum Intermediate Catch Event. Cabang "Tidak" wajib langsung mem-bypass ke Merge Gateway hilir agar tidak terjadi kebuntuan permanen.
6. **Pola Penangkapan Asinkron Bertahap**: Untuk entitas pengawas/analitik (misal: Tim Retensi), gunakan pola: `Start Event (Message)` -> `Drafting Task` -> `Intermediate Catch Event (Message)` -> `Finalization Task` -> `End Event`.
7. **Hukum Penyeragaman Single-Start Pool (Unified Single-Start Pool Architecture)**: Setiap `bpmn:process` di dalam `bpmn:participant` (Pool) otonom wajib memiliki **Tepat Satu Canonical Start Event**. Dilarang menempatkan multi-start event terputus dalam satu pool. Seluruh variasi alur internal dicabangkan dari satu start event melalui *Exclusive Gateway Router* awal (misal: `[ROLE]_GW_JenisTugas`).
8. **Hukum Konversi Task Interaktif untuk Penangkapan Pesan (Law of Interactive Message Tasks)**: Elemen `bpmn:intermediateCatchEvent` (Message) pasif yang membekukan simulasi token di Camunda Modeler wajib dikonversi menjadi aktivitas interaktif berupa `bpmn:userTask` atau `bpmn:receiveTask` yang dapat diklik (*clickable stepping*) oleh operator penguji untuk memajukan token. Garis `bpmn:messageFlow` tetap dihubungkan ke task tersebut.
9. **Hukum Jaminan Aliran Token pada Fork-Join Paralel (Guaranteed Parallel Join Token Delivery)**: Setiap jalur cabang yang keluar dari AND Split wajib memiliki aktivitas internal terarah yang menghasilkan token maju (*forward-progressing token*) menuju AND Join. Dilarang keras menempatkan cabang buntu atau penantian pasif tanpa kepastian aliran di dalam segmen paralel.
10. **Hukum Semantik Boundary Timer Event Menginterupsi (Interrupting Boundary Timer Semantics)**: Gunakan elemen `<bpmn:boundaryEvent attachedToRef="..." cancelActivity="true">` pada User Task / Receive Task dengan `<bpmn:timerEventDefinition>` dan penetapan durasi ISO 8601 (`PT...H`) untuk pemodelan timeout/SLA. Hal ini memungkinkan pengujian interaktif dua skenario: penyelesaian normal (klik task) vs batas waktu kedaluwarsa (klik boundary timer event).
11. **Hukum Batas Siklus Pengulangan (Hard Loop Termination & Counter Guardrails)**: Setiap alur loop (retry, revisi, penjadwalan ulang) wajib memiliki *Counter Task* pencatat iterasi dan *Exclusive Gateway* pembatas maksimum (misal: "Percobaan ke-N", "Apakah Percobaan < 3? Ya -> Retry; Tidak -> Eskalasi / Batalkan").

---

## 8. Gerbang Audit Mutu BEF4LLM & Kriteria Pelepasan

Sebelum berkas `.bpmn` disahkan oleh agen AUDITOR, model proses wajib mencapai skor total minimum:
$$\text{Q}_{\text{total}} = \frac{\text{Q}_{\text{val}} + \text{Q}_{\text{syn}} + \text{Q}_{\text{prag}} + \text{Q}_{\text{sem}}}{4} \ge 0.85$$

### 8.1 Dimensi 1: Validitas XSD (Q_val) — Skor Biner (1.0)
- Berkas XML lolos verifikasi skema BPMN 2.0 resmi OMG (`http://www.omg.org/spec/BPMN/20100524/MODEL`).
- Semua namespace XML lengkap (`bpmn`, `bpmndi`, `dc`, `di`, `xsi`).

### 8.2 Dimensi 2: Kualitas Sintaksis (Q_syn) — 17 Indikator Wajib
- [ ] Cek 1: Setiap process memiliki minimal 1 `startEvent`.
- [ ] Cek 2: Setiap process memiliki minimal 1 `endEvent`.
- [ ] Cek 3: Tidak ada simpul menggantung pada seluruh Task (memiliki incoming dan outgoing flow).
- [ ] Cek 4: Seluruh sequence flow merujuk ID `sourceRef` dan `targetRef` valid.
- [ ] Cek 5: Sequence Flow 100% terisolasi di dalam pool (tidak lintas pool).
- [ ] Cek 6: Message Flow tidak berada di dalam satu pool yang sama.
- [ ] Cek 7: Message Flow menghubungkan antar-pool berbeda.
- [ ] Cek 8: Gateway Split memiliki minimal 2 outgoing flow.
- [ ] Cek 9: Gateway Join memiliki minimal 2 incoming flow.
- [ ] Cek 10: Tipe gateway seimbang simetris (AND-AND, XOR-XOR).
- [ ] Cek 11: Bebas Deadlock / Token Starvation pada cabang paralel dan catch events.
- [ ] Cek 12: Bebas Uncontrolled Merge (selalu ada XOR Join eksplisit).
- [ ] Cek 13: Seluruh Task dan Gateway memiliki atribut `name` yang bermakna.
- [ ] Cek 14: Seluruh Participant merujuk atribut `processRef` yang valid.
- [ ] Cek 15: Arsitektur Flat 100% bebas dari Sub-Process turunan drilldown (tidak membuka tab baru di Camunda Modeler).
- [ ] Cek 16: Seluruh simpul terhubung utuh ke rantai aliran urutan (Zero Disconnected Notations).
- [ ] Cek 17: Kesiapan Simulasi Token (Token Simulation Readiness) — Memenuhi arsitektur Single-Start Pool, bebas dari intermediate catch event pasif unclickable, dan seluruh cabang AND Split menjamin pasokan token ke AND Join.

### 8.3 Dimensi 3: Kualitas Pragmatis (Q_prag) — Keterbacaan & Uji Geometri
- **Uji Geometri Wajib Nol Cacat**:
  - `Shape Collision`: 0 elemen beririsan (*zero overlapping bounds*).
  - `Label Collision`: 0 label menimpa notasi atau alur lain.
  - `Line Penetration`: 0 garis alur yang memotong kotak aktivitas yang tidak bersangkutan.
- **Uji Simulasi Token Dinamis (Zero-Stoppage Guarantee)**: Seluruh alur utama dan alternatif wajib lolos penelusuran token interaktif end-to-end tanpa kebuntuan (*deadlock*) pada `bpmn-js-token-simulation` (Camunda Modeler).
- **Control-Flow Complexity (CFC)**: Maksimal bernilai 10 per diagram proses utama.
- **Struktur Linear**: Alur bergerak dominan dari kiri ke kanan.
- **Konvensi Label**: Format `[Kata Kerja Aktif] + [Objek Spesifik]`.
- **Kepatuhan Zero Emoji**: Bersih mutlak dari karakter emoji/emoticon.

### 8.4 Dimensi 4: Kesejajaran Semantik & RACI (Q_sem)
- **Ketertelusuran SOP**: Seluruh aktivitas merefleksikan klausul SOP tertulis tanpa penambahan atau pengurangan sepihak (*zero hallucination*).
- **Akuntabilitas RACI**: Setiap aktivitas memiliki dokumentasi wewenang RACI lengkap di dalam elemen `<bpmn:documentation>`.

---

## 9. Format Deliverable & Lokasi Penyimpanan

```text
DELIVERABLES/<NAMA-PROYEK>/<NAMA-PROSES>.bpmn
```

- **Format Penamaan**: Huruf kapital (UPPERCASE) 1 hingga 4 kata dipisahkan tanda hubung tunggal (`-`), ekstensi `.bpmn`.
- **Default Staging Transit**: Jika pengguna tidak menyebutkan folder target spesifik saat penugasan, seluruh artefak wajib disimpan di wadah transit: `DELIVERABLES/TEMPORARY/<NAMA-PROSES>.bpmn` sesuai [[PROTOKOL-ROUTING-TASK]].
- **Draf Pengujian**: Diletakkan di `SECOND-BRAIN/INBOX/<NAMA-PROSES>-DRAFT.bpmn`.
- **Pratinjau Percakapan**: Sebelum ditulis permanen, diagram swimlane berbasis karakter teks ASCII wajib ditampilkan di obrolan chat Cowork.
