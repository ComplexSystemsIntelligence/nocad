> Control matching and the nodes receiving a shared input signal. Its unmatched nodes are the nodes with a dedicated input. Nodes that receive the signal of an existing input (signal sharing only).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.design.control_matching.html

# nocad.design.control_matching

nocad.design.control_matching(*adj*, *method='path_finding'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#control_matching)

Control matching and the nodes receiving a *shared* input signal.

Returns:

**matching**`Matching`

Its unmatched nodes are the nodes with a dedicated input.

**shared**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Nodes that receive the signal of an existing input (signal sharing only).
