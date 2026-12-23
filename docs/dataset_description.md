# Deskripsi Dataset

Sumber: Enriched Traffic Datasets for Madrid versi 4 (Mendeley Data, doi 10.17632/697ht4f65b.4). Data lalu lintas berasal dari Madrid Open Data Portal dan atribut jalan dari OpenStreetMap.
Berkas yang dipakai adalah `MTD_complete_data.csv` pada folder Subset dataset.

| Aspek | Nilai |
|---|---|
| Ukuran berkas | 829,3 MB, MD5 773251d3fdef44b22dc7a9648359b79a |
| Baris | 3.699.308 pengamatan per jam |
| Sensor | 300 |
| Rentang | 1 Juni 2022 sampai 31 Oktober 2023 |
| Kolom | 17 (9 numerik, 5 kategorikal, 2 geometri WKT, 1 waktu) |
| Missing value dan duplikat | Tidak ada |

Kolom yang dibaca notebook: id, date, longitude, latitude, traffic_intensity, day_type, wind, temperature, precipitation, oneway, lanes, highway, maxspeed, length.

## Temuan utama
- Intensitas miring ke kanan (rata-rata 591,4, median 412,8, maksimum 25.734, skewness 1,59). Transformasi log1p dipakai dan outlier dipertahankan.
- Jam tersepi pukul 04.00 (rata-rata 120,3) dan tersibuk pukul 14.00 (rata-rata 900,5).
- Korelasi antarfitur numerik lemah (maksimum 0,34), sehingga tidak ada fitur dibuang karena multikolinearitas.
- Cuaca hampir tidak berkorelasi dengan intensitas dan tidak dipakai pada model akhir.
- Kolom day_type tidak konsisten untuk hari Sabtu (94,6% berlabel Working day), sehingga jenis hari diturunkan dari tanggal.

## Pembagian data
Hold-out temporal. Latih sebelum 1 Juli 2023 (2.821.386 baris), uji sesudahnya (877.922 baris). Eksperimen memakai sampel acak 100.000 baris latih dan 100.000 baris uji (seed 42).
