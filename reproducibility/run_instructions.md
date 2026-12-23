# Instruksi Menjalankan Eksperimen

## 1. Lingkungan
Lingkungan asli kelompok adalah Google Colab (Python 3.13.18, 2 CPU, RAM 13,6 GB). Versi paket pada `requirements.txt` sama dengan `environment_info.json`.

```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Data
Ikuti `data/README.md`, hasil akhirnya berkas `data/raw/MTD_complete_data.csv`.

## 3. Menjalankan notebook
Buka `notebooks/Final_Notebook_B03_M2_sampai_M7.ipynb` (Jupyter atau Colab) dan jalankan seluruh sel dari atas ke bawah. Notebook mencari data pada variabel lingkungan `B03_PATH`, dan bila tidak ada memakai `../data/raw/MTD_complete_data.csv`. Di Colab, notebook memasang Google Drive dan membaca `/content/drive/MyDrive/Project_Kelompok8_B03/MTD_complete_data.csv`.

```
cd notebooks
jupyter nbconvert --to notebook --execute --inplace Final_Notebook_B03_M2_sampai_M7.ipynb
```

Waktu tuning pada data penuh sekitar 23 menit untuk tiga model (325, 328, dan 716 detik), dan total notebook lebih lama dari itu.
Tabel dan gambar ditulis ke `notebooks/out_uas/` dan `notebooks/figs_uas/`, lalu sel terakhir (8) membuat ZIP hasil.

## 4. Pemeriksaan cepat alur (opsional)
Mode smoke memakai sampel kecil sehingga seluruh alur selesai dalam beberapa menit. Mode ini hanya untuk memeriksa alur, bukan untuk angka laporan.

```
B03_SMOKE=1 B03_PATH=/jalur/ke/data_kecil.csv jupyter nbconvert --to notebook --execute Final_Notebook_B03_M2_sampai_M7.ipynb
```

## 5. Memeriksa hasil
- Metrik akhir ada pada `results/evaluation/m6_konfirmasi_data_uji.csv`.
- Pemeriksaan reproduksi ada pada `results/evaluation/m7_pemeriksaan_reproduksi.csv`. Hash label uji acuan adalah `4bdf4f50837d8d2eb1d5edcedb94ad29`.
- Model dapat dimuat di luar notebook.

```python
import sys; sys.path.insert(0, '.')   # dari root repository
import joblib
model = joblib.load('models/final_model/final_model.joblib')
labels = model.predict(dataframe_dengan_kolom_mentah)
```

## 6. Berkas pendukung
- `environment.txt` adalah `pip freeze` dari lingkungan Colab, dan `environment_info.json` memuat versi paket utama serta MD5 data.
- `experiment_config.json` adalah konfigurasi Milestone 2 sampai 5, dan `experiment_config_M6_M7.json` konfigurasi Milestone 6 dan 7.
- `REPRODUCIBILITY.md` dibuat otomatis oleh bagian 7.6 notebook final (catatan ringkas Milestone 7).

## 7. Jika hasil run ulang berbeda dari laporan
Hasil resmi yang dirujuk laporan adalah berkas asli di `results/`, `experiments/`, dan `models/` (dari run pada data penuh di Colab).
Setelah notebook selesai, jalankan dari root repository.

```
python -m src.organize_results
```

Perintah ini membandingkan isi berkas baru dengan berkas asli tanpa menimpanya.

- Identik, salinan baru dibuang dan hasil dinyatakan terbukti sama.
- Berbeda, salinan baru disimpan di subfolder `_rerun/` pada folder tujuan, sehingga bisa dibandingkan tanpa mengubah hasil asli.
- Belum ada, berkas dipindahkan ke folder tujuannya.

Kolom waktu eksekusi (detik fit, lama tuning) hampir pasti berbeda di mesin lain. Selisih kecil pada angka metrik dapat muncul bila versi library atau perangkat keras berbeda,
karena operasi floating point dan multithreading tidak dijamin bit-identik lintas lingkungan. Untuk hasil terdekat dengan laporan, pakai versi pada `requirements.txt` dan data dengan MD5 yang sama.
