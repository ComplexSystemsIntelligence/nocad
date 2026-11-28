# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Network distances, relative degree, control and observation depth.

For a linear system the relative degree :math:`r_{kl}` of output :math:`y_k` with
respect to input :math:`u_l` is the smallest :math:`r` with
:math:`\mathbf{c}_k\mathbf{A}^{r-1}\mathbf{b}_l\neq0`: the number of integrations between
the input and the output. In the network of the state variables it is (generically)
the length of the shortest path from the driver node of :math:`u_l` to the sensor node
of :math:`y_k` plus one. NOCAD works with the network distance itself, the
*relative order* of the papers, and reduces it by adding driver and sensor nodes.

Two node-level quantities summarize how quickly a state is reached:

* control depth :math:`\rho^C_i=\min_{d\in\mathcal{D}}\ell_{di}`: the distance from the
  nearest driver node;
* observation depth :math:`\rho^O_i=\min_{s\in\mathcal{S}}\ell_{is}`: the distance to the
  nearest sensor node.

The nearest driver (sensor) of every node defines a partition of the network into
*control regions* (*observation regions*), the network Voronoi cells of the drivers.
"""

from __future__ import annotations

from collections import deque

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import shortest_path

from ._graph import as_adjacency
from ._utils import as_index_array

__all__ = [
    "geodesic_distances",
    "all_shortest_paths",
    "diameter",
    "relative_degree",
    "relative_degree_matrix",
    "control_depth",
    "observation_depth",
    "control_regions",
    "observation_regions",
    "placement_cost",
    "control_distance_matrix",
    "observation_distance_matrix",
]


def geodesic_distances(adj, weighted: bool = False) -> np.ndarray:
    r"""Matrix of shortest-path lengths :math:`\ell_{ij}` from :math:`x_i` to :math:`x_j`.

    Parameters
    ----------
    adj : array-like or sparse, shape (N, N)
    weighted : bool, default=False
        Use edge weights as lengths (Dijkstra); otherwise every edge has length one.

    Returns
    -------
    dist : ndarray of shape (N, N), ``inf`` where no path exists, zero diagonal.

    Examples
    --------
    >>> geodesic_distances([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    array([[ 0.,  1.,  2.],
           [inf,  0.,  1.],
           [inf, inf,  0.]])
    """
    A = as_adjacency(adj, weighted=weighted)
    if A.shape[0] == 0:
        return np.zeros((0, 0))
    if weighted:
        return shortest_path(abs(A), method="D", directed=True)
    return shortest_path(sp.csr_array(A, dtype=float), method="D", directed=True, unweighted=True)


def all_shortest_paths(adj) -> np.ndarray:
    """MATLAB ``allShortestPaths`` (weighted Dijkstra on the given weights)."""
    return geodesic_distances(adj, weighted=True)


def diameter(adj) -> float:
    """Longest finite geodesic distance (MATLAB ``diam``)."""
    d = geodesic_distances(adj)
    finite = d[np.isfinite(d)]
    return float(finite.max()) if finite.size else 0.0


def _multi_source_bfs(adj: sp.csr_array, sources: np.ndarray):
    n = adj.shape[0]
    depth = np.full(n, np.inf)
    region = np.full(n, -1, dtype=int)
    q = deque()
    for s in sources:
        depth[s] = 0.0
        region[s] = s
        q.append(s)
    indptr, indices = adj.indptr, adj.indices
    while q:
        u = q.popleft()
        for w in indices[indptr[u] : indptr[u + 1]]:
            if not np.isfinite(depth[w]):
                depth[w] = depth[u] + 1
                region[w] = region[u]
                q.append(w)
    return depth, region


def control_depth(adj, drivers) -> np.ndarray:
    r"""Distance :math:`\rho^C_i` of every state from the nearest driver node (``inf`` if not reachable).

    Examples
    --------
    >>> control_depth([[0, 1, 0], [0, 0, 1], [0, 0, 0]], [0])
    array([0., 1., 2.])
    """
    A = as_adjacency(adj)
    return _multi_source_bfs(A, as_index_array(drivers, A.shape[0]))[0]


def observation_depth(adj, sensors) -> np.ndarray:
    r"""Distance :math:`\rho^O_i` of every state to the nearest sensor node (``inf`` if it cannot reach one).

    Examples
    --------
    >>> observation_depth([[0, 1, 0], [0, 0, 1], [0, 0, 0]], [2])
    array([2., 1., 0.])
    """
    A = as_adjacency(adj)
    return _multi_source_bfs(sp.csr_array(A.T), as_index_array(sensors, A.shape[0]))[0]


def control_regions(adj, drivers) -> np.ndarray:
    """Nearest driver node of every state (``-1`` if unreachable): network Voronoi cells.

    Ties are broken by breadth-first order (the smaller driver index wins at equal depth).
    """
    A = as_adjacency(adj)
    return _multi_source_bfs(A, as_index_array(drivers, A.shape[0]))[1]


def observation_regions(adj, sensors) -> np.ndarray:
    """Nearest sensor node of every state (``-1`` if it reaches none)."""
    A = as_adjacency(adj)
    return _multi_source_bfs(sp.csr_array(A.T), as_index_array(sensors, A.shape[0]))[1]


def relative_degree_matrix(adj, drivers, sensors, classical: bool = True) -> np.ndarray:
    r"""Relative degrees :math:`r_{kl}` between every sensor (row) and driver (column).

    Parameters
    ----------
    classical : bool, default=True
        Return :math:`\ell_{d_l s_k}+1` (the classical relative degree); with ``False`` the
        network distance :math:`\ell_{d_l s_k}` (the relative order of the NOCAD papers).
        ``inf`` where the sensor cannot be reached from the driver.
    """
    d = geodesic_distances(adj)
    drivers = as_index_array(drivers, d.shape[0])
    sensors = as_index_array(sensors, d.shape[0])
    r = d[np.ix_(drivers, sensors)].T
    return r + 1 if classical else r


def relative_degree(adj, drivers, sensors, classical: bool = False) -> float:
    r"""Relative degree (order) of a configuration (MATLAB ``degreeRel``).

    :math:`r=\max_k\min_l \ell_{d_l s_k}`: every sensor is assigned to its closest driver
    and the worst sensor decides. Sensors that no driver reaches are ignored, as in the
    MATLAB toolbox. With ``classical=True`` one is added.

    Examples
    --------
    >>> relative_degree([[0, 1, 0], [0, 0, 1], [0, 0, 0]], drivers=[0], sensors=[2])
    2.0
    """
    r = relative_degree_matrix(adj, drivers, sensors, classical=False)
    if r.size == 0:
        return 0.0
    per_sensor = r.min(axis=1)
    per_sensor[~np.isfinite(per_sensor)] = 0
    val = float(per_sensor.max())
    return val + 1 if classical else val


def placement_cost(dist, nodes, beta: float = 0.5):
    r"""Cost of a driver or sensor configuration (MATLAB ``getCost``).

    .. math::
        \mathrm{cost}(\mathcal{S},\beta)=\beta\max_i\rho_i+(1-\beta)\frac{1}{N}\sum_i\rho_i,
        \qquad \rho_i=\min_{s\in\mathcal{S}} d_{s i},

    i.e. the worst and the mean relative order of the states when every state is
    assigned to its closest configured node.

    Parameters
    ----------
    dist : ndarray of shape (N, N)
        Distances ``dist[s, i]`` from a configured node ``s`` to state ``i``: the geodesic
        distances of the network for drivers, of the reversed network for sensors.
        Infinite entries should be replaced by a large finite value (the MATLAB code uses N).
    nodes : array-like of int
    beta : float, default=0.5

    Returns
    -------
    cost, max_order, mean_order : float

    Examples
    --------
    >>> dist = np.array([[0, 1, 2, 3], [2, 0, 1, 2], [1, 2, 0, 1], [4, 4, 4, 0]])
    >>> placement_cost(dist, [0, 2])
    (0.75, 1.0, 0.5)
    """
    nodes = np.asarray(nodes, dtype=int)
    rho = np.min(np.asarray(dist)[nodes, :], axis=0)
    mx, mean = float(rho.max()), float(rho.mean())
    return beta * mx + (1 - beta) * mean, mx, mean


def control_distance_matrix(A, B) -> np.ndarray:
    r"""MATLAB ``clusterControl``: number of derivations :math:`\ell+1` needed by driver :math:`j`
    (column) to influence state :math:`i` (row); zero for non-drivers and unreachable states."""
    A = sp.csr_array(A) if sp.issparse(A) else sp.csr_array(np.asarray(A, dtype=float))
    adj = sp.csr_array(A.T)
    d = geodesic_distances(adj).T + 1  # rows: influenced state, cols: driver
    d[~np.isfinite(d)] = 0
    B = sp.csr_array(B) if sp.issparse(B) else sp.csr_array(np.atleast_2d(np.asarray(B, dtype=float)))
    drivers = np.asarray((B != 0).sum(axis=1)).ravel() > 0
    d[:, ~drivers] = 0
    return d


def observation_distance_matrix(A, C) -> np.ndarray:
    r"""MATLAB ``clusterObserve``: derivations :math:`\ell+1` needed by sensor :math:`j` (column) to
    observe state :math:`i` (row); zero for non-sensors and states it cannot see."""
    A = sp.csr_array(A) if sp.issparse(A) else sp.csr_array(np.asarray(A, dtype=float))
    C = sp.csr_array(C) if sp.issparse(C) else sp.csr_array(np.atleast_2d(np.asarray(C, dtype=float)))
    return control_distance_matrix(sp.csr_array(A.T), sp.csr_array(C.T))
