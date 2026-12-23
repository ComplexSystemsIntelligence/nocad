> Lin’s structural controllability test. True iff every state is accessible from the inputs and rank_g[A,B]=N. C.-T. Lin, “Structural controllability”, IEEE Transactions on Automatic Control 19 (1974) 201–208.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.structural.is_structurally_controllable.html

# nocad.structural.is_structurally_controllable

nocad.structural.is_structurally_controllable(*A*, *B*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/structural.html#is_structurally_controllable)

Lin’s structural controllability test.

Parameters:

**A**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `sparse`, `shape` (`N`, `N`)

**B**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like) or `sparse`, `shape` (`N`, `M`)

Returns:

[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values)

`True` iff every state is accessible from the inputs and $\operatorname{rank}_g[\mathbf{A},\mathbf{B}]=N$.

References

[1]

C.-T. Lin, “Structural controllability”, IEEE Transactions on Automatic Control 19 (1974) 201–208.

Examples

```
>>> A = [[0, 0, 0], [1, 0, 0], [1, 0, 0]]   # x1 -> x2, x1 -> x3 (a dilation)
>>> is_structurally_controllable(A, [[1], [0], [0]])
False
>>> is_structurally_controllable(A, [[1, 0], [0, 1], [0, 0]])
True

```
