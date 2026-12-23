> Longest-path levels of the strongly connected components. Number of components on the longest chain from a source component to the node’s component, and from it to a sink component (0 on sources and sinks).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.component_levels.html

# nocad.annotation.component_levels

nocad.annotation.component_levels(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/annotation.html#component_levels)

Longest-path levels of the strongly connected components.

Returns:

**control_level, observation_level**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int), `one``value``per``node`

Number of components on the longest chain from a source component to the node’s component, and from it to a sink component (0 on sources and sinks).

Examples

```
>>> component_levels([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
(array([0, 1, 2]), array([2, 1, 0]))

```
