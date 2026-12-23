> Network colored by control depth ρ^C_i (or observation depth ρ^O_i). Every state is colored by its distance from the nearest driver node (to the nearest sensor node);

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_depth_map.html

# nocad.viz.plot_depth_map

nocad.viz.plot_depth_map(*adj*, *nodes*, *kind='control'*, *pos=None*, *ax=None*, *regions=True*, *labels=None*, *node_size=240*, *title=None*, *colorbar=True*, *drivers=None*, *sensors=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/maps.html#plot_depth_map)

Network colored by control depth $\rho^C_i$ (or observation depth $\rho^O_i$).

Every state is colored by its distance from the nearest driver node (to the nearest sensor node); the light hulls are the control (observation) regions, the sets of states that share their nearest driver (sensor). The largest depth is the relative order of the configuration; states that no driver reaches (that reach no sensor) are drawn white with a vermilion rim.

Parameters:

**nodes**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Driver nodes (`kind="control"`) or sensor nodes (`kind="observation"`).

## Examples using `nocad.viz.plot_depth_map`

!

[Control and observation depth maps](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_05_depth_maps.html)

Control and observation depth maps

!

[Set covering and centrality-based placement](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_02_heuristics.html)

Set covering and centrality-based placement

!

[Heat exchanger networks](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_01_heat_exchanger_network.html)

Heat exchanger networks

!

[The frontal neural network of C. elegans](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_02_celegans.html)

The frontal neural network of C. elegans
