# STANDAR OPERASIONAL PROSEDUR PEMODELAN PROSES BISNIS BPMN 2.0

Dokumen ini memuat aturan baku tata kelola, taksonomi arsitektur proses (Level 0 vs Level 1), notasi grafis resmi OMG BPMN 2.0 (ISO/IEC 19510), kaidah geometris bebas tumpang tindih (*zero-collision layout*), pencegahan kebuntuan (*anti-deadlock*), serta gerbang mutu verifikasi formal BEF4LLM untuk seluruh aktivitas pemodelan proses bisnis dan perumusan SOP dalam ekosistem vault `MUALNURDARZA`.

---

## 1. Prinsip Utama & Lima Pilar BPMN Berkualitas

Setiap artefak pemodelan proses bisnis yang dihasilkan di dalam sistem wajib memenuhi **Lima Pilar BPMN Berkualitas**:

1. **Rapi (Neat & Clean Geometry)**:
   - Diagram bebas 100% dari tumpang tindih (*zero overlaps*) antar-notasi, teks label, maupun garis penghubung.
   - Mengikuti grid teratur, perataan sumbu yang presisi, dan lintasan garis alur ortogonal (*manhattan routing*) yang tidak memotong kotak aktivitas lain.
2. **Konsisten (Consistent Standards & Metadata)**:
   - Dimensi elemen seragam (Task 100-120x70-80px, Gateway 50x50px, Event 36x36px).
   - Seluruh aktivitas memuat dokumentasi matriks wewenang RACI di dalam tag `<bpmn:documentation>`.
   - Konvensi penamaan aktivitas berformat baku: `[Kata Kerja Aktif] + [Objek Spesifik]`.
3. **Jelas Penggunaan Notasinya (Rich BPMN 2.0 Semantics & Flat Canvas Architecture)**:
   - Memanfaatkan ragam notasi semantik resmi: *Service Task* (otomatis sistem), *User Task* (manusia berinteraksi sistem), *Send/Receive Task* (pertukaran pesan asinkron), *Intermediate Catch Event* (menunggu kedatangan berkas/data), *Timer Start Event* (jadwal mingguan/periodik otomatis), dan *Text Annotation* berasosiasi.
   - **Arsitektur Kanvas Datar (Flat Canvas Architecture)**: Default pemodelan mengutamakan alur tugas sekuensial datar (*flat task chain*) dalam satu bidang pandang kanvas, **meniadakan sub-proses bersarang (*nested sub-process drilldown*) yang membuka tab baru** di Camunda Modeler. Hal ini menjamin visibilitas penuh alur end-to-end tanpa ada logika tersembunyi.
   - **Konektivitas Utuh (Zero Disconnected Notations)**: Seluruh simpul (Task, Gateway, Intermediate Catch Event) wajib terangkai utuh dalam rantai aliran urutan (`incoming` dan `outgoing` sequence flow) di dalam pool bersangkutan. Dilarang keras menempatkan *floating event* tanpa aliran masuk.
4. **Pemisahan atau Penggabungan Pool Sesuai Kompleksitas (Adaptive Pool Complexity)**:
   - Mengadopsi taksonomi dua level: **Level 0 (LV0)** untuk proses internal operasional linier sederhana, dan **Level 1 (LV1)** untuk kolaborasi strategis multi-entitas otonom yang melibatkan pertukaran pesan asinkron.
5. **Siap Disimulasikan (Token Simulation-Ready Architecture & Anti-Stoppage Design)**:
   - Diagram 100% bebas dari titik henti mati (*passive dead-ends*), pemblokiran token (*unclickable choke points*), maupun kebuntuan penggabungan paralel (*starving parallel joins*) saat diuji menggunakan mesin eksekusi token (seperti `bpmn-js-token-simulation` pada Camunda Modeler).
   - Menjamin setiap token yang diproduksi dari Start Event dapat mengalir mulus hingga End Event melalui interaksi klik yang deterministik dan teruji.

---

## 2. Taksonomi Level Kompleksitas: LV0 vs LV1

Pemilihan arsitektur pool wajib disesuaikan dengan derajat kompleksitas dan interaksi organisasi:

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

### 2.1 Arsitektur Level 0 (LV0: Single Pool Attached Lanes)
- **Kapan Digunakan**:
  - Alur kerja operasional internal linier di mana seluruh aktor berada di bawah satu garis komando operasional langsung.
  - Tidak ada jeda asinkron yang panjang atau dependensi data antar-sistem yang terpisah.
- **Kaidah Arsitektur**:
  - Satu `bpmn:participant` membungkus satu `bpmn:process`.
  - Pembagian tanggung jawab menggunakan `bpmn:laneSet` dan `bpmn:lane` yang saling menempel secara vertikal.
  - Alur kendali antar-peran menggunakan `bpmn:sequenceFlow` yang berpindah dari satu lane ke lane lain.
  - Dilarang menggunakan `bpmn:messageFlow` di dalam satu pool tunggal.

### 2.2 Arsitektur Level 1 (LV1: Multi-Pool Collaborative Architecture)
- **Kapan Digunakan**:
  - Kolaborasi strategis lintas entitas otonom (misal: BI, BP/HRBP, BA, PCO, Manajemen Eksekutif/Aul, atau Pelanggan Eksternal).
  - Terdapat pertukaran dokumen resmi, data warehouse, tiket investigasi, dan eskalasi kebijakan yang berjalan secara asinkron.
- **Kaidah Arsitektur**:
  - Menggunakan elemen pembungkus utama `bpmn:collaboration`.
  - Setiap peran/fungsi otonom wajib dimodelkan sebagai Pool mandiri (`bpmn:participant`) dengan `bpmn:process` terpisah.
  - **Hukum Isolasi Alur**:
    - `bpmn:sequenceFlow`: **Haram menyeberang batas pool**. Seluruh urutan logika dieksekusi secara mandiri di dalam masing-masing proses.
    - `bpmn:messageFlow`: **Satu-satunya penghubung antar-pool**. Menghubungkan *Send Task* ke *Start Event (Message)*, *Send Task* ke *Intermediate Catch Event (Message)*, atau antar-aktivitas lintas pool.
  - **Arsitektur Flat Kanvas & Eliminasi Sub-Process Drilldown**: Rangkaian aktivitas di dalam setiap pool disajikan secara datar (*flat*) menggunakan deretan tugas sekuensial dan gerbang keputusan eksplisit. Menghindari pembungkus `<bpmn:subProcess>` turunan yang membuka tab baru di Camunda Modeler, sehingga seluruh aliran koordinasi lintas fungsi dapat dilihat langsung dalam satu tampilan kanvas utuh.
  - **Pencegahan Kebuntuan Asinkron**: Setiap penangkapan pesan eksternal yang bersifat kondisional wajib diamankan dengan gerbang bypass (*Exclusive Gateway*) agar tidak terjadi kebuntuan (*deadlock*).

---

## 3. Diagram Alur Prosedur Pemodelan BPMN

```mermaid
flowchart TD
    Req["Permintaan Pemodelan Proses / SOP"] --> Step1["[1] VISUALISATOR & ANALIS: Evaluasi Kompleksitas (Tentukan LV0 vs LV1)"]
    
    Step1 --> Step2["[2] VISUALISATOR: Penyusunan Narasi Alur & Matriks RACI"]
    Step2 --> Step3["[3] VISUALISATOR: Seleksi Notasi, Penomoran Sub-Process, & Anti-Deadlock"]
    Step3 --> Step4["[4] VISUALISATOR: Sintesis XML & Penerapan Kaidah Geometris Bebas Tabrakan"]
    
    Step4 --> GateAudit{"[5] Gerbang Mutu BEF4LLM & Verifikasi Geometri (AUDITOR)"}
    
    GateAudit -->|"Q_total < 0.85 atau Ada Tabrakan/Deadlock"| Fix["Refinement Loop: Perbaiki Koordinat / Logika Gateway"]
    Fix --> Step3
    
    GateAudit -->|"Q_total >= 0.85 & Valid Geometri"| Preview["[6] Presentasi Preview Diagram di Chat Cowork"]
    
    Preview --> Approve{"Persetujuan Pengguna?"}
    Approve -->|"Revisi Alur"| Step2
    Approve -->|"Disetujui"| Release["[7] Pelepasan Berkas ke DELIVERABLES/<PROYEK>/<PROSES>.bpmn"]
```

---

## 4. Matriks Wewenang & Tanggung Jawab (RACI)

| Tahapan Kerja | ORKESTRATOR | ANALIS | VISUALISATOR | AUDITOR |
| :--- | :---: | :---: | :---: | :---: |
| 1. Evaluasi Batas Entitas & Tingkat LV0/LV1 | A | R | C | I |
| 2. Perumusan Narasi & Matriks RACI 22+ Aktivitas | I | R | C | I |
| 3. Desain Notasi, Sub-Process, & Anti-Deadlock | I | C | R | C |
| 4. Konstruksi XML & Tata Letak Bebas Tabrakan | I | I | R | I |
| 5. Pengujian Gerbang Mutu BEF4LLM & Geometri | A | I | C | R |
| 6. Penyajian Preview Diagram di Chat (Mermaid Chart MCP jika kompatibel) | I | I | R | I |
| 7. Rilis Artefak Resmi ke Deliverables | A | I | R | C |

*Keterangan: R = Responsible (Pelaksana), A = Accountable (Penanggung Jawab Tunggal), C = Consulted (Konsultasi), I = Informed (Penerima Laporan).*

---

## 5. Kaidah Geometris Tata Letak Bebas Tumpang Tindih (Zero-Collision Layout)

Untuk menjamin diagram langsung terbaca rapi dan tidak saling bertabrakan saat dibuka di Camunda Modeler, bpmn.io, maupun perangkat lunak pemodelan lainnya, pemodel wajib menerapkan **Lima Hukum Geometri BPMN**:

### 5.1 Hukum 1: Horizontal Staggering pada Tugas Pengiriman Asinkron (Dispatch)
Ketika satu aktivitas atau gateway paralel mendistribusikan penugasan ke beberapa pool yang berbeda, **dilarang menumpuk Send Task secara vertikal pada koordinat X yang sama**.
- *Alasan*: Alur pesan vertikal dari task bagian atas akan menabrak kotak task di bawahnya saat meluncur ke pool tujuan.
- *Aturan*: Berikan pergeseran (*staggering*) horizontal minimal 120-160px pada sumbu X untuk setiap Send Task paralel. Contoh: Task 1 pada x=3060, Task 2 pada x=3220, Task 3 pada x=3060 dengan elevasi vertikal terpisah.

### 5.2 Hukum 2: Dedicated Inter-Pool Routing Corridors (Buffer 50-70px)
Setiap pasang pool yang bersebelahan wajib memiliki celah pemisah (*inter-pool buffer*) selebar 50 hingga 70 piksel.
- *Aliran Pesan Horizontal*: Segmen horizontal dari `bpmn:messageFlow` hanya boleh berjalan di dalam koridor penyangga ini.
- *Larangan*: Dilarang mengarahkan garis alur pesan menembus interior aktivitas atau sub-process di dalam pool lain. Garis pesan hanya boleh melintas tegak lurus secara vertikal di ruang kosong antar-task.

### 5.3 Hukum 3: Pemisahan Vertikal Simetris pada Catch Events Paralel
Ketika dua atau lebih *Intermediate Catch Event* menangkap balasan dari pool bawahan dan alurnya bermuara ke *Parallel Join Gateway* yang sama:
- *Aturan*: Jangan letakkan kedua catch event pada sumbu Y yang sama secara horizontal.
- *Penataan*: Posisikan Catch Event A pada jalur atas (y_gateway - 65px) dan Catch Event B pada jalur bawah (y_gateway + 45px). Alur keluar dari masing-masing event memasuki gateway join secara simetris dari sisi atas dan bawah.

### 5.4 Hukum 4: Boundary Extension & Titik Pangkal Keluar Sub-Process
- *Margin Internal*: Lebar kotak `<bpmn:subProcess isExpanded="true">` wajib menyediakan ruang bebas minimal 45-50px dari *End Event* internal ke garis batas kanan sub-process.
- *Pangkal Sequence Flow*: `bpmn:sequenceFlow` yang menghubungkan sub-process ke aktivitas hilir **wajib berawal dari batas terluar sub-process**, bukan berawal dari *End Event* internal sub-process.
- *Boundary Event*: Ditempatkan menempel pada garis tepi luar (*border*) sub-process dengan label yang tidak menimpa garis eskalasi.

### 5.5 Hukum 5: Expressway Routing Corridor untuk Pesan Jarak Jauh
Ketika sebuah aktivitas di pool bawah (misal: Pool 4 / BA) harus mengirimkan tembusan dokumen ke pool paling atas (misal: Pool 1 / Aul) dan di antara keduanya terdapat pool padat aktivitas:
- *Aturan*: Garis alur pesan dilarang memotong vertikal di tengah-tengah diagram.
- *Jalur Tol*: Arahkan alur pesan horizontal ke sisi paling kanan kanvas (di luar seluruh kotak aktivitas, misal x=4420), lalu naik tegak lurus ke koridor atas, dan masuk ke event penerima.

---

## 6. Standar Dimensi Elemen & Perhitungan Koordinat

```text
+---------------------------------------------------------------------------------------+
| Elemen BPMN            | Lebar (w) | Tinggi (h) | Posisi Label Default               |
+------------------------+-----------+------------+------------------------------------+
| Pool (Participant)     | 4000-4800 | 180 - 680  | Header vertikal kiri               |
| Sub-Process (Expanded) | 480 - 820 | 160 - 310  | Header teks kiri atas internal     |
| User / Service Task    | 110 - 130 | 70         | Tengah interior kotak              |
| Send / Receive Task    | 120       | 70         | Tengah interior kotak              |
| Gateway (Semua Jenis)  | 50        | 50         | Di atas / di bawah belah ketupat   |
| Start / End Event      | 36        | 36         | Di bawah lingkaran (y + 45px)      |
| Intermediate Catch     | 36        | 36         | Di atas / di bawah (margin 15px)   |
| Boundary Event         | 36        | 36         | Di atas / di samping border        |
| Text Annotation        | 250 - 320 | 65 - 80    | Menghadap task asosiasi            |
+------------------------+-----------+------------+------------------------------------+
```

### 6.1 Rumus Perhitungan BPMNLabel Bebas Tabrakan
Setiap elemen yang memerlukan label eksternal wajib mendefinisikan blok `<bpmndi:BPMNLabel>` lengkap dengan `<dc:Bounds>`:
- **Event di Jalur Horizontal**:
  - `lx = x_event - (lebar_label / 2) + 18`
  - `ly = y_event + 43` (di bawah) atau `ly = y_event - tinggi_label - 10` (di atas)
- **Gateway Percabangan**:
  - `lx = x_gateway - 10`
  - `ly = y_gateway - 30` (di atas) agar tidak bersinggungan dengan garis keluar cabang

---

## 7. Protokol Desain Anti-Deadlock, Keseimbangan Simetri, & Kesiapan Simulasi Token (Simulation-Ready Architecture)

Kegagalan logika eksekusi dan terhentinya simulasi token (*simulation stoppage*) pada model BPMN wajib dicegah dengan mematuhi sepuluh hukum arsitektur:

### 7.1 Hukum Keseimbangan Simetri Split-Join
- **Simetri Paralel (AND)**: Setiap divergensi `bpmn:parallelGateway` (AND Split) wajib ditutup dengan konvergensi `bpmn:parallelGateway` (AND Join) yang seimbang. Dilarang menutup percabangan AND dengan XOR Join.
- **Simetri Eksklusif (XOR)**: Setiap divergensi `bpmn:exclusiveGateway` (XOR Split) yang jalurnya bertemu kembali wajib ditutup melalui `bpmn:exclusiveGateway` (XOR Join) sebelum melangkah ke aktivitas hilir. Dilarang menutup percabangan XOR dengan AND Join.

### 7.2 Hukum Pencegahan Token Starvation (Larangan Terminasi Prematur)
Jika suatu proses membuka percabangan paralel (AND Split), seluruh cabang wajib mengalirkan token hingga mencapai AND Join.
- Dilarang membuat salah satu cabang paralel berakhir pada `bpmn:endEvent` lokal mendahului AND Join, karena akan mengakibatkan AND Join menunggu token selamanya (*permanent token starvation / deadlock*).
- Jika cabang paralel memiliki hasil gagal atau penolakan, gunakan pola **Konsolidasi Status**:
  1. Tandai status penolakan pada cabang tersebut melalui aktivitas penanda.
  2. Salurkan token tetap masuk ke AND Join.
  3. Tempatkan XOR Gateway evaluasi status tepat setelah AND Join untuk menentukan apakah proses lanjut atau dibatalkan.
- Pengecualian: Penggunaan `bpmn:endEvent` dengan `terminateEventDefinition` diizinkan jika dan hanya jika kegagalan pada cabang tersebut memang dirancang secara sadar untuk membunuh seluruh proses instans seketika.

### 7.3 Hukum Pencegahan Uncontrolled Merge
Dilarang menghubungkan dua atau lebih `bpmn:sequenceFlow` masuk langsung ke satu elemen `bpmn:userTask`, `serviceTask`, atau `manualTask`. Setiap titik temu beberapa alur alternatif wajib memiliki Exclusive Gateway konvergensi (XOR Join) eksplisit.

### 7.4 Hukum Bypass Kondisional pada Catch Events (Pencegahan Starvation Lintas Pool)
Ketika sebuah proses dalam pool hilir menunggu kiriman laporan atau berkas dari pool eksternal yang pemicunya bersifat kondisional (misal: PCO yang hanya aktif jika RTL BP membutuhkan pembinaan):
- **Wajib Memasang Gateway Bypass Eksklusif**: Sebelum *Intermediate Catch Event*, pasang *Exclusive Gateway* evaluasi (`[ROLE]_GW_Cek[Kondisi]`).
- **Cabang "Ya"**: Mengalirkan token menuju `bpmn:intermediateCatchEvent` untuk menunggu pesan kiriman.
- **Cabang "Tidak"**: Mengalirkan token mem-bypass *catch event* langsung menuju `Exclusive Gateway (Merge)`.
- *Dampak Mutlak*: Mencegah proses hilir mengalami *permanent token starvation* (menunggu pesan yang tidak pernah dikirimkan) ketika kondisi cabang eksternal tidak terpenuhi.

### 7.5 Pola Penangkapan Asinkron Bertahap (Sequential Phased Catch Pattern)
Untuk peran analitik/pengawasan (seperti Tim Retensi/Aul) yang menerima masukan awal dan temuan audit lapangan pada waktu berbeda:
1. **Pemicu Awal**: Proses dipicu oleh `bpmn:startEvent` (Message) dari laporan awal pengawas lapangan (BP).
2. **Fase Inisiasi**: Menjalankan aktivitas telaah data dan penyusunan draf awal pemodelan/proyeksi (`bpmn:userTask`).
3. **Fase Tunggu**: Menempatkan `bpmn:intermediateCatchEvent` (Message) di tengah alur sekuensial untuk menangkap laporan hasil verifikasi bukti fisik dari auditor (BA).
4. **Fase Finalisasi**: Melanjutkan ke aktivitas sinkronisasi rekomendasi kebijakan, pengesahan proyeksi definitif, dan penerbitan target ke Head Office (`bpmn:endEvent`).
- Pola ini menggantikan percabangan paralel buatan yang rentan *deadlock* dengan urutan kronologis nyata yang stabil.

### 7.6 Hukum Penyeragaman Single-Start Pool (Unified Single-Start Pool Architecture)
Setiap `bpmn:process` di dalam `bpmn:participant` (Pool) otonom wajib memiliki **Tepat Satu Canonical Start Event** (`bpmn:startEvent`).
- *Cacat Desain Simulasi*: Memasang dua atau lebih `startEvent` terputus dalam satu pool (contoh: pool Teknisi yang memiliki Start Event Survei dan Start Event Instalasi terpisah tanpa urutan alur) menyebabkan mesin simulasi token terfragmentasi dan alur sekunder tidak pernah terpicu.
- *Aturan Baku*: Satukan titik picu pool ke dalam satu `bpmn:startEvent` utama (bertipe None atau Message), lalu segera pasang *Exclusive Gateway Router* awal (misal: `Teknisi_GW_JenisTugas`) untuk mencabangkan token ke alur spesifik (misal: Cabang Survei Lokasi vs Cabang Instalasi Layanan). Hal ini menjamin 100% alur dapat dieksekusi dari satu token awal.

### 7.7 Hukum Konversi Task Interaktif untuk Penangkapan Pesan (Law of Interactive Message Tasks)
Untuk menjamin proses tidak membeku saat dijalankan di perangkat lunak simulator token (Camunda Modeler `bpmn-js-token-simulation`):
- *Cacat Desain Simulasi*: Elemen `bpmn:intermediateCatchEvent` (Message) bersifat pasif. Ketika pengujian token dijalankan secara lokal per-proses atau per-lintasan, simulator berhenti total di simpul tersebut karena ketiadaan injeksi pemicu asinkron dari pool eksternal (*unclickable choke point*).
- *Aturan Baku*: Titik penangkapan pesan dan konfirmasi antar-entitas wajib dikonversikan menjadi aktivitas interaktif berupa `bpmn:userTask` atau `bpmn:receiveTask` yang dapat diklik langsung (*clickable stepping*) oleh operator penguji untuk memajukan token.
- *Semantik Kolaborasi*: Garis `bpmn:messageFlow` tetap dihubungkan dari Send Task pengirim ke User/Receive Task penerima, sehingga memvalidasi pertukaran pesan sekaligus memungkinkan penelusuran token interaktif.

### 7.8 Hukum Jaminan Aliran Token pada Fork-Join Paralel (Guaranteed Parallel Join Token Delivery)
Pada percabangan paralel (`bpmn:parallelGateway` / AND Split):
- *Cacat Desain Simulasi*: Salah satu cabang paralel menunggu input eksternal secara pasif tanpa kepastian penyelesaian, sehingga AND Join membeku (*starving join deadlock*) karena token dari cabang tersebut tidak pernah tiba.
- *Aturan Baku*: Setiap jalur cabang yang keluar dari AND Split wajib memiliki aktivitas internal terarah yang menghasilkan token maju (*forward-progressing token*) menuju AND Join. Dilarang keras menempatkan cabang buntu atau penantian pasif tanpa kepastian aliran di dalam segmen paralel.

### 7.9 Hukum Semantik Boundary Timer Event Menginterupsi (Interrupting Boundary Timer Semantics)
Untuk penanganan batas waktu operasional (SLA proses, batas waktu pembayaran, timeout penugasan):
- *Sintaks Standar*: Sematkan elemen `<bpmn:boundaryEvent>` pada User Task / Receive Task dengan atribut pembatalan mutlak `cancelActivity="true"`, dilengkapi `<bpmn:timerEventDefinition>` dan penetapan durasi ISO 8601 (`<bpmn:timeDuration>PT...H</bpmn:timeDuration>`).
```xml
<bpmn:userTask id="Finance_Task_TungguBayar" name="Tunggu Konfirmasi Pembayaran Pelanggan"/>
<bpmn:boundaryEvent id="Finance_Boundary_Timeout" name="Batas Waktu Bayar (24 Jam)" attachedToRef="Finance_Task_TungguBayar" cancelActivity="true">
  <bpmn:timerEventDefinition id="TimerDef_Bayar24H">
    <bpmn:timeDuration>PT24H</bpmn:timeDuration>
  </bpmn:timerEventDefinition>
</bpmn:boundaryEvent>
```
- *Mekanisme Simulasi Ganda*: Operator penguji dapat memilih dua skenario secara deterministik:
  1. *Skenario Normal*: Klik User Task untuk menyelesaikan proses sebelum batas waktu berakhir.
  2. *Skenario Timeout*: Klik Boundary Timer Event untuk menginterupsi task aktif, membatalkan aktivitas, dan mengarahkan token ke jalur eskalasi/terminasi.

### 7.10 Hukum Batas Siklus Pengulangan (Hard Loop Termination & Counter Guardrails)
Setiap alur penugasan berulang, revisi berkas, survei ulang, retry pembayaran, atau penjadwalan teknisi:
- *Cacat Desain Simulasi*: Siklus pengulangan tanpa pengaman (*infinite retry loop*) yang memutar token tanpa batas akhir.
- *Aturan Baku*: Wajib menyertakan *Counter Task* (aktivitas pencatat iterasi) dan *Exclusive Gateway* evaluasi batas maksimum (misal: "Percobaan Pembayaran ke-N", "Apakah Percobaan < 3? Ya -> Retry; Tidak -> Batalkan / Eskalasi").

---

## 8. Standar Gerbang Mutu BEF4LLM (Kriteria Pelepasan)

Sebelum berkas `.bpmn` disahkan oleh agen AUDITOR, model proses wajib mencapai skor total minimum:
$$\text{Q}_{\text{total}} = \frac{\text{Q}_{\text{val}} + \text{Q}_{\text{syn}} + \text{Q}_{\text{prag}} + \text{Q}_{\text{sem}}}{4} \ge 0.85$$

### 8.1 Dimensi 1: Validitas XSD ($\text{Q}_{\text{val}}$) — Bobot Biner
- Berkas lolos validasi skema XML BPMN 2.0 resmi OMG (`http://www.omg.org/spec/BPMN/20100524/MODEL`).
- Seluruh namespace wajib terdefinisi utuh (`bpmn`, `bpmndi`, `dc`, `di`, `xsi`).
- Nilai $\text{Q}_{\text{val}}$ wajib 1.0. Jika 0.0, berkas langsung ditolak tanpa audit lanjutan.

### 8.2 Dimensi 2: Kualitas Sintaksis ($\text{Q}_{\text{syn}}$) — 17 Indikator BEF4LLM
Model wajib lolos minimal 16 dari 17 parameter sintaksis ($\text{Q}_{\text{syn}} \ge 0.941$):
1. Keberadaan minimal 1 Start Event per proses.
2. Keberadaan minimal 1 End Event per proses.
3. Ketiadaan simpul menggantung pada seluruh Task (memiliki incoming dan outgoing flow).
4. Validitas seluruh referensi `sourceRef` dan `targetRef`.
5. Kepatuhan batas isolasi Sequence Flow (100% terisolasi di dalam masing-masing pool).
6. Kepatuhan batas Message Flow (tidak berada di dalam satu pool yang sama).
7. Validitas koneksi Message Flow lintas pool berbeda.
8. Derajat keluar Gateway Split minimal 2 cabang outgoing.
9. Derajat masuk Gateway Join minimal 2 cabang incoming.
10. Keseimbangan simetri pasangan Split dan Join (AND-AND, XOR-XOR).
11. Ketiadaan cacat deadlock / token starvation pada cabang paralel dan catch events.
12. Ketiadaan *uncontrolled merge* (selalu melalui Gateway konvergen eksplisit).
13. Deskripsi nama yang bermakna pada seluruh Task dan Gateway.
14. Validitas referensi `processRef` pada seluruh Participant.
15. Arsitektur Flat 100% bebas dari Sub-Process turunan drilldown (tidak membuka tab baru di Camunda Modeler).
16. Seluruh simpul terhubung utuh ke rantai aliran urutan (Zero Disconnected Notations).
17. Kesiapan Simulasi Token (Token Simulation Readiness): Memenuhi arsitektur Single-Start Pool, bebas dari intermediate catch event pasif unclickable, dan seluruh cabang AND Split menjamin pasokan token ke AND Join.

### 8.3 Dimensi 3: Kualitas Pragmatis ($\text{Q}_{\text{prag}}$) — Keterbacaan & Uji Geometri
- **Uji Geometri Bebas Tabrakan (Wajib Nol Defect)**:
  - *Shape Collision*: 0 elemen beririsan (*zero overlapping bounds*).
  - *Label Collision*: 0 label menimpa notasi atau alur lain.
  - *Line Penetration*: 0 garis alur yang memotong kotak aktivitas yang tidak bersangkutan.
- **Uji Simulasi Token Dinamis (Zero-Stoppage Guarantee)**: Seluruh alur utama dan alternatif wajib lolos penelusuran token interaktif end-to-end tanpa kebuntuan (*deadlock*) pada `bpmn-js-token-simulation` (Camunda Modeler).
- **Control-Flow Complexity (CFC)**: Maksimal bernilai 10 per diagram proses utama.
- **Konvensi Label**: Format `[Kata Kerja Aktif] + [Objek Spesifik]`.
- **Arah Alur**: Bergerak dominan dari kiri ke kanan secara horizontal.

### 8.4 Dimensi 4: Kualitas Semantik ($\text{Q}_{\text{sem}}$) — Akurasi Bisnis
- Seluruh langkah kerja merefleksikan klausul SOP tertulis tanpa penambahan atau pengurangan sepihak (*zero hallucination*).
- Setiap aktivitas terikat pada penanggung jawab tunggal dalam matriks RACI yang tercatat pada elemen `<bpmn:documentation>`.

---

## 9. Format Deliverable & Lokasi Penyimpanan

1. **Format Berkas Resmi**:
   - Ekstensi berkas wajib `.bpmn` (bukan `.xml`).
   - Berkas wajib memuat seksi `<bpmndi:BPMNDiagram>` lengkap dengan koordinat Waypoints ortogonal.
2. **Lokasi Penyimpanan**:
   - Seluruh artefak resmi disimpan pada folder terisolasi: `DELIVERABLES/<NAMA-PROYEK>/<NAMA-PROSES>.bpmn`.
   - Berkas deliverable sementara atau yang tidak ditentukan foldernya secara spesifik oleh pengguna wajib disimpan di wadah penampungan sementara: `DELIVERABLES/TEMPORARY/<NAMA-PROSES>.bpmn` sesuai [[PROTOKOL-ROUTING-TASK]].
   - Draf pengujian sementara diletakkan di `SECOND-BRAIN/INBOX/<NAMA-PROSES>-DRAFT.bpmn`.
3. **Penyajian Pratinjau**:
   - Sebelum berkas disimpan, diagram swimlane berbasis karakter teks ASCII wajib ditampilkan di jendela obrolan Claude Cowork untuk konfirmasi dan persetujuan pengguna.

---

## 10. Dokumen Rujukan Terkait

- [[TATA-KELOLA-SISTEM]] — Tata kelola terpadu direktori dan kebijakan nol emoji.
- [[STANDAR-SOP-ISO-APQC-BPMN]] — Rujukan standar ISO 9001:2015 Klausul 4.4, APQC PCF, dan RACI.
- [[DUAL-FRAMEWORK-KARPATHY]] — Spektrum Karpathy Business Analyst untuk ketertelusuran kebutuhan operasional.
- `.claude/skills/BPMN-MODELING/SKILL.md` — Modul operasional instruksi eksekusi agen VISUALISATOR.
