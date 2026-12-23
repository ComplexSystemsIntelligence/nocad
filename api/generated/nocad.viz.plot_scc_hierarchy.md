> Draw the network level by level on its condensation (see hierarchy_layout()). Strongly connected components are shaded: source components (they need a driver node) blue, sink components (they need a sensor node) vermilion…

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_scc_hierarchy.html

# nocad.viz.plot_scc_hierarchy

nocad.viz.plot_scc_hierarchy(*adj*, *drivers=None*, *sensors=None*, *direction='control'*, *matching=None*, *ax=None*, *labels=None*, *node_size=230*, *title=None*, *legend=True*, *level_labels=True*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/structure.html#plot_scc_hierarchy)

Draw the network level by level on its condensation (see [`hierarchy_layout()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.hierarchy_layout.html#nocad.viz.hierarchy_layout)).

Strongly connected components are shaded: source components (they need a driver node) blue, sink components (they need a sensor node) vermilion, components that are both (isolated parts) purple. Driver and sensor nodes are computed with path finding when not given; `drivers=()` draws none.

Returns:

**ax**[`matplotlib`](https://matplotlib.org/stable/index.html#module-matplotlib)`Axes`

## Examples using `nocad.viz.plot_scc_hierarchy`

!

[The SCC hierarchy: where inputs and outputs must go](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_01_scc_hierarchy.html)

The SCC hierarchy: where inputs and outputs must go

!

[Heat exchanger networks](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_01_heat_exchanger_network.html)

Heat exchanger networks

!

[The frontal neural network of C. elegans](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_02_celegans.html)

The frontal neural network of C. elegans
