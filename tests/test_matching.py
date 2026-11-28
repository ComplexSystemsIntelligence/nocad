import itertools

import networkx as nx
import numpy as np

from nocad import all_maximum_matchings, edge_classes, maximum_matching, node_roles
from nocad._graph import edge_list


def nx_matching_size(M):
    n = M.shape[0]
    G = nx.Graph()
    G.add_nodes_from([("o", i) for i in range(n)], bipartite=0)
    G.add_nodes_from([("i", i) for i in range(n)], bipartite=1)
    for j, i in zip(*np.nonzero(M), strict=True):
        G.add_edge(("o", j), ("i", i))
    m = nx.bipartite.maximum_matching(G, top_nodes=[("o", i) for i in range(n)])
    return len(m) // 2


def test_matching_is_valid_and_maximum(small_graphs):
    for M in small_graphs:
        m = maximum_matching(M)
        mb = m.matched_by
        starts = mb[mb >= 0]
        assert len(set(starts)) == starts.size  # no two matched edges share a start
        for i in m.matched:
            assert M[mb[i], i]
        assert m.size == nx_matching_size(M)


def test_node_roles_against_enumeration(small_graphs):
    for M in small_graphs:
        all_m = all_maximum_matchings(M)
        unmatched_sets = [set(x.unmatched) for x in all_m]
        roles = node_roles(M)
        if all_m and all_m[0].is_perfect():
            assert (roles == "intermittent").all()
            continue
        for v in range(M.shape[0]):
            k = sum(v in s for s in unmatched_sets)
            expected = "critical" if k == len(all_m) else ("redundant" if k == 0 else "intermittent")
            assert roles[v] == expected, (M.astype(int), v, roles)


def test_edge_classes_against_enumeration(small_graphs):
    for M in small_graphs:
        all_m = all_maximum_matchings(M)
        classes = edge_classes(M)
        for j, i in edge_list(M):
            k = sum(x.matched_by[i] == j for x in all_m)
            expected = "critical" if k == len(all_m) else ("redundant" if k == 0 else "ordinary")
            assert classes[(int(j), int(i))] == expected


def test_matching_properties():
    m = maximum_matching([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    assert m.is_perfect() and m.size == 3
    assert sorted(map(tuple, m.edges.tolist())) == [(0, 1), (1, 2), (2, 0)]
    e = maximum_matching(np.zeros((3, 3)))
    assert e.size == 0 and list(e.unmatched) == [0, 1, 2]


def test_critical_nodes_are_sources():
    rng = np.random.default_rng(1)
    for _ in range(20):
        M = rng.random((8, 8)) < 0.2
        roles = node_roles(M)
        indeg = M.sum(axis=0)
        assert np.array_equal(roles == "critical", indeg == 0)


def test_enumeration_count_star():
    star = np.zeros((4, 4), bool)
    star[0, 1:] = True
    assert len(all_maximum_matchings(star)) == 3
    assert all(itertools.chain([True]))
