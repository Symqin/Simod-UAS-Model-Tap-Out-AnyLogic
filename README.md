# Simod-UAS-Model-Tap-Out (Versi AnyLogic 8.9.10 PLE)

Model **Discrete Event Simulation (DES)** gerbang keluar (*tap-out*) **Karcis vs RFID** dalam format proyek **AnyLogic 8.9.10 Personal Learning Edition**, dikonversi dari model Python/SimPy asal di [NarendraYSF/Simod-UAS-Model-Tap-Out](https://github.com/NarendraYSF/Simod-UAS-Model-Tap-Out).

## Isi Repository
- [`TapOutModel/TapOutModel.alp`](TapOutModel/TapOutModel.alp) — File proyek AnyLogic PLE siap dibuka & dijalankan (terakhir disimpan dengan versi 8.9.11).
- [`build_anylogic_model.py`](build_anylogic_model.py) — Skrip generator Python (standard library) untuk membangun ulang `TapOutModel.alp` dari folder `data/`.
- [`data/`](data/) — Parameter 6 sel & 12 model distribusi waktu layanan hasil fitting:
  - `00_parameter_model.csv`
  - `03_model_input_terpilih.csv`
  - `input_models.json`
- [`Panduan_Lengkap_Model_TapOut_SimPy_dan_AnyLogic.pdf`](Panduan_Lengkap_Model_TapOut_SimPy_dan_AnyLogic.pdf) — Panduan lengkap 13 halaman (Bahasa Indonesia): penjelasan tiap variabel, diagram blok, perbandingan SimPy vs AnyLogic, interpretasi hasil, dan **panduan membuat model AnyLogic secara manual dari nol (8 langkah)**.
- [`Laporan/`](Laporan/) — Laporan lengkap 46 halaman; perbandingan SimPy dan AnyLogic ada di Bagian 6.8 dan 6.9.
- [`Perbandingan SimPy vs AnyLogic/`](Perbandingan%20SimPy%20vs%20AnyLogic/) — Versi Word Bagian 6.8 dan 6.9, serta data empat kali eksperimen 900 run.
- [`Modul Tutorial AnyLogic/`](Modul%20Tutorial%20AnyLogic/) — Bahan belajar membuat model dari nol:
  - `Modul Tutorial AnyLogic Tap-Out.docx` — modul langkah demi langkah.
  - `Video/Video Tutorial AnyLogic.mp4` — video 25 menit tanpa suara, dengan nomor tahap yang sama seperti modul.
  - `kode/` — potongan kode yang tinggal disalin.
  - `Contoh Jadi/` — contoh model yang sudah selesai. `Rekaman/` adalah model yang dirakit di video dengan bantuan asisten AI.

Kode SimPy, data CSV, dan hasil simulasinya ada di [repo SimPy](https://github.com/NarendraYSF/Simod-UAS-Model-Tap-Out).

## Fitur Utama Model
- **Animasi 2D Gerbang & Kendaraan Nyata** (AnyLogic Space Markup):
  - Jalan aspal 3 lajur dengan marka kuning/putus-putus, 3 jalur antrean `Path` (`pathQueue1..3`), dan 3 titik layanan `PointNode` (`nodeGate1..3`).
  - Agent `Vehicle` berbentuk mobil 2D *top-down* (biru = RFID, oranye = Karcis), lengkap dengan roda, kaca, atap, dan lampu.
  - Kios gerbang, lampu LED (merah = sibuk, hijau = kosong), dan **palang pintu beranimasi** (menutup saat melayani, terangkat saat kosong).
- **Konfigurasi Jalur Dinamis (Mengapa 3 Gate?)**:
  - **Sesi 1 & Sesi 2** (`Selasa-S1/S2`, `Rabu-S1/S2`): **2 gate aktif** (`1 Karcis + 1 RFID`); `Jalur 3` otomatis abu-abu (*Nonaktif*).
  - **Sesi 3** (`Selasa-S3`, `Rabu-S3`): **3 gate aktif** (`2 Karcis + 1 RFID`), wajib karena total waktu layanan `Selasa-S3 Karcis` mencapai `5.244,3 s > 3.600 s`.
- **Logika & Distribusi Waktu Layanan**:
  - Kedatangan Poisson selama `3600 s`, ditutup `stopArrivalsEvent`, lalu sistem dikosongkan (*drain*) otomatis hingga antrean habis.
  - Routing **Join-the-Shortest-Queue (JSQ)**, disiplin **FIFO**, seri diputus ke indeks jalur terendah.
  - **12 distribusi waktu layanan** identik dengan `input_models.json`: `gamma(alpha, scale, 0.0)` (5 sel), `sampleInvGauss` via *Michael-Schucany-Haas* (3 sel), dan `sampleEmpirical` (4 sel).
- **3 Eksperimen Bawaan**:
  1. `Simulation` — Interaktif dengan slider `cellIndex` (`0..5`), `scenarioIndex` (`0..2`), dan `rateMultiplier` (`0.8..1.6`), seed tetap `20261006`.
  2. `ScenarioComparison` — 6 sel × 3 skenario × 50 replikasi (`900 run` paralel), ringkasan di Console & ekspor `hasil_anylogic_skenario.csv`.
  3. `SensitivityAnalysis` — Default `Selasa-S3`, 3 skenario × 5 pengali laju (`0.8..1.6`) × 30 replikasi (`450 run` paralel), ekspor `hasil_anylogic_sensitivitas.csv`.

## Cara Menjalankan
1. Buka **AnyLogic PLE** versi 8.9.11.
2. Pilih **File → Open...** dan arahkan ke `TapOutModel/TapOutModel.alp`.
3. Di panel **Projects**, klik kanan **`Simulation: Main`** → **Run** → tekan **Play (▶)**.
   - Ubah kecepatan animasi ke `x10`–`x20` untuk melihat mobil mengantre & palang pintu bergerak, atau klik **Virtual Time (`>>|`)** untuk langsung melihat hasil akhir di `3600 s + drain`.

## Regenerasi `TapOutModel.alp`
```bash
python3 build_anylogic_model.py
```

## Catatan
- Untuk mengubah jumlah replikasi pada eksperimen multi-run menjadi `N`, ubah rentang parameter `repIndex` menjadi `From = 0, To = N - 1, Step = 1`.
- Penjelasan lengkap setiap variabel dan cara merakit ulang secara manual tersedia di [`Panduan_Lengkap_Model_TapOut_SimPy_dan_AnyLogic.pdf`](Panduan_Lengkap_Model_TapOut_SimPy_dan_AnyLogic.pdf).
