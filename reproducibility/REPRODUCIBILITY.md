# Reproducibility Project B03
1. Unduh MTD_complete_data.csv dari folder Subset dataset pada https://data.mendeley.com/datasets/697ht4f65b (versi 4). MD5 berkas yang dipakai: 773251d3fdef44b22dc7a9648359b79a.
2. Pasang dependency: pip install -r requirements.txt (Python 3.13.18).
3. Sesuaikan PATH pada sel 0.2 notebook, lalu jalankan seluruh sel secara berurutan (Run all).
4. Seed 42 dipakai pada pengambilan sampel, K-Means, GMM, ParameterSampler, dan Optuna TPESampler. Pembagian waktu: latih sebelum 2023-07-01, uji sesudahnya.
5. Model final: K-Means {'n_clusters': 2, 'init': 'k-means++', 'n_init': 1, 'tol': 0.01}. Pipeline tersimpan pada final_model.joblib dan memberi label identik pada data uji (True).
