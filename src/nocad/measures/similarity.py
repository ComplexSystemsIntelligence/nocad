# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Reachability and the similarity measures of drivers, sensors and edges.

The *controlled set* of a node is the set of nodes it can reach, the *observed set*
the set of nodes that can reach it. Comparing these sets with the Jaccard index
:math:`J(X,Y)=|X\cap Y|/|X\cup Y|` gives three measures introduced with the NOCAD
toolbox: the similarity of two driver (sensor) nodes, weighted by how similar their
distances to the common states are; the similarity of the two endpoints of an edge,
which is one for edges on cycles; and the similarity of two edges,
which reveals redundant parts of the network.
"""

from __future__ import annotations

import numpy as np
import scipy.sparse as sp

from .._graph import as_adjacency, edge_list
from ..distances import control_distance_matrix, observation_distance_matrix

__all__ = [
    "reachability",
    "reach_c",
    "reach_o",
    "jaccard",
    "sim_weighting",
    "driver_similarity",
    "sensor_similarity",
    "endpoint_similarity",
    "edge_similarity",
]


def reachability(adj) -> np.ndarray:
    r"""Reachability matrix: ``R[i, j]`` is True iff :math:`x_j` can be reached from :math:`x_i`
    (every node reaches itself).

    Examples
    --------
    >>> reachability([[0, 1], [0, 0]]).astype(int)
    array([[1, 1],
           [0, 1]])
    """
    from scipy.sparse.csgraph import shortest_path

    A = as_adjacency(adj)
    n = A.shape[0]
    if n == 0:
        return np.zeros((0, 0), dtype=bool)
    d = shortest_path(sp.csr_array(A, dtype=float), directed=True, unweighted=True)
    return np.isfinite(d)


def reach_c(A) -> np.ndarray:
    r"""MATLAB ``reachC``: row :math:`i` marks the states that node :math:`i` can influence,
    computed from the state-transition matrix."""
    A = as_adjacency(A)
    return reachability(sp.csr_array(A.T))


def reach_o(A) -> np.ndarray:
    r"""MATLAB ``reachO``: row :math:`i` marks the states that node :math:`i` can observe."""
    return reachability(as_adjacency(A))


def jaccard(set1, set2) -> float:
    """Jaccard similarity of two sets given as boolean (or 0/1) vectors; 0 if both are empty.

    Examples
    --------
    >>> jaccard([1, 1, 0], [1, 0, 1])
    0.3333333333333333
    """
    a, b = np.asarray(set1) != 0, np.asarray(set2) != 0
    union = np.logical_or(a, b).sum()
    return float(np.logical_and(a, b).sum() / union) if union else 0.0


def sim_weighting(dist1, dist2) -> float:
    r"""Agreement of the distances of two nodes to their common states (MATLAB ``simWeighting``).

    .. math:: w=1-\frac{\sum_{i\in X\cap Y}|d_{i1}-d_{i2}|}{|X\cap Y|\,\max(d)}

    with zero entries meaning "not in the set".
    """
    d1, d2 = np.asarray(dist1, dtype=float), np.asarray(dist2, dtype=float)
    common = (d1 != 0) & (d2 != 0)
    if not common.any():
        return 0.0
    mx = max(d1.max(), d2.max())
    return float(1 - np.abs(d1[common] - d2[common]).sum() / (mx * common.sum()))


def _pair_similarity(dist: np.ndarray, nodes: np.ndarray) -> np.ndarray:
    n = dist.shape[0]
    S = np.zeros((n, n))
    for a in nodes:
        for b in nodes:
            S[a, b] = jaccard(dist[:, a], dist[:, b]) * sim_weighting(dist[:, a], dist[:, b])
    return S


def driver_similarity(A, B) -> np.ndarray:
    r"""Similarity of every pair of driver nodes (MATLAB ``driverSimilarity``).

    Jaccard index of the sets of states the two drivers influence, multiplied by
    :func:`sim_weighting` of the number of derivations needed to reach them.
    """
    dist = control_distance_matrix(A, B)
    Bs = sp.csr_array(B) if sp.issparse(B) else sp.csr_array(np.atleast_2d(np.asarray(B, dtype=float)))
    drivers = np.flatnonzero(np.asarray((Bs != 0).sum(axis=1)).ravel() > 0)
    return _pair_similarity(dist, drivers)


def sensor_similarity(A, C) -> np.ndarray:
    """Similarity of every pair of sensor nodes (MATLAB ``sensorSimilarity``)."""
    dist = observation_distance_matrix(A, C)
    Cs = sp.csr_array(C) if sp.issparse(C) else sp.csr_array(np.atleast_2d(np.asarray(C, dtype=float)))
    sensors = np.flatnonzero(np.asarray((Cs != 0).sum(axis=0)).ravel() > 0)
    return _pair_similarity(dist, sensors)


def endpoint_similarity(adj) -> sp.csr_array:
    r"""Endpoint similarity of every edge (MATLAB ``endpointSim``).

    .. math:: s(e)=J(R^{out}_{start},R^{out}_{end})\cdot J(R^{in}_{start},R^{in}_{end})
    """
    A = as_adjacency(adj)
    R = reachability(A)
    n = A.shape[0]
    E = edge_list(A)
    vals = [jaccard(R[:, j], R[:, i]) * jaccard(R[j], R[i]) for j, i in E]
    return sp.csr_array((vals, (E[:, 0], E[:, 1])), shape=(n, n)) if E.size else sp.csr_array((n, n))


def edge_similarity(adj) -> tuple[np.ndarray, np.ndarray]:
    r"""Similarity of every pair of edges (MATLAB ``similarity``).

    .. math::
        s(e,f)=J(e^C_S,f^C_S)\,J(e^O_E,f^O_E)\,J(e^C_E,f^C_E)\,J(e^O_S,f^O_S)

    where :math:`e^C_S` is the controlled (reachable) set of the start node of :math:`e`,
    :math:`e^O_E` the observed set (nodes reaching it) of its end node, and so on.

    Returns
    -------
    S : ndarray of shape (n_edges, n_edges)
    edges : ndarray of shape (n_edges, 2)
    """
    A = as_adjacency(adj)
    R = reachability(A).astype(float)
    E = edge_list(A)
    m = E.shape[0]
    if m == 0:
        return np.zeros((0, 0)), E

    def jac_matrix(X):
        inter = X @ X.T
        size = X.sum(axis=1)
        union = size[:, None] + size[None, :] - inter
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(union > 0, inter / union, 0.0)

    S = (
        jac_matrix(R[E[:, 0]])
        * jac_matrix(R[:, E[:, 1]].T)
        * jac_matrix(R[E[:, 1]])
        * jac_matrix(R[:, E[:, 0]].T)
    )
    return S, E
