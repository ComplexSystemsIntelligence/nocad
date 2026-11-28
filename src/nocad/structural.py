# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Controllability and observability tests: structural (graph) and numerical (rank).

A system :math:`(\mathbf{A},\mathbf{B})` is *controllable* if the state can be driven
from any initial value to any final value in finite time; Kalman's criterion asks for
:math:`\operatorname{rank}[\mathbf{B},\mathbf{A}\mathbf{B},\dots,\mathbf{A}^{N-1}\mathbf{B}]=N`.
A *structured* system fixes only the zero pattern of the matrices; it is *structurally
controllable* if almost all numerical realizations of the pattern are controllable.
Lin's theorem characterizes structural controllability by two graph conditions:

1. accessibility: every state can be reached from an input in the system graph;
2. no dilation: the generic rank of :math:`[\mathbf{A},\mathbf{B}]` is :math:`N`
   (a matching covers every state).

Observability is the dual property of :math:`(\mathbf{A}^{\mathsf T},\mathbf{C}^{\mathsf T})`.
"""

from __future__ import annotations

from collections import deque

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import maximum_bipartite_matching

from ._utils import check_random_state

__all__ = [
    "structural_rank",
    "is_structurally_controllable",
    "is_structurally_observable",
    "accessible_states",
    "controllability_matrix",
    "observability_matrix",
    "controllable_subspace_dimension",
    "generic_controllable_dimension",
    "is_controllable",
    "is_observable",
    "pbh_uncontrollable_modes",
    "control_centrality",
    "observe_centrality",
    "random_realization",
]


def _sp(M) -> sp.csr_array:
    if sp.issparse(M):
        out = sp.csr_array(M)
    else:
        out = sp.csr_array(np.atleast_2d(np.asarray(M, dtype=float)))
    out = out.copy()
    out.eliminate_zeros()
    return out


def structural_rank(M) -> int:
    """Generic (structural) rank of a matrix: the size of a maximum matching between its
    rows and columns through non-zero entries.

    Examples
    --------
    >>> structural_rank([[1, 1], [1, 1]]), structural_rank([[1, 0], [1, 0]])
    (2, 1)
    """
    S = _sp(M)
    if S.nnz == 0:
        return 0
    perm = maximum_bipartite_matching(sp.csr_array(S != 0, dtype=np.int8), perm_type="column")
    return int((np.asarray(perm) >= 0).sum())


def accessible_states(A, B) -> np.ndarray:
    r"""Boolean mask of the states reachable from the inputs in the graph of :math:`(\mathbf{A},\mathbf{B})`.

    Edges: input :math:`u_l\to x_i` if :math:`b_{il}\neq0`; state :math:`x_j\to x_i` if
    :math:`a_{ij}\neq0`.
    """
    A, B = _sp(A), _sp(B)
    n = A.shape[0]
    adj = sp.csr_array(A.T != 0)
    start = np.flatnonzero(np.asarray((B != 0).sum(axis=1)).ravel() > 0) if B.shape[1] else np.zeros(0, int)
    seen = np.zeros(n, dtype=bool)
    seen[start] = True
    q = deque(start.tolist())
    while q:
        u = q.popleft()
        for w in adj.indices[adj.indptr[u] : adj.indptr[u + 1]]:
            if not seen[w]:
                seen[w] = True
                q.append(w)
    return seen


def is_structurally_controllable(A, B) -> bool:
    r"""Lin's structural controllability test.

    Parameters
    ----------
    A : array-like or sparse, shape (N, N)
    B : array-like or sparse, shape (N, M)

    Returns
    -------
    bool
        ``True`` iff every state is accessible from the inputs and
        :math:`\operatorname{rank}_g[\mathbf{A},\mathbf{B}]=N`.

    References
    ----------
    .. [1] C.-T. Lin, "Structural controllability", IEEE Transactions on Automatic
       Control 19 (1974) 201--208.

    Examples
    --------
    >>> A = [[0, 0, 0], [1, 0, 0], [1, 0, 0]]   # x1 -> x2, x1 -> x3 (a dilation)
    >>> is_structurally_controllable(A, [[1], [0], [0]])
    False
    >>> is_structurally_controllable(A, [[1, 0], [0, 1], [0, 0]])
    True
    """
    A, B = _sp(A), _sp(B)
    n = A.shape[0]
    if B.shape[0] != n:
        raise ValueError("A and B must have the same number of rows")
    if n == 0:
        return True
    if not accessible_states(A, B).all():
        return False
    return structural_rank(sp.hstack([A, B], format="csr")) == n


def is_structurally_observable(A, C) -> bool:
    """Structural observability: structural controllability of the dual pair
    :math:`(\\mathbf{A}^{\\mathsf T},\\mathbf{C}^{\\mathsf T})`."""
    A, C = _sp(A), _sp(C)
    return is_structurally_controllable(sp.csr_array(A.T), sp.csr_array(C.T))


def controllability_matrix(A, B) -> np.ndarray:
    r"""Kalman controllability matrix
    :math:`[\mathbf{B},\mathbf{A}\mathbf{B},\dots,\mathbf{A}^{N-1}\mathbf{B}]` (dense)."""
    A = np.asarray(A.toarray() if sp.issparse(A) else A, dtype=float)
    B = np.asarray(B.toarray() if sp.issparse(B) else B, dtype=float)
    if B.ndim == 1:
        B = B[:, None]
    blocks = [B]
    for _ in range(A.shape[0] - 1):
        blocks.append(A @ blocks[-1])
    return np.hstack(blocks)


def observability_matrix(A, C) -> np.ndarray:
    r"""Kalman observability matrix
    :math:`[\mathbf{C};\mathbf{C}\mathbf{A};\dots;\mathbf{C}\mathbf{A}^{N-1}]` (dense)."""
    A = np.asarray(A.toarray() if sp.issparse(A) else A, dtype=float)
    C = np.asarray(C.toarray() if sp.issparse(C) else C, dtype=float)
    return controllability_matrix(A.T, np.atleast_2d(C).T).T


def controllable_subspace_dimension(A, B, tol: float | None = None) -> int:
    r"""Dimension of the controllable subspace of a numerical pair.

    Block Arnoldi iteration with full re-orthogonalization (the orthogonal
    controllability staircase): the Krylov space is built one orthonormal direction at a
    time, which is numerically far more reliable than the rank of the Kalman matrix.

    Examples
    --------
    >>> controllable_subspace_dimension([[0, 0], [1, 0]], [[1], [0]])
    2
    """
    A = A.toarray() if sp.issparse(A) else np.asarray(A, dtype=float)
    B = B.toarray() if sp.issparse(B) else np.asarray(B, dtype=float)
    if B.ndim == 1:
        B = B[:, None]
    n = A.shape[0]
    if n == 0 or B.size == 0:
        return 0
    scale = max(np.abs(A).max(initial=0.0), np.abs(B).max(initial=0.0), 1.0)
    tol = (n * 1e-10 * scale) if tol is None else tol
    Q = np.zeros((n, 0))
    block = B.copy()
    while True:
        new = []
        for v in block.T:
            w = v - Q @ (Q.T @ v)
            w = w - Q @ (Q.T @ w)  # second pass of Gram-Schmidt
            for q in new:
                w = w - q * (q @ w)
            nrm = np.linalg.norm(w)
            if nrm > tol:
                new.append(w / nrm)
        if not new:
            break
        N = np.column_stack(new)
        Q = np.column_stack([Q, N])
        if Q.shape[1] >= n:
            break
        block = A @ N
    return int(min(Q.shape[1], n))


def random_realization(M, random_state=None, low: float = 0.5, high: float = 1.5):
    """Random numerical realization of a zero pattern: magnitudes in ``[low, high]``, random signs."""
    rng = check_random_state(random_state)
    S = sp.coo_array(_sp(M))
    vals = rng.uniform(low, high, S.nnz) * rng.choice([-1.0, 1.0], S.nnz)
    return sp.csr_array((vals, (S.row, S.col)), shape=S.shape)


def generic_controllable_dimension(A, B, n_trials: int = 2, random_state=0) -> int:
    r"""Generic dimension of the controllable subspace of a structured pair.

    The maximum of :func:`controllable_subspace_dimension` over ``n_trials`` random
    realizations of the zero patterns; with probability one a single trial already
    attains the generic value (Hosoe's generic dimension).
    """
    rng = check_random_state(random_state)
    A, B = _sp(A), _sp(B)
    best = 0
    for _ in range(n_trials):
        d = controllable_subspace_dimension(random_realization(A, rng), random_realization(B, rng))
        best = max(best, d)
    return best


def is_controllable(A, B, method: str = "structural", tol: float | None = None, random_state=0) -> bool:
    r"""Controllability of :math:`(\mathbf{A},\mathbf{B})`.

    Parameters
    ----------
    method : {"structural", "kalman", "generic"}
        ``"structural"``: Lin's graph test on the zero patterns (exact, fast);
        ``"kalman"``: rank test on the given numerical matrices (controllable subspace);
        ``"generic"``: rank test on a random realization of the patterns.

    Examples
    --------
    >>> A = [[-1, 0], [1, -1]]
    >>> is_controllable(A, [[1], [0]]), is_controllable(A, [[0], [1]])
    (True, False)
    """
    n = A.shape[0] if sp.issparse(A) else np.shape(A)[0]
    if method == "structural":
        return is_structurally_controllable(A, B)
    if method == "kalman":
        return controllable_subspace_dimension(A, B, tol) == n
    if method == "generic":
        return generic_controllable_dimension(A, B, random_state=random_state) == n
    raise ValueError(f"unknown method {method!r}")


def is_observable(A, C, method: str = "structural", tol: float | None = None, random_state=0) -> bool:
    """Observability of :math:`(\\mathbf{A},\\mathbf{C})`; dual of :func:`is_controllable`."""
    A = A.toarray() if sp.issparse(A) and method != "structural" else A
    if method == "structural":
        return is_structurally_observable(A, C)
    At = np.asarray(A, dtype=float).T
    Ct = (C.toarray() if sp.issparse(C) else np.atleast_2d(np.asarray(C, dtype=float))).T
    return is_controllable(At, Ct, method=method, tol=tol, random_state=random_state)


def pbh_uncontrollable_modes(A, B, tol: float = 1e-8) -> np.ndarray:
    r"""Eigenvalues :math:`\lambda` of :math:`\mathbf{A}` with
    :math:`\operatorname{rank}[\mathbf{A}-\lambda\mathbf{I},\mathbf{B}]<N` (PBH test)."""
    A = A.toarray() if sp.issparse(A) else np.asarray(A, dtype=float)
    B = B.toarray() if sp.issparse(B) else np.asarray(B, dtype=float)
    n = A.shape[0]
    lams = np.linalg.eigvals(A)
    bad = []
    for lam in np.unique(np.round(lams, 10)):
        s = np.linalg.svd(np.hstack([A - lam * np.eye(n), B]), compute_uv=False)
        if s[-1] < tol * max(1.0, s[0]):
            bad.append(lam)
    return np.asarray(bad)


def control_centrality(A, B=None, nodes=None, method: str = "generic", random_state=0) -> np.ndarray:
    r"""Control centrality: generic dimension of the controllable subspace from one node.

    Parameters
    ----------
    A : array-like or sparse, shape (N, N)
        State-transition matrix (structure, or weights for ``method="sprank"``).
    B : array-like, optional
        If given, centralities are computed for its driver nodes only (MATLAB
        ``controlCentrality``); other entries are zero.
    nodes : array-like of int, optional
        Nodes to evaluate (overrides ``B``); default all nodes.
    method : {"generic", "sprank"}
        ``"generic"``: dimension of the controllable subspace of a random realization
        (Liu et al. 2012, Hosoe's generic dimension); ``"sprank"``: structural rank of the
        numerically computed Kalman matrix, as in the MATLAB toolbox (an upper bound).

    Returns
    -------
    cc : ndarray of shape (N,)

    References
    ----------
    .. [1] Y.-Y. Liu, J.-J. Slotine, A.-L. Barabási, "Control centrality and
       hierarchical structure in complex networks", PLoS ONE 7 (2012) e44459.

    Examples
    --------
    >>> A = [[0, 0, 0], [1, 0, 0], [0, 1, 0]]   # chain x1 -> x2 -> x3
    >>> control_centrality(A)
    array([3, 2, 1])
    """
    A = _sp(A)
    n = A.shape[0]
    if nodes is None:
        if B is not None:
            nodes = np.flatnonzero(np.asarray((_sp(B) != 0).sum(axis=1)).ravel() > 0)
        else:
            nodes = np.arange(n)
    nodes = np.asarray(nodes, dtype=int)
    cc = np.zeros(n, dtype=int)
    rng = check_random_state(random_state)
    adj = sp.csr_array(A.T != 0)
    for i in nodes:
        reach = _reach_from(adj, i)
        idx = np.flatnonzero(reach)
        sub = A[idx][:, idx]
        b = np.zeros((idx.size, 1))
        b[np.searchsorted(idx, i), 0] = 1.0
        if method == "generic":
            cc[i] = controllable_subspace_dimension(random_realization(sub, rng), b)
        elif method == "sprank":
            cc[i] = structural_rank(controllability_matrix(sub, b))
        else:
            raise ValueError(f"unknown method {method!r}")
    return cc


def observe_centrality(A, C=None, nodes=None, method: str = "generic", random_state=0) -> np.ndarray:
    """Observe centrality: control centrality of the dual system (MATLAB ``observeCentrality``)."""
    A = _sp(A)
    Bt = None if C is None else sp.csr_array(_sp(C).T)
    return control_centrality(sp.csr_array(A.T), Bt, nodes=nodes, method=method, random_state=random_state)


def _reach_from(adj: sp.csr_array, start: int) -> np.ndarray:
    seen = np.zeros(adj.shape[0], dtype=bool)
    seen[start] = True
    q = deque([start])
    while q:
        u = q.popleft()
        for w in adj.indices[adj.indptr[u] : adj.indptr[u + 1]]:
            if not seen[w]:
                seen[w] = True
                q.append(w)
    return seen
