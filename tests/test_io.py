# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
"""Import, export and annotation: round trips and consistency with the analysis functions."""

import numpy as np
import pytest
import scipy.sparse as sp

import nocad
from nocad import io as nio
from nocad.annotation import annotate, component_levels
from nocad.datasets import load_nocad_example, make_hen_case_study, make_random_network

FORMATS = [
    ".graphml",
    ".gexf",
    ".gml",
    ".cyjs",
    ".json",
    ".net",
    ".edgelist",
    ".csv",
    ".tsv",
    ".xlsx",
    ".mat",
    ".npz",
]
WITH_CONFIG = {".graphml", ".gexf", ".gml", ".cyjs", ".json", ".csv", ".tsv", ".xlsx", ".mat"}


@pytest.fixture
def example():
    return load_nocad_example().adj


@pytest.mark.parametrize("ext", FORMATS)
def test_file_round_trip(tmp_path, example, ext):
    if ext == ".xlsx":
        pytest.importorskip("openpyxl")
    labels = [f"state {i}" if ext not in (".net",) else f"s{i}" for i in range(1, 10)]
    paths = nio.write(example, tmp_path / f"net{ext}", labels=labels)
    assert all(p.exists() for p in paths)
    net = nio.read(tmp_path / f"net{ext}")
    assert net.labels == labels
    assert (net.adj != example).nnz == 0
    if ext in WITH_CONFIG:
        assert net.drivers.tolist() == [7]
        assert net.sensors.tolist() == [0, 8]


def test_round_trip_with_isolated_node_and_self_loops(tmp_path):
    adj = np.zeros((4, 4))
    adj[0, 1] = adj[1, 1] = adj[2, 2] = 1  # x4 isolated
    for ext in (".graphml", ".edgelist", ".csv", ".npz"):
        nio.write(adj, tmp_path / f"g{ext}")
        net = nio.read(tmp_path / f"g{ext}")
        assert net.n_states == 4 and (net.adj != nocad.as_adjacency(adj)).nnz == 0


def test_dot_export(example):
    src = nio.to_dot(example)
    assert src.startswith("digraph nocad")
    assert "u1 -> n7" in src and "n8 -> y2" in src
    assert "rank=same" in src
    assert src.count("->") == example.nnz + 3  # edges + one input + two outputs


def test_networkx_names_flow_through(tmp_path):
    nx = pytest.importorskip("networkx")
    G = nx.DiGraph([("feed", "reactor"), ("reactor", "reactor"), ("reactor", "flash"), ("flash", "product")])
    d = nocad.InputOutputDesign().fit(G)
    assert d.labels_ == ["feed", "reactor", "flash", "product"]
    H = d.to_networkx()
    assert set(H.nodes) == set(G.nodes) and set(H.edges) == set(G.edges)
    assert H.nodes["feed"]["driver"] and H.nodes["product"]["sensor"]
    net = nio.from_networkx(H)
    assert net.drivers.tolist() == [0] and net.labels == d.labels_
    pos = nx.spring_layout(G, seed=0)
    P = nocad.resolve_pos(G, pos)
    assert np.allclose(P[1], pos["reactor"])


def test_weights_preserved():
    nx = pytest.importorskip("networkx")
    G = nx.DiGraph()
    G.add_edge("a", "b", weight=2.5)
    G.add_edge("b", "a", weight=-1.0)
    net = nio.from_networkx(G, weight="weight")
    assert net.weights.toarray().tolist() == [[0.0, 2.5], [-1.0, 0.0]]
    H = nio.to_networkx(net.adj, net.labels, weights=net.weights)
    assert H.edges["a", "b"]["weight"] == 2.5


def test_pandas_and_state_space():
    import pandas as pd

    net = nio.from_pandas_edgelist(
        pd.DataFrame({"source": ["a", "b"], "target": ["b", "c"]}), nodes=["c", "b", "a", "d"]
    )
    assert net.labels == ["c", "b", "a", "d"] and net.adj.nnz == 2 and net.adj[2, 1]
    A, B, C, D = nocad.generate_matrices(load_nocad_example().adj)
    ss = nio.from_state_space(A, B, C, D)
    assert ss.drivers.tolist() == [7] and ss.sensors.tolist() == [0, 8]
    nodes, edges = nio.to_pandas(load_nocad_example().adj)
    assert len(nodes) == 9 and len(edges) == 15


def test_python_control_round_trip(example):
    control = pytest.importorskip("control")
    d = nocad.InputOutputDesign().fit(example)
    sys = nio.to_control(d)
    assert sys.nstates == 9 and sys.ninputs == 1 and sys.noutputs == 2
    assert np.linalg.matrix_rank(control.ctrb(sys.A, sys.B)) == 9
    assert np.linalg.matrix_rank(control.obsv(sys.A, sys.C)) == 9
    back = nio.from_control(sys)
    assert (back.adj != example).nnz == 0 and back.labels == [f"x{i}" for i in range(1, 10)]


def test_igraph_round_trip(example):
    pytest.importorskip("igraph")
    g = nio.to_igraph(example)
    assert g.vcount() == 9 and g.ecount() == 15 and g.vs.find(name="x8")["driver"]
    net = nio.from_igraph(g)
    assert (net.adj != example).nnz == 0 and net.drivers.tolist() == [7]


def test_annotation_consistency():
    for adj in (
        load_nocad_example().adj,
        make_hen_case_study().adj,
        make_random_network(60, 1.8, random_state=2).adj,
    ):
        d = nocad.InputOutputDesign().fit(adj)
        ann = annotate(adj, design=d)
        nodes, edges = ann.nodes, ann.edges
        assert np.flatnonzero(nodes.driver).tolist() == d.driver_nodes_.tolist()
        assert np.flatnonzero(nodes.sensor).tolist() == d.sensor_nodes_.tolist()
        assert (nodes.control_role.to_numpy() == nocad.node_roles(adj)).all()
        assert edges.control_matched.sum() == d.control_matching_.size
        assert edges.observation_matched.sum() == d.observation_matching_.size
        # a controllable and observable design leaves no bud unattached
        assert "unattached" not in set(nodes.control_cactus) and "unattached" not in set(
            nodes.observation_cactus
        )
        assert (nodes.control_depth >= 0).all() and (nodes.observation_depth >= 0).all()
        assert ann.graph["n_inputs"] == d.n_inputs_ and ann.graph["n_states"] == d.n_states_
        cls = nocad.edge_classes(adj, d.control_matching_)
        assert all(
            cls[(j, i)] == c
            for j, i, c in zip(edges.source_index, edges.target_index, edges.control_class, strict=True)
        )


def test_component_levels_match_hierarchy_layout():
    adj = make_random_network(40, 1.4, random_state=5).adj
    lv, _ = component_levels(adj)
    lay = nocad.viz.hierarchy_layout(adj)
    cond = lay.condensation
    assert (lay.level[cond.labels] == lv).all()


# ---------------------------------------------------------------- NetworkX cross-validation
nx = pytest.importorskip("networkx")


def _nx(adj):
    A = nocad.as_adjacency(adj)
    G = nx.DiGraph()
    G.add_nodes_from(range(A.shape[0]))
    G.add_edges_from(map(tuple, nocad.edge_list(A)))
    return G


@pytest.mark.parametrize("seed", range(4))
def test_scc_and_condensation_against_networkx(seed):
    adj = make_random_network(80, 1.6, random_state=seed, self_loops=0.2).adj
    G = _nx(adj)
    cond = nocad.condensation(adj)
    ours = {frozenset(np.flatnonzero(cond.labels == c).tolist()) for c in range(cond.n_components)}
    theirs = {frozenset(c) for c in nx.strongly_connected_components(G)}
    assert ours == theirs
    C = nx.condensation(G)
    assert cond.sources.size == sum(1 for v in C if C.in_degree(v) == 0)
    assert cond.sinks.size == sum(1 for v in C if C.out_degree(v) == 0)
    # topological labels: every edge between components goes forward
    for j, i in nocad.edge_list(adj):
        assert cond.labels[j] <= cond.labels[i]


@pytest.mark.parametrize("seed", range(4))
def test_matching_size_against_networkx(seed):
    adj = make_random_network(70, 2.0, random_state=seed).adj
    n = adj.shape[0]
    B = nx.Graph()
    B.add_nodes_from((("out", v) for v in range(n)), bipartite=0)
    B.add_nodes_from((("in", v) for v in range(n)), bipartite=1)
    B.add_edges_from((("out", int(j)), ("in", int(i))) for j, i in nocad.edge_list(adj))
    M = nx.bipartite.hopcroft_karp_matching(B, top_nodes=[("out", v) for v in range(n)])
    assert nocad.maximum_matching(adj).size == len(M) // 2


@pytest.mark.parametrize("seed", range(3))
def test_depth_regions_and_distances_against_networkx(seed):
    adj = make_random_network(60, 1.8, random_state=seed).adj
    G = _nx(adj)
    drivers = nocad.driver_nodes(adj)
    lengths = nx.multi_source_dijkstra_path_length(G, set(drivers.tolist()))
    depth = nocad.control_depth(adj, drivers)
    for v in range(adj.shape[0]):
        assert depth[v] == lengths.get(v, np.inf)
    regions = nocad.control_regions(adj, drivers)
    d = nocad.geodesic_distances(adj)
    for v in np.flatnonzero(np.isfinite(depth)):
        assert d[regions[v], v] == depth[v]
    sp_len = dict(nx.all_pairs_shortest_path_length(G))
    finite = [x for row in sp_len.values() for x in row.values()]
    assert nocad.distances.diameter(adj) == max(finite)


def test_centralities_against_networkx():
    adj = make_random_network(50, 3.0, random_state=1).adj
    G = _nx(adj)
    cl = nocad.measures.closeness_centrality(adj)
    ref_in = nx.closeness_centrality(G)
    ref_out = nx.closeness_centrality(G.reverse())
    assert np.allclose(cl["in"], [ref_in[v] for v in range(50)])
    assert np.allclose(cl["out"], [ref_out[v] for v in range(50)])
    R = nocad.measures.reachability(adj)
    for v in range(50):
        assert set(np.flatnonzero(R[v])) == nx.descendants(G, v) | {v}


def test_pagerank_against_networkx_without_dangling_nodes():
    adj = sp.csr_array(nocad.add_node_dynamics(make_random_network(40, 3.0, random_state=3).adj))
    adj = sp.csr_array((adj + sp.eye_array(40, k=1, dtype=bool) + sp.eye_array(40, k=-39, dtype=bool)) > 0)
    G = _nx(adj)
    ref = nx.pagerank(G, alpha=0.85, tol=1e-12, max_iter=1000)
    assert np.allclose(nocad.measures.pagerank(adj), [100 * ref[v] for v in range(40)], atol=1e-6)


def test_driver_types_use_koenig_criterion():
    hen = make_hen_case_study()
    A, B, C, D = nocad.generate_matrices(hen.adj)
    assert nocad.driver_types(A, B)["inaccessible"].sum() == 1  # perfect matching: accessibility only
    worm = nocad.datasets.load_network("celegans131")
    types = annotate(worm.adj).nodes.query("driver").driver_type.value_counts().to_dict()
    assert types == {"source": 7, "internal": 4, "external": 1}


def test_edges_point_from_cause_to_effect():
    # a few regulators act on many operons, not the reverse (Shen-Orr et al. 2002)
    for name in ("ecoli", "yeast"):
        A = nocad.datasets.load_network(name).adj
        assert A.sum(axis=1).max() > 2 * A.sum(axis=0).max(), name
    assert nocad.datasets.load_network("ecoli").adj.sum(axis=1).max() == 72
    # the sensory neuron ASHL projects to the command interneurons (White et al. 1986)
    b = nocad.datasets.load_network("celegans131")
    out = {b.labels[j] for j in np.flatnonzero(b.adj[[b.labels.index("ASHL")], :].toarray())}
    assert {"AVAL", "AVBL", "AVDL"} <= out
