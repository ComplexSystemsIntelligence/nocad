> One simulated annealing run with n_add additional nodes. Distances D[s, i] from a candidate node to every state (finite). Nodes that must stay in the configuration.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.anneal.html

# nocad.placement.anneal

nocad.placement.anneal(*D*, *fixed*, *n_add*, *method='gdfcmsa'*, *beta=0.5*, *n_iter=500*, *t_max=10.0*, *t_min=0.01*, *m_max=10.0*, *m_min=2.0*, *rng=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/placement/annealing.html#anneal)

One simulated annealing run with `n_add` additional nodes.

Parameters:

**D**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`N`, `N`)

Distances `D[s,i]` from a candidate node to every state (finite).

**fixed**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Nodes that must stay in the configuration.

Returns:

**nodes**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int) (`fixed``first`), `cost`[`float`](https://docs.python.org/3/builtins/functions.html#float)

## Examples using `nocad.placement.anneal`

!

[Simulated annealing: mCLASA and GDFCMSA](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_03_annealing.html)

Simulated annealing: mCLASA and GDFCMSA
