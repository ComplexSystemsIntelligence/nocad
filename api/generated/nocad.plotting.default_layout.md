> Node positions for a network drawing. Seed of the spring layout. Half-width of the bounding box of the result. "auto" (Kamada–Kawai up to 80 nodes, spring above, disconnected parts side by side);

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.default_layout.html

# nocad.plotting.default_layout

nocad.plotting.default_layout(*adj*, *random_state=0*, *scale=1.0*, *method='auto'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/plotting.html#default_layout)

Node positions for a network drawing.

Parameters:

**adj**`network`

**random_state**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Seed of the spring layout.

**scale**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Half-width of the bounding box of the result.

**method**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), default=”auto”

`"auto"` (Kamada–Kawai up to 80 nodes, spring above, disconnected parts side by side); a NetworkX layout (`"kamada_kawai"`, `"spring"`, `"spectral"`, `"circular"`, `"shell"`); `"multipartite"` (NetworkX multipartite layout with the levels of the SCC hierarchy as layers); `"hierarchy"` and `"observation_hierarchy"` ([`nocad.viz.hierarchy_layout()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.hierarchy_layout.html#nocad.viz.hierarchy_layout)). `"default"` is an alias of `"auto"`.

Returns:

**pos**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`N`, 2); [`as_pos_dict()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.as_pos_dict.html#nocad.plotting.as_pos_dict)`turns``it``into``a``NetworkX``pos`.

## Examples using `nocad.plotting.default_layout`

!

[Control and observation depth maps](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_05_depth_maps.html)

Control and observation depth maps

!

[Node roles across all maximum matchings](https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_01_node_roles.html)

Node roles across all maximum matchings

!

[Robustness of input and output configurations](https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_04_robustness.html)

Robustness of input and output configurations

!

[Similarity of drivers, sensors and edges](https://complexsystemsintelligence.github.io/nocad/auto_examples/05_measures/plot_03_similarity.html)

Similarity of drivers, sensors and edges

!

[Set covering and centrality-based placement](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_02_heuristics.html)

Set covering and centrality-based placement

!

[Heat exchanger networks](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_01_heat_exchanger_network.html)

Heat exchanger networks
