# IF2116-ML-Project-B03

**Kepadatan Lalu Lintas Berdasarkan Waktu dan Lokasi, Pengelompokan Kondisi Lalu Lintas Kota Madrid dengan Clustering Klasik**

| Item | Keterangan |
|---|---|
| Project ID | B03 |
| Mata kuliah | IF2116 Pembelajaran Mesin, kelas IF B-Pagi |
| Kelompok | 8 |
| Anggota | Daniel Pangihutan Siregar (231112256), Arisanti Nurlaili (231112294), Maria Hana Gultom (231112124) |
| Dataset | Enriched Traffic Datasets for Madrid versi 4, subset 300 sensor (Mendeley Data, doi 10.17632/697ht4f65b.4) |
| Pendekatan | Unsupervised learning (clustering), validasi hold-out temporal |

## Ringkasan hasil

Model final adalah **K-Means dengan K = 2** (init k-means++, n_init 1, tol 0,01) pada 20 fitur hasil rekayasa dan seleksi, dibungkus dalam satu `sklearn.pipeline.Pipeline`.
Pada data uji (Juli sampai Oktober 2023) model memperoleh Silhouette 0,1933, Davies-Bouldin 1,844, Calinski-Harabasz 24.208, dan eta2 0,4802.
Dua cluster yang terbentuk adalah kondisi lengang (40,4% data, sekitar 172 kendaraan per jam) dan kondisi aktif (59,6% data, sekitar 833 kendaraan per jam).
Pembentuk cluster utama adalah waktu (jam) dan tingkat intensitas, bukan atribut jalan. Rincian lengkap ada pada `reports/final_report/`.

## Notebook final

Seluruh eksperimen ada pada **satu notebook**, `notebooks/Final_Notebook_B03_M2_sampai_M7.ipynb`. Notebook ini menyatukan enam notebook milestone. Sel Setup (bagian 0) ditulis sekali dan bagian lain disusun berurutan dengan nomor bagian yang sama seperti notebook asalnya.

| Bagian | Isi | Berasal dari |
|---|---|---|
| 0 | Setup, muat data, fitur dasar, preprocessing acuan, fungsi evaluasi | `Milestone_2_Pertemuan_9` |
| 1.1 sampai 1.4 | Baseline B0 sampai B3, kandidat UTS, BIRCH | `Milestone_2_Pertemuan_9` |
| 2.1 sampai 2.7 | Analisis, rekayasa, dan seleksi fitur, eksperimen konfigurasi A, B, C, D | `Milestone_3_Pertemuan_10` |
| 3.1 sampai 3.6 | Diagnosis model dan representasi kurva harian sensor | `Milestone_4_Pertemuan_11` |
| 4.1 sampai 4.8 dan 5 | Enam eksperimen diagnostik, konfigurasi, dan log | `Milestone_5_Pertemuan_12` |
| 6.1 sampai 6.12 | Hyperparameter tuning, perbandingan model, pemilihan model final, konfirmasi data uji | `Milestone_6_Pertemuan_13` |
| 7.1 sampai 7.7 dan 8 | Pipeline final, interpretasi, analisis kesalahan, robustness, reproducibility, ZIP hasil | `Milestone_7_Pertemuan_14` |

Penggabungan hanya membuang sel yang dobel (setup M3 sampai M7, sel feature engineering 2.2 di M6 yang identik dengan di M3, dan sel ZIP M5). Kode eksperimen tidak diubah. Satu-satunya perubahan kode adalah lokasi bawaan data pada sel 0.2 (`../data/raw/MTD_complete_data.csv`).

## Struktur repository

- `notebooks/` notebook final.
- `data/` petunjuk data (data mentah tidak di-commit, 829 MB).
- `results/` tabel, gambar, evaluasi, dan analisis kesalahan dari run asli.
- `experiments/` hasil baseline, kandidat model, eksperimen fitur, tuning, dan perbandingan model.
- `models/final_model/` model final dan `models/model_config.json`.
- `src/` modul pendukung (lihat catatan di bawah).
- `reports/` laporan M2 sampai M7 dan laporan final.
- `reproducibility/` lingkungan, seed, konfigurasi, dan instruksi menjalankan.
- `docs/` ringkasan proyek, rumusan masalah, deskripsi dataset, referensi.

## Cara menjalankan singkat

1. `pip install -r requirements.txt`
2. Unduh `MTD_complete_data.csv` (folder Subset dataset, versi 4) lalu letakkan di `data/raw/`. Lihat `data/README.md`.
3. Buka `notebooks/Final_Notebook_B03_M2_sampai_M7.ipynb` dan jalankan seluruh sel dari atas ke bawah.

Panduan lengkap ada di `reproducibility/run_instructions.md`.

## Catatan transparansi

- **Hasil di `results/`, `experiments/`, dan `models/`** adalah keluaran asli eksperimen kelompok pada data penuh (3.699.308 baris) di Google Colab. Output sel yang tersimpan pada notebook juga berasal dari run tersebut.
- Notebook final **belum pernah dijalankan gabungan pada data penuh**. Dulu M2 sampai M5 dan M6 sampai M7 dijalankan sebagai dua kelompok. Alur gabungan diuji dari awal sampai akhir pada mode `B03_SMOKE=1` dengan data sintetis kecil. Uji itu hanya memeriksa kelengkapan alur, dan seluruh 75 berkas keluaran yang dihasilkan sama dengan daftar berkas hasil asli kelompok. Angka penelitian tetap berasal dari eksperimen pada data nyata.
- **Menjalankan ulang tidak otomatis menimpa hasil asli.** Notebook menulis ke `notebooks/out_uas/` dan `notebooks/figs_uas/`. Perintah `python -m src.organize_results` (dari root repository) memindahkan hasil ke struktur repository tanpa menimpa. Berkas yang sama dibuang, dan yang berbeda disimpan di `_rerun/`.
- **`src/`** berisi kelas dan fungsi yang diekstrak dari notebook tanpa mengubah logikanya. Notebook final tetap mandiri dan tidak mengimpor `src/`. Modul ini dibutuhkan terutama untuk memuat model: `models/final_model/final_model.joblib` adalah model yang sama dengan hasil Colab, dengan kelas `RelFeatures` dan `ColSel` dipetakan ke `src/feature_engineering.py` sehingga dapat dimuat di luar notebook. Parameter K-Means hasil pemuatan sudah dicocokkan dengan laporan.
