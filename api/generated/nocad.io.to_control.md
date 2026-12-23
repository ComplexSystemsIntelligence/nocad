> python-control StateSpace system with the structure of a design. "random": a random realization of the free parameters of A (generic values, as in the structural theory); "pattern": the 0/1 pattern.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.to_control.html

# nocad.io.to_control

nocad.io.to_control(*obj*, *values='random'*, *random_state=0*, *dt=0*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/io.html#to_control)

python-control `StateSpace` system with the structure of a design.

Parameters:

**obj**`InputOutputDesign` or [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple) (`A`, `B`, `C`, `D`) `of``zero``patterns`

**values**{“random”, “pattern”}, default=”random”

`"random"`: a random realization of the free parameters of $\mathbf{A}$ (generic values, as in the structural theory); `"pattern"`: the 0/1 pattern.

**random_state**[`int`](https://docs.python.org/3/builtins/functions.html#int) or [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator)

**dt**0 or [`True`](https://docs.python.org/3/builtins/constants.html#True) or [`float`](https://docs.python.org/3/builtins/functions.html#float)

Sampling time (0: continuous time).

Returns:

**sys**`control.StateSpace``with``state`, [`input`](https://docs.python.org/3/builtins/functions.html#input)`and``output` names.
