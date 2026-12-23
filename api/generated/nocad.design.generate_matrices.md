> State-space matrices of a controllable and observable system on a network. Adjacency matrix; numeric weights are kept in A=W^mathsf T. D is a zero matrix of shape (K, M).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.design.generate_matrices.html

# nocad.design.generate_matrices

nocad.design.generate_matrices(*adj*, *method='path_finding'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/design.html#generate_matrices)

State-space matrices of a controllable and observable system on a network.

Parameters:

**adj**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `sparse`, `shape` (`N`, `N`)

Adjacency matrix; numeric weights are kept in $\mathbf{A}=\mathbf{W}^{\mathsf T}$.

**method**{“path_finding”, “signal_sharing”, “minimum”, “matching”}

Returns:

**A, B, C, D**`arrays` (`sparse``if``adj``is``sparse`)

$\mathbf{D}$ is a zero matrix of shape (K, M).

Examples

```
>>> A, B, C, D = generate_matrices([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
>>> B.ravel(), C.ravel(), D.shape
(array([1., 0., 0.]), array([0., 0., 1.]), (1, 1))

```
