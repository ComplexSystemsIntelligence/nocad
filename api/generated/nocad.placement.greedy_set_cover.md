> Greedy (Chvátal) set cover. Elements to cover (all by default). Sets that are selected beforehand.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.greedy_set_cover.html

# nocad.placement.greedy_set_cover

nocad.placement.greedy_set_cover(*sets*, *universe=None*, *fixed=()*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/placement/heuristics.html#greedy_set_cover)

Greedy (Chvátal) set cover.

Parameters:

**sets**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), `shape` (`n_sets`, `n_elements`)

**universe**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), `shape` (n_elements,), `optional`

Elements to cover (all by default).

**fixed**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Sets that are selected beforehand.

Returns:

**selected**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int) (`fixed``sets``first`, `then``in``the``order``of``selection`)

Examples

```
>>> S = np.array([[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1]], dtype=bool)
>>> greedy_set_cover(S)
array([0, 2])

```
