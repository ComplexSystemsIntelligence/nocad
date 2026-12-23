> name, group, n_states, n_edges, DESCR and, for celegans131, positions (131, 2) and labels. Interoperability: NetworkX, files and role annotations Control profiles of real and model networks

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_network.html

# nocad.datasets.load_network

nocad.datasets.load_network(*name*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/datasets.html#load_network)

Load a bundled network.

Returns:

**data**`Bunch``with``adj` ([bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)`CSR``adjacency``matrix``of``the``state``variables`),

`name`, `group`, `n_states`, `n_edges`, `DESCR` and, for `celegans131`, `positions` (131, 2) and `labels`.

Examples

```
>>> net = load_network("celegans131")
>>> net.adj.shape, net.n_edges
((131, 131), 764)

```

## Examples using `nocad.datasets.load_network`

!

[Interoperability: NetworkX, files and role annotations](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_05_interoperability.html)

Interoperability: NetworkX, files and role annotations

!

[Control profiles of real and model networks](https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_02_control_profiles.html)

Control profiles of real and model networks

!

[The seven connection types](https://complexsystemsintelligence.github.io/nocad/auto_examples/04_connection_types/plot_01_connection_types.html)

The seven connection types

!

[Networks with and without system dynamics](https://complexsystemsintelligence.github.io/nocad/auto_examples/04_connection_types/plot_02_network_sets.html)

Networks with and without system dynamics

!

[Heat maps of node and edge dynamics](https://complexsystemsintelligence.github.io/nocad/auto_examples/04_connection_types/plot_03_dynamics_heatmap.html)

Heat maps of node and edge dynamics

!

[The frontal neural network of C. elegans](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_02_celegans.html)

The frontal neural network of C. elegans

!

[State matrices of real dynamical systems](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_03_dynamical_benchmarks.html)

State matrices of real dynamical systems
