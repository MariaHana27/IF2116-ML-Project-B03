"""Seleksi fitur tanpa label dalam tiga tahap (varians, korelasi, backward elimination berbasis ARI)."""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import adjusted_rand_score


def group_of6(n):
    n = n.split('__', 1)[1]
    if n.startswith('highway_group_'): return 'highway_group'
    if n in ('hour_sin', 'hour_cos'): return 'hour_siklik'
    if n in ('dow_sin', 'dow_cos'): return 'dow_siklik'
    return n


def unsup_select(Xtr_, names, n_sub=20_000, *, seed=42, k_final=3, var_thr=0.005, corr_thr=0.85, ari_drop=0.97):
    lo, hi = np.percentile(Xtr_, 1, axis=0), np.percentile(Xtr_, 99, axis=0)
    v = MinMaxScaler().fit_transform(np.clip(Xtr_, lo, hi)).var(axis=0)
    keep = [i for i in range(Xtr_.shape[1]) if v[i] >= var_thr]
    sub = Xtr_[np.random.RandomState(seed).choice(len(Xtr_), min(n_sub, len(Xtr_)), replace=False)]
    while True:
        C = np.abs(np.corrcoef(sub[:, keep], rowvar=False)); np.fill_diagonal(C, 0)
        if len(keep) < 2 or C.max() <= corr_thr: break
        a, b = np.unravel_index(C.argmax(), C.shape); keep.pop(a if C[a].mean() >= C[b].mean() else b)
    while True:
        base = KMeans(k_final, n_init=3, random_state=seed).fit_predict(sub[:, keep]); groups = {}
        for i in keep: groups.setdefault(group_of6(names[i]), []).append(i)
        if len(groups) < 3: break
        cand = [(g_, adjusted_rand_score(base, KMeans(k_final, n_init=3, random_state=seed).fit_predict(sub[:, [i for i in keep if i not in ix]])), ix) for g_, ix in groups.items()]
        g_, ari, ix = max(cand, key=lambda x: x[1])
        if ari < ari_drop: break
        keep = [i for i in keep if i not in ix]
    return keep
