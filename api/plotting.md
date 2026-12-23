> Drawing primitives for networks of state variables. All functions accept an optional ax and return the Axes they drew on; they never call plt.show().

Source: https://complexsystemsintelligence.github.io/nocad/api/plotting.html

# Plotting primitives

Drawing primitives for networks of state variables.

All functions accept an optional `ax` and return the [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes) they drew on; they never call `plt.show()`. Roles have fixed colors in every figure of the package and the book: driver nodes and inputs blue, sensor nodes and outputs vermilion, nodes that are both purple, matched edges green, other states gray (Okabe–Ito palette).

Network drawing, role colors and layouts.

## Functions

| [`default_layout`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.default_layout.html#nocad.plotting.default_layout)(adj[, random_state, scale, ...]) | Node positions for a network drawing. |
|---|---|
| [`as_pos_dict`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.as_pos_dict.html#nocad.plotting.as_pos_dict)(pos[, G]) | NetworkX-style `pos` dictionary from an `(N,2)` array. |
| [`draw_network`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.draw_network.html#nocad.plotting.draw_network)(adj, pos[, ax, node_color, ...]) | Draw a directed network with arrows, self-loops and input/output stubs. |
| [`plot_network`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.plot_network.html#nocad.plotting.plot_network)(adj[, drivers, sensors, ...]) | Draw a network with its driver and sensor nodes and, optionally, a matching. |
| [`role_colors`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.role_colors.html#nocad.plotting.role_colors)(n[, drivers, sensors, base]) | Node colors by role (driver, sensor, both, other). |
| [`legend_handles`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.legend_handles.html#nocad.plotting.legend_handles)([kinds]) | Legend entries for the role colors. |

## Constants

| [`PALETTE`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.PALETTE.html#nocad.plotting.PALETTE) | Okabe–Ito color-blind-safe palette, fixed assignment order. |
|---|---|
| [`ROLE_COLORS`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.ROLE_COLORS.html#nocad.plotting.ROLE_COLORS) | Fixed colors of node roles and edge kinds. |
| [`LAYOUTS`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.LAYOUTS.html#nocad.plotting.LAYOUTS) | Layouts accepted by [`default_layout()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.default_layout.html#nocad.plotting.default_layout). |
