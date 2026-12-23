> Similarity of every pair of edges (MATLAB similarity). where e^C_S is the controlled (reachable) set of the start node of e, e^O_E the observed set (nodes reaching it) of its end node, and so on.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.edge_similarity.html

# nocad.measures.edge_similarity

nocad.measures.edge_similarity(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/similarity.html#edge_similarity)

Similarity of every pair of edges (MATLAB `similarity`).

$$
s(e,f)=J(e^C_S,f^C_S)\,J(e^O_E,f^O_E)\,J(e^C_E,f^C_E)\,J(e^O_S,f^O_S)
$$

where $e^C_S$ is the controlled (reachable) set of the start node of $e$, $e^O_E$ the observed set (nodes reaching it) of its end node, and so on.

Returns:

**S**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`n_edges`, `n_edges`)

**edges**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (`n_edges`, 2)

## Examples using `nocad.measures.edge_similarity`

!

[Similarity of drivers, sensors and edges](https://complexsystemsintelligence.github.io/nocad/auto_examples/05_measures/plot_03_similarity.html)

Similarity of drivers, sensors and edges
