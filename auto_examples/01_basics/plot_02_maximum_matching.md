> A matching is a set of edges without common start or end nodes; a node is matched when a matching edge ends in it.

Source: https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_02_maximum_matching.html

# Maximum matching and the minimum number of driver nodes

A matching is a set of edges without common start or end nodes; a node is matched when a matching edge ends in it. Liu, Slotine and Barabási proved that the unmatched nodes of a *maximum* matching form a minimum set of driver nodes (the minimum input theorem). The four-node network of the NOCAD manual, a three-cycle with a tail, has several maximum matchings: the number of driver nodes is fixed, their positions are not. On random networks the share of driver nodes falls with the mean degree, the classical result of network controllability.

## One matching, two pictures

```Python
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.datasets import [load_four_node_example](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_four_node_example.html#nocad.datasets.load_four_node_example), [make_random_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_random_network.html#nocad.datasets.make_random_network)
from nocad.plotting import [draw_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.draw_network.html#nocad.plotting.draw_network)
from nocad.viz import [plot_bipartite_matching](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_bipartite_matching.html#nocad.viz.plot_bipartite_matching)

# [snippet:matching]
adj = [load_four_node_example](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_four_node_example.html#nocad.datasets.load_four_node_example)().adj
m = nocad.maximum_matching(adj)
print("size of the matching:", m.size)
print("matched edges (start, end):", (m.edges + 1).tolist())
print("unmatched (driver) nodes:", m.unmatched + 1)
# [/snippet:matching]

pos = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)([[-0.55, 0.65], [0.55, 0.65], [0.0, -0.25], [0.0, -1.1]])
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(7.2, 3.4), gridspec_kw={"width_ratios": [1.1, 1]})
hl = {(int(a), int(b)): {"color": [nocad.plotting.ROLE_COLORS](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.ROLE_COLORS.html#nocad.plotting.ROLE_COLORS)["matched"], "lw": 2.6} for a, b in m.edges}
[draw_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.draw_network.html#nocad.plotting.draw_network)(adj, pos, ax=axes[0], highlight=hl, drivers=m.unmatched, node_size=420, font_size=9)
axes[0].set_title("directed network: matched edges green", fontsize=9)
[plot_bipartite_matching](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_bipartite_matching.html#nocad.viz.plot_bipartite_matching)(adj, m, ax=axes[1], title="bipartite representation")
fig.tight_layout()

```

![directed network: matched edges green, bipartite representation](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_02_maximum_matching_001.png)

```
size of the matching: 3
matched edges (start, end): [[3, 1], [1, 2], [2, 3]]
unmatched (driver) nodes: [4]

```

## All maximum matchings

The small network has two maximum matchings. Each leaves exactly one node unmatched, but a different one: $x_4$ when the cycle is matched by itself and the tail is left over, $x_1$ when the stem runs through the cycle into the tail. Nodes $x_1$ and $x_4$ are therefore *intermittent* driver nodes, $x_2$ and $x_3$ are never driver nodes (*redundant*). [snippet:enumerate]

```Python
all_m = nocad.all_maximum_matchings(adj)
for k, mm in enumerate(all_m, start=1):
    print(f"matching {k}: edges {(mm.edges + 1).tolist()}  drivers {mm.unmatched + 1}")
print("node roles:", nocad.node_roles(adj))
# [/snippet:enumerate]
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, len(all_m), figsize=(3.0 * len(all_m), 2.9))
for k, (ax, mm) in enumerate(zip([np.atleast_1d](https://numpy.org/doc/stable/reference/generated/numpy.atleast_1d.html#numpy.atleast_1d)(axes), all_m, strict=True), start=1):
    hl = {(int(a), int(b)): {"color": [nocad.plotting.ROLE_COLORS](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.ROLE_COLORS.html#nocad.plotting.ROLE_COLORS)["matched"], "lw": 2.6} for a, b in mm.edges}
    [draw_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.draw_network.html#nocad.plotting.draw_network)(adj, pos, ax=ax, highlight=hl, drivers=mm.unmatched, node_size=380, font_size=9)
    ax.set_title(f"maximum matching {k}: driver $x_{{{mm.unmatched[0] + 1}}}$", fontsize=9)
fig.tight_layout()

```

![maximum matching 1: driver $x_{4}$, maximum matching 2: driver $x_{1}$](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_02_maximum_matching_002.png)

```
matching 1: edges [[3, 1], [1, 2], [2, 3]]  drivers [4]
matching 2: edges [[1, 2], [2, 3], [3, 4]]  drivers [1]
node roles: ['intermittent' 'redundant' 'redundant' 'intermittent']

```

## Parameter study: mean degree

The share of driver nodes $n_D=N_D/N$ of Erdős–Rényi and scale-free networks with $N=300$ nodes. Sparse networks need many inputs because of their many sources, sinks and dilations; the heterogeneous scale-free networks need more than random ones of the same mean degree.

```Python
degrees = [np.linspace](https://numpy.org/doc/stable/reference/generated/numpy.linspace.html#numpy.linspace)(0.5, 8, 14)
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.2, 3.4))
for k, kind in enumerate(["erdos_renyi", "scale_free"]):
    share = 
    for kd in degrees:
        vals = [nocad.n_driver_nodes([make_random_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_random_network.html#nocad.datasets.make_random_network)(300, kd, kind=kind, random_state=s).adj, "matching") / 300
                for s in range(3)]
        share.append([np.mean](https://numpy.org/doc/stable/reference/generated/numpy.mean.html#numpy.mean)(vals))
    ax.plot(degrees, share, marker="os"[k], ms=4, lw=1.5, color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[k],
            label=kind.replace("_", "-"))
ax.set_xlabel(r"mean degree $\langle k\rangle$")
ax.set_ylabel("share of driver nodes $n_D$")
ax.set_title("driver nodes of random networks (N = 300)", fontsize=10)
ax.grid(True, color="0.9")
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()

```

![driver nodes of random networks (N = 300)](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_02_maximum_matching_003.png)

**Take-away.** Maximum matching fixes how many driver nodes are needed, not which ones; denser and more homogeneous networks are controlled by a smaller share of their nodes.

**Total running time of the script:** (0 minutes 3.718 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
