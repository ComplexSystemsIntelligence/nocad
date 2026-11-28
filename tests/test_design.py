import itertools

import numpy as np
import pytest
import scipy.sparse as sp

import nocad
from nocad import (
    InputOutputDesign,
    driver_nodes,
    generate_matrices,
    is_structurally_controllable,
    maximum_matching_pf,
    sensor_nodes,
)
from nocad.datasets import load_nocad_example, make_competing_cycles, make_cycle_example
from nocad.structural import is_controllable


def controllable_with(M, drivers):
    n = M.shape[0]
    B = np.zeros((n, len(drivers)))
    for c, d in enumerate(drivers):
        B[d, c] = 1
    return is_structurally_controllable(M.T.astype(float), B)


def brute_force_min_drivers(M):
    n = M.shape[0]
    for k in range(1, n + 1):
        for D in itertools.combinations(range(n), k):
            if controllable_with(M, D):
                return k
    return n


@pytest.mark.parametrize("method", ["path_finding", "signal_sharing", "minimum"])
def test_designs_are_controllable_and_observable(small_graphs, method):
    for M in small_graphs:
        d = InputOutputDesign(method).fit(M)
        assert d.is_controllable(), (method, M.astype(int))
        assert d.is_observable(), (method, M.astype(int))


def test_minimum_matches_brute_force(small_graphs):
    for M in small_graphs:
        nmin = driver_nodes(M, "minimum").size
        assert nmin == brute_force_min_drivers(M), M.astype(int)
        assert driver_nodes(M, "path_finding").size >= nmin
        assert sensor_nodes(M, "minimum").size == brute_force_min_drivers(M.T)


def test_signal_sharing_inputs_not_more_than_path_finding(small_graphs):
    for M in small_graphs:
        A, B, C, D = generate_matrices(M, "signal_sharing")
        A2, B2, C2, D2 = generate_matrices(M, "path_finding")
        assert B.shape[1] <= B2.shape[1]
        assert np.all((B2 != 0).sum(axis=0) == 1)  # path finding: dedicated inputs


def test_manual_example_pf():
    adj = [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 1], [0, 0, 0, 0]]
    matched, unmatched, mb, removable = maximum_matching_pf(adj)
    assert list(unmatched) == [0] and list(mb) == [-1, 0, 1, 2]


def test_cycle_example_pf_vs_ss():
    adj = make_cycle_example().adj
    assert driver_nodes(adj, "path_finding").size == 1
    assert driver_nodes(adj, "signal_sharing").size == 2
    A, B, C, D = generate_matrices(adj, "signal_sharing")
    assert B.shape == (4, 1) and B[:, 0].sum() == 2  # one input, shared by two nodes


def test_competing_cycles_minimum():
    adj = make_competing_cycles().adj
    assert driver_nodes(adj, "minimum").size == 2
    assert driver_nodes(adj, "path_finding").size >= 2


def test_nocad_example_design():
    adj = load_nocad_example().adj
    d = InputOutputDesign().fit(adj)
    assert list(d.driver_nodes_) == [7] and list(d.sensor_nodes_) == [0, 8]
    A, B, C, D = d.matrices()
    assert A.shape == (9, 9) and B.shape == (9, 1) and C.shape == (2, 9) and D.shape == (2, 1)
    assert is_controllable(A, B, "generic") and nocad.is_observable(A, C, "generic")


def test_generate_matrices_types():
    adj = sp.csr_array(np.array([[0, 2.0, 0], [0, 0, 3.0], [0, 0, 0]]))
    A, B, C, D = generate_matrices(adj)
    assert sp.issparse(A) and A[1, 0] == 2.0
    A, B, C, D = generate_matrices(adj.toarray())
    assert isinstance(A, np.ndarray)


def test_unknown_method():
    with pytest.raises(ValueError):
        driver_nodes([[0, 1], [0, 0]], "foo")


def test_estimator_api():
    d = InputOutputDesign()
    assert repr(d) == "InputOutputDesign()"
    d.set_params(method="ss")
    assert "ss" in repr(d)
    with pytest.raises(RuntimeError):
        InputOutputDesign().matrices()
