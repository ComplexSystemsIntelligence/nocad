# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Maximum matching of a directed network and its matching-invariant structure.

A *matching* :math:`\mathcal{M}` of a directed network is a set of edges no two of
which share a start node or an end node. In the bipartite representation every node
:math:`x_i` is split into an out-copy :math:`x_i^+` and an in-copy :math:`x_i^-`, and an
edge :math:`x_j\to x_i` joins :math:`x_j^+` and :math:`x_i^-`; a directed matching is an
ordinary matching of this bipartite graph. A node is *matched* when an edge of the
matching ends in it. Liu, Slotine and Barabási showed that the unmatched nodes of a
maximum matching are a minimum set of driver nodes (their *minimum input theorem*).

Maximum matchings are not unique. Two results describe what all of them share:

* node roles (Jia et al. 2013): a node is a driver node in *every* minimum driver set
  (critical), in *some* (intermittent) or in *none* (redundant);
* edge classes (Liu et al. 2011): an edge belongs to *every* maximum matching
  (critical), to *some* (ordinary) or to *none* (redundant).

Both are computed here from one maximum matching with alternating-path arguments
(Dulmage--Mendelsohn decomposition) instead of enumerating the matchings.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components, maximum_bipartite_matching

from ._graph import as_adjacency, edge_list

__all__ = [
    "Matching",
    "maximum_matching",
    "matching_size",
    "node_roles",
    "edge_classes",
    "all_maximum_matchings",
    "NODE_ROLES",
    "EDGE_CLASSES",
]

NODE_ROLES = ("critical", "intermittent", "redundant")
EDGE_CLASSES = ("critical", "ordinary", "redundant")


@dataclass
class Matching:
    r"""A matching of a directed network.

    Attributes
    ----------
    matched_by : ndarray of shape (N,)
        ``matched_by[i] = j`` if the edge :math:`x_j\to x_i` is in the matching,
        ``-1`` if :math:`x_i` is unmatched (MATLAB ``matchedBy`` minus one).
    """

    matched_by: np.ndarray

    @property
    def n_nodes(self) -> int:
        return int(self.matched_by.size)

    @property
    def size(self) -> int:
        """Number of matched edges :math:`|\\mathcal{M}|`."""
        return int((self.matched_by >= 0).sum())

    @property
    def matched(self) -> np.ndarray:
        """Nodes with an incoming matched edge."""
        return np.flatnonzero(self.matched_by >= 0)

    @property
    def unmatched(self) -> np.ndarray:
        """Nodes without an incoming matched edge (driver candidates)."""
        return np.flatnonzero(self.matched_by < 0)

    @property
    def matches(self) -> np.ndarray:
        """``matches[j] = i`` if :math:`x_j\\to x_i` is matched, else ``-1`` (out-copy view)."""
        out = np.full(self.n_nodes, -1, dtype=int)
        ends = self.matched
        out[self.matched_by[ends]] = ends
        return out

    @property
    def edges(self) -> np.ndarray:
        """Matched edges as an ``(|M|, 2)`` array of (start, end) pairs."""
        ends = self.matched
        return np.column_stack([self.matched_by[ends], ends]).astype(int)

    def is_perfect(self) -> bool:
        return self.size == self.n_nodes

    def copy(self) -> Matching:
        return Matching(self.matched_by.copy())


def maximum_matching(adj) -> Matching:
    r"""Maximum matching of a directed network (Hopcroft--Karp).

    Parameters
    ----------
    adj : array-like or sparse, shape (N, N)
        Adjacency matrix, ``adj[j, i] != 0`` iff :math:`x_j\to x_i`.

    Returns
    -------
    Matching

    Notes
    -----
    The directed matching is the maximum matching of the bipartite graph
    :math:`(\{x_j^+\},\{x_i^-\},\mathcal{E})`; SciPy's Hopcroft--Karp implementation runs in
    :math:`O(|\mathcal{E}|\sqrt{N})`. The unmatched nodes are the driver nodes of the
    minimum input theorem [1]_; the unmatched nodes of the reversed network are the
    sensor nodes [2]_.

    References
    ----------
    .. [1] Y.-Y. Liu, J.-J. Slotine, A.-L. Barabási, "Controllability of complex
       networks", Nature 473 (2011) 167--173.
    .. [2] Y.-Y. Liu, J.-J. Slotine, A.-L. Barabási, "Observability of complex
       systems", PNAS 110 (2013) 2460--2465.

    Examples
    --------
    >>> m = maximum_matching([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 1], [0, 0, 0, 0]])
    >>> m.size, m.unmatched
    (3, array([3]))
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    if n == 0 or A.nnz == 0:
        return Matching(np.full(n, -1, dtype=int))
    # perm[i] = row (start node) matched to column (end node) i
    perm = maximum_bipartite_matching(sp.csr_array(A, dtype=np.int8), perm_type="row")
    return Matching(np.asarray(perm, dtype=int))


def matching_size(adj) -> int:
    """Size of a maximum matching, i.e. the generic rank of :math:`\\mathbf{A}`."""
    return maximum_matching(adj).size


def _predecessors(A: sp.csr_array):
    T = sp.csr_array(A.T)
    return T.indptr, T.indices


def node_roles(adj, matching: Matching | None = None) -> np.ndarray:
    r"""Role of every node across all maximum matchings (Jia et al. 2013).

    Parameters
    ----------
    adj : array-like or sparse, shape (N, N)
    matching : Matching, optional
        A maximum matching; computed if omitted.

    Returns
    -------
    roles : ndarray of str, shape (N,)
        ``"critical"`` (driver node in every minimum driver set), ``"intermittent"``
        (in some) or ``"redundant"`` (in none).

    Notes
    -----
    With a perfect matching one driver node suffices and any node may be it, so all
    nodes are intermittent. A node with an incoming edge :math:`x_j\to x_i` can always be matched (if it is
    unmatched, swap the matched edge of :math:`x_j^+` for :math:`x_j\to x_i`), so the
    critical nodes are exactly the nodes with zero in-degree. A node is unmatched in
    *some* maximum matching iff it can be reached from an unmatched node by an even
    alternating path :math:`x_u^- - x_j^+ = x_v^-`; the breadth-first search over these
    steps runs in :math:`O(|\mathcal{E}|)`.

    References
    ----------
    .. [1] T. Jia, Y.-Y. Liu, E. Csóka, M. Pósfai, J.-J. Slotine, A.-L. Barabási,
       "Emergence of bimodality in controlling complex networks", Nature
       Communications 4 (2013) 2002.

    Examples
    --------
    >>> node_roles([[0, 1, 1], [0, 0, 0], [0, 0, 0]])
    array(['critical', 'intermittent', 'intermittent'], dtype='<U12')
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    m = matching if matching is not None else maximum_matching(A)
    matches = m.matches
    pptr, pind = _predecessors(A)
    can_be_unmatched = np.zeros(n, dtype=bool)
    queue = deque(m.unmatched.tolist())
    can_be_unmatched[m.unmatched] = True
    while queue:
        u = queue.popleft()
        for j in pind[pptr[u] : pptr[u + 1]]:
            v = matches[j]
            if v >= 0 and not can_be_unmatched[v]:
                can_be_unmatched[v] = True
                queue.append(v)
    indeg = np.diff(pptr)
    if n and m.size == n:  # perfect matching: N_D = 1 and any node may be the driver
        return np.full(n, "intermittent", dtype="<U12")
    roles = np.full(n, "redundant", dtype="<U12")
    roles[can_be_unmatched] = "intermittent"
    roles[indeg == 0] = "critical"
    return roles


def edge_classes(adj, matching: Matching | None = None) -> dict[tuple[int, int], str]:
    r"""Class of every edge across all maximum matchings (Liu et al. 2011).

    Returns
    -------
    classes : dict mapping (start, end) to ``"critical"`` (in every maximum matching:
        removing it increases the number of driver nodes), ``"ordinary"`` (in some) or
        ``"redundant"`` (in none: removing it never changes the driver nodes).

    Notes
    -----
    Orient the bipartite graph: non-matching edges :math:`x_j^+\to x_i^-`, matching edges
    :math:`x_i^-\to x_j^+`. An edge belongs to some maximum matching iff it is matched, or
    lies on an alternating cycle (its endpoints are in one strongly connected component
    of the oriented graph), or on an even alternating path from a free vertex (its tail
    is reachable from a free out-copy, or its head reaches a free in-copy). A matched edge
    avoids some maximum matching under the same conditions. This is the linear-time
    characterization of maximally matchable edges (Tassa 2012).

    Examples
    --------
    >>> c = edge_classes([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    >>> c[(0, 1)], c[(1, 2)]
    ('critical', 'critical')
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    m = matching if matching is not None else maximum_matching(A)
    E = edge_list(A)
    if E.size == 0:
        return {}
    mb = m.matched_by
    is_matched = mb[E[:, 1]] == E[:, 0]
    # vertices: out-copies 0..n-1, in-copies n..2n-1
    src = np.where(is_matched, n + E[:, 1], E[:, 0])
    dst = np.where(is_matched, E[:, 0], n + E[:, 1])
    D = sp.csr_array((np.ones(E.shape[0], dtype=bool), (src, dst)), shape=(2 * n, 2 * n))
    _, scc = connected_components(D, directed=True, connection="strong")
    matches = m.matches
    free_out = np.flatnonzero(matches < 0)
    free_in = n + m.unmatched
    reach_from_free_out = _bfs(D, free_out)
    reach_to_free_in = _bfs(sp.csr_array(D.T), free_in)
    out = {}
    for (j, i), matched in zip(E, is_matched, strict=True):
        u, v = j, n + i
        flexible = scc[u] == scc[v] or reach_from_free_out[u] or reach_to_free_in[v]
        if matched:
            out[(int(j), int(i))] = "ordinary" if flexible else "critical"
        else:
            out[(int(j), int(i))] = "ordinary" if flexible else "redundant"
    return out


def _bfs(G: sp.csr_array, starts) -> np.ndarray:
    seen = np.zeros(G.shape[0], dtype=bool)
    starts = np.asarray(starts, dtype=int)
    seen[starts] = True
    queue = deque(starts.tolist())
    indptr, indices = G.indptr, G.indices
    while queue:
        u = queue.popleft()
        for w in indices[indptr[u] : indptr[u + 1]]:
            if not seen[w]:
                seen[w] = True
                queue.append(w)
    return seen


def all_maximum_matchings(adj, limit: int = 10000) -> list[Matching]:
    """Enumerate the maximum matchings of a small network (for teaching and tests).

    Backtracking over end nodes; stops after ``limit`` matchings. Use only for
    networks with a few dozen edges.

    Examples
    --------
    >>> len(all_maximum_matchings([[0, 1, 1], [0, 0, 0], [0, 0, 0]]))
    2
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    target = maximum_matching(A).size
    pptr, pind = _predecessors(A)
    preds = [list(pind[pptr[i] : pptr[i + 1]]) for i in range(n)]
    used = np.zeros(n, dtype=bool)
    current = np.full(n, -1, dtype=int)
    result: list[Matching] = []

    def rec(i: int, size: int):
        if len(result) >= limit:
            return
        if size + (n - i) < target:
            return
        if i == n:
            if size == target:
                result.append(Matching(current.copy()))
            return
        for j in preds[i]:
            if not used[j]:
                used[j] = True
                current[i] = j
                rec(i + 1, size + 1)
                current[i] = -1
                used[j] = False
        rec(i + 1, size)

    rec(0, 0)
    return result
