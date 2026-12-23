> NetworkX-style pos dictionary from an (N, 2) array. Keys are the nodes of G if it is a networkx graph, the labels of G if it is a DataFrame, otherwise the integer indices.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.plotting.as_pos_dict.html

# nocad.plotting.as_pos_dict

nocad.plotting.as_pos_dict(*pos*, *G=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/plotting.html#as_pos_dict)

NetworkX-style `pos` dictionary from an `(N,2)` array.

Keys are the nodes of `G` if it is a networkx graph, the labels of `G` if it is a DataFrame, otherwise the integer indices.

Examples

```
>>> as_pos_dict([[0, 0], [1, 0]])
{0: (0.0, 0.0), 1: (1.0, 0.0)}

```
