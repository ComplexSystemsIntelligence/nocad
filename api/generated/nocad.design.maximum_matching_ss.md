> Maximum matching with signal sharing (MATLAB maximumMatchingSS). One node of every matched source SCC; it receives a shared input signal.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.design.maximum_matching_ss.html

# nocad.design.maximum_matching_ss

nocad.design.maximum_matching_ss(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#maximum_matching_ss)

Maximum matching with signal sharing (MATLAB `maximumMatchingSS`).

Returns:

**matched, unmatched**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

**unmatched_scc**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

One node of every matched source SCC; it receives a shared input signal.

**matched_by**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (N,)

Examples

```
>>> adj = [[0, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 0], [0, 0, 1, 0]]
>>> maximum_matching_ss(adj)[2]
array([0])

```
