"""Merapikan keluaran notebook (folder scratch out_uas dan figs_uas) ke struktur repository.

Dipakai setelah notebook final dijalankan, dari root repository   python -m src.organize_results
"""
import os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (pola nama berkas, folder tujuan relatif terhadap root repository). Aturan pertama yang cocok dipakai.
RULES = [
    (r'.*\.png$',                                    'results/figures'),
    (r'final_model\.joblib$',                        'models/final_model'),
    (r'(experiment_config.*\.json|environment_info\.json|REPRODUCIBILITY\.md)$', 'reproducibility'),
    (r'requirements\.txt$',                          'reproducibility'),
    (r'data_experiment_log.*\.csv$',                 'results/tables'),
    (r'm2_perbandingan\.csv$',                       'experiments/baseline'),
    (r'm2_.*\.csv$',                                 'experiments/candidate_models'),
    (r'm3_.*\.csv$',                                 'experiments/feature_experiments'),
    (r'm4_diagnosis_.*\.csv$',                       'results/error_analysis'),
    (r'm4_.*\.csv$',                                 'experiments/feature_experiments'),
    (r'm5_exp[12]_.*\.csv$',                         'results/error_analysis'),
    (r'm5_.*\.csv$',                                 'results/evaluation'),
    (r'm6_(trial_|tabel1_|tabel2_|terbaik_|fold_|konfigurasi_).*\.csv$', 'experiments/hyperparameter_tuning'),
    (r'm6_(tabel3_|tabel4_|seleksi_).*\.csv$',       'experiments/model_comparison'),
    (r'm6_.*\.csv$',                                 'results/evaluation'),
    (r'm7_error_.*\.csv$',                           'results/error_analysis'),
    (r'm7_.*\.csv$',                                 'results/evaluation'),
]
RENAME = {'requirements.txt': 'environment.txt'}


def destination(fname):
    for pat, dest in RULES:
        if re.match(pat, fname): return dest
    return 'results/tables'


def organize(src_dirs=('out_uas', 'figs_uas'), root=ROOT, verbose=True):
    """Pindahkan keluaran notebook ke struktur repository tanpa menimpa hasil asli.

    Jika berkas tujuan belum ada, berkas dipindahkan. Jika sudah ada dan isinya identik, salinan scratch dibuang
    (hasil terbukti sama). Jika sudah ada tetapi isinya berbeda, hasil run ulang disimpan di subfolder _rerun/
    sehingga hasil asli yang dirujuk laporan tidak berubah dan selisihnya bisa dibandingkan.
    """
    import filecmp
    new_n = same_n = diff = 0; diff_files = []
    base = os.path.join(root, 'notebooks')
    for d in src_dirs:
        p = os.path.join(base, d)
        if not os.path.isdir(p): continue
        for fname in sorted(os.listdir(p)):
            fp = os.path.join(p, fname)
            if not os.path.isfile(fp): continue
            out_dir = os.path.join(root, destination(fname)); os.makedirs(out_dir, exist_ok=True)
            target = os.path.join(out_dir, RENAME.get(fname, fname))
            if not os.path.exists(target):
                shutil.move(fp, target); new_n += 1
            elif filecmp.cmp(fp, target, shallow=False):
                os.remove(fp); same_n += 1
            else:
                rr = os.path.join(out_dir, '_rerun'); os.makedirs(rr, exist_ok=True)
                shutil.move(fp, os.path.join(rr, RENAME.get(fname, fname))); diff += 1; diff_files.append(RENAME.get(fname, fname))
    if verbose:
        print(f'{new_n} berkas baru, {same_n} identik dengan hasil asli, {diff} berbeda (disimpan di _rerun/)')
        if diff_files: print('Berbeda', diff_files, '| selisih waktu eksekusi dan versi library adalah penyebab yang lazim')
    return new_n, same_n, diff


if __name__ == '__main__':
    organize()
