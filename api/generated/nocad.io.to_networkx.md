> NetworkX digraph of a network, with the annotations as node and edge attributes. Node names (default: names of the input graph, else x1, x2,...). Add the columns of nocad.annotation.annotate() as attributes;

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.to_networkx.html

# nocad.io.to_networkx

nocad.io.to_networkx(*adj*, *labels=None*, ***, *annotate=True*, *design=None*, *method='path_finding'*, *drivers=None*, *sensors=None*, *node_ids='label'*, *layout=None*, *weights=None*, *centrality=False*, *robustness=False*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/io.html#to_networkx)

NetworkX digraph of a network, with the annotations as node and edge attributes.

Parameters:

**adj**`network` or `InputOutputDesign`

**labels**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Node names (default: names of the input graph, else `x1,x2,...`).

**annotate**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), default=True

Add the columns of [`nocad.annotation.annotate()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.annotate.html#nocad.annotation.annotate) as attributes; graph attributes hold the network-level values.

**design, method, drivers, sensors, centrality, robustness**

Passed to [`annotate()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.annotate.html#nocad.annotation.annotate).

**node_ids**{“label”, “index”}, default=”label”

Use the labels or the integer indices as node identifiers (the label is always stored in the `label` attribute).

**layout**{“hierarchy”, “default”, …} `or`[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`N`, 2), `optional`

Store positions as `x` and `y` node attributes.

**weights**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `optional`

Numeric adjacency matrix; its entries are stored as the `weight` edge attribute.

Returns:

**G**[`networkx.DiGraph`](https://networkx.org/documentation/stable/reference/classes/digraph.html#networkx.DiGraph)

Examples

```
>>> from nocad.datasets import load_nocad_example
>>> G = to_networkx(load_nocad_example().adj)
>>> G.nodes["x8"]["io_role"], G.edges["x8", "x6"]["control_cactus"], G.graph["n_inputs"]
('driver', 'stem', 1)

```
