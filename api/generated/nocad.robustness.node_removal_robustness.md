> Controllability and observability after the removal of every single state variable. Configurations to test (either may be omitted).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.robustness.node_removal_robustness.html

# nocad.robustness.node_removal_robustness

nocad.robustness.node_removal_robustness(*adj*, *drivers=None*, *sensors=None*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/robustness.html#node_removal_robustness)

Controllability and observability after the removal of every single state variable.

Parameters:

**adj**`network`

**drivers, sensors**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Configurations to test (either may be omitted).

Returns:

**result**`Bunch``with``controllable` / `observable` ([bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)[`array`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`over``the``removed`

node), `control_robustness` / `observe_robustness` (share of survived removals) and `control_critical` / `observe_critical` (critical nodes).

Examples

```
>>> r = node_removal_robustness([[0, 1, 0], [0, 0, 1], [0, 0, 0]], drivers=[0])
>>> r.control_critical, r.control_robustness
(array([0, 1]), 0.3333333333333333)

```
