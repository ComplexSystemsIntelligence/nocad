> The relative degree r_kl of output y_k with respect to input u_l counts the integrations between them: the smallest r with c_kA^r-1b_l≠0.

Source: https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_01_relative_degree.html

# Relative degree in the network

The relative degree $r_{kl}$ of output $y_k$ with respect to input $u_l$ counts the integrations between them: the smallest $r$ with $\mathbf{c}_k\mathbf{A}^{r-1}\mathbf{b}_l\neq0$. In the network it is (generically) the shortest path from the driver node to the sensor node plus one. With disturbances acting on every state, the *relative order* of a configuration is the largest network distance of a state from its nearest driver (to its nearest sensor). The cost of the NOCAD papers weighs this worst case against the mean: $\beta\max_i\rho_i+(1-\beta)\frac1N\sum_i\rho_i$.

## Relative degrees of the NOCAD example

```Python
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.datasets import [load_nocad_example](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_nocad_example.html#nocad.datasets.load_nocad_example)
from nocad.placement import [configuration_cost](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.configuration_cost.html#nocad.placement.configuration_cost)

adj = [load_nocad_example](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_nocad_example.html#nocad.datasets.load_nocad_example)().adj
design = nocad.InputOutputDesign().fit(adj)
# [snippet:reldeg]
R = nocad.relative_degree_matrix(adj, design.driver_nodes_, design.sensor_nodes_)
print("classical relative degrees (rows: sensors, columns: drivers):\n", R)
print("relative order of the configuration:", nocad.relative_degree(adj, design.driver_nodes_, design.sensor_nodes_))
for drivers in ([7], [3, 7]):
    cost, mx, mean = [configuration_cost](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.configuration_cost.html#nocad.placement.configuration_cost)(adj, drivers, kind="drivers", beta=0.5)
    print(f"drivers {[np.add](https://numpy.org/doc/stable/reference/generated/numpy.add.html#numpy.add)(drivers, 1)}: cost {cost:.4f}, max {mx:.0f}, mean {mean:.4f}")
# [/snippet:reldeg]

```

```
classical relative degrees (rows: sensors, columns: drivers):
 [[5.]
 [4.]]
relative order of the configuration: 4.0
drivers [8]: cost 3.2222, max 4, mean 2.4444
drivers [4 8]: cost 1.5556, max 2, mean 1.1111

```

## Numerical check: the first non-zero Markov parameter

For a random realization of the pattern the relative degree is the first $r$ for which $\\mathbf{c}\\mathbf{A}^{r-1}\\mathbf{b}$ is non-zero; it matches the network distance plus one.

```Python
from nocad.structural import [random_realization](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.structural.random_realization.html#nocad.structural.random_realization)

A = [random_realization](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.structural.random_realization.html#nocad.structural.random_realization)(nocad.adjacency_to_state_matrix(adj), 0).toarray()
b = [np.zeros](https://numpy.org/doc/stable/reference/generated/numpy.zeros.html#numpy.zeros)(9)
b[7] = 1
dist = nocad.geodesic_distances(adj)[7]
r_num = 
for s in range(9):
    c = [np.zeros](https://numpy.org/doc/stable/reference/generated/numpy.zeros.html#numpy.zeros)(9)
    c[s] = 1
    r = next((k for k in range(1, 12) if abs(c @ [np.linalg.matrix_power](https://numpy.org/doc/stable/reference/generated/numpy.linalg.matrix_power.html#numpy.linalg.matrix_power)(A, k - 1) @ b) > 1e-12), [np.inf](https://numpy.org/doc/stable/reference/constants.html#numpy.inf))
    r_num.append(r)
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.0, 3.2))
ax.bar([np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(9) - 0.18, dist + 1, width=0.36, color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[0], label="network distance + 1")
ax.bar([np.arange](https://numpy.org/doc/stable/reference/generated/numpy.arange.html#numpy.arange)(9) + 0.18, r_num, width=0.36, color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[2], label=r"first $r$ with $cA^{r-1}b\neq0$")
ax.set_xticks(range(9))
ax.set_xticklabels([f"x{i + 1}" for i in range(9)])
ax.set_ylabel("relative degree")
ax.set_title("input at $x_8$, output at each state", fontsize=10)
ax.legend(frameon=False, fontsize=8)
ax.grid(True, axis="y", color="0.9")
fig.tight_layout()

```

![input at $x_8$, output at each state](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_01_relative_degree_001.png)

## Parameter study: the weight beta

All configurations of two drivers that contain $x_8$ (needed for controllability), ranked by the cost for three values of $\\beta$: the worst case dominates for $\\beta=1$, the mean for $\\beta=0$.

```Python
cands = [k for k in range(9) if k != 7]
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.4, 3.3))
for j, beta in enumerate((0.0, 0.5, 1.0)):
    costs = [[configuration_cost](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.configuration_cost.html#nocad.placement.configuration_cost)(adj, [7, k], "drivers", beta)[0] for k in cands]
    ax.plot(range(len(cands)), costs, marker="osD"[j], ms=4, color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[j], label=f"beta = {beta}")
ax.set_xticks(range(len(cands)))
ax.set_xticklabels([f"x{k + 1}" for k in cands])
ax.set_xlabel("second driver node (first: $x_8$)")
ax.set_ylabel("cost")
ax.set_title("cost of two-driver configurations", fontsize=10)
ax.legend(frameon=False, fontsize=8)
ax.grid(True, color="0.9")
fig.tight_layout()

```

![cost of two-driver configurations](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_01_relative_degree_002.png)

**Take-away.** The network distance is the relative degree in disguise; a cost that mixes its worst case and its mean ranks the candidate configurations; for the NOCAD example a second driver at $x_4$ or $x_5$ is best whatever the weight.

**Total running time of the script:** (0 minutes 0.199 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
