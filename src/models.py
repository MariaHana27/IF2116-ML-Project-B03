"""Model kustom proyek, BIRCH dengan batas jumlah sub-cluster."""
from sklearn.base import BaseEstimator
from sklearn.cluster import Birch


class BirchCapped(BaseEstimator):
    def __init__(self, threshold=1.0, branching_factor=50, n_clusters=3, max_sub=8000):
        self.threshold = threshold; self.branching_factor = branching_factor; self.n_clusters = n_clusters; self.max_sub = max_sub
    def fit(self, X, y=None):
        b = Birch(threshold=self.threshold, branching_factor=self.branching_factor, n_clusters=None).fit(X)
        self.n_sub_ = len(b.subcluster_centers_)
        if self.n_sub_ > self.max_sub: raise RuntimeError('sub-cluster melebihi batas')
        b.set_params(n_clusters=self.n_clusters); b.partial_fit(); self.model_ = b; self.subcluster_centers_ = b.subcluster_centers_
        return self
    def predict(self, X): return self.model_.predict(X)
