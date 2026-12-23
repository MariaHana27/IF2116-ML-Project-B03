"""Fungsi visualisasi."""
import numpy as np
from sklearn.metrics import silhouette_samples


def sil_plot(ax, Xs_, lab_, title):
    sv = silhouette_samples(Xs_, lab_); avg = sv.mean(); y0 = 10; rows = []
    for c in np.unique(lab_):
        v = np.sort(sv[lab_ == c]); ax.fill_betweenx(np.arange(y0, y0 + len(v)), 0, v, alpha=0.75); ax.text(-0.08, y0 + len(v) / 2, f'c{c}')
        rows.append({'cluster': int(c), 'n': len(v), 'silhouette_rata2': float(v.mean()), 'tidak_sesuai_%': float((v < 0).mean() * 100)}); y0 += len(v) + 10
    ax.axvline(avg, color='red', ls='--'); ax.set_title(f'{title}\nrata-rata={avg:.3f}', fontsize=10); ax.set_yticks([]); return rows
