# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Structural heuristics for additional driver and sensor nodes: set covering and centrality.

A configuration found by maximum matching ensures controllability and observability
with very few inputs and outputs, so the relative order of the system (the distance
of the states from the nearest driver, or to the nearest sensor) becomes large.
These heuristics add nodes until every state is within a required distance
:math:`r_{\max}`:

* grassroot set covering: the sets of states reachable within :math:`r_{\max}` steps
  from every node are covered greedily (controllability is *not* guaranteed);
* retrofit set covering: the same, keeping the nodes of the matching-based design;
* centrality-based retrofit: in every control region that violates the bound, the
  node with the largest product of betweenness and closeness is added.

All functions work on drivers; pass the reversed network for sensors.
"""

from __future__ import annotations

import numpy as np
import scipy.sparse as sp

from .._graph import as_adjacency
from ..distances import control_depth, control_regions

__all__ = ["reach_within", "greedy_set_cover", "set_cover", "set_cover_except", "centrality_retrofit"]


def reach_within(adj, r_max: int) -> np.ndarray:
    r"""Boolean matrix ``R[i, j]``: :math:`x_j` is reachable from :math:`x_i` in at most
    :math:`r_{\max}` steps (every node reaches itself)."""
    A = as_adjacency(adj)
    n = A.shape[0]
    I = sp.identity(n, dtype=bool, format="csr")
    step = sp.csr_array((A + I) > 0, dtype=np.int32)
    R = sp.csr_array(I, dtype=np.int32)
    for _ in range(int(r_max)):
        R = sp.csr_array((R @ step) > 0, dtype=np.int32)
    return R.toarray().astype(bool)


def greedy_set_cover(sets: np.ndarray, universe: np.ndarray | None = None, fixed=()) -> np.ndarray:
    """Greedy (Chvátal) set cover.

    Parameters
    ----------
    sets : ndarray of bool, shape (n_sets, n_elements)
    universe : ndarray of bool, shape (n_elements,), optional
        Elements to cover (all by default).
    fixed : array-like of int
        Sets that are selected beforehand.

    Returns
    -------
    selected : ndarray of int (fixed sets first, then in the order of selection)

    Examples
    --------
    >>> S = np.array([[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1]], dtype=bool)
    >>> greedy_set_cover(S)
    array([0, 2])
    """
    sets = np.asarray(sets, dtype=bool)
    todo = np.ones(sets.shape[1], dtype=bool) if universe is None else np.asarray(universe, dtype=bool).copy()
    selected = [int(f) for f in fixed]
    for f in selected:
        todo &= ~sets[f]
    while todo.any():
        gain = (sets & todo).sum(axis=1)
        gain[selected] = -1
        best = int(np.argmax(gain))
        if gain[best] <= 0:
            break  # remaining elements cannot be covered
        selected.append(best)
        todo &= ~sets[best]
    return np.asarray(selected, dtype=int)


def set_cover(adj, r_max: int) -> np.ndarray:
    r"""Grassroot set covering (MATLAB ``setCover``): nodes whose :math:`r_{\max}`-step reach
    covers the network. Structural controllability is not guaranteed.

    Examples
    --------
    >>> set_cover([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]], 1)
    array([0, 2])
    """
    return np.sort(greedy_set_cover(reach_within(adj, r_max)))


def set_cover_except(adj, r_max: int, selected) -> np.ndarray:
    """Retrofit set covering (MATLAB ``setCoverExcept``): keep ``selected`` and cover the rest."""
    sel = np.asarray(selected, dtype=int)
    return np.sort(np.unique(greedy_set_cover(reach_within(adj, r_max), fixed=sel)))


def _scores(sub: sp.csr_array) -> np.ndarray:
    import networkx as nx

    from .._graph import to_networkx
    from ..measures.network import closeness_centrality

    G = to_networkx(sub)
    bc = nx.betweenness_centrality(G, normalized=True)
    b = np.array([bc[i] for i in range(sub.shape[0])])
    c = closeness_centrality(sub)["out"]
    return b, c


def centrality_retrofit(adj, nodes, r_max: int, max_rounds: int | None = None) -> np.ndarray:
    r"""Centrality-based retrofit (MATLAB ``analyseComponents``).

    The states are assigned to their nearest configured node (control regions). In every
    region whose largest distance exceeds :math:`r_{\max}` (and among the states that no
    configured node reaches) the node maximizing :math:`B(i)\,C^{out}(i)` in the induced
    subnetwork is added, where :math:`B` is the normalized betweenness and :math:`C^{out}`
    the out-closeness. The rounds repeat until the bound holds.

    Notes
    -----
    The MATLAB function recurses into each region with the old and the new node; here the
    whole network is re-partitioned after every round, which gives the same result when
    the regions do not interact and always terminates.
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    chosen = set(int(v) for v in np.asarray(nodes, dtype=int))
    rounds = 0
    while True:
        depth = control_depth(A, sorted(chosen))
        region = control_regions(A, sorted(chosen))
        groups = []
        for a in sorted(chosen):
            idx = np.flatnonzero(region == a)
            if idx.size and depth[idx].max() > r_max:
                groups.append(idx)
        lost = np.flatnonzero(region < 0)
        if lost.size:
            groups.append(lost)
        if not groups or len(chosen) >= n:
            break
        for idx in groups:
            sub = sp.csr_array(A[idx][:, idx])
            b, c = _scores(sub)
            score = b * c + 1e-9 * c  # closeness breaks ties when no shortest path passes a node
            score[np.isin(idx, list(chosen))] = -np.inf
            if np.all(~np.isfinite(score)):
                continue
            chosen.add(int(idx[int(np.argmax(score))]))
        rounds += 1
        if max_rounds is not None and rounds >= max_rounds:
            break
    return np.asarray(sorted(chosen), dtype=int)
