import numpy as np
import pytest

from nocad import generate_matrices
from nocad.datasets import load_nocad_example
from nocad.distances import diameter
from nocad.measures import (
    closeness_centrality,
    degree,
    degree_freeman,
    degree_variance,
    density,
    driver_similarity,
    edge_similarity,
    endpoint_similarity,
    get_config,
    jaccard,
    measures_tables,
    pagerank,
    pearson_dir,
    percent_loop_sym,
    reachability,
    sim_weighting,
    system_measures,
)


@pytest.fixture
def example():
    return load_nocad_example().adj


def test_manual_system_measures(example):
    # values printed in Chapter 3 of the MATLAB NOCAD manual
    assert density(example) == pytest.approx(15 / 81)
    assert diameter(example) == 4
    assert degree_variance(example) == pytest.approx(2.6667, abs=1e-4)
    assert degree_freeman(example) == pytest.approx(0.4286, abs=1e-4)
    assert percent_loop_sym(example) == (0.0, 40.0)
    assert int(np.argmax(degree(example))) == 3  # x4 has the highest degree


def test_system_measures_structure(example):
    A, B, C, D = generate_matrices(example)
    data = system_measures(A, B, C, D)
    m = data.system.measure
    assert m.controllable and m.observable
    assert m.num_nodes == 9 and m.num_edges == 15
    assert data.node.cluster.Rc.shape == (9, 9)
    assert data.edge.similarity.shape == (15, 15)
    tables = measures_tables(A, B, C, D)
    assert len(tables.nodes) == 9 and len(tables.edges) == 15


def test_pagerank_sums_to_100(example):
    assert pagerank(example).sum() == pytest.approx(100)


def test_closeness_and_pearson(example):
    c = closeness_centrality(example)
    assert int(np.argmax(c["total"])) == 3
    for kind in ("in-in", "in-out", "out-out", "out-in"):
        assert -1 <= pearson_dir(example, kind) <= 1
    with pytest.raises(ValueError):
        pearson_dir(example, "foo")


def test_similarities(example):
    assert jaccard([1, 0], [0, 0]) == 0.0
    assert sim_weighting([1, 2, 0], [1, 2, 0]) == 1.0
    R = reachability(example)
    assert R.diagonal().all()
    S, E = edge_similarity(example)
    assert np.allclose(S, S.T) and np.allclose(np.diag(S), 1)
    es = endpoint_similarity(example)
    assert es.shape == (9, 9)
    A, B, C, D = generate_matrices(example)
    ds = driver_similarity(A, B)
    assert ds[7, 7] == pytest.approx(1.0)


def test_config_errors():
    with pytest.raises(ValueError):
        get_config(foo=True)
