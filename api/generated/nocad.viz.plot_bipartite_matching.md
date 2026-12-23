> Bipartite representation with a maximum matching and the edge classes. Out-copies x_j^+ on the left, in-copies x_i^- on the right (see bipartite_layout()). Matched edges are thick;

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_bipartite_matching.html

# nocad.viz.plot_bipartite_matching

nocad.viz.plot_bipartite_matching(*adj*, *matching=None*, *classes=True*, *ax=None*, *labels=None*, *title=None*, *legend=True*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/structure.html#plot_bipartite_matching)

Bipartite representation with a maximum matching and the edge classes.

Out-copies $x_j^+$ on the left, in-copies $x_i^-$ on the right (see [`bipartite_layout()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.bipartite_layout.html#nocad.viz.bipartite_layout)). Matched edges are thick; with `classes` the color tells whether an edge is in every maximum matching (critical, green), in some (ordinary, orange) or in none (redundant, light gray, dotted). Unmatched in-copies receive an input arrow: they are the driver nodes of this matching.

## Examples using `nocad.viz.plot_bipartite_matching`

!

[Maximum matching and the minimum number of driver nodes](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_02_maximum_matching.html)

Maximum matching and the minimum number of driver nodes

!

[The bipartite view: matchings, dilations and edge classes](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_02_bipartite_view.html)

The bipartite view: matchings, dilations and edge classes
