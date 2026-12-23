> Every state in the plane of its control depth and observation depth. The sum ρ^C_i+ρ^O_i is the length of the shortest input–output path through x_i; the dotted diagonals are its level lines.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_operability_plane.html

# nocad.viz.plot_operability_plane

nocad.viz.plot_operability_plane(*adj*, *drivers*, *sensors*, *ax=None*, *labels=None*, *annotate=True*, *r_max=None*, *title=None*, *axes=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/maps.html#plot_operability_plane)

Every state in the plane of its control depth and observation depth.

The sum $\rho^C_i+\rho^O_i$ is the length of the shortest input–output path through $x_i$; the dotted diagonals are its level lines. States far up and to the right are slow both to steer and to see; the largest coordinates are the relative orders of the input and the output configuration. Marginal bars count the states at every depth.

Parameters:

**axes**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)`with``"main"`, `"top"`, `"right"``axes`, `optional`

Draw into existing axes (`ax` gets the marginal axes appended otherwise).

Returns:

**axes**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)`with``"main"`, `"top"``and``"right"` axes.

## Examples using `nocad.viz.plot_operability_plane`

!

[The operability plane](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_06_operability_plane.html)

The operability plane
