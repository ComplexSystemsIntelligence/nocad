import numpy as np
import pytest
import scipy.sparse as sp

import nocad
from nocad import (
    apply_connection_type,
    condensation,
    connection_type,
    control_depth,
    control_profile,
    control_regions,
    driver_types,
    geodesic_distances,
    node_removal_robustness,
    observation_depth,
    relative_degree,
    relative_degree_matrix,
    strongly_connected_components,
)
from nocad.connection import add_edges, connection_type_counts, connection_type_study, dynamics_heatmap
from nocad.datasets import (
    list_networks,
    load_network,
    load_nocad_example,
    make_heat_exchanger_network,
    make_hen_case_study,
    make_random_network,
    make_water_tanks,
)
from nocad.placement import Placement, configuration_cost, improve_configuration, set_cover


def test_scc_topological_labels():
    rng = np.random.default_rng(0)
    for _ in range(20):
        M = rng.random((10, 10)) < 0.15
        lab = strongly_connected_components(M)
        r, c = np.nonzero(M)
        assert np.all(lab[r] <= lab[c])
    cond = condensation([[0, 1, 0], [1, 0, 0], [0, 1, 0]])
    assert cond.nontrivial.tolist() == [False, True] or cond.nontrivial.sum() == 1


def test_distances_and_depth():
    chain = np.eye(4, k=1)
    d = geodesic_distances(chain)
    assert d[0, 3] == 3 and np.isinf(d[3, 0])
    assert control_depth(chain, [0]).tolist() == [0, 1, 2, 3]
    assert observation_depth(chain, [3]).tolist() == [3, 2, 1, 0]
    assert control_regions(chain, [0, 2]).tolist() == [0, 0, 2, 2]
    assert relative_degree(chain, [0], [3]) == 3
    assert relative_degree_matrix(chain, [0], [3]).item() == 4


def test_manual_improvement_example():
    adj = load_nocad_example().adj
    cost, mx, mean = configuration_cost(adj, [3, 7], "drivers", 0.5)
    assert (round(cost, 4), mx, round(mean, 4)) == (1.5556, 2.0, 1.1111)
    for method in ("set_cover", "retrofit", "centrality", "mclasa", "gdfcmsa"):
        p = Placement(kind="drivers", method=method, r_max=2, n_iter=100, n_runs=3, random_state=0).fit(adj)
        assert p.max_order_ <= 2
    t = improve_configuration(adj, 2, n_iter=100, n_runs=2)
    assert len(t) == 10 and set(t.kind) == {"drivers", "sensors"}


def test_exact_robustness_of_manual_example():
    r = node_removal_robustness(load_nocad_example().adj, drivers=[3, 7])
    # removing x8 leaves the dilation x4 -> {x5, x6}: Lin's test flags it
    assert r.control_critical.tolist() == [1, 3, 6, 7]


def test_annealing_n_add():
    hen = make_hen_case_study()
    p = Placement(kind="sensors", method="gdfcmsa", n_add=3, n_iter=200, n_runs=3, random_state=0)
    p.fit(hen.adj)
    assert p.nodes_.size == p.base_nodes_.size + 3
    assert p.history_ is not None and len(p.history_) == 2
    with pytest.raises(ValueError):
        Placement(method="retrofit").fit(hen.adj)


def test_set_cover_chain():
    nodes = set_cover(np.eye(5, k=1), 1)
    assert nodes.tolist() == [0, 2, 3]  # greedy: ties go to the smaller index
    assert control_depth(np.eye(5, k=1), nodes).max() <= 1


def test_connection_types():
    assert connection_type([[0, 1], [0, 0]], 0, 1) == "a"
    assert connection_type([[0, 1], [0, 1]], 0, 1) == "c"
    assert connection_type([[0, 1], [1, 1]], 0, 1) == "f"
    g = apply_connection_type(np.eye(3, k=1), "g")
    assert connection_type(g, 0, 1) == "g"
    counts = connection_type_counts(g)
    assert counts["g"] == 2
    A = add_edges(np.eye(4, k=1), 2, 1, random_state=0)
    assert A.diagonal().sum() == 2
    h = dynamics_heatmap(make_random_network(15, 1.5, random_state=0).adj, levels=3, n_repeats=2)
    assert h.drivers.shape == (3, 3) and h.drivers[-1, -1] <= h.drivers[0, 0]
    tab = connection_type_study({"tanks": make_water_tanks().adj})
    assert len(tab) == 7


def test_water_tanks_connection_effect():
    phys = make_water_tanks(4, "branch", "physical").adj
    conn = make_water_tanks(4, "branch", "connected").adj
    assert nocad.n_driver_nodes(phys) == 3
    assert nocad.n_driver_nodes(conn) == 1


def test_profiles_and_types():
    p = control_profile(np.eye(5, k=1))
    assert p["n_d"] == 1 and p["eta_s"] == 1.0
    A = np.array([[0, 0, 0], [1, 0, 0], [1, 0, 0]])
    t = driver_types(A, [[1, 0], [0, 1], [0, 0]])
    assert t["source"].tolist() == [True, False, False]


def test_datasets():
    assert len(list_networks("III")) == 18
    for name in ("celegans", "build", "dolphins"):
        net = load_network(name)
        assert sp.issparse(net.adj) and net.adj.shape[0] == net.n_states
    with pytest.raises(ValueError):
        load_network("nope")
    hen = make_hen_case_study()
    assert hen.adj.shape == (22, 22) and hen.adj.nnz == 56
    with pytest.raises(ValueError):
        make_heat_exchanger_network([["E1", "X"]], [["E1"]])
    sf = make_random_network(40, 2, kind="scale_free", random_state=1)
    assert sf.adj.shape == (40, 40)


def test_dynamical_systems_keep_driver_counts():
    # Set III: adding self-loops and interactions hardly changes the counts
    net = load_network("cdplayer")
    full = apply_connection_type(net.adj, "g")
    assert nocad.n_driver_nodes(full) <= nocad.n_driver_nodes(net.adj)
