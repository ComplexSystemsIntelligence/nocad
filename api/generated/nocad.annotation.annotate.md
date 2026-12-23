> Node and edge tables with the controllability and observability role of every element. Adjacency matrix, sparse matrix, networkx.DiGraph or pandas.DataFrame; node names of graphs and data frames become the labels.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.annotate.html

# nocad.annotation.annotate

nocad.annotation.annotate(*adj*, *design=None*, ***, *method='path_finding'*, *drivers=None*, *sensors=None*, *labels=None*, *centrality=False*, *robustness=False*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/annotation.html#annotate)

Node and edge tables with the controllability and observability role of every element.

Parameters:

**adj**`network`

Adjacency matrix, sparse matrix, `networkx.DiGraph` or `pandas.DataFrame`; node names of graphs and data frames become the labels.

**design**`InputOutputDesign`, `optional`

A fitted design; designed with `method` when omitted.

**method**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), default=”path_finding”

Design method if `design` is None (see `InputOutputDesign`).

**drivers, sensors**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Configuration to annotate instead of the design’s nodes (for example the result of a [`Placement`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement)); matchings and cacti still come from the design.

**labels**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Node names (default: names of the input graph, else `x1,x2,...`).

**centrality**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), default=False

Add `control_centrality` and `observe_centrality` (generic ranks).

**robustness**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), default=False

Add `control_critical` / `observe_critical`: the loss of the node destroys structural controllability / observability of the configuration.

Returns:

**result**`Bunch``with``nodes``and``edges` ([`pandas`](https://pandas.pydata.org/docs/index.html#module-pandas)`DataFrames`, `columns``described``in`

[`NODE_COLUMNS`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.NODE_COLUMNS.html#nocad.annotation.NODE_COLUMNS) and [`EDGE_COLUMNS`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.EDGE_COLUMNS.html#nocad.annotation.EDGE_COLUMNS)), `graph` (dict of network-level values) and `design`.

Examples

```
>>> from nocad.datasets import load_nocad_example
>>> ann = annotate(load_nocad_example().adj)
>>> ann.nodes.loc[ann.nodes.driver, ["label", "control_role", "driver_type"]].values.tolist()
[['x8', 'critical', 'source']]
>>> ann.edges.query("control_cactus == 'stem'")[["source", "target"]].values.tolist()
[['x6', 'x7'], ['x7', 'x9'], ['x8', 'x6']]

```
