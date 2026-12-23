> Zero pattern of the system matrix left[beginsmallmatrixA&B C&0endsmallmatrixright] in block-triangular order. Rows are the equations dot x_i, columns the states x_j.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_structure_matrix.html

# nocad.viz.plot_structure_matrix

nocad.viz.plot_structure_matrix(*adj*, *B=None*, *C=None*, *matching=None*, *order='scc'*, *ax=None*, *labels=None*, *title=None*, *design='path_finding'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/viz/structure.html#plot_structure_matrix)

Zero pattern of the system matrix $\left[\begin{smallmatrix}\mathbf{A}&\mathbf{B}\\
\mathbf{C}&\mathbf{0}\end{smallmatrix}\right]$ in block-triangular order.

Rows are the equations $\dot x_i$, columns the states $x_j$. With `order="scc"` states are sorted by a topological order of the strongly connected components (source components first), so $\mathbf{A}$ becomes block lower triangular and the diagonal blocks are the components; the entries of the control matching (green rings) form a transversal that, completed by the entries of $\mathbf{B}$, covers every row: the generic-rank condition of Lin’s theorem. Source blocks are outlined blue (they need a non-zero in $\mathbf{B}$), sink blocks vermilion (they need a non-zero in $\mathbf{C}$).

Parameters:

**B, C**[array_like](https://numpy.org/doc/stable/glossary.html#term-array_like), `optional`

Input and output matrices; designed by `design` when omitted.

**order**{“scc”, “natural”}

## Examples using `nocad.viz.plot_structure_matrix`

!

[The system matrix in block-triangular order](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_04_structure_matrix.html)

The system matrix in block-triangular order
