> Layered layout of the condensation of a network. "control": source components on top (level 0), edges point downward; "observation": sink components on the bottom level.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.hierarchy_layout.html

# nocad.viz.hierarchy_layout

nocad.viz.hierarchy_layout(*adj*, *direction='control'*, *level_gap=1.25*, *node_gap=0.7*, *n_sweeps=12*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/layouts.html#hierarchy_layout)

Layered layout of the condensation of a network.

Parameters:

**adj**`network`

**direction**{“control”, “observation”}

`"control"`: source components on top (level 0), edges point downward; `"observation"`: sink components on the bottom level.

**level_gap, node_gap**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Vertical distance of levels and horizontal distance of trivial components.

**n_sweeps**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Barycenter sweeps for the order of the components on a level.

Returns:

**layout**`Bunch``with``pos` (`N`, 2), `level` (`per``component`), `center` (`p`, 2),

`radius` (p,), `condensation` and `levels` (list of component lists).

## Examples using `nocad.viz.hierarchy_layout`

!

[The SCC hierarchy: where inputs and outputs must go](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_01_scc_hierarchy.html)

The SCC hierarchy: where inputs and outputs must go
