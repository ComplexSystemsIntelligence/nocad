> Between two connected state variables x_i→ x_j the block left[beginsmallmatrixa_ii&a_ija_ji&a_jjendsmallmatrixright] can take seven essentially different patterns (Leitold, Vathy-Fogarassy and Abonyi 2017): the bare edge (a), a…

Source: https://complexsystemsintelligence.github.io/nocad/auto_examples/04_connection_types/plot_01_connection_types.html

# The seven connection types

Between two connected state variables $x_i\to x_j$ the block $\left[\begin{smallmatrix}a_{ii}&a_{ij}\\a_{ji}&a_{jj}\end{smallmatrix}\right]$ can take seven essentially different patterns (Leitold, Vathy-Fogarassy and Abonyi 2017): the bare edge (a), a self-loop on the source (b) or on the target (c) or on both (d), an interaction (e), and the interaction with one (f) or two (g) self-loops. Self-loops stand for capacities (accumulation, the dependence of a flow on the level it drains), symmetric pairs for flows driven by differences. Turning every edge of a network into one type changes its driver and sensor nodes.

## The patterns

```Python
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.connection import CONNECTION_TYPES, [connection_type_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.connection.connection_type_study.html#nocad.connection.connection_type_study)
from nocad.datasets import [load_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_network.html#nocad.datasets.load_network), [make_random_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_random_network.html#nocad.datasets.make_random_network)
from nocad.plotting import [draw_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.draw_network.html#nocad.plotting.draw_network)

pos = [np.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html#numpy.array)([[-0.5, 0.0], [0.5, 0.0]])
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 7, figsize=(11.0, 1.9))
for ax, (kind, (ls, lt, rev)) in zip(axes, CONNECTION_TYPES.items(), strict=True):
    M = [np.zeros](https://numpy.org/doc/stable/reference/generated/numpy.zeros.html#numpy.zeros)((2, 2))
    M[0, 1] = 1
    M[0, 0], M[1, 1], M[1, 0] = ls, lt, rev
    [draw_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.draw_network.html#nocad.plotting.draw_network)(M, pos, ax=ax, node_size=380, font_size=9, labels=["xi", "xj"], draw_loops="arc", io_stubs=False,
                 stub_length=0.05)
    ax.set_ylim(-0.45, 0.6)
    ax.set_title(f"type {kind}", fontsize=9)
fig.tight_layout()

```

![type a, type b, type c, type d, type e, type f, type g](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_01_connection_types_001.png)

## The effect on a sparse network

The shares below use the exact minimum of dedicated inputs; path finding gives the same counts except for the self-loop types, where its greedy choices cost extra driver nodes (printed for comparison). [snippet:types]

```Python
nets = {"random (N=100)": [make_random_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_random_network.html#nocad.datasets.make_random_network)(100, 1.5, random_state=0).adj,
        "dolphins": [load_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_network.html#nocad.datasets.load_network)("dolphins").adj,
        "s208 circuit": [load_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_network.html#nocad.datasets.load_network)("s208").adj}
table = [connection_type_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.connection.connection_type_study.html#nocad.connection.connection_type_study)(nets, method="minimum")
print(table.pivot(index="type", columns="network", values="driver_share").round(3))
# [/snippet:types]
pf = [connection_type_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.connection.connection_type_study.html#nocad.connection.connection_type_study)(nets, method="path_finding")
print("path finding:")
print(pf.pivot(index="type", columns="network", values="driver_share").round(3))
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(9.0, 3.3), sharey=True)
for ax, col, word in zip(axes, ("driver_share", "sensor_share"), ("driver", "sensor"), strict=True):
    piv = table.pivot(index="type", columns="network", values=col)
    x = [np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(len(piv.index))
    for k, net in enumerate(piv.columns):
        ax.bar(x + (k - 1) * 0.27, piv[net], width=0.27, color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[k], label=net)
    ax.set_xticks(x)
    ax.set_xticklabels(piv.index)
    ax.set_xlabel("connection type applied to every edge")
    ax.set_title(f"share of {word} nodes", fontsize=10)
    ax.grid(True, axis="y", color="0.9")
axes[0].set_ylabel("share of the states")
axes[1].legend(frameon=False, fontsize=8)
fig.tight_layout()

```

![share of driver nodes, share of sensor nodes](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_01_connection_types_002.png)

```
network  dolphins  random (N=100)  s208 circuit
type
a           0.306            0.29         0.238
b           0.258            0.21         0.082
c           0.242            0.21         0.082
d           0.242            0.21         0.082
e           0.032            0.07         0.008
f           0.016            0.07         0.008
g           0.016            0.07         0.008
path finding:
network  dolphins  random (N=100)  s208 circuit
type
a           0.306            0.29         0.238
b           0.323            0.30         0.090
c           0.242            0.21         0.082
d           0.242            0.21         0.082
e           0.032            0.07         0.008
f           0.016            0.07         0.008
g           0.016            0.07         0.008

```

**Take-away.** Self-loops (types b–d) remove a part of the dilations and with them many driver and sensor nodes; the interaction types (e–g) leave little more than one input and one output per weakly connected component. When many self-looped sources compete for the same unmatched nodes, the greedy choices of path finding cost extra inputs, which the exact minimum avoids.

**Total running time of the script:** (0 minutes 0.770 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
