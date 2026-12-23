> Contract every strongly connected component to a node.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.components.condensation.html

# nocad.components.condensation

nocad.components.condensation(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/components.html#condensation)

Contract every strongly connected component to a node.

Examples

```
>>> c = condensation([[0, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
>>> c.labels, c.sources, c.sinks
(array([0, 0, 1, 1]), array([0]), array([1]))

```
