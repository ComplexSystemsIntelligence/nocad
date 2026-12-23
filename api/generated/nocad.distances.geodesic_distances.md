> Matrix of shortest-path lengths ell_ij from x_i to x_j. Use edge weights as lengths (Dijkstra); otherwise every edge has length one.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.geodesic_distances.html

# nocad.distances.geodesic_distances

nocad.distances.geodesic_distances(*adj*, *weighted=False*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/distances.html#geodesic_distances)

Matrix of shortest-path lengths $\ell_{ij}$ from $x_i$ to $x_j$.

Parameters:

**adj**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `sparse`, `shape` (`N`, `N`)

**weighted**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), default=False

Use edge weights as lengths (Dijkstra); otherwise every edge has length one.

Returns:

**dist**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`N`, `N`), `inf``where``no``path``exists`, `zero` diagonal.

Examples

```
>>> geodesic_distances([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
array([[ 0.,  1.,  2.],
       [inf,  0.,  1.],
       [inf, inf,  0.]])

```
