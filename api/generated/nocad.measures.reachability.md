> Reachability matrix: R[i, j] is True iff x_j can be reached from x_i (every node reaches itself).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.reachability.html

# nocad.measures.reachability

nocad.measures.reachability(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/similarity.html#reachability)

Reachability matrix: `R[i,j]` is True iff $x_j$ can be reached from $x_i$ (every node reaches itself).

Examples

```
>>> reachability([[0, 1], [0, 0]]).astype(int)
array([[1, 1],
       [0, 1]])

```
