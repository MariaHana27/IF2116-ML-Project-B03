"""Fungsi evaluasi clustering (internal metric, eta2, kestabilan ARI)."""
import numpy as np, pandas as pd
from sklearn.metrics import (silhouette_score, davies_bouldin_score,
                             calinski_harabasz_score, adjusted_rand_score)

SEED = 42
SILH_N = 20_000


def configure(seed=None, silh_n=None):
    """Samakan konstanta modul dengan konfigurasi notebook (SEED dan SILH_N)."""
    global SEED, SILH_N
    if seed is not None: SEED = seed
    if silh_n is not None: SILH_N = silh_n


def eta2(labels, y):
    labels = np.asarray(labels); y = np.asarray(y, float); m = labels != -1
    labels, y = labels[m], y[m]
    ss_tot = ((y - y.mean())**2).sum()
    if ss_tot == 0 or len(np.unique(labels)) < 2: return np.nan
    ss_b = sum((labels == c).sum() * (y[labels == c].mean() - y.mean())**2 for c in np.unique(labels))
    return float(ss_b / ss_tot)


def score(Xs, labels, y=None, n=None, seed=None):
    n = n or SILH_N
    seed = SEED if seed is None else seed
    labels = np.asarray(labels); m = labels != -1; Xm, lm = Xs[m], labels[m]
    out = {'silhouette': np.nan, 'davies_bouldin': np.nan, 'calinski_harabasz': np.nan, 'eta2_log_int': np.nan,
           'n_cluster': int(len(np.unique(lm))), 'porsi_min_%': np.nan}
    if len(np.unique(lm)) < 2: return out
    out['silhouette'] = silhouette_score(Xm, lm, sample_size=min(n, len(Xm)), random_state=seed)
    out['davies_bouldin'] = davies_bouldin_score(Xm, lm)
    out['calinski_harabasz'] = calinski_harabasz_score(Xm, lm)
    out['porsi_min_%'] = float(pd.Series(lm).value_counts(normalize=True).min() * 100)
    if y is not None: out['eta2_log_int'] = eta2(labels, y)
    return out


def mean_pairwise_ari(label_list):
    a = [adjusted_rand_score(label_list[i], label_list[j]) for i in range(len(label_list)) for j in range(i+1, len(label_list))]
    return float(np.mean(a)) if a else np.nan, float(np.min(a)) if a else np.nan
