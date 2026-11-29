"""
Networks with and without system dynamics
=========================================

Leitold, Vathy-Fogarassy and Abonyi compared three sets of networks: networks used in
controllability studies whose dynamics can be interpreted (Set I), networks without
system dynamics (Set II) and the state matrices of real dynamical systems (Set III).
Self-influence and interactions are common in Set III and rare elsewhere; adding them
to Set I and II removes most driver and sensor nodes, while the counts of the real
dynamical systems hardly change, because they contain these dynamics already.
"""

# %%
# Self-loops and symmetric edges in the three sets
# ------------------------------------------------
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import nocad
from nocad.datasets import list_networks, load_network
from nocad.measures import percent_loop_sym

names = list_networks("I") + list_networks("II") + [n for n in list_networks("III")
                                                       if load_network(n).n_states <= 1100]
# [snippet:sets]
rows = []
for name in names:
    net = load_network(name)
    loops, sym = percent_loop_sym(net.adj)
    n = net.n_states
    row = {"network": name, "set": net.group, "N": n, "loops %": loops, "symmetric %": sym}
    for kind in ("a", "d", "e", "g"):
        G = nocad.apply_connection_type(net.adj, kind)
        row[f"drivers {kind}"] = nocad.n_driver_nodes(G, "minimum") / n
        row[f"sensors {kind}"] = nocad.sensor_nodes(G, "minimum").size / n
    rows.append(row)
table = pd.DataFrame(rows)
# [/snippet:sets]
print(table.groupby("set")[["loops %", "symmetric %", "drivers a", "drivers g", "sensors a", "sensors g"]]
      .median().round(3))

fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3), sharey=True)
for ax, col in zip(axes, ("loops %", "symmetric %"), strict=True):
    data = [table.loc[table.set == g, col] for g in ("I", "II", "III")]
    ax.boxplot(data, tick_labels=["Set I", "Set II", "Set III"], widths=0.5,
               medianprops={"color": nocad.plotting.PALETTE[1]})
    for k, d in enumerate(data, start=1):
        ax.scatter(np.full(len(d), k) + np.linspace(-0.12, 0.12, len(d)), d, s=12,
                   color=nocad.plotting.PALETTE[0], zorder=3)
    ax.set_title({"loops %": "self-loops (% of nodes)", "symmetric %": "symmetric edges (% of edges)"}[col],
                 fontsize=10)
    ax.grid(True, axis="y", color="0.9")
fig.tight_layout()

# %%
# Driver and sensor shares by connection type
# -------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.3), sharey=True)
for ax, word in zip(axes, ("drivers", "sensors"), strict=True):
    x = np.arange(4)
    for k, g in enumerate(("I", "II", "III")):
        sub = table[table.set == g]
        means = [sub[f"{word} {t}"].mean() for t in ("a", "d", "e", "g")]
        ax.bar(x + (k - 1) * 0.27, means, width=0.27, color=nocad.plotting.PALETTE[k], label=f"Set {g}")
    ax.set_xticks(x)
    ax.set_xticklabels(["original (a)", "loops (d)", "pairs (e)", "both (g)"])
    ax.set_title(f"mean share of {word[:-1]} nodes", fontsize=10)
    ax.grid(True, axis="y", color="0.9")
axes[0].set_ylabel("share of the states")
axes[1].legend(frameon=False, fontsize=8)
fig.tight_layout()

# %%
# **Take-away.** Real dynamical systems already contain self-influence and
# interactions, so their driver and sensor counts do not move; networks without these
# dynamics overestimate the number of inputs and outputs a dynamical system would need.
