> Add nodes by mCLASA or GDFCMSA (MATLAB mCLASArMax, GDFCMSArMax,...addMax). For sensors pass the reversed network, so that distances run from the sensor candidates to the states.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.annealing_placement.html

# nocad.placement.annealing_placement

nocad.placement.annealing_placement(*adj*, *fixed*, *method='gdfcmsa'*, *r_max=None*, *n_add=None*, *beta=0.5*, *n_iter=500*, *n_runs=10*, *random_state=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/placement/annealing.html#annealing_placement)

Add nodes by mCLASA or GDFCMSA (MATLAB `mCLASArMax`, `GDFCMSArMax`, `...addMax`).

Parameters:

**adj**`network`

For sensors pass the reversed network, so that distances run from the sensor candidates to the states.

**fixed**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Nodes of the matching-based configuration (kept).

**r_max**[`float`](https://docs.python.org/3/builtins/functions.html#float), `optional`

Add nodes one at a time until the maximal relative order is at most `r_max`.

**n_add**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Add exactly `n_add` nodes (used if `r_max` is None).

**n_iter, n_runs**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Annealing iterations per run and independent runs per number of added nodes.

Returns:

**nodes**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Best configuration found (sorted).

**history**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

For every number of added nodes $K^+$: best cost, maximal and mean relative order and the configuration.
