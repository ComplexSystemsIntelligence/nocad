> Network with every node colored by a column of the annotation table. A column of nocad.annotation.annotate() ("io_role", "control_role", "driver_type", "control_cactus", "scc", "control_depth", …).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_annotation.html

# nocad.viz.plot_annotation

nocad.viz.plot_annotation(*adj*, *column*, *annotation=None*, *pos=None*, *ax=None*, *labels=None*, *node_size=240*, *title=None*, *legend=True*, *cmap=None*, *design=None*, *method='path_finding'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/maps.html#plot_annotation)

Network with every node colored by a column of the annotation table.

Parameters:

**adj**`network`

**column**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

A column of [`nocad.annotation.annotate()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.annotate.html#nocad.annotation.annotate) (`"io_role"`, `"control_role"`, `"driver_type"`, `"control_cactus"`, `"scc"`, `"control_depth"`, …). Text and boolean columns are drawn with fixed categorical colors, numeric columns with a sequential colormap (`-1`, unreachable, in white).

**annotation**`Bunch` or `DataFrame`, `optional`

Result of [`annotate()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.annotate.html#nocad.annotation.annotate) or its node table; computed (with `design` or `method`) when omitted.

**pos**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray) or [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), `optional`

Positions (NetworkX-style dictionaries accepted).

Returns:

**ax**[`matplotlib`](https://matplotlib.org/stable/index.html#module-matplotlib)`Axes`

## Examples using `nocad.viz.plot_annotation`

!

[Interoperability: NetworkX, files and role annotations](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_05_interoperability.html)

Interoperability: NetworkX, files and role annotations
