# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Connection types: node and edge dynamics in the network of the state variables.

The physical topology of a system (pipes, wires, reactions) is not the network of its
state variables. The balance equations of mass, energy and momentum usually make a
state variable depend on itself (*self-influence*, a self-loop: the outflow of a tank
depends on its level) and make the interaction between two variables depend on both
of them (*interaction*, a symmetric pair of edges: the flow between connected vessels
depends on the level difference). Leitold, Vathy-Fogarassy and Abonyi (2017) listed the
seven possible patterns of the :math:`2\times2` block

.. math::
    \mathbf{A}(i,j)=\begin{bmatrix}a_{ii}&a_{ij}\\a_{ji}&a_{jj}\end{bmatrix},\qquad a_{ji}\neq0,

and showed that adding these dynamics changes the number of driver and sensor nodes
drastically for networks that are not dynamical systems, but not for real state-space
models.

========  =========================================================  ==============
type      pattern (edge :math:`x_i\to x_j` always present)            meaning
========  =========================================================  ==============
``a``     no further entry                                            logical link
``b``     self-loop on the source :math:`x_i`                          source capacity
``c``     self-loop on the target :math:`x_j`                          accumulation
``d``     both self-loops                                              (b) and (c)
``e``     edge :math:`x_j\to x_i` too                                  interaction
``f``     interaction and one self-loop                                (b) and (e)
``g``     interaction and both self-loops                              (d) and (e)
========  =========================================================  ==============
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import scipy.sparse as sp

from ._graph import as_adjacency
from ._utils import Bunch, check_random_state
from .design import driver_nodes, sensor_nodes

__all__ = [
    "CONNECTION_TYPES",
    "connection_type",
    "connection_type_counts",
    "add_node_dynamics",
    "add_edge_dynamics",
    "apply_connection_type",
    "free_loops",
    "free_symmetric",
    "add_edges",
    "dynamics_heatmap",
    "connection_type_study",
]

#: (loop on source, loop on target, reverse edge) for every type
CONNECTION_TYPES = {
    "a": (False, False, False),
    "b": (True, False, False),
    "c": (False, True, False),
    "d": (True, True, False),
    "e": (False, False, True),
    "f": (True, False, True),
    "g": (True, True, True),
}


def connection_type(adj, i: int, j: int) -> str | None:
    r"""Type (``"a"``--``"g"``) of the connection between :math:`x_i` and :math:`x_j`.

    ``None`` if the two nodes are not connected. For a symmetric pair with a single
    self-loop the type is ``"f"`` whichever node carries the loop.

    Examples
    --------
    >>> connection_type([[1, 1], [0, 0]], 0, 1), connection_type([[1, 1], [1, 1]], 0, 1)
    ('b', 'g')
    """
    A = as_adjacency(adj)
    ij, ji = bool(A[i, j]), bool(A[j, i])
    if not (ij or ji):
        return None
    if not ij:
        i, j = j, i
    li, lj, rev = bool(A[i, i]), bool(A[j, j]), bool(A[j, i])
    if rev and lj and not li:
        li, lj = True, False
    for name, pattern in CONNECTION_TYPES.items():
        if pattern == (li, lj, rev):
            return name
    return None  # pragma: no cover


def connection_type_counts(adj) -> dict[str, int]:
    """Number of connected node pairs of every type."""
    A = as_adjacency(adj)
    U = sp.coo_array(sp.triu(A + A.T, k=1))
    counts = dict.fromkeys(CONNECTION_TYPES, 0)
    for i, j in zip(U.row, U.col, strict=True):
        counts[connection_type(A, int(i), int(j))] += 1
    return counts


def add_node_dynamics(adj, nodes=None) -> sp.csr_array:
    """Add self-loops (self-influence) to the given nodes (all nodes by default)."""
    A = as_adjacency(adj).tolil()
    n = A.shape[0]
    idx = np.arange(n) if nodes is None else np.asarray(nodes, dtype=int)
    A[idx, idx] = True
    return sp.csr_array(A)


def add_edge_dynamics(adj, edges=None) -> sp.csr_array:
    """Add the reverse of the given edges (all edges by default): interactions."""
    A = as_adjacency(adj)
    if edges is None:
        return sp.csr_array((A + A.T) > 0)
    A = A.tolil()
    for j, i in np.asarray(edges, dtype=int).reshape(-1, 2):
        A[i, j] = True
    return sp.csr_array(A)


def apply_connection_type(adj, kind: str) -> sp.csr_array:
    """Turn every edge of the network into a connection of the given type.

    Examples
    --------
    >>> apply_connection_type([[0, 1], [0, 0]], "d").toarray().astype(int)
    array([[1, 1],
           [0, 1]])
    """
    if kind not in CONNECTION_TYPES:
        raise ValueError(f"unknown connection type {kind!r}")
    A = as_adjacency(adj)
    loop_src, loop_dst, rev = CONNECTION_TYPES[kind]
    C = sp.coo_array(A)
    off = C.row != C.col
    out = A.tolil()
    if loop_src:
        out[C.row[off], C.row[off]] = True
    if loop_dst:
        out[C.col[off], C.col[off]] = True
    if rev:
        out[C.col[off], C.row[off]] = True
    return sp.csr_array(out)


def free_loops(adj) -> np.ndarray:
    """Nodes without a self-loop."""
    return np.flatnonzero(~np.asarray(as_adjacency(adj).diagonal()).astype(bool))


def free_symmetric(adj) -> np.ndarray:
    r"""Edges :math:`x_i\to x_j` that are missing while :math:`x_j\to x_i` exists, as (i, j) pairs."""
    A = as_adjacency(adj)
    M = sp.coo_array(sp.csr_array(A.T) > A)
    keep = M.row != M.col
    return np.column_stack([M.row[keep], M.col[keep]]).astype(int)


def add_edges(adj, n_loops: int, n_sym: int, random_state=None) -> sp.csr_array:
    """Add ``n_loops`` random self-loops and ``n_sym`` random reverse edges (MATLAB ``addEdges``)."""
    rng = check_random_state(random_state)
    A = as_adjacency(adj).tolil()
    fl, fs = free_loops(A), free_symmetric(A)
    n_loops, n_sym = min(n_loops, fl.size), min(n_sym, fs.shape[0])
    if n_loops:
        idx = rng.choice(fl, size=n_loops, replace=False)
        A[idx, idx] = True
    if n_sym:
        rows = fs[rng.choice(fs.shape[0], size=n_sym, replace=False)]
        A[rows[:, 0], rows[:, 1]] = True
    return sp.csr_array(A)


def dynamics_heatmap(
    adj, levels=11, n_repeats: int = 5, method: str = "path_finding", random_state=0
) -> Bunch:
    r"""Driver and sensor counts as self-influence and interactions are added (MATLAB ``heatmaps``).

    A share :math:`p_\ell` of the missing self-loops and a share :math:`p_s` of the missing
    reverse edges are added at random, ``n_repeats`` times for every grid point, and the
    mean numbers of driver and sensor nodes are recorded.

    Parameters
    ----------
    adj : network
    levels : int or array-like, default=11
        Shares of the missing loops/reverse edges to add (``int``: evenly spaced in [0, 1]).
    n_repeats : int, default=5
    method : str, default="path_finding"
        Driver/sensor method, see :func:`nocad.driver_nodes`.

    Returns
    -------
    result : Bunch with ``loop_percent`` and ``sym_percent`` (final percentages along the
        axes), ``drivers`` and ``sensors`` (mean counts, shape (n_levels, n_levels),
        rows = self-loop level, columns = interaction level) and ``levels``.
    """
    rng = check_random_state(random_state)
    A = as_adjacency(adj)
    n = A.shape[0]
    lv = np.linspace(0, 1, levels) if np.isscalar(levels) else np.asarray(levels, dtype=float)
    fl, fs = free_loops(A), free_symmetric(A)
    drivers = np.zeros((lv.size, lv.size))
    sensors = np.zeros_like(drivers)
    from .measures.network import percent_loop_sym

    loop_pct = np.zeros(lv.size)
    sym_pct = np.zeros(lv.size)
    for a, pl in enumerate(lv):
        for b, ps in enumerate(lv):
            nl, ns = int(round(pl * fl.size)), int(round(ps * fs.shape[0]))
            reps = 1 if (nl in (0, fl.size) and ns in (0, fs.shape[0])) else n_repeats
            d = s = 0.0
            for _ in range(reps):
                B = add_edges(A, nl, ns, rng)
                d += driver_nodes(B, method).size
                s += sensor_nodes(B, method).size
                if b == 0:
                    loop_pct[a] = percent_loop_sym(B)[0]
                if a == 0:
                    sym_pct[b] = percent_loop_sym(B)[1]
            drivers[a, b] = d / reps
            sensors[a, b] = s / reps
    return Bunch(
        levels=lv, loop_percent=loop_pct, sym_percent=sym_pct, drivers=drivers, sensors=sensors, n_states=n
    )


def connection_type_study(networks: dict, method: str = "path_finding") -> pd.DataFrame:
    """Share of driver and sensor nodes when every edge is turned into each connection type.

    Parameters
    ----------
    networks : dict mapping a name to a network

    Returns
    -------
    table : DataFrame with one row per (network, type): ``n_states``, ``drivers``,
        ``sensors``, ``driver_share``, ``sensor_share``.
    """
    rows = []
    for name, adj in networks.items():
        A = as_adjacency(adj)
        n = A.shape[0]
        for kind in CONNECTION_TYPES:
            T = apply_connection_type(A, kind)
            nd, ns = driver_nodes(T, method).size, sensor_nodes(T, method).size
            rows.append(
                {
                    "network": name,
                    "type": kind,
                    "n_states": n,
                    "drivers": nd,
                    "sensors": ns,
                    "driver_share": nd / n,
                    "sensor_share": ns / n,
                }
            )
    return pd.DataFrame(rows)
