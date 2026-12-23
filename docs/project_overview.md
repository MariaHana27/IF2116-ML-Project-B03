# Project Overview B03

Proyek ini mengelompokkan kondisi lalu lintas Kota Madrid berdasarkan waktu dan lokasi memakai metode clustering klasik.
Satu unit observasi adalah satu sensor pada satu jam. Data tidak berlabel, sehingga seluruh evaluasi memakai metrik internal
(Silhouette, Davies-Bouldin, Calinski-Harabasz), eta2 pada log-intensitas, dan Adjusted Rand Index untuk kestabilan.

## Alur proyek

1. UTS (M1) dan Milestone 2 menetapkan baseline B0 sampai B3, kandidat K-Means, Gaussian Mixture, Ward, DBSCAN, dan BIRCH.
2. Milestone 3 membentuk tujuh fitur turunan (delta_lag, nbr_mean, nbr_gap, rel_hour, dow_sin, dow_cos, is_holiday) dan seleksi fitur tanpa label.
3. Milestone 4 dan 5 menguji representasi kurva harian sensor serta enam eksperimen diagnostik.
4. Milestone 6 melakukan tuning hyperparameter dengan validasi temporal expanding-window tiga fold dan memilih model final.
5. Milestone 7 melakukan interpretasi, analisis kesalahan, robustness, dan dokumentasi reproducibility.

## Model final

K-Means K = 2 pada 20 fitur terseleksi. Evaluasi akhir dilakukan satu kali pada data uji Juli sampai Oktober 2023.
Laporan lengkap ada pada `reports/final_report/`, dan laporan per milestone pada `reports/M2` sampai `reports/M7`.
