# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Why is a node a driver (sensor) node? Driver types and control profiles.

Ruths and Ruths (2014) explain the driver nodes of a network by three structures:
*source nodes* (no incoming edge, they must be driven directly), *external dilations*
(a surplus of sink nodes over source nodes) and *internal dilations* (a branching
inside the network, where one path must split into several). The *control profile*
:math:`(\eta_s,\eta_e,\eta_i)` gives the share of each class among the driver nodes and
places a network in a triangle; the *observation profile* is the same on the
reversed network.
"""

from __future__ import annotations

import numpy as np
import scipy.sparse as sp

from ._graph import as_adjacency
from .matching import maximum_matching, node_roles

__all__ = ["driver_types", "sensor_types", "control_profile", "observation_profile", "DRIVER_TYPES"]

DRIVER_TYPES = ("source", "external", "internal", "inaccessible")


def _nodes_from(M, axis: int) -> np.ndarray:
    S = sp.csr_array(M) if sp.issparse(M) else sp.csr_array(np.atleast_2d(np.asarray(M, dtype=float)))
    return np.asarray((S != 0).sum(axis=axis)).ravel() > 0


def _types(adj: sp.csr_array, selected: np.ndarray) -> dict[str, np.ndarray]:
    n = adj.shape[0]
    indeg = np.asarray(adj.sum(axis=0)).ravel()
    outdeg = np.asarray(adj.sum(axis=1)).ravel()
    source = selected & (indeg == 0)
    external = selected & (outdeg == 0)
    internal = np.zeros(n, dtype=bool)
    inaccessible = np.zeros(n, dtype=bool)
    AT = sp.csr_array(adj.T)
    rest = np.flatnonzero(selected & ~source & ~external)
    deficient = rest.size and not maximum_matching(adj).is_perfect()
    roles = node_roles(adj) if deficient else np.full(n, "redundant")
    for i in rest:
        parents = np.unique(AT.indices[AT.indptr[i] : AT.indptr[i + 1]])
        prev = None
        children = np.zeros(0, dtype=int)
        while prev is None or not np.array_equal(parents, prev):
            prev = parents
            children = np.unique(adj[parents].indices) if parents.size else np.zeros(0, int)
            parents = np.unique(AT[children].indices) if children.size else np.zeros(0, int)
        if children.size > parents.size or roles[i] != "redundant":
            internal[i] = True
        else:
            inaccessible[i] = True
    return {"source": source, "external": external, "internal": internal, "inaccessible": inaccessible}


def driver_types(A, B) -> dict[str, np.ndarray]:
    r"""Type of every driver node (MATLAB ``driverType``).

    Parameters
    ----------
    A : array-like or sparse, shape (N, N)
        State-transition matrix.
    B : array-like or sparse, shape (N, M)
        Input matrix; its non-zero rows are the driver nodes.

    Returns
    -------
    types : dict of boolean masks, keys ``"source"`` (no incoming edge), ``"external"``
        (no outgoing edge), ``"internal"`` (a set of parents with more children than
        parents contains it: an internal dilation) and ``"inaccessible"`` (the rest).

    Notes
    -----
    For a driver node :math:`x_i` that is neither a source nor a sink, the parents
    :math:`P` and children :math:`Q` are grown alternately (children of the parents,
    parents of the children) until they no longer change; :math:`|Q|>|P|` is a dilation
    (the MATLAB test). The closure is the connected component of :math:`x_i^-` in the
    bipartite graph, which can be balanced as a whole while containing a dilation, so
    the node is also classified as internal if some maximum matching leaves it
    unmatched (by König's theorem it then lies in a set of states with fewer parents
    than members). The remaining drivers exist for accessibility only: inaccessible.

    Examples
    --------
    >>> A = [[0, 0, 0], [1, 0, 0], [1, 0, 0]]
    >>> t = driver_types(A, [[1, 0], [0, 1], [0, 0]])
    >>> t["source"], t["external"]
    (array([ True, False, False]), array([False,  True, False]))
    """
    adj = as_adjacency(sp.csr_array(A).T if sp.issparse(A) else np.asarray(A, dtype=float).T)
    return _types(adj, _nodes_from(B, axis=1))


def sensor_types(A, C) -> dict[str, np.ndarray]:
    """Type of every sensor node (MATLAB ``sensorType``): driver types of the dual system."""
    adj = as_adjacency(A)  # reversed network: edges x_i -> x_j iff a_ij != 0
    return _types(adj, _nodes_from(C, axis=0))


def control_profile(adj) -> dict[str, float]:
    r"""Control profile :math:`(\eta_s,\eta_e,\eta_i)` of a network (Ruths and Ruths 2014).

    .. math::
        N_s=\#\text{sources},\quad N_e=\max(0,N_t-N_s),\quad N_i=N_D-N_s-N_e,\quad
        \eta_\ast=N_\ast/N_D,

    where :math:`N_t` is the number of sink nodes and
    :math:`N_D=\max(N-|\mathcal{M}^\ast|,1)` the minimum number of driver nodes.

    Returns
    -------
    profile : dict with keys ``eta_s``, ``eta_e``, ``eta_i``, ``n_s``, ``n_e``, ``n_i``, ``n_d``.

    References
    ----------
    .. [1] J. Ruths, D. Ruths, "Control profiles of complex networks", Science 343
       (2014) 1373--1376.

    Examples
    --------
    >>> p = control_profile([[0, 1, 1], [0, 0, 0], [0, 0, 0]])
    >>> p["n_d"], p["eta_s"], p["eta_e"]
    (2, 0.5, 0.5)
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    indeg = np.asarray(A.sum(axis=0)).ravel()
    outdeg = np.asarray(A.sum(axis=1)).ravel()
    nd = max(n - maximum_matching(A).size, 1)
    ns = int((indeg == 0).sum())
    nt = int((outdeg == 0).sum())
    ne = max(0, nt - ns)
    ni = nd - ns - ne
    if ni < 0:  # isolated nodes count as sources and sinks; keep the profile in the simplex
        ne = max(0, nd - ns)
        ni = nd - ns - ne
    return {
        "eta_s": ns / nd,
        "eta_e": ne / nd,
        "eta_i": ni / nd,
        "n_s": ns,
        "n_e": ne,
        "n_i": ni,
        "n_d": nd,
    }


def observation_profile(adj) -> dict[str, float]:
    """Observation profile: the control profile of the reversed network."""
    return control_profile(sp.csr_array(as_adjacency(adj).T))
