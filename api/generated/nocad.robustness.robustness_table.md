> Robustness of several configurations (MATLAB robust over the five methods). Node names used for the critical nodes (indices are returned otherwise).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.robustness.robustness_table.html

# nocad.robustness.robustness_table

nocad.robustness.robustness_table(*adj*, *configurations*, *labels=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/robustness.html#robustness_table)

Robustness of several configurations (MATLAB `robust` over the five methods).

Parameters:

**configurations**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)`mapping``a``name``to``(drivers,sensors)`

**labels**[sequence](https://docs.python.org/3/glossary.html#term-sequence)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), `optional`

Node names used for the critical nodes (indices are returned otherwise).

Returns:

`DataFrame``with` control/observe `robustness``and``the``critical``nodes``of``every` configuration.

Examples

```
>>> t = robustness_table([[0, 1], [0, 0]], {"one": ([0], [1])}, labels=["x1", "x2"])
>>> t.loc[0, "control_critical"], t.loc[0, "observe_critical"]
(['x1'], ['x2'])

```
