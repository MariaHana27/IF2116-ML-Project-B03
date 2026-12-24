# Data

Data mentah **tidak** disimpan di GitHub karena berukuran 829 MB (lihat `.gitignore`).

1. Buka https://data.mendeley.com/datasets/697ht4f65b (versi 4).
2. Unduh `MTD_complete_data.csv` dari folder **Subset dataset**. Jangan unduh folder Complete dataset (sekitar 10 GB).
3. Letakkan berkas di `data/raw/MTD_complete_data.csv`.
4. Periksa integritas. MD5 yang dipakai kelompok adalah `773251d3fdef44b22dc7a9648359b79a`.

Notebook mencari data dengan urutan variabel lingkungan `B03_PATH`, lalu `data/raw/MTD_complete_data.csv`, lalu Google Drive (Colab).

Folder `processed/` dan `external/` disediakan sesuai struktur repository. Pada proyek ini seluruh hasil olahan dihitung ulang secara deterministik (seed 42) di dalam notebook, sehingga tidak ada berkas data olahan yang perlu disimpan.
