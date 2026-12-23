# Random state

Seed tunggal **42** dipakai di seluruh proyek.

| Komponen | Pemakaian seed |
|---|---|
| Pengambilan sampel latih dan uji | `DataFrame.sample(random_state=42)` |
| K-Means, Gaussian Mixture | `random_state=42` |
| Random Search BIRCH | `ParameterSampler(random_state=42)` |
| Optuna | `TPESampler(seed=42)` |
| Silhouette dan seleksi fitur | `random_state=42` pada subsampling |

Pembagian waktu tidak acak. Latih sebelum 2023-07-01 dan uji sesudahnya. Empat blok validasi temporal tuning ditetapkan tetap pada `experiment_config_M6_M7.json`.
Pipeline final dilatih ulang dari awal dan dimuat dari berkas, dan label data uji identik pada kedua kasus (ARI 1,0). Hasilnya ada pada `results/evaluation/m7_pemeriksaan_reproduksi.csv`.
