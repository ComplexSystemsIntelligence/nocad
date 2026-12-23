> Draw the control (observation) cacti of a design (see control_cacti()). Every input u_l starts a lane with its stem; buds hang from the node whose edge (orange, dashed) attaches them; edges outside the cacti are faint.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_control_cacti.html

# nocad.viz.plot_control_cacti

nocad.viz.plot_control_cacti(*adj*, *method='path_finding'*, *kind='control'*, *ax=None*, *labels=None*, *show_other_edges=True*, *node_size=230*, *title=None*, *legend=True*, *cacti=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/structure.html#plot_control_cacti)

Draw the control (observation) cacti of a design (see [`control_cacti()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.control_cacti.html#nocad.viz.control_cacti)).

Every input $u_l$ starts a lane with its stem; buds hang from the node whose edge (orange, dashed) attaches them; edges outside the cacti are faint. For `kind="observation"` the cacti of the reversed network are drawn mirrored, so the stems run into the outputs $y_k$ on the right and all arrows keep their original direction.

## Examples using `nocad.viz.plot_control_cacti`

!

[Control cacti: a picture of why a system is controllable](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_03_control_cacti.html)

Control cacti: a picture of why a system is controllable
