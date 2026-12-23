> Driver nodes of a network (nodes that receive an input signal).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.design.driver_nodes.html

# nocad.design.driver_nodes

nocad.design.driver_nodes(*adj*, *method='path_finding'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#driver_nodes)

Driver nodes of a network (nodes that receive an input signal).

Parameters:

**adj**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `sparse`, `shape` (`N`, `N`)

**method**{“path_finding”, “signal_sharing”, “minimum”, “matching”}

Returns:

**drivers**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int) ([`sorted`](https://docs.python.org/3/builtins/functions.html#sorted)), `including``the``nodes``of``shared` signals.

Examples

```
>>> adj = [[0, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]  # x1 <-> x2 -> x3 -> x4
>>> driver_nodes(adj), driver_nodes(adj, "signal_sharing")
(array([0]), array([0, 2]))

```
