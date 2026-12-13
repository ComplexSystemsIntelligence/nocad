"""
The seven connection types
==========================

Between two connected state variables :math:`x_i\\to x_j` the block
:math:`\\left[\\begin{smallmatrix}a_{ii}&a_{ij}\\\\a_{ji}&a_{jj}\\end{smallmatrix}\\right]`
can take seven essentially different patterns (Leitold, Vathy-Fogarassy and Abonyi
2017): the bare edge (a), a self-loop on the source (b) or on the target (c) or on both
(d), an interaction (e), and the interaction with one (f) or two (g) self-loops.
Self-loops stand for capacities (accumulation, the dependence of a flow on the level
it drains), symmetric pairs for flows driven by differences. Turning every edge of a
network into one type changes its driver and sensor nodes.
"""

# %%
# The patterns
# ------------
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.connection import CONNECTION_TYPES, connection_type_study
from nocad.datasets import load_network, make_random_network
from nocad.plotting import draw_network

pos = np.array([[-0.5, 0.0], [0.5, 0.0]])
fig, axes = plt.subplots(1, 7, figsize=(11.0, 1.9))
for ax, (kind, (ls, lt, rev)) in zip(axes, CONNECTION_TYPES.items(), strict=True):
    M = np.zeros((2, 2))
    M[0, 1] = 1
    M[0, 0], M[1, 1], M[1, 0] = ls, lt, rev
    draw_network(M, pos, ax=ax, node_size=380, font_size=9, labels=["xi", "xj"], draw_loops="arc", io_stubs=False,
                 stub_length=0.05)
    ax.set_ylim(-0.45, 0.6)
    ax.set_title(f"type {kind}", fontsize=9)
fig.tight_layout()

# %%
# The effect on a sparse network
# ------------------------------
# The shares below use the exact minimum of dedicated inputs; path finding gives the
# same counts except for the self-loop types, where its greedy choices cost extra
# driver nodes (printed for comparison).
# [snippet:types]
nets = {"random (N=100)": make_random_network(100, 1.5, random_state=0).adj,
        "dolphins": load_network("dolphins").adj,
        "s208 circuit": load_network("s208").adj}
table = connection_type_study(nets, method="minimum")
print(table.pivot(index="type", columns="network", values="driver_share").round(3))
# [/snippet:types]
pf = connection_type_study(nets, method="path_finding")
print("path finding:")
print(pf.pivot(index="type", columns="network", values="driver_share").round(3))
fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3), sharey=True)
for ax, col, word in zip(axes, ("driver_share", "sensor_share"), ("driver", "sensor"), strict=True):
    piv = table.pivot(index="type", columns="network", values=col)
    x = np.arange(len(piv.index))
    for k, net in enumerate(piv.columns):
        ax.bar(x + (k - 1) * 0.27, piv[net], width=0.27, color=nocad.plotting.PALETTE[k], label=net)
    ax.set_xticks(x)
    ax.set_xticklabels(piv.index)
    ax.set_xlabel("connection type applied to every edge")
    ax.set_title(f"share of {word} nodes", fontsize=10)
    ax.grid(True, axis="y", color="0.9")
axes[0].set_ylabel("share of the states")
axes[1].legend(frameon=False, fontsize=8)
fig.tight_layout()

# %%
# **Take-away.** Self-loops (types b--d) remove a part of the dilations and with them
# many driver and sensor nodes; the interaction types (e--g) leave little more than one
# input and one output per weakly connected component. When many self-looped sources
# compete for the same unmatched nodes, the greedy choices of path finding cost extra
# inputs, which the exact minimum avoids.
