> Network from an edge-list DataFrame (one row per edge x_j→ x_i). nodes (list or DataFrame with a label column) fixes the node order and adds isolated nodes; its other columns become node_data.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.from_pandas_edgelist.html

# nocad.io.from_pandas_edgelist

nocad.io.from_pandas_edgelist(*edges*, *source='source'*, *target='target'*, *weight=None*, *nodes=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/io.html#from_pandas_edgelist)

Network from an edge-list DataFrame (one row per edge $x_j\to x_i$).

`nodes` (list or DataFrame with a `label` column) fixes the node order and adds isolated nodes; its other columns become `node_data`.

Examples

```
>>> import pandas as pd
>>> net = from_pandas_edgelist(pd.DataFrame({"source": ["a", "b"], "target": ["b", "c"]}))
>>> net.labels, int(net.adj.nnz)
(['a', 'b', 'c'], 2)

```
