> Expected number of outgoing (and incoming) edges per node. Erdős–Rényi graph, or a static-model scale-free graph with in- and out-degree exponent exponent (Goh et al. 2001 weights w_ipropto i^-1/(γ-1)).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_random_network.html

# nocad.datasets.make_random_network

nocad.datasets.make_random_network(*n_states=50*, *mean_degree=2.0*, *kind='erdos_renyi'*, *exponent=2.5*, *self_loops=0.0*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/datasets.html#make_random_network)

Random directed network.

Parameters:

**n_states**[`int`](https://docs.python.org/3/builtins/functions.html#int)

**mean_degree**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Expected number of outgoing (and incoming) edges per node.

**kind**{“erdos_renyi”, “scale_free”}

Erdős–Rényi graph, or a static-model scale-free graph with in- and out-degree exponent `exponent` (Goh et al. 2001 weights $w_i\propto i^{-1/(\gamma-1)}$).

**self_loops**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Probability of a self-loop on every node.

Examples

```
>>> make_random_network(20, 2.0, random_state=0).adj.shape
(20, 20)

```

## Examples using `nocad.datasets.make_random_network`

!

[Maximum matching and the minimum number of driver nodes](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_02_maximum_matching.html)

Maximum matching and the minimum number of driver nodes

!

[Source components: signal sharing, path finding and the exact minimum](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_03_path_finding_signal_sharing.html)

Source components: signal sharing, path finding and the exact minimum

!

[The SCC hierarchy: where inputs and outputs must go](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_01_scc_hierarchy.html)

The SCC hierarchy: where inputs and outputs must go

!

[The bipartite view: matchings, dilations and edge classes](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_02_bipartite_view.html)

The bipartite view: matchings, dilations and edge classes

!

[An operability dashboard](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_07_dashboard.html)

An operability dashboard

!

[Node roles across all maximum matchings](https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_01_node_roles.html)

Node roles across all maximum matchings

!

[Control profiles of real and model networks](https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_02_control_profiles.html)

Control profiles of real and model networks

!

[Driver and sensor types of a design](https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_03_driver_types.html)

Driver and sensor types of a design

!

[The seven connection types](https://complexsystemsintelligence.github.io/nocad/auto_examples/04_connection_types/plot_01_connection_types.html)

The seven connection types

!

[System characterisation: network and node measures](https://complexsystemsintelligence.github.io/nocad/auto_examples/05_measures/plot_01_network_measures.html)

System characterisation: network and node measures

!

[Control centrality](https://complexsystemsintelligence.github.io/nocad/auto_examples/05_measures/plot_02_control_centrality.html)

Control centrality
