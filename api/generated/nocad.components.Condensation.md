> Condensation of a network. Component of every node (topologically ordered labels). Edges between components. Number of nodes in every component. Nodes of every component.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.components.Condensation.html

# nocad.components.Condensation

classnocad.components.Condensation(*labels*, *dag*, *sizes*, *members*, *nontrivial*, *sources*, *sinks*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/components.html#Condensation)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Condensation of a network.

Attributes:

**labels**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (N,)

Component of every node (topologically ordered labels).

**dag**[`scipy.sparse.csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array)`of``shape` (`p`, `p`)

Edges between components.

**sizes**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (p,)

Number of nodes in every component.

**members**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Nodes of every component.

**nontrivial**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), `shape` (p,)

Component contains a cycle (more than one node, or one node with a self-loop).

**sources, sinks**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Components without incoming / outgoing edges in the condensation.
