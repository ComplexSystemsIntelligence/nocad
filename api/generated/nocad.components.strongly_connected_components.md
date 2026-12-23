> Label of the strongly connected component of every node. Labels are 0..p-1 in a topological order of the condensation: every edge between two components goes from a smaller to a larger label.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.components.strongly_connected_components.html

# nocad.components.strongly_connected_components

nocad.components.strongly_connected_components(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/components.html#strongly_connected_components)

Label of the strongly connected component of every node.

Labels are `0..p-1` in a topological order of the condensation: every edge between two components goes from a smaller to a larger label.

Parameters:

**adj**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `sparse`, `shape` (`N`, `N`)

Returns:

**labels**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (N,)

Examples

```
>>> strongly_connected_components([[0, 1, 0], [1, 0, 1], [0, 0, 0]])
array([0, 0, 1])

```
