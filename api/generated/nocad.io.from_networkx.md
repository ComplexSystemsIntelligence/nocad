> Network of state variables from a NetworkX graph. Edge attribute with the numeric values of a_ij (structure only if None). Node order (default: G.nodes()).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.from_networkx.html

# nocad.io.from_networkx

nocad.io.from_networkx(*G*, *weight=None*, *nodes=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/io.html#from_networkx)

Network of state variables from a NetworkX graph.

Parameters:

**G**[`networkx.DiGraph`](https://networkx.org/documentation/stable/reference/classes/digraph.html#networkx.DiGraph) (`an``undirected``graph``is`[`read`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.read.html#nocad.io.read)`as``symmetric`)

**weight**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Edge attribute with the numeric values of $a_{ij}$ (structure only if None).

**nodes**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list), `optional`

Node order (default: `G.nodes()`).

Returns:

**net**`Bunch``with``adj` (`sparse``adjacency`), `labels` (`node``names``as``strings`),

`nodes` (original node objects), `node_data` (DataFrame of node attributes), `drivers` / `sensors` (from boolean `driver` / `sensor` attributes, if any) and `weights` (sparse weighted adjacency if `weight` is given).

Examples

```
>>> import networkx as nx
>>> G = nx.DiGraph([("tank1", "tank2"), ("tank2", "tank2")])
>>> net = from_networkx(G)
>>> net.labels, net.adj.toarray().astype(int).tolist()
(['tank1', 'tank2'], [[0, 1], [0, 1]])

```
