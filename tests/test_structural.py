import numpy as np

from nocad import control_centrality, controllable_subspace_dimension, is_controllable, structural_rank
from nocad.structural import (
    controllability_matrix,
    generic_controllable_dimension,
    is_structurally_controllable,
    observability_matrix,
    pbh_uncontrollable_modes,
    random_realization,
)


def test_lin_agrees_with_generic_rank(small_graphs):
    rng = np.random.default_rng(7)
    for M in small_graphs:
        n = M.shape[0]
        A = M.T.astype(float)
        for _ in range(3):
            k = int(rng.integers(1, n + 1))
            B = np.zeros((n, k))
            for c in range(k):
                B[rng.integers(n), c] = 1
            s = is_structurally_controllable(A, B)
            g = generic_controllable_dimension(A, B, n_trials=3, random_state=rng) == n
            assert s == g, (M.astype(int), B)


def test_kalman_small():
    A = np.array([[0.0, 0], [1, 0]])
    assert controllable_subspace_dimension(A, [[1], [0]]) == 2
    assert controllable_subspace_dimension(A, [[0], [1]]) == 1
    assert np.linalg.matrix_rank(controllability_matrix(A, [[1], [0]])) == 2
    assert observability_matrix(A, [[0, 1]]).shape == (2, 2)
    assert is_controllable(A, [[1], [0]], method="kalman")


def test_numeric_cancellation_detected():
    # symmetric star: structurally controllable from the hub only with distinct leaf dynamics
    A = np.array([[0, 0, 0], [1, -1, 0], [1, 0, -1.0]])
    B = np.array([[1.0], [0], [0]])
    assert not is_controllable(A, B, method="kalman")  # identical leaves
    assert len(pbh_uncontrollable_modes(A, B)) == 1


def test_structural_rank():
    assert structural_rank(np.eye(3)) == 3
    assert structural_rank([[1, 1, 0], [0, 0, 0]]) == 1


def test_control_centrality_generic_le_sprank():
    rng = np.random.default_rng(3)
    for _ in range(10):
        M = rng.random((7, 7)) < 0.3
        A = M.T.astype(float)
        g = control_centrality(A)
        s = control_centrality(A, method="sprank")
        assert np.all(g <= s)


def test_random_realization_pattern():
    M = np.array([[0, 1], [1, 0]])
    R = random_realization(M, 0).toarray()
    assert np.array_equal(R != 0, M != 0)
