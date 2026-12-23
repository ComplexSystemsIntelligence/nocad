> Three structural heuristics add driver or sensor nodes until every state is within a required distance r_max: grassroot set covering covers the network with the r_max-step reach of the selected nodes, retrofit set covering keeps…

Source: https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_02_heuristics.html

# Set covering and centrality-based placement

Three structural heuristics add driver or sensor nodes until every state is within a required distance $r_{\max}$: *grassroot* set covering covers the network with the $r_{\max}$-step reach of the selected nodes, *retrofit* set covering keeps the nodes of the matching-based design and covers the rest, and the *centrality-based retrofit* adds, in every region that violates the bound, the node with the largest product of betweenness and closeness. Grassroot set covering may lose controllability, because it ignores the matching.

## Three heuristics on the heat exchanger network

```Python
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.datasets import [make_hen_case_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_hen_case_study.html#nocad.datasets.make_hen_case_study)
from nocad.placement import [Placement](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement)
from nocad.plotting import [default_layout](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.default_layout.html#nocad.plotting.default_layout)
from nocad.viz import [plot_depth_map](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_depth_map.html#nocad.viz.plot_depth_map)

hen = [make_hen_case_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_hen_case_study.html#nocad.datasets.make_hen_case_study)()
pos = [default_layout](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.default_layout.html#nocad.plotting.default_layout)(hen.adj)
# [snippet:heuristics]
results = {}
for method in ("set_cover", "retrofit", "centrality"):
    p = [Placement](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement)(kind="sensors", method=method, r_max=2).fit(hen.adj)
    results[method] = p
    print(f"{method:10s} sensors={len(p.nodes_):2d} added={p.n_added_:2d} max={p.max_order_:.0f} "
          f"mean={p.mean_order_:.2f} cost={p.cost_:.3f}")
# [/snippet:heuristics]
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 3, figsize=(13.0, 3.9))
for ax, (name, p) in zip(axes, results.items(), strict=True):
    [plot_depth_map](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_depth_map.html#nocad.viz.plot_depth_map)(hen.adj, p.nodes_, "observation", pos=pos, ax=ax, labels=hen.labels, node_size=210,
                   title=f"{name.replace('_', ' ')}: {len(p.nodes_)} sensors")
fig.tight_layout()

```

![set cover: 7 sensors, retrofit: 7 sensors, centrality: 8 sensors](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_02_heuristics_001.png)

```
set_cover  sensors= 7 added= 4 max=2 mean=0.95 cost=1.477
retrofit   sensors= 7 added= 4 max=2 mean=1.00 cost=1.500
centrality sensors= 8 added= 5 max=2 mean=0.86 cost=1.432

```

## Parameter study: the bound r_max

The number of sensors each heuristic needs for bounds from 0 (every state measured) to 6; a hollow marker would show a configuration that is not observable. On this network every configuration stays observable.

```Python
bounds = range(0, 7)
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.2, 3.4))
for k, method in enumerate(("set_cover", "retrofit", "centrality")):
    counts, ok = , 
    for r in bounds:
        p = [Placement](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement)(kind="sensors", method=method, r_max=r).fit(hen.adj)
        counts.append(len(p.nodes_))
        C = [np.zeros](https://numpy.org/doc/stable/reference/generated/numpy.zeros.html#numpy.zeros)((len(p.nodes_), 22))
        C[range(len(p.nodes_)), p.nodes_] = 1
        ok.append(nocad.is_observable(nocad.adjacency_to_state_matrix(hen.adj), C))
    col = [nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[k]
    ax.plot(list(bounds), counts, color=col, lw=1.4, label=method.replace("_", " "))
    for r, c, o in zip(bounds, counts, ok, strict=True):
        ax.scatter(r, c, s=26, color=col if o else "white", edgecolors=col, zorder=3)
ax.set_xlabel(r"required relative order $r_{\max}$")
ax.set_ylabel("number of sensors")
ax.set_title("sensors needed by the heuristics (HEN)", fontsize=10)
ax.grid(True, color="0.9")
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()

```

![sensors needed by the heuristics (HEN)](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_02_heuristics_002.png)

## Grassroot set covering ignores the matching

A star $x_1\to\{x_2,x_3,x_4\}$ shows what can go wrong: one driver at $x_1$ reaches every state in one step, but two of the leaves stay unmatched, so set covering returns an uncontrollable configuration, retrofit a controllable one.

```Python
star = [np.zeros](https://numpy.org/doc/stable/reference/generated/numpy.zeros.html#numpy.zeros)((4, 4))
star[0, 1:] = 1
for method in ("set_cover", "retrofit"):
    p = [Placement](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement)(kind="drivers", method=method, r_max=1).fit(star)
    B = [np.zeros](https://numpy.org/doc/stable/reference/generated/numpy.zeros.html#numpy.zeros)((4, len(p.nodes_)))
    B[p.nodes_, range(len(p.nodes_))] = 1
    print(f"{method:10s} drivers {[f'x{v + 1}' for v in p.nodes_]} controllable: {nocad.is_controllable(star.T, B)}")

```

```
set_cover  drivers ['x1'] controllable: False
retrofit   drivers ['x1', 'x3', 'x4'] controllable: True

```

**Take-away.** Set covering is the natural formulation of the bound on the relative order; keeping the matching-based nodes (retrofit) guarantees observability at the price of a few more sensors.

**Total running time of the script:** (0 minutes 0.984 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
