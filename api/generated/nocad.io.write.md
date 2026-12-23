> Write a network, a design or an annotated configuration to a file. with adj (and labels) such as the result of read() Output file; the format follows the extension (see FORMATS).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.write.html

# nocad.io.write

nocad.io.write(*obj*, *path*, *format=None*, ***, *labels=None*, *annotate=True*, *layout='hierarchy'*, ***kwargs*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/io.html#write)

Write a network, a design or an annotated configuration to a file.

Parameters:

**obj**`network` (`adjacency`, `sparse`, `networkx`, `DataFrame`), `InputOutputDesign` or `a``Bunch`

with `adj` (and `labels`) such as the result of [`read()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.read.html#nocad.io.read)

**path**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) or [`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)

Output file; the format follows the extension (see [`FORMATS`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.FORMATS.html#nocad.io.FORMATS)).

**format**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Override the format name (`"graphml"`, `"gexf"`, `"gml"`, `"cytoscape"`, `"node_link"`, `"dot"`, `"pajek"`, `"edgelist"`, `"csv"`, `"excel"`, `"matlab"`, `"npz"`).

**annotate**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), default=True

Include the role annotations of [`nocad.annotation.annotate()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.annotate.html#nocad.annotation.annotate).

**layout**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) or [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray), default=”hierarchy”

Node positions stored in GEXF, Cytoscape and GraphML files (`None` for none).

****kwargs**

Passed to [`to_networkx()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.to_networkx.html#nocad.io.to_networkx) / [`nocad.annotation.annotate()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.annotate.html#nocad.annotation.annotate) (`design`, `method`, `drivers`, `sensors`, `centrality`, `robustness`).

Returns:

**paths**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`pathlib.Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)

The files written (CSV writes a node file beside the edge file).
