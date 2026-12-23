> Place additional driver or sensor nodes to bound the relative order. Required bound on the relative order (network distance). Needed by the set covering and centrality methods; the annealing methods add nodes until it holds.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html

# nocad.placement.Placement

classnocad.placement.Placement(*kind='sensors'*, *method='gdfcmsa'*, *r_max=None*, *n_add=None*, *beta=0.5*, *n_iter=500*, *n_runs=10*, *base='path_finding'*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/placement.html#Placement)

Bases: `BaseEstimator`

Place additional driver or sensor nodes to bound the relative order.

Parameters:

**kind**{“sensors”, “drivers”}, default=”sensors”

**method**{“set_cover”, “retrofit”, “centrality”, “mclasa”, “gdfcmsa”}, default=”gdfcmsa”

**r_max**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Required bound on the relative order (network distance). Needed by the set covering and centrality methods; the annealing methods add nodes until it holds.

**n_add**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Number of nodes added by the annealing methods when `r_max` is None.

**beta**[`float`](https://docs.python.org/3/builtins/functions.html#float), default=0.5

Weight of the worst case in the cost.

**n_iter, n_runs**[`int`](https://docs.python.org/3/builtins/functions.html#int), default=500, 10

Annealing iterations and independent runs.

**base**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), default=”path_finding”

Method of the initial (fixed) configuration, see `nocad.driver_nodes()`.

**random_state**[`int`](https://docs.python.org/3/builtins/functions.html#int), `Generator` or [`None`](https://docs.python.org/3/builtins/constants.html#None)

Attributes:

**base_nodes_**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Matching-based configuration that ensures controllability (observability).

**nodes_**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Final configuration.

**n_added_**[`int`](https://docs.python.org/3/builtins/functions.html#int)

**cost_, max_order_, mean_order_**[`float`](https://docs.python.org/3/builtins/functions.html#float)

**depth_**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (N,)

Control (observation) depth of every state for the final configuration.

**history_**[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

Annealing methods: best result for every number of added nodes.

Examples

```
>>> from nocad.datasets import load_nocad_example
>>> p = Placement(kind="drivers", method="retrofit", r_max=2).fit(load_nocad_example().adj)
>>> p.base_nodes_, p.nodes_, p.max_order_
(array([7]), array([3, 7]), 2.0)

```

## Examples using `nocad.placement.Placement`

!

[Control and observation depth maps](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_05_depth_maps.html)

Control and observation depth maps

!

[The operability plane](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_06_operability_plane.html)

The operability plane

!

[Robustness of input and output configurations](https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_04_robustness.html)

Robustness of input and output configurations

!

[Set covering and centrality-based placement](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_02_heuristics.html)

Set covering and centrality-based placement

!

[Simulated annealing: mCLASA and GDFCMSA](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_03_annealing.html)

Simulated annealing: mCLASA and GDFCMSA

!

[Heat exchanger networks](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_01_heat_exchanger_network.html)

Heat exchanger networks
