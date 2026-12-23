> Cost of a driver or sensor configuration (MATLAB getCost). i.e. the worst and the mean relative order of the states when every state is assigned to its closest configured node.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.placement_cost.html

# nocad.distances.placement_cost

nocad.distances.placement_cost(*dist*, *nodes*, *beta=0.5*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/distances.html#placement_cost)

Cost of a driver or sensor configuration (MATLAB `getCost`).

$$
\mathrm{cost}(\mathcal{S},\beta)=\beta\max_i\rho_i+(1-\beta)\frac{1}{N}\sum_i\rho_i,
\qquad \rho_i=\min_{s\in\mathcal{S}} d_{s i},
$$

i.e. the worst and the mean relative order of the states when every state is assigned to its closest configured node.

Parameters:

**dist**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`N`, `N`)

Distances `dist[s,i]` from a configured node `s` to state `i`: the geodesic distances of the network for drivers, of the reversed network for sensors. Infinite entries should be replaced by a large finite value (the MATLAB code uses N).

**nodes**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

**beta**[`float`](https://docs.python.org/3/builtins/functions.html#float), default=0.5

Returns:

**cost, max_order, mean_order**[`float`](https://docs.python.org/3/builtins/functions.html#float)

Examples

```
>>> dist = np.array([[0, 1, 2, 3], [2, 0, 1, 2], [1, 2, 0, 1], [4, 4, 4, 0]])
>>> placement_cost(dist, [0, 2])
(0.75, 1.0, 0.5)

```
