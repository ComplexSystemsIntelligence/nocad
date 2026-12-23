> A configuration is robust if the system stays structurally controllable (observable) when a state variable fails.

Source: https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_04_robustness.html

# Robustness of input and output configurations

A configuration is robust if the system stays structurally controllable (observable) when a state variable fails. `nocad.node_removal_robustness()` removes every state in turn, with its edges and its input or output, and tests Lin’s conditions on what is left; the states whose loss destroys controllability are the *critical nodes*. Minimal designs are fragile; additional drivers buy robustness.

## The NOCAD example

```Python
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.datasets import [load_nocad_example](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_nocad_example.html#nocad.datasets.load_nocad_example), [make_hen_case_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_hen_case_study.html#nocad.datasets.make_hen_case_study)
from nocad.plotting import [default_layout](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.default_layout.html#nocad.plotting.default_layout)
from nocad.viz import [plot_robustness_map](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_robustness_map.html#nocad.viz.plot_robustness_map)

adj = [load_nocad_example](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_nocad_example.html#nocad.datasets.load_nocad_example)().adj
pos = [default_layout](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.default_layout.html#nocad.plotting.default_layout)(adj)
# [snippet:robust]
for drivers in ([7], [3, 7]):
    r = nocad.node_removal_robustness(adj, drivers=drivers)
    print(f"drivers {[np.add](https://numpy.org/doc/stable/reference/generated/numpy.add.html#numpy.add)(drivers, 1)}: robustness {r.control_robustness:.3f}, critical {r.control_critical + 1}")
# [/snippet:robust]
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(10.0, 3.8))
for ax, drivers in zip(axes, ([7], [3, 7]), strict=True):
    r = nocad.node_removal_robustness(adj, drivers=drivers)
    [plot_robustness_map](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_robustness_map.html#nocad.viz.plot_robustness_map)(adj, r, pos=pos, ax=ax, drivers=drivers, legend=ax is axes[1],
                        title=f"drivers {', '.join(f'x{d + 1}' for d in drivers)}: "
                              f"{r.control_robustness:.0%} of the removals tolerated")
fig.tight_layout()

```

![drivers x8: 33% of the removals tolerated, drivers x4, x8: 56% of the removals tolerated](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_04_robustness_001.png)

```
drivers [8]: robustness 0.333, critical [1 2 4 6 7 8]
drivers [4 8]: robustness 0.556, critical [2 4 7 8]

```

## Parameter study: more drivers, more robustness

Drivers added to the heat exchanger network by GDFCMSA reduce the relative order; the share of tolerated node removals grows with them.

```Python
hen = [make_hen_case_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_hen_case_study.html#nocad.datasets.make_hen_case_study)()
ks = range(0, 9)
rob, order = , 
for k in ks:
    if k == 0:
        nodes = nocad.driver_nodes(hen.adj)
    else:
        nodes = [nocad.placement.Placement](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement)(kind="drivers", method="gdfcmsa", n_add=k, n_iter=250, n_runs=3,
                                          random_state=0).fit(hen.adj).nodes_
    rob.append(nocad.node_removal_robustness(hen.adj, drivers=nodes).control_robustness)
    order.append(nocad.control_depth(hen.adj, nodes).max())
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.2, 3.4))
ax.plot(list(ks), rob, marker="o", color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[2], label="robustness")
ax.set_xlabel("additional drivers $K^+$")
ax.set_ylabel("tolerated node removals", color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[2])
ax2 = ax.twinx()
ax2.plot(list(ks), order, marker="s", color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[0], label="max control depth")
ax2.set_ylabel("maximal control depth", color=[nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[0])
ax.set_title("heat exchanger network: robustness and depth", fontsize=10)
ax.grid(True, color="0.9")
fig.tight_layout()

```

![heat exchanger network: robustness and depth](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_04_robustness_002.png)

**Take-away.** A minimal design depends on every link of its stems; extra drivers placed for a small relative order also make the configuration tolerate failures.

**Total running time of the script:** (0 minutes 0.682 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
