> A matching of a directed network. matched_by[i] = j if the edge x_j→ x_i is in the matching, -1 if x_i is unmatched (MATLAB matchedBy minus one). Matched edges as an (|M|, 2) array of (start, end) pairs.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.matching.Matching.html

# nocad.matching.Matching

classnocad.matching.Matching(*matched_by*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/matching.html#Matching)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A matching of a directed network.

Attributes:

**matched_by**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)`of``shape` (N,)

`matched_by[i]=j` if the edge $x_j\to x_i$ is in the matching, `-1` if $x_i$ is unmatched (MATLAB `matchedBy` minus one).

propertyedges

Matched edges as an `(|M|,2)` array of (start, end) pairs.

propertymatched

Nodes with an incoming matched edge.

propertymatches

`matches[j]=i` if $x_j\to x_i$ is matched, else `-1` (out-copy view).

propertysize

Number of matched edges $|\mathcal{M}|$.

propertyunmatched

Nodes without an incoming matched edge (driver candidates).
