import matplotlib.pyplot as plt
import numpy as np
import pytest

import nocad
from nocad import viz
from nocad.datasets import load_nocad_example, make_cycle_example, make_hen_case_study, make_random_network
from nocad.plotting import default_layout, plot_network


@pytest.fixture(autouse=True)
def close():
    yield
    plt.close("all")


@pytest.fixture
def example():
    return load_nocad_example().adj


def test_hierarchy_layout_levels(example):
    lay = viz.hierarchy_layout(example)
    lab = lay.condensation.labels
    for j, i in nocad.edge_list(example):
        if lab[j] != lab[i]:
            assert lay.level[lab[j]] < lay.level[lab[i]]
    obs = viz.hierarchy_layout(example, direction="observation")
    assert obs.level[lay.condensation.sinks].max() == obs.level.max()
    assert np.isfinite(lay.pos).all()
    with pytest.raises(ValueError):
        viz.hierarchy_layout(example, direction="up")


def test_cacti_cover_all_nodes():
    for s in range(15):
        net = make_random_network(25, 1.8, self_loops=0.3, random_state=s).adj
        for method in ("path_finding", "minimum", "signal_sharing"):
            c = viz.control_cacti(net, method=method)
            nodes = [v for st in c.stems for v in st] + [v for b in c.buds for v in b]
            assert sorted(nodes) == list(range(25))
            assert c.unattached == []  # the designs are controllable
            lay = viz.cactus_layout(c, 25)
            assert np.isfinite(lay.pos).all()


def test_cacti_example(example):
    c = viz.control_cacti(example)
    assert c.stems == [[7, 5, 6, 8]]
    assert sorted(map(sorted, c.buds)) == [[0, 1, 2], [3, 4]]


def test_bipartite_layout_horizontal_matching(example):
    lay = viz.bipartite_layout(example)
    for j, i in lay.matching.edges:
        assert lay.out_pos[j, 1] == lay.in_pos[i, 1]


@pytest.mark.parametrize("kind", ["control", "observation"])
def test_plots_run(example, kind):
    d = nocad.InputOutputDesign().fit(example)
    pos = default_layout(example)
    viz.plot_scc_hierarchy(example, direction=kind)
    viz.plot_control_cacti(example, kind=kind)
    viz.plot_depth_map(example, d.driver_nodes_ if kind == "control" else d.sensor_nodes_, kind, pos=pos)
    viz.plot_distance_matrix(example, d.driver_nodes_ if kind == "control" else d.sensor_nodes_, kind)
    viz.plot_structure_matrix(example)
    viz.plot_bipartite_matching(example)
    viz.plot_node_roles(example, pos=pos)
    viz.plot_edge_classes(example, pos=pos)
    axes = viz.plot_operability_plane(example, d.driver_nodes_, d.sensor_nodes_, r_max=2)
    assert set(axes) == {"main", "top", "right"}
    r = nocad.node_removal_robustness(example, drivers=d.driver_nodes_, sensors=d.sensor_nodes_)
    viz.plot_robustness_map(example, r, kind=kind, pos=pos)
    plot_network(example, d.driver_nodes_, d.sensor_nodes_, matching=d.control_matching_)


def test_study_plots():
    viz.plot_control_profiles({"a": nocad.control_profile(np.eye(4, k=1))}, {"a": "chain"})
    h = nocad.dynamics_heatmap(make_cycle_example().adj, levels=3, n_repeats=1)
    viz.plot_dynamics_heatmap(h)
    p = nocad.placement.Placement(method="mclasa", n_add=2, n_iter=50, n_runs=2, random_state=0)
    p.fit(make_hen_case_study().adj)
    viz.plot_placement_history({"mclasa": p.history_})
    fig = viz.plot_operability_summary(make_random_network(15, 1.5, random_state=0).adj)
    assert len(fig.axes) >= 4
