> Compute the measures of the system characterisation module. State-space matrices; the network is W=A^mathsf T. Output of get_config(); all measures by default.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.system_measures.html

# nocad.measures.system_measures

nocad.measures.system_measures(*A*, *B*, *C*, *D=None*, *config=None*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/summary.html#system_measures)

Compute the measures of the system characterisation module.

Parameters:

**A, B, C, D**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `sparse`

State-space matrices; the network is $\mathbf{W}=\mathbf{A}^{\mathsf T}$.

**config**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict), `optional`

Output of [`get_config()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.get_config.html#nocad.measures.get_config); all measures by default.

Returns:

**data**`Bunch``with``the``nested``structure``of``MATLAB``matricesToStruct`:

`data.system.describe` (matrices, effect graph), `data.system.measure` (network-level values), `data.node.centrality`, `data.node.cluster` and `data.edge`.

Examples

```
>>> from nocad import generate_matrices
>>> from nocad.datasets import load_nocad_example
>>> A, B, C, D = generate_matrices(load_nocad_example().adj)
>>> data = system_measures(A, B, C, D, get_config(edge_similarity=False))
>>> data.system.measure.num_nodes, data.system.measure.num_edges, data.system.measure.diameter
(9, 15, 4.0)

```
