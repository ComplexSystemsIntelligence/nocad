> Placing K^+ additional sensors to minimize the cost is a medoid problem on the network (every state belongs to its nearest sensor).

Source: https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_03_annealing.html

# Simulated annealing: mCLASA and GDFCMSA

Placing $K^+$ additional sensors to minimize the cost is a medoid problem on the network (every state belongs to its nearest sensor). Leitold, Vathy-Fogarassy and Abonyi solved it by simulated annealing: *mCLASA* replaces a random additional sensor by a random state, *GDFCMSA* draws the replacement from the fuzzy memberships of the states in the removed sensor, computed with geodesic distances and a fuzziness exponent that falls from 10 to 2 during the run. The nodes required for observability are kept fixed.

## Cost against the number of additional sensors

```Python
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.datasets import [make_hen_case_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_hen_case_study.html#nocad.datasets.make_hen_case_study)
from nocad.distances import [geodesic_distances](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.geodesic_distances.html#nocad.distances.geodesic_distances), [placement_cost](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.placement_cost.html#nocad.distances.placement_cost)
from nocad.placement import [Placement](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement), [anneal](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.anneal.html#nocad.placement.anneal)
from nocad.viz import [plot_placement_history](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_placement_history.html#nocad.viz.plot_placement_history)

hen = [make_hen_case_study](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_hen_case_study.html#nocad.datasets.make_hen_case_study)()
hist = {}
# [snippet:annealing]
for method in ("mclasa", "gdfcmsa"):
    p = [Placement](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement)(kind="sensors", method=method, r_max=0, n_iter=400, n_runs=5, random_state=0).fit(hen.adj)
    hist[method] = p.history_
    print(method, p.history_[["n_added", "cost", "max_order", "mean_order"]].round(3).to_string(index=False))
# [/snippet:annealing]
fig, axes = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(1, 2, figsize=(9.6, 3.4))
[plot_placement_history](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_placement_history.html#nocad.viz.plot_placement_history)(hist, ax=axes[0], value="cost", title="best cost of 5 runs")
[plot_placement_history](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_placement_history.html#nocad.viz.plot_placement_history)(hist, ax=axes[1], value="max_order", title="maximal relative order")
fig.tight_layout()

```

![best cost of 5 runs, maximal relative order](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_03_annealing_001.png)

```
mclasa  n_added  cost  max_order  mean_order
       0 4.318        6.0       2.636
       1 2.864        4.0       1.727
       2 2.182        3.0       1.364
       3 2.045        3.0       1.091
       4 1.455        2.0       0.909
       5 1.386        2.0       0.773
       6 1.341        2.0       0.682
       7 0.773        1.0       0.545
       8 0.750        1.0       0.500
       9 0.727        1.0       0.455
      10 0.705        1.0       0.409
      11 0.682        1.0       0.364
      12 0.659        1.0       0.318
      13 0.636        1.0       0.273
      14 0.614        1.0       0.227
      15 0.591        1.0       0.182
      16 0.568        1.0       0.136
      17 0.545        1.0       0.091
      18 0.523        1.0       0.045
      19 0.000        0.0       0.000
gdfcmsa  n_added  cost  max_order  mean_order
       0 4.318        6.0       2.636
       1 2.864        4.0       1.727
       2 2.182        3.0       1.364
       3 2.045        3.0       1.091
       4 1.455        2.0       0.909
       5 1.386        2.0       0.773
       6 1.318        2.0       0.636
       7 0.773        1.0       0.545
       8 0.750        1.0       0.500
       9 0.727        1.0       0.455
      10 0.705        1.0       0.409
      11 0.682        1.0       0.364
      12 0.659        1.0       0.318
      13 0.636        1.0       0.273
      14 0.614        1.0       0.227
      15 0.591        1.0       0.182
      16 0.568        1.0       0.136
      17 0.545        1.0       0.091
      18 0.523        1.0       0.045
      19 0.000        0.0       0.000

```

## Parameter study: iterations and convergence

Mean and spread of the final cost of 20 independent runs with $K^+=4$ against the number of iterations: the membership-guided moves of GDFCMSA reach good configurations with fewer iterations.

```Python
G = nocad.as_adjacency(hen.adj).T
D = [geodesic_distances](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.geodesic_distances.html#nocad.distances.geodesic_distances)(G)
D[~[np.isfinite](https://numpy.org/doc/stable/reference/generated/numpy.isfinite.html#numpy.isfinite)(D)] = D.shape[0]
fixed = nocad.sensor_nodes(hen.adj)
iters = [25, 50, 100, 200, 400]
rng = [np.random.default_rng](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng)(0)
fig, ax = [plt.subplots](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html#matplotlib.pyplot.subplots)(figsize=(5.2, 3.4))
for k, method in enumerate(("mclasa", "gdfcmsa")):
    mean, lo, hi = , , 
    for it in iters:
        c = [[placement_cost](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.placement_cost.html#nocad.distances.placement_cost)(D, [anneal](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.anneal.html#nocad.placement.anneal)(D, fixed, 4, method=method, n_iter=it, rng=rng)[0])[0] for _ in range(20)]
        mean.append([np.mean](https://numpy.org/doc/stable/reference/generated/numpy.mean.html#numpy.mean)(c))
        lo.append([np.percentile](https://numpy.org/doc/stable/reference/generated/numpy.percentile.html#numpy.percentile)(c, 10))
        hi.append([np.percentile](https://numpy.org/doc/stable/reference/generated/numpy.percentile.html#numpy.percentile)(c, 90))
    col = [nocad.plotting.PALETTE](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE)[k]
    ax.plot(iters, mean, marker="os"[k], color=col, label=method)
    ax.fill_between(iters, lo, hi, color=col, alpha=0.15)
ax.set_xscale("log")
ax.set_xticks(iters, [str(i) for i in iters])
ax.minorticks_off()
ax.set_xlabel("iterations per run")
ax.set_ylabel("final cost ($K^+$ = 4)")
ax.set_title("convergence of the annealing methods", fontsize=10)
ax.grid(True, color="0.9")
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()

```

![convergence of the annealing methods](https://complexsystemsintelligence.github.io/nocad/_images/sphx_glr_plot_03_annealing_002.png)

**Take-away.** Both annealing methods reduce the relative order steadily as sensors are added; guiding the moves by fuzzy memberships makes the search converge faster.

**Total running time of the script:** (0 minutes 3.073 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
