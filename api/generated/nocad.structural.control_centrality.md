> Control centrality: generic dimension of the controllable subspace from one node. State-transition matrix (structure, or weights for method="sprank").

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.structural.control_centrality.html

# nocad.structural.control_centrality

nocad.structural.control_centrality(*A*, *B=None*, *nodes=None*, *method='generic'*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/structural.html#control_centrality)

Control centrality: generic dimension of the controllable subspace from one node.

Parameters:

**A**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `sparse`, `shape` (`N`, `N`)

State-transition matrix (structure, or weights for `method="sprank"`).

**B**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `optional`

If given, centralities are computed for its driver nodes only (MATLAB `controlCentrality`); other entries are zero.

**nodes**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Nodes to evaluate (overrides `B`); default all nodes.

**method**{“generic”, “sprank”}

`"generic"`: dimension of the controllable subspace of a random realization (Liu et al. 2012, Hosoe’s generic dimension); `"sprank"`: structural rank of the numerically computed Kalman matrix, as in the MATLAB toolbox (an upper bound).

Returns:

**cc**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (N,)

References

[1]

Y.-Y. Liu, J.-J. Slotine, A.-L. Barabási, “Control centrality and hierarchical structure in complex networks”, PLoS ONE 7 (2012) e44459.

Examples

```
>>> A = [[0, 0, 0], [1, 0, 0], [0, 1, 0]]   # chain x1 -> x2 -> x3
>>> control_centrality(A)
array([3, 2, 1])

```
