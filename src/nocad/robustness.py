# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Robustness of input and output configurations against the loss of a state variable.

A configuration is evaluated by removing one state variable at a time (with its edges
and, if it is a driver or sensor node, its input or output) and testing whether the
damaged system is still structurally controllable (observable). The share of
removals the configuration survives is its robustness; the nodes whose loss destroys
controllability (observability) are its *critical nodes* (MATLAB ``robust``).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import scipy.sparse as sp

from ._graph import as_adjacency
from ._utils import Bunch
from .structural import is_structurally_controllable

__all__ = ["node_removal_robustness", "robustness_table", "edge_removal_robustness"]


def _controllable_with(adj: sp.csr_array, drivers: np.ndarray) -> bool:
    n = adj.shape[0]
    if n == 0:
        return True
    if drivers.size == 0:
        return False
    B = sp.csr_array((np.ones(drivers.size), (drivers, np.arange(drivers.size))), shape=(n, drivers.size))
    return is_structurally_controllable(sp.csr_array(adj.T), B)


def _remove(adj: sp.csr_array, v: int, nodes: np.ndarray):
    keep = np.flatnonzero(np.arange(adj.shape[0]) != v)
    sub = sp.csr_array(adj[keep][:, keep])
    rest = nodes[nodes != v]
    return sub, rest - (rest > v)


def node_removal_robustness(adj, drivers=None, sensors=None) -> Bunch:
    """Controllability and observability after the removal of every single state variable.

    Parameters
    ----------
    adj : network
    drivers, sensors : array-like of int, optional
        Configurations to test (either may be omitted).

    Returns
    -------
    result : Bunch with ``controllable`` / ``observable`` (boolean array over the removed
        node), ``control_robustness`` / ``observe_robustness`` (share of survived
        removals) and ``control_critical`` / ``observe_critical`` (critical nodes).

    Examples
    --------
    >>> r = node_removal_robustness([[0, 1, 0], [0, 0, 1], [0, 0, 0]], drivers=[0])
    >>> r.control_critical, r.control_robustness
    (array([0, 1]), 0.3333333333333333)
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    out = Bunch(n_states=n)
    for name, nodes, G in (("control", drivers, A), ("observe", sensors, sp.csr_array(A.T))):
        if nodes is None:
            continue
        nodes = np.asarray(nodes, dtype=int)
        ok = np.zeros(n, dtype=bool)
        for v in range(n):
            sub, rest = _remove(G, v, nodes)
            ok[v] = _controllable_with(sub, rest)
        key = "controllable" if name == "control" else "observable"
        out[key] = ok
        out[f"{name}_robustness"] = float(ok.mean()) if n else 1.0
        out[f"{name}_critical"] = np.flatnonzero(~ok)
    return out


def edge_removal_robustness(adj, drivers=None, sensors=None) -> Bunch:
    """Controllability and observability after the removal of every single edge.

    Returns a Bunch with ``edges`` (E, 2) and boolean arrays ``controllable`` /
    ``observable`` over the removed edge, plus the robustness shares.
    """
    from ._graph import edge_list

    A = as_adjacency(adj)
    E = edge_list(A)
    out = Bunch(edges=E)
    for name, nodes, transpose in (("control", drivers, False), ("observe", sensors, True)):
        if nodes is None:
            continue
        nodes = np.asarray(nodes, dtype=int)
        ok = np.zeros(E.shape[0], dtype=bool)
        for k, (j, i) in enumerate(E):
            L = A.tolil()
            L[j, i] = False
            G = sp.csr_array(L)
            G.eliminate_zeros()
            ok[k] = _controllable_with(sp.csr_array(G.T) if transpose else G, nodes)
        key = "controllable" if name == "control" else "observable"
        out[key] = ok
        out[f"{name}_robustness"] = float(ok.mean()) if E.size else 1.0
    return out


def robustness_table(adj, configurations: dict, labels=None) -> pd.DataFrame:
    """Robustness of several configurations (MATLAB ``robust`` over the five methods).

    Parameters
    ----------
    configurations : dict mapping a name to ``(drivers, sensors)``
    labels : sequence of str, optional
        Node names used for the critical nodes (indices are returned otherwise).

    Returns
    -------
    DataFrame with control/observe robustness and the critical nodes of every configuration.

    Examples
    --------
    >>> t = robustness_table([[0, 1], [0, 0]], {"one": ([0], [1])}, labels=["x1", "x2"])
    >>> t.loc[0, "control_critical"], t.loc[0, "observe_critical"]
    (['x1'], ['x2'])
    """

    def name_of(nodes):
        nodes = np.asarray(nodes, dtype=int).tolist()
        return [labels[v] for v in nodes] if labels is not None else nodes

    rows = []
    for name, (drivers, sensors) in configurations.items():
        r = node_removal_robustness(adj, drivers, sensors)
        rows.append(
            {
                "configuration": name,
                "control_robustness": r.get("control_robustness"),
                "observe_robustness": r.get("observe_robustness"),
                "control_critical": name_of(r.get("control_critical", np.zeros(0, int))),
                "observe_critical": name_of(r.get("observe_critical", np.zeros(0, int))),
            }
        )
    return pd.DataFrame(rows)
