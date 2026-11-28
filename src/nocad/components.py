# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Strongly connected components and the condensation of a network.

A strongly connected component (SCC) is a maximal set of nodes in which every node
can be reached from every other one. Contracting every SCC to a single node gives
the *condensation*, a directed acyclic graph. Its sources (*source* or *root* SCCs,
no incoming edges) must contain a driver node, its sinks (*sink* or *top* SCCs, no
outgoing edges) a sensor node; this is the accessibility half of Lin's structural
controllability theorem.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components

from ._graph import as_adjacency

__all__ = [
    "Condensation",
    "strongly_connected_components",
    "components",
    "condensation",
    "source_components",
    "sink_components",
    "topological_order",
    "is_trivial_component",
]


def strongly_connected_components(adj) -> np.ndarray:
    """Label of the strongly connected component of every node.

    Labels are ``0..p-1`` in a topological order of the condensation: every edge
    between two components goes from a smaller to a larger label.

    Parameters
    ----------
    adj : array-like or sparse, shape (N, N)

    Returns
    -------
    labels : ndarray of shape (N,)

    Examples
    --------
    >>> strongly_connected_components([[0, 1, 0], [1, 0, 1], [0, 0, 0]])
    array([0, 0, 1])
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    if n == 0:
        return np.zeros(0, dtype=int)
    _, raw = connected_components(A, directed=True, connection="strong")
    p = raw.max() + 1
    # condensation edges between raw labels, then a topological order (Kahn)
    C = sp.coo_array(A)
    a, b = raw[C.row], raw[C.col]
    keep = a != b
    D = sp.csr_array((np.ones(keep.sum(), dtype=bool), (a[keep], b[keep])), shape=(p, p))
    order = _kahn(D, key=_first_node(raw, p))
    relabel = np.empty(p, dtype=int)
    relabel[order] = np.arange(p)
    return relabel[raw]


def components(adj) -> tuple[np.ndarray, np.ndarray]:
    """MATLAB NOCAD ``components``: component index of every node and component sizes."""
    labels = strongly_connected_components(adj)
    return labels, np.bincount(labels) if labels.size else np.zeros(0, dtype=int)


def _first_node(raw, p):
    first = np.full(p, np.iinfo(np.int64).max)
    np.minimum.at(first, raw, np.arange(raw.size))
    return first


def _kahn(D: sp.csr_array, key=None) -> np.ndarray:
    """Topological order of a DAG; ties broken by ``key`` (smallest first)."""
    import heapq

    p = D.shape[0]
    indeg = np.asarray(D.sum(axis=0)).ravel().astype(int)
    key = np.arange(p) if key is None else np.asarray(key)
    heap = [(key[v], v) for v in range(p) if indeg[v] == 0]
    heapq.heapify(heap)
    order = []
    indptr, indices = D.indptr, D.indices
    while heap:
        _, v = heapq.heappop(heap)
        order.append(v)
        for w in indices[indptr[v] : indptr[v + 1]]:
            indeg[w] -= 1
            if indeg[w] == 0:
                heapq.heappush(heap, (key[w], w))
    if len(order) != p:  # pragma: no cover - a condensation is always acyclic
        raise ValueError("graph is not acyclic")
    return np.asarray(order, dtype=int)


@dataclass
class Condensation:
    """Condensation of a network.

    Attributes
    ----------
    labels : ndarray of shape (N,)
        Component of every node (topologically ordered labels).
    dag : scipy.sparse.csr_array of shape (p, p)
        Edges between components.
    sizes : ndarray of shape (p,)
        Number of nodes in every component.
    members : list of ndarray
        Nodes of every component.
    nontrivial : ndarray of bool, shape (p,)
        Component contains a cycle (more than one node, or one node with a self-loop).
    sources, sinks : ndarray of int
        Components without incoming / outgoing edges in the condensation.
    """

    labels: np.ndarray
    dag: sp.csr_array
    sizes: np.ndarray
    members: list
    nontrivial: np.ndarray
    sources: np.ndarray
    sinks: np.ndarray

    @property
    def n_components(self) -> int:
        return int(self.sizes.size)


def condensation(adj) -> Condensation:
    """Contract every strongly connected component to a node.

    Examples
    --------
    >>> c = condensation([[0, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
    >>> c.labels, c.sources, c.sinks
    (array([0, 0, 1, 1]), array([0]), array([1]))
    """
    A = as_adjacency(adj)
    labels = strongly_connected_components(A)
    p = int(labels.max()) + 1 if labels.size else 0
    C = sp.coo_array(A)
    a, b = labels[C.row], labels[C.col]
    keep = a != b
    dag = sp.csr_array((np.ones(keep.sum(), dtype=bool), (a[keep], b[keep])), shape=(p, p))
    dag.sum_duplicates()
    sizes = np.bincount(labels, minlength=p)
    members = [np.flatnonzero(labels == c) for c in range(p)]
    loops = np.asarray(A.diagonal()).astype(bool)
    nontrivial = (sizes > 1) | np.array([bool(loops[m].any()) for m in members], dtype=bool)
    indeg = np.asarray(dag.sum(axis=0)).ravel()
    outdeg = np.asarray(dag.sum(axis=1)).ravel()
    return Condensation(
        labels=labels,
        dag=dag,
        sizes=sizes,
        members=members,
        nontrivial=nontrivial,
        sources=np.flatnonzero(indeg == 0),
        sinks=np.flatnonzero(outdeg == 0),
    )


def source_components(adj) -> list[np.ndarray]:
    """Node sets of the source (root) SCCs: no incoming edge from outside.

    Every source SCC must contain at least one driver node (accessibility).
    """
    c = condensation(adj)
    return [c.members[k] for k in c.sources]


def sink_components(adj) -> list[np.ndarray]:
    """Node sets of the sink (top) SCCs: no outgoing edge to the outside.

    Every sink SCC must contain at least one sensor node.
    """
    c = condensation(adj)
    return [c.members[k] for k in c.sinks]


def topological_order(adj) -> np.ndarray:
    """Order of the nodes in which every edge between components points forward.

    Nodes of the same SCC are contiguous and keep their original order.
    """
    labels = strongly_connected_components(adj)
    return np.lexsort((np.arange(labels.size), labels))


def is_trivial_component(adj, nodes) -> bool:
    """A single node without a self-loop is a trivial component (no cycle inside)."""
    A = as_adjacency(adj)
    nodes = np.atleast_1d(nodes)
    return nodes.size == 1 and not bool(A[nodes[0], nodes[0]])
