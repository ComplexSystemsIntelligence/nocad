> The second module of NOCAD computes about fifty measures of a system from its state-space matrices: network-level values (size, density, diameter, degree centralization, assortativity, relative degree, the share of self-loops and…

Source: https://complexsystemsintelligence.github.io/nocad/auto_examples/05_measures/plot_01_network_measures.html

# System characterisation: network and node measures

The second module of NOCAD computes about fifty measures of a system from its state-space matrices: network-level values (size, density, diameter, degree centralization, assortativity, relative degree, the share of self-loops and of symmetric edges), node centralities (degrees, closeness, betweenness, PageRank, control and observe centrality) and the clustering and similarity measures of the drivers, sensors and edges. [`nocad.measures.measures_tables()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.measures_tables.html#nocad.measures.measures_tables) returns them as pandas tables. For the nine-state example of the NOCAD manual the density, diameter, degree variance, Freeman centralization and share of symmetric edges agree with the values printed in the manual.

## The measures of the NOCAD example

```Python
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.datasets import [load_nocad_example](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_nocad_example.html#nocad.datasets.load_nocad_example)
from nocad.measures import [measures_tables](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.measures_tables.html#nocad.measures.measures_tables)

adj = [load_nocad_example](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_nocad_example.html#nocad.datasets.load_nocad_example)().adj
# [snippet:tables]
A, B, C, D = nocad.generate_matrices(adj)
tables = [measures_tables](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.measures_tables.html#nocad.measures.measures_tables)(A, B, C, D)
print(tables.system)
print(tables.nodes[["degree", "closeness", "betweenness", "pagerank", "control", "observe"]].round(3))
# [/snippet:tables]

```

```
                    value
controllable         True
observable           True
num_nodes               9
num_edges              15
density          0.185185
diameter              4.0
degree_freeman   0.428571
degree_variance  2.666667
degree_relative       4.0
r_in_in         -0.363766
r_in_out        -0.332531
r_out_out         0.28339
r_out_in         0.201945
percent_loops         0.0
percent_sym          40.0
    degree  closeness  betweenness  pagerank  control  observe
x1       3      0.513          1.0    25.420        0        7
x2       5      0.700          9.0    26.463        0        0
x3       2      0.488          0.0    13.740        0        0
x4       6      0.894          9.0     6.075        0        0
x5       4      0.744          0.0     3.784        0        0
x6       4      0.719          7.0     5.904        0        0
x7       4      0.525          4.0     7.366        0        0
x8       1      0.364          0.0     2.493        9        0
x9       1      0.312          0.0     8.754        0        6

```

## Node centralities side by side

```Python
cols = ["degree_scott", "closeness", "betweenness", "pagerank"]
vals = tables.nodes[cols].to_numpy(float)
vals = vals / [np.where](https://numpy.org/doc/stable/reference/generated/numpy.where.html#numpy.where)(vals.max(axis=0) > 0, vals.max(axis=0), 1)
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(6.4, 3.3))
x = [np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(len(tables.nodes))
for k, c in enumerate(cols):
    ax.bar(x + (k - 1.5) * 0.2, vals[:, k], width=0.2, color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[k], label=c.replace("_", " "))
ax.set_xticks(x)
ax.set_xticklabels(tables.nodes.index)
ax.set_ylabel("value / maximum")
ax.set_title("node centralities of the NOCAD example (normalized)", fontsize=10)
ax.legend(frameon=False, fontsize=7, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.12))
ax.grid(True, axis="y", color="0.9")
fig.tight_layout()

```

![node centralities of the NOCAD example (normalized)](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_01_network_measures_001.png)

## Parameter study: measures of growing random networks

Density, diameter and degree centralization of Erdős–Rényi networks with N = 100 against the mean degree: the diameter peaks where the giant component forms.

```Python
from nocad.datasets import [make_random_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_random_network.html#nocad.datasets.make_random_network)
from nocad.distances import [diameter](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.diameter.html#nocad.distances.diameter)
from nocad.measures import [degree_freeman](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree_freeman.html#nocad.measures.degree_freeman), [density](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.density.html#nocad.measures.density)

degrees = [np.linspace](https://numpy.org/doc/stable/reference/generated/numpy.linspace.html#numpy.linspace)(0.5, 6, 12)
rows = {"density x 10": , "diameter / 10": , "Freeman centralization": }
for k in degrees:
    v = {key:  for key in rows}
    for s in range(3):
        a = [make_random_network](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_random_network.html#nocad.datasets.make_random_network)(100, k, random_state=s).adj
        v["density x 10"].append(10 * [density](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.density.html#nocad.measures.density)(a))
        v["diameter / 10"].append([diameter](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.diameter.html#nocad.distances.diameter)(a) / 10)
        v["Freeman centralization"].append([degree_freeman](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree_freeman.html#nocad.measures.degree_freeman)(a))
    for key in rows:
        rows[key].append([np.mean](https://numpy.org/doc/stable/reference/generated/numpy.mean.html#numpy.mean)(v[key]))
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.2, 3.4))
for k, (name, y) in enumerate(rows.items()):
    ax.plot(degrees, y, marker="osD"[k], ms=4, color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[k], label=name)
ax.set_xlabel(r"mean degree $\langle k\rangle$")
ax.set_title("network measures of random networks (N = 100)", fontsize=10)
ax.grid(True, color="0.9")
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()

```

![network measures of random networks (N = 100)](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_01_network_measures_002.png)

**Take-away.** One call gives the measures that the NOCAD papers use to relate the structure of a network to the effort of controlling and observing it, in tables that are easy to compare across systems.

**Total running time of the script:** (0 minutes 0.321 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
