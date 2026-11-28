# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Network and node measures of the system characterisation module.

The definitions follow the MATLAB NOCAD toolbox so that results can be compared:
the density divides by :math:`N^2` because self-loops (integrating state variables)
are allowed; degrees exclude self-loops; Scott's normalized degree divides by
:math:`2(N-1)`; the closeness of a node multiplies the share of reachable nodes by
their inverse mean distance.
"""

from __future__ import annotations

import numpy as np
import scipy.sparse as sp

from .._graph import as_adjacency, edge_list
from ..distances import geodesic_distances

__all__ = [
    "num_nodes",
    "num_edges",
    "density",
    "degree_in",
    "degree_out",
    "degree",
    "degree_scott",
    "degree_variance",
    "degree_freeman",
    "pearson_dir",
    "degree_correlation",
    "percent_loop_sym",
    "closeness_centrality",
    "node_betweenness",
    "edge_betweenness",
    "pagerank",
]


def num_nodes(adj) -> int:
    """Number of state variables :math:`N`."""
    return int(as_adjacency(adj).shape[0])


def num_edges(adj) -> int:
    r"""Number of edges :math:`|\mathcal{E}|` (self-loops included)."""
    return int(as_adjacency(adj).nnz)


def density(adj) -> float:
    r"""Density :math:`|\mathcal{E}|/N^2` (self-loops are possible edges).

    Examples
    --------
    >>> density([[1, 1], [0, 0]])
    0.5
    """
    n = num_nodes(adj)
    return num_edges(adj) / n**2 if n else 0.0


def _no_loops(adj) -> sp.csr_array:
    A = as_adjacency(adj).tolil()
    A.setdiag(False)
    A = sp.csr_array(A)
    A.eliminate_zeros()
    return A


def degree_in(adj) -> np.ndarray:
    """In-degree of every node, self-loops excluded."""
    return np.asarray(_no_loops(adj).sum(axis=0)).ravel().astype(int)


def degree_out(adj) -> np.ndarray:
    """Out-degree of every node, self-loops excluded."""
    return np.asarray(_no_loops(adj).sum(axis=1)).ravel().astype(int)


def degree(adj) -> np.ndarray:
    """Total degree (in + out), self-loops excluded."""
    return degree_in(adj) + degree_out(adj)


def degree_scott(adj) -> np.ndarray:
    r"""Scott's normalized degree :math:`d_i/(2(N-1))` for directed networks."""
    n = num_nodes(adj)
    return degree(adj) / (2 * (n - 1)) if n > 1 else np.zeros(n)


def degree_variance(adj) -> float:
    """Population variance of the total degrees."""
    d = degree(adj)
    return float(d.var()) if d.size else 0.0


def degree_freeman(adj) -> float:
    r"""Freeman's degree centralization :math:`\sum_i(d_{\max}-d_i)/((N-1)(N-2))`."""
    n = num_nodes(adj)
    if n <= 2:
        return float("nan")
    d = degree(adj)
    return float((d.max() - d).sum() / ((n - 1) * (n - 2)))


def pearson_dir(adj, kind: str = "out-in") -> float:
    r"""Degree assortativity of a directed network (Pearson correlation over the edges).

    Parameters
    ----------
    kind : {"in-in", "in-out", "out-out", "out-in"}
        Degree of the start node and degree of the end node of every edge, as in MATLAB
        ``pearsonDir`` (types 1--4). Degrees include self-loops here, as in the MATLAB code.

    Returns
    -------
    r : float (``nan`` if a degree sequence is constant)
    """
    A = as_adjacency(adj)
    indeg = np.asarray(A.sum(axis=0)).ravel()
    outdeg = np.asarray(A.sum(axis=1)).ravel()
    pick = {"in": indeg, "out": outdeg}
    try:
        f, t = kind.split("-")
        df, dt = pick[f], pick[t]
    except (KeyError, ValueError) as exc:
        raise ValueError("kind must be one of 'in-in', 'in-out', 'out-out', 'out-in'") from exc
    E = edge_list(A)
    if E.shape[0] < 2:
        return float("nan")
    x, y = df[E[:, 0]].astype(float), dt[E[:, 1]].astype(float)
    sx, sy = x - x.mean(), y - y.mean()
    den = np.sqrt((sx**2).sum() * (sy**2).sum())
    return float((sx * sy).sum() / den) if den > 0 else float("nan")


def degree_correlation(adj) -> dict[str, np.ndarray]:
    """Mean degree of the neighbors of every node (MATLAB ``degreeCorrel``).

    Returns a dict with ``"in-in"``, ``"in-out"``, ``"out-out"``, ``"out-in"``: the first
    word selects the neighbors (in- or out-neighbors), the second the degree counted at
    the neighbors.
    """
    A = sp.csr_array(as_adjacency(adj), dtype=float)
    din, dout = degree_in(adj).astype(float), degree_out(adj).astype(float)

    def safe(num, den):
        out = np.zeros_like(num)
        nz = den > 0
        out[nz] = num[nz] / den[nz]
        return out

    return {
        "in-in": safe(A.T @ din, din),
        "in-out": safe(A.T @ dout, din),
        "out-out": safe(A @ dout, dout),
        "out-in": safe(A @ din, dout),
    }


def percent_loop_sym(adj) -> tuple[float, float]:
    r"""Percentage of nodes with a self-loop and of edges whose reverse edge also exists.

    Returns
    -------
    percent_loop : float
        :math:`100\cdot\#\{i:a_{ii}\neq0\}/N`.
    percent_sym : float
        :math:`100\cdot` (edges :math:`x_i\to x_j`, :math:`i\neq j`, with :math:`x_j\to x_i`
        present) / (edges without self-loops), the definition of the NOCAD manual.

    Examples
    --------
    >>> percent_loop_sym([[1, 1], [1, 0]])
    (50.0, 100.0)
    >>> percent_loop_sym([[0, 1, 1], [1, 0, 0], [0, 0, 0]])
    (0.0, 66.66666666666667)
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    loops = int(np.count_nonzero(A.diagonal()))
    off = _no_loops(A)
    m = off.nnz
    sym = int(off.multiply(sp.csr_array(off.T)).nnz)
    return (100.0 * loops / n if n else 0.0), (100.0 * sym / m if m else 0.0)


def closeness_centrality(adj) -> dict[str, np.ndarray]:
    r"""Out-, in- and total closeness of every node (MATLAB ``closenessCentrality``).

    .. math::
        C^{out}_i=\frac{|R^{out}_i|}{N-1}\cdot\frac{|R^{out}_i|}{\sum_{j\in R^{out}_i}\ell_{ij}},

    with :math:`R^{out}_i` the nodes reachable from :math:`x_i`; in-closeness uses the
    nodes that reach :math:`x_i`, and the total closeness is their sum.
    """
    d = geodesic_distances(adj)
    n = d.shape[0]
    d = np.where(np.isfinite(d), d, 0.0)
    reach = d > 0
    out = {}
    for name, axis in (("out", 1), ("in", 0)):
        cnt = reach.sum(axis=axis).astype(float)
        far = d.sum(axis=axis)
        with np.errstate(divide="ignore", invalid="ignore"):
            c = (cnt / max(n - 1, 1)) * np.where(far > 0, cnt / far, 0.0)
        out[name] = np.nan_to_num(c)
    out["total"] = out["in"] + out["out"]
    return out


def node_betweenness(adj, normalized: bool = False) -> np.ndarray:
    r"""Betweenness of every node: the number of shortest paths that pass through it."""
    import networkx as nx

    from .._graph import to_networkx

    G = to_networkx(_no_loops(adj))
    bc = nx.betweenness_centrality(G, normalized=normalized)
    return np.array([bc[i] for i in range(G.number_of_nodes())])


def edge_betweenness(adj, normalized: bool = False) -> sp.csr_array:
    """Edge betweenness as a sparse matrix aligned with the adjacency matrix."""
    import networkx as nx

    from .._graph import to_networkx

    A = _no_loops(adj)
    G = to_networkx(A)
    eb = nx.edge_betweenness_centrality(G, normalized=normalized)
    n = A.shape[0]
    rows, cols, vals = [], [], []
    for (u, v), val in eb.items():
        rows.append(u)
        cols.append(v)
        vals.append(val)
    return sp.csr_array((vals, (rows, cols)), shape=(n, n))


def pagerank(adj, alpha: float = 0.85) -> np.ndarray:
    r"""PageRank in percent, as in MATLAB ``pageRank``.

    Solves :math:`(\mathbf{D}-\alpha\mathbf{W}^{\mathsf T})\mathbf{z}=\mathbf{1}`,
    :math:`\mathbf{p}=\mathbf{D}\mathbf{z}` with :math:`D_{ii}=\max(d^{out}_i,1)` and
    returns :math:`100\,\mathbf{p}/\sum_i p_i`.
    """
    A = sp.csr_array(as_adjacency(adj), dtype=float)
    n = A.shape[0]
    if n == 0:
        return np.zeros(0)
    dout = np.maximum(np.asarray(A.sum(axis=1)).ravel(), 1.0)
    D = sp.diags_array(dout)
    from scipy.sparse.linalg import spsolve

    z = spsolve(sp.csc_array(D - alpha * A.T), np.ones(n))
    p = dout * np.atleast_1d(z)
    return 100.0 * p / p.sum()
