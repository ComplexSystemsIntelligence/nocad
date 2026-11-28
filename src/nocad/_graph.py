# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Conversion between the representations of a network of state variables.

The network :math:`\mathcal{G}` of a linear system :math:`\dot{\mathbf{x}}=\mathbf{A}\mathbf{x}+\dots`
has an edge :math:`x_j\to x_i` whenever :math:`a_{ij}\neq 0`. Its adjacency matrix
(``adj``, rows are start nodes) is therefore the transpose of :math:`\mathbf{A}`.
"""

from __future__ import annotations

import numpy as np
import scipy.sparse as sp

__all__ = [
    "as_adjacency",
    "node_labels",
    "resolve_labels",
    "resolve_pos",
    "adjacency_to_state_matrix",
    "state_matrix_to_adjacency",
    "edge_list",
    "to_networkx",
    "n_nodes",
]


def _is_networkx(G) -> bool:
    return type(G).__module__.startswith("networkx")


def as_adjacency(G, *, weighted: bool = False) -> sp.csr_array:
    """Return the adjacency matrix of a network as a sparse CSR array.

    Parameters
    ----------
    G : array-like, sparse matrix, networkx.DiGraph or pandas.DataFrame
        Square matrix with ``G[i, j] != 0`` iff there is an edge :math:`x_i\\to x_j`,
        or a directed networkx graph (nodes in insertion order).
    weighted : bool, default=False
        Keep the numeric weights; otherwise a boolean structure is returned.

    Returns
    -------
    adj : scipy.sparse.csr_array of shape (N, N)

    Examples
    --------
    >>> adj = as_adjacency([[0, 1], [0, 0]])
    >>> adj.toarray()
    array([[False,  True],
           [False, False]])
    """
    if _is_networkx(G):
        import networkx as nx

        M = nx.to_scipy_sparse_array(G, nodelist=list(G.nodes()), weight="weight" if weighted else None)
        M = sp.csr_array(M)
    elif hasattr(G, "to_numpy") and hasattr(G, "columns"):
        M = sp.csr_array(np.asarray(G.to_numpy(), dtype=float))
    elif sp.issparse(G):
        M = sp.csr_array(G)
    else:
        M = sp.csr_array(np.asarray(G, dtype=float))
    if M.shape[0] != M.shape[1]:
        raise ValueError(f"adjacency matrix must be square, got shape {M.shape}")
    M = M.copy()
    M.eliminate_zeros()
    if weighted:
        return M.astype(float)
    out = sp.csr_array(M != 0)
    out.sort_indices()
    return out


def n_nodes(G) -> int:
    """Number of nodes (state variables) of a network."""
    if _is_networkx(G):
        return G.number_of_nodes()
    return int(np.shape(G)[0]) if not sp.issparse(G) else int(G.shape[0])


def node_labels(G, prefix: str = "x", start: int = 1) -> list[str]:
    """Labels of the nodes: networkx node names, DataFrame index, or ``x1, x2, ...``.

    Examples
    --------
    >>> node_labels([[0, 1], [1, 0]])
    ['x1', 'x2']
    """
    if _is_networkx(G):
        return [str(v) for v in G.nodes()]
    if hasattr(G, "index") and hasattr(G, "columns"):
        return [str(v) for v in G.index]
    return [f"{prefix}{i + start}" for i in range(n_nodes(G))]


def resolve_labels(G, labels=None):
    """Labels to draw: ``False`` stays ``False``, given labels are used as strings, and
    otherwise the node names of the input (:func:`node_labels`)."""
    if labels is False:
        return False
    if labels is None:
        return node_labels(G)
    return [str(v) for v in labels]


def resolve_pos(G, pos):
    """Positions as an ``(N, 2)`` array.

    ``pos`` may be an array, a mapping from node to coordinates in the NetworkX style
    (keys: the nodes of a networkx graph, the labels, or the integer indices), or None.

    Examples
    --------
    >>> resolve_pos([[0, 1], [0, 0]], {"x1": (0, 0), "x2": (1, 0)}).tolist()
    [[0.0, 0.0], [1.0, 0.0]]
    """
    if pos is None:
        return None
    if isinstance(pos, dict):
        n = n_nodes(G)
        keys = list(G.nodes()) if _is_networkx(G) else list(range(n))
        names = node_labels(G)
        out = np.zeros((n, 2))
        for i in range(n):
            for key in (keys[i], names[i], i):
                if key in pos:
                    out[i] = np.asarray(pos[key], dtype=float)[:2]
                    break
            else:
                raise KeyError(f"no position for node {names[i]!r}")
        return out
    return np.asarray(pos, dtype=float)


def adjacency_to_state_matrix(adj, weighted: bool = False):
    """Structure (or weights) of :math:`\\mathbf{A}=\\mathbf{W}^{\\mathsf T}` from the adjacency matrix."""
    return sp.csr_array(as_adjacency(adj, weighted=weighted).T)


def state_matrix_to_adjacency(A, weighted: bool = False):
    """Adjacency matrix :math:`\\mathbf{W}=\\mathbf{A}^{\\mathsf T}` of the state variables."""
    return sp.csr_array(as_adjacency(A, weighted=weighted).T)


def edge_list(adj) -> np.ndarray:
    """Edges as an ``(E, 2)`` int array of (start, end) pairs, row-major order."""
    A = sp.coo_array(as_adjacency(adj))
    order = np.lexsort((A.col, A.row))
    return np.column_stack([A.row[order], A.col[order]]).astype(int)


def to_networkx(adj, labels=None):
    """Directed networkx graph of the network (node attribute ``label``)."""
    import networkx as nx

    A = as_adjacency(adj)
    G = nx.DiGraph()
    n = A.shape[0]
    labels = labels if labels is not None else node_labels(A)
    for i in range(n):
        G.add_node(i, label=labels[i])
    G.add_edges_from(map(tuple, edge_list(A)))
    return G
