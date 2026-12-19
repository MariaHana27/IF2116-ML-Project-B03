# Project B03: Kepadatan Lalu Lintas Berdasarkan Waktu dan Lokasi

Final Project Pembelajaran Mesin, Kelompok Delapan (VIII).
Pengelompokan kondisi lalu lintas kota Madrid dengan clustering klasik (tanpa label).

Anggota: Daniel Pangihutan Siregar (231112256), Arisanti Nurlaili (231112294), Maria Hana Gultom (231112124).

## Dataset
Enriched Traffic Datasets for Madrid (Gomez dan Ilarri), versi 4, subset 300 sensor, 1 Juni 2022 sampai 31 Oktober 2023, 3.699.308 observasi per jam.
Sumber: https://data.mendeley.com/datasets/697ht4f65b (DOI 10.17632/697ht4f65b.4), lisensi CC BY 4.0.
Data tidak disertakan di repository karena ukurannya (file subset sekitar 790 MB).

## Struktur repository
| Berkas / folder | Isi |
|---|---|
| `Project_B03_UTS_Final.ipynb` | Notebook Milestone 1 (UTS) |
| `Project_B03_UAS_Final.ipynb` | Notebook Milestone 2 sampai 5 (Pertemuan 9 sampai 12), satu berkas dengan penanda per pertemuan |
| `out_uas/` | Tabel hasil (CSV), log eksperimen, dan konfigurasi eksperimen |
| `figs_uas/` | Gambar hasil eksperimen |
| `Laporan_Milestone1_UTS_B03_Final_Kelompok8.pdf` | Laporan Milestone 1 (UTS) |
| `Laporan_Milestone2_P09_B03_Kelompok8.pdf` | Laporan Milestone 2: model tambahan BIRCH |
| `Laporan_Milestone3_P10_B03_Kelompok8.pdf` | Laporan Milestone 3: feature analysis, engineering, selection |
| `Laporan_Milestone4_P11_B03_Kelompok8.pdf` | Laporan Milestone 4: representasi kurva harian sensor |
| `Laporan_Milestone5_P12_B03_Kelompok8.pdf` | Laporan Milestone 5: evaluasi lanjutan dan diagnostik |

## Penanda bagian pada `Project_B03_UAS_Final.ipynb`
| Bagian | Pertemuan | Milestone | Isi |
|---|---|---|---|
| 0.1 sampai 0.5 | - | Setup | Import, muat data, fitur dasar, preprocessing UTS, fungsi evaluasi |
| 1.1 sampai 1.4 | 9 | Milestone 2 | Model tambahan BIRCH, tuning, perbandingan dengan baseline dan kandidat UTS |
| 2.1 sampai 2.7 | 10 | Milestone 3 | Feature analysis, feature engineering, feature selection, konfigurasi A/B/C/D |
| 3.1 sampai 3.6 | 11 | Milestone 4 | Diagnosis model, representasi kurva harian sensor, perbandingan A/B/C |
| 4.1 sampai 4.8 | 12 | Milestone 5 | Enam eksperimen diagnostik dan rangkuman bukti |
| 5 dan 6 | - | Penutup | Konfigurasi, log eksperimen, dan pengemasan hasil menjadi zip |

## Menjalankan ulang
1. Unduh `MTD_complete_data.csv` dari folder *Subset dataset* pada halaman Mendeley (jangan memakai folder *Complete dataset*, sekitar 10 GB).
2. Unggah ke Google Drive dan sesuaikan variabel `PATH` pada sel 0.2.
3. Jalankan seluruh sel secara berurutan di Google Colab (Run all).
4. Hasil ditulis ke `out_uas/` dan `figs_uas/`. Sel 6 mengemasnya menjadi satu file zip dan mengunduhnya.

Parameter tetap: seed 42, batas pembagian waktu 1 Juli 2023, sampel latih dan uji masing-masing 100.000 baris.
Versi perangkat lunak: Python 3.13, scikit-learn 1.6.1, pandas 2.2.3, numpy 2.4.6.
