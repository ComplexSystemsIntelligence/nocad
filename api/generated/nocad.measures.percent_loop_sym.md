> Percentage of nodes with a self-loop and of edges whose reverse edge also exists. 100· (edges x_i→ x_j, i≠ j, with x_j→ x_i present) / (edges without self-loops), the definition of the NOCAD manual.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.percent_loop_sym.html

# nocad.measures.percent_loop_sym

nocad.measures.percent_loop_sym(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/network.html#percent_loop_sym)

Percentage of nodes with a self-loop and of edges whose reverse edge also exists.

Returns:

**percent_loop**[`float`](https://docs.python.org/3/builtins/functions.html#float)

$100\cdot\#\{i:a_{ii}\neq0\}/N$.

**percent_sym**[`float`](https://docs.python.org/3/builtins/functions.html#float)

$100\cdot$ (edges $x_i\to x_j$, $i\neq j$, with $x_j\to x_i$ present) / (edges without self-loops), the definition of the NOCAD manual.

Examples

```
>>> percent_loop_sym([[1, 1], [1, 0]])
(50.0, 100.0)
>>> percent_loop_sym([[0, 1, 1], [1, 0, 0], [0, 0, 0]])
(0.0, 66.66666666666667)

```

## Examples using `nocad.measures.percent_loop_sym`

!

[Networks with and without system dynamics](https://complexsystemsintelligence.github.io/nocad/auto_examples/04_connection_types/plot_02_network_sets.html)

Networks with and without system dynamics

!

[State matrices of real dynamical systems](https://complexsystemsintelligence.github.io/nocad/auto_examples/07_applications/plot_03_dynamical_benchmarks.html)

State matrices of real dynamical systems
