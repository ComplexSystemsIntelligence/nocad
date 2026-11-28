import matplotlib

matplotlib.use("Agg")

import numpy as np
import pytest


def random_digraph(n, p, rng, loops=0.0):
    M = rng.random((n, n)) < p
    np.fill_diagonal(M, rng.random(n) < loops)
    return M


@pytest.fixture
def small_graphs():
    rng = np.random.default_rng(12345)
    graphs = []
    for _ in range(60):
        n = int(rng.integers(2, 7))
        p = float(rng.uniform(0.1, 0.6))
        graphs.append(random_digraph(n, p, rng, loops=float(rng.uniform(0, 0.4))))
    return graphs
