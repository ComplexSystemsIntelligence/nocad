> Distances between the configured nodes (columns) and the states (rows). Rows are sorted by region and depth, so that every driver (sensor) appears as a block of the states it serves first;

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_distance_matrix.html

# nocad.viz.plot_distance_matrix

nocad.viz.plot_distance_matrix(*adj*, *nodes*, *kind='control'*, *ax=None*, *labels=None*, *title=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/maps.html#plot_distance_matrix)

Distances between the configured nodes (columns) and the states (rows).

Rows are sorted by region and depth, so that every driver (sensor) appears as a block of the states it serves first; cells are the number of derivations $\ell+1$ (the MATLAB `controlling`/`observing` matrices), empty where the node does not reach the state.

## Examples using `nocad.viz.plot_distance_matrix`

!

[Control and observation depth maps](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_05_depth_maps.html)

Control and observation depth maps
