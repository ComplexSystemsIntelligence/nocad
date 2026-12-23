> Draw a directed network with arrows, self-loops and input/output stubs. Positions; a NetworkX-style dictionary (node to coordinates) is accepted. Default: colors by role (driver / sensor / both / other).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.draw_network.html

# nocad.plotting.draw_network

nocad.plotting.draw_network(*adj*, *pos*, *ax=None*, ***, *node_color=None*, *node_size=260*, *labels=None*, *label_color='white'*, *font_size=7.5*, *edge_color=None*, *edge_width=0.9*, *edge_alpha=0.85*, *highlight=None*, *drivers=()*, *sensors=()*, *io_stubs=True*, *io_labels=True*, *arrow_size=9*, *zorder=2*, *curved_symmetric=True*, *draw_loops='ring'*, *node_edgecolor='white'*, *stub_length=0.16*, *input_labels=None*, *output_labels=None*, *shared=()*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/plotting.html#draw_network)

Draw a directed network with arrows, self-loops and input/output stubs.

Parameters:

**adj**`network`

**pos**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`N`, 2) `or`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

Positions; a NetworkX-style dictionary (node to coordinates) is accepted.

**node_color**`color` or [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of``colors`, `optional`

Default: colors by role (driver / sensor / both / other).

**labels**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) or [`False`](https://docs.python.org/3/builtins/constants.html#False), `optional`

Node labels (default: the node names of a networkx graph or DataFrame, else `x1,x2,...`); `False` hides them.

**highlight**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)`mapping` (`start`, `end`) `to``a`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)`of``FancyArrowPatch`[`keyword`](https://docs.python.org/3/library/keyword.html#module-keyword) arguments,

e.g. `{(0,1):{"color":"#009E73","lw":2.2}}`; other edges use `edge_color`.

**drivers, sensors**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Drawn with input arrows $u_l\to x_i$ (blue) and output arrows $x_i\to y_k$ (vermilion) when `io_stubs` is True.

Returns:

**ax**[`matplotlib`](https://matplotlib.org/stable/index.html#module-matplotlib)`Axes`

## Examples using `nocad.plotting.draw_network`

!

[From a state-space model to the network of its state variables](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_01_state_space_network.html)

From a state-space model to the network of its state variables

!

[Maximum matching and the minimum number of driver nodes](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_02_maximum_matching.html)

Maximum matching and the minimum number of driver nodes

!

[Source components: signal sharing, path finding and the exact minimum](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_03_path_finding_signal_sharing.html)

Source components: signal sharing, path finding and the exact minimum

!

[Structural and numerical controllability](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_04_structural_vs_numeric.html)

Structural and numerical controllability

!

[The seven connection types](https://complexsystemsintelligence.github.io/nocad/auto_examples/04_connection_types/plot_01_connection_types.html)

The seven connection types

!

[Similarity of drivers, sensors and edges](https://complexsystemsintelligence.github.io/nocad/auto_examples/05_measures/plot_03_similarity.html)

Similarity of drivers, sensors and edges
