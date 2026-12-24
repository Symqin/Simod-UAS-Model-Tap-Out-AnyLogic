# Simulasi Gerbang Tap-Out: Karcis vs RFID (AnyLogic)

Model **Discrete Event Simulation (DES)** antrean kendaraan di gerbang keluar (*tap-out*) kampus. Model ini membandingkan waktu tunggu tiga skenario gerbang: **As-Is**, **Full RFID**, dan **Full Karcis**.

Model dibuat dengan **AnyLogic Personal Learning Edition**, dikonversi dari model Python/SimPy di [NarendraYSF/Simod-UAS-Model-Tap-Out](https://github.com/NarendraYSF/Simod-UAS-Model-Tap-Out).

![Simulasi berjalan: diagram alur, animasi gerbang, grafik antrean, dan ringkasan metrik](gambar/simulasi-berjalan.png)

*Simulasi Selasa-S3, skenario As-Is, pada detik ke-302.*

## Daftar Isi
- [Cara menjalankan](#cara-menjalankan)
- [Tampilan](#tampilan)
- [Hasil](#hasil)
- [Cara kerja model](#cara-kerja-model)
- [Eksperimen](#eksperimen)
- [Isi repository](#isi-repository)
- [Catatan](#catatan)

## Cara Menjalankan
1. Buka **AnyLogic PLE** versi 8.9.11.
2. Pilih **File → Open...**, lalu buka [`TapOutModel/TapOutModel.alp`](TapOutModel/TapOutModel.alp).
3. Di panel **Projects**, klik kanan **`Simulation: Main`** → **Run**, lalu tekan **Play (▶)**.
4. Atur kecepatan ke `x10`–`x20` untuk melihat mobil mengantre dan palang bergerak. Klik **Virtual Time (`>>|`)** untuk langsung ke hasil akhir.

## Tampilan

### Halaman awal
Pilih sesi, skenario, dan pengali laju kedatangan lewat slider.

![Halaman awal dengan tiga slider](gambar/halaman-awal.png)

### Hasil akhir satu run
Selasa-S3 As-Is dengan seed `20261006`: 521 kendaraan, rata-rata waktu tunggu 18,69 detik.

![Hasil akhir simulasi setelah sistem kosong](gambar/hasil-akhir.png)

### Eksperimen perbandingan skenario
Eksperimen `ScenarioComparison` menjalankan 900 run, lalu menyimpan ringkasannya ke CSV.

![Eksperimen ScenarioComparison selesai 900 dari 900 run](gambar/perbandingan-skenario.png)

### Model di editor AnyLogic
![Blok proses dan panel Properties di editor AnyLogic](gambar/editor-anylogic.png)

*Empat gambar di bagian ini diambil dari model `TapOutRekaman`, yaitu model yang dirakit ulang di video tutorial dengan bantuan asisten AI.*

## Hasil
Rata-rata waktu tunggu antrean dalam detik, ± setengah lebar CI 95%, dari 50 replikasi:

| Sesi | As-Is | Full RFID | Full Karcis |
|---|---:|---:|---:|
| Selasa-S1 | 3,16 ± 0,35 | 0,85 ± 0,14 | 0,67 ± 0,09 |
| Selasa-S2 | 7,87 ± 0,65 | 5,99 ± 0,65 | 1,96 ± 0,14 |
| Selasa-S3 | 17,06 ± 1,36 | 6,22 ± 0,50 | 8,55 ± 0,69 |
| Rabu-S1 | 1,95 ± 0,20 | 0,38 ± 0,07 | 0,33 ± 0,06 |
| Rabu-S2 | 10,91 ± 1,13 | 3,05 ± 0,20 | 3,43 ± 0,25 |
| Rabu-S3 | 0,77 ± 0,07 | 0,15 ± 0,03 | 0,13 ± 0,03 |

- Pada **Selasa-S3**, sesi dengan waktu tunggu As-Is tertinggi, Full RFID memberi waktu tunggu paling rendah.
- Pada **Selasa-S2**, justru Full Karcis yang paling rendah. Jadi skenario terbaik bergantung pada sesinya.

Sumber: [`hasil_anylogic_skenario.csv`](Modul%20Tutorial%20AnyLogic/Contoh%20Jadi/Rekaman/hasil_anylogic_skenario.csv) dari model `TapOutRekaman`. Pembahasan lengkap dan perbandingannya dengan SimPy ada di [laporan](Laporan/), Bagian 6.8 dan 6.9.

## Cara Kerja Model
![Diagram alur: sourceArrivals, selectLane, tiga pasang queueLane dan delayLane, lalu sinkExit](gambar/diagram-alur.png)

Kendaraan datang dari `sourceArrivals`, dipilihkan jalur oleh `selectLane`, mengantre di `queueLane1..3`, dilayani di `delayLane1..3`, lalu keluar lewat `sinkExit`.

- **Kedatangan:** Poisson selama `3600 s`, ditutup `stopArrivalsEvent`. Setelah itu sistem dikosongkan (*drain*) sampai antrean habis.
- **Pemilihan jalur:** *Join-the-Shortest-Queue* (JSQ) dengan disiplin FIFO. Kalau seri, dipilih jalur berindeks terendah.
- **Waktu layanan:** 12 distribusi sesuai `input_models.json`, yaitu `gamma(alpha, scale, 0.0)` (5 sel), `sampleInvGauss` dengan metode *Michael-Schucany-Haas* (3 sel), dan `sampleEmpirical` (4 sel).

### Jumlah gerbang
| Sesi | Gerbang aktif pada As-Is |
|---|---|
| Sesi 1 dan 2 (`Selasa-S1/S2`, `Rabu-S1/S2`) | 2 gerbang: 1 Karcis + 1 RFID; Jalur 3 abu-abu (*Nonaktif*) |
| Sesi 3 (`Selasa-S3`, `Rabu-S3`) | 3 gerbang: 2 Karcis + 1 RFID |

Jumlah gerbang ini adalah **asumsi**, karena tidak tercatat di data. Dua gerbang Karcis dipakai pada Sesi 3 karena total waktu layanan `Selasa-S3 Karcis` mencapai `5.244,3 s`, melebihi durasi sesi `3.600 s`.

### Animasi
- Jalan 3 lajur dengan jalur antrean `pathQueue1..3` dan titik layanan `nodeGate1..3`.
- Mobil tampak atas dari agent `Vehicle`: **biru = RFID**, **oranye = Karcis**.
- Lampu merah berarti gerbang sibuk, hijau berarti kosong. Palang menutup saat melayani dan terangkat saat kosong.

## Eksperimen
| Eksperimen | Isi | Keluaran |
|---|---|---|
| `Simulation` | Interaktif: `cellIndex` (`0..5`), `scenarioIndex` (`0..2`), `rateMultiplier` (`0.8..1.6`), seed tetap `20261006` | Animasi dan metrik |
| `ScenarioComparison` | 6 sel × 3 skenario × 50 replikasi = **900 run** | `hasil_anylogic_skenario.csv` |
| `SensitivityAnalysis` | `Selasa-S3`, 3 skenario × 5 pengali laju × 30 replikasi = **450 run** | `hasil_anylogic_sensitivitas.csv` |

## Isi Repository
| Lokasi | Isi |
|---|---|
| [`TapOutModel/TapOutModel.alp`](TapOutModel/TapOutModel.alp) | Model utama, terakhir disimpan dengan AnyLogic 8.9.11 |
| [`Laporan/`](Laporan/) | Laporan lengkap 46 halaman (PDF) |
| [`Modul Tutorial AnyLogic/`](Modul%20Tutorial%20AnyLogic/) | Modul Word, video 25 menit tanpa suara, potongan kode, dan contoh model jadi |
| [`data/`](data/) | Parameter 6 sel dan 12 distribusi waktu layanan |
| [`build_anylogic_model.py`](build_anylogic_model.py) | Skrip Python (*standard library*) pembuat `TapOutModel.alp` dari folder `data/` |
| [`gambar/`](gambar/) | Gambar untuk README ini |

Kode SimPy, data CSV, dan hasil simulasinya ada di [repo SimPy](https://github.com/NarendraYSF/Simod-UAS-Model-Tap-Out).

## Catatan
- Untuk mengubah jumlah replikasi menjadi `N`, ubah parameter `repIndex` menjadi `From = 0, To = N - 1, Step = 1`.
- Untuk membuat ulang model dari skrip, jalankan perintah berikut. **Perintah ini menimpa `TapOutModel.alp`**, jadi simpan salinannya dulu.

  ```bash
  python3 build_anylogic_model.py
  ```
- Cara merakit model secara manual ada di [`Modul Tutorial AnyLogic/`](Modul%20Tutorial%20AnyLogic/).
