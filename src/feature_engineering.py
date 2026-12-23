"""Transformer rekayasa fitur relatif dan pemilih kolom.

Kelas didefinisikan di modul (bukan di notebook) agar model final yang disimpan dengan joblib
dapat dimuat kembali dari proses Python mana pun yang memuat repository ini.
"""
import numpy as np, pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class RelFeatures(BaseEstimator, TransformerMixin):
    def __init__(self, sm=None, g=None): self.sm = sm; self.g = g
    def fit(self, X, y=None): return self
    def transform(self, X):
        X = X.copy()
        X['rel_intensity'] = X['traffic_intensity'].values / X['id'].map(self.sm).values
        X['rel_hour'] = X['traffic_intensity'].values / self.g.reindex(pd.MultiIndex.from_frame(X[['id', 'hour', 'is_non_working']])).values
        return X


class ColSel(BaseEstimator, TransformerMixin):
    def __init__(self, keep=None): self.keep = keep
    def fit(self, X, y=None): return self
    def transform(self, X): return X if self.keep is None else X[:, self.keep]


def rel_stats(fe, mask):
    """Statistik per sensor (rata-rata) dan per sensor-jam-jenis hari, dihitung hanya dari baris bertanda mask."""
    sub = fe.loc[mask]
    return (sub.groupby('id')['traffic_intensity'].mean().replace(0, np.nan),
            sub.groupby(['id', 'hour', 'is_non_working'])['traffic_intensity'].mean().replace(0, np.nan))
