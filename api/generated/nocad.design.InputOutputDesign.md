> Design inputs and outputs that make a network controllable and observable. How perfectly matched source (sink) SCCs are handled; see the module docstring.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.design.InputOutputDesign.html

# nocad.design.InputOutputDesign

classnocad.design.InputOutputDesign(*method='path_finding'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#InputOutputDesign)

Bases: `BaseEstimator`

Design inputs and outputs that make a network controllable and observable.

Parameters:

**method**{“path_finding”, “signal_sharing”, “minimum”, “matching”}, default=”path_finding”

How perfectly matched source (sink) SCCs are handled; see the module docstring.

Attributes:

**adj_**[`scipy.sparse.csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array)`of``shape` (`N`, `N`)

Boolean adjacency matrix of the network.

**labels_**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)`of`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Node names (networkx node names or DataFrame index of the input, else `x1,x2,...`).

**A_, B_, C_, D_**[`scipy.sparse.csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array)

State-space matrices, $\mathbf{A}=\mathbf{W}^{\mathsf T}$ (weights kept).

**control_matching_**`Matching`

Matching of $\mathcal{G}$ whose unmatched nodes have dedicated inputs.

**observation_matching_**`Matching`

Matching of $\mathcal{G}^{\mathsf T}$ whose unmatched nodes have dedicated outputs.

**driver_nodes_, sensor_nodes_**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

All nodes receiving an input / measured by an output (shared ones included).

**shared_driver_nodes_, shared_sensor_nodes_**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of`[`int`](https://docs.python.org/3/builtins/functions.html#int)

Nodes on a shared signal (signal sharing only).

**n_inputs_, n_outputs_, n_drivers_, n_sensors_**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Examples

```
>>> from nocad.datasets import load_nocad_example
>>> design = InputOutputDesign().fit(load_nocad_example().adj)
>>> design.driver_nodes_, design.sensor_nodes_
(array([7]), array([0, 8]))

```

annotate(***kwargs*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#InputOutputDesign.annotate)

Node and edge tables of the design ([`nocad.annotation.annotate()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.annotation.annotate.html#nocad.annotation.annotate)).

is_controllable()[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#InputOutputDesign.is_controllable)

Structural controllability of the designed system (Lin’s theorem).

is_observable()[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#InputOutputDesign.is_observable)

Structural observability of the designed system.

matrices(*dense=True*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#InputOutputDesign.matrices)

`(A,B,C,D)` as dense arrays (default) or sparse arrays.

to_networkx(***kwargs*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#InputOutputDesign.to_networkx)

Annotated NetworkX digraph of the design ([`nocad.io.to_networkx()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.to_networkx.html#nocad.io.to_networkx)).

write(*path*, ***kwargs*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#InputOutputDesign.write)

Write the annotated design to a file; the format follows the extension ([`nocad.io.write()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.io.write.html#nocad.io.write)).
