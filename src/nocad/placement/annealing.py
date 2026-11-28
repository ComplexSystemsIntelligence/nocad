# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Simulated annealing placement of additional driver and sensor nodes.

Leitold, Vathy-Fogarassy and Abonyi (2018) cast the placement of :math:`K^+` additional
sensors as a medoid problem on the network: the configured nodes are medoids, every
state belongs to its closest medoid, and the cost

.. math::
    \mathrm{cost}(\mathcal{S},\beta)=\beta\max_i\rho_i+(1-\beta)\frac{1}{N}\sum_i\rho_i

combines the worst and the mean relative order. The :math:`K` nodes required for
observability stay fixed; the additional ones are moved by simulated annealing with
the temperature schedule :math:`T_{t+1}=\alpha T_t`,
:math:`\alpha=(T_{\min}/T_{\max})^{1/t_{\max}}`.

* **mCLASA** (modified Clustering Large Applications based on Simulated Annealing)
  replaces a random additional node by a random state.
* **GDFCMSA** (Geodesic Distance based Fuzzy c-Medoid clustering with Simulated
  Annealing) draws the replacement by roulette wheel from the fuzzy memberships of the
  states in the removed medoid,

  .. math::
      \mu_{ij}=\Big[\sum_{k}\big(d_{ij}/d_{kj}\big)^{2/(m-1)}\Big]^{-1},

  computed from symmetric geodesic distances, with the fuzziness :math:`m` decreasing
  from :math:`m_{\max}=10` to :math:`m_{\min}=2` along the run: the search starts
  wide and ends near the hard medoid assignment.
"""

from __future__ import annotations

import numpy as np

from .._utils import check_random_state
from ..distances import geodesic_distances, placement_cost

__all__ = ["anneal", "annealing_placement"]


def _prepare(adj):
    D = geodesic_distances(adj)
    n = D.shape[0]
    D[~np.isfinite(D)] = n  # MATLAB: unreachable -> the largest distance
    return D


def anneal(
    D: np.ndarray,
    fixed,
    n_add: int,
    method: str = "gdfcmsa",
    beta: float = 0.5,
    n_iter: int = 500,
    t_max: float = 10.0,
    t_min: float = 1e-2,
    m_max: float = 10.0,
    m_min: float = 2.0,
    rng=None,
):
    """One simulated annealing run with ``n_add`` additional nodes.

    Parameters
    ----------
    D : ndarray of shape (N, N)
        Distances ``D[s, i]`` from a candidate node to every state (finite).
    fixed : array-like of int
        Nodes that must stay in the configuration.

    Returns
    -------
    nodes : ndarray of int (fixed first), cost : float
    """
    rng = check_random_state(rng)
    n = D.shape[0]
    fixed = np.asarray(fixed, dtype=int)
    if n_add <= 0:
        return fixed.copy(), placement_cost(D, fixed, beta)[0] if fixed.size else np.inf
    forbidden = np.flatnonzero((D == n).sum(axis=1) >= n - 2)
    pool = np.setdiff1d(np.arange(n), np.union1d(fixed, forbidden))
    if pool.size < n_add:
        pool = np.setdiff1d(np.arange(n), fixed)
    extra = rng.choice(pool, size=min(n_add, pool.size), replace=False)
    nodes = np.concatenate([fixed, extra]).astype(int)
    K = fixed.size
    k_add = nodes.size - K
    if k_add == 0:
        return nodes, placement_cost(D, nodes, beta)[0]
    Df = np.minimum(D, D.T)
    cost = placement_cost(D, nodes, beta)[0]
    best_nodes, best_cost = nodes.copy(), cost
    T, m = t_max, m_max
    tau = (t_min / t_max) ** (1.0 / n_iter)
    tau_m = (m_min / m_max) ** (1.0 / n_iter)
    for _ in range(n_iter):
        pick = K + int(rng.integers(k_add))
        if method == "gdfcmsa":
            dist = Df[nodes, :] + 1e-4
            w = dist ** (-2.0 / (m - 1.0))
            mu = w / w.sum(axis=0, keepdims=True)
            p = mu[pick].copy()
        elif method == "mclasa":
            p = np.ones(n)
        else:
            raise ValueError(f"unknown method {method!r}")
        p[nodes] = 0.0  # never duplicate a configured node
        if p.sum() <= 0:
            break
        new = int(rng.choice(n, p=p / p.sum()))
        trial = nodes.copy()
        trial[pick] = new
        c_new = placement_cost(D, trial, beta)[0]
        if c_new <= cost or rng.random() < np.exp(-(c_new - cost) / T):
            nodes, cost = trial, c_new
            if cost < best_cost:
                best_nodes, best_cost = nodes.copy(), cost
        T *= tau
        m *= tau_m
    return best_nodes, best_cost


def annealing_placement(
    adj,
    fixed,
    method: str = "gdfcmsa",
    r_max: float | None = None,
    n_add: int | None = None,
    beta: float = 0.5,
    n_iter: int = 500,
    n_runs: int = 10,
    random_state=None,
):
    r"""Add nodes by mCLASA or GDFCMSA (MATLAB ``mCLASArMax``, ``GDFCMSArMax``, ``...addMax``).

    Parameters
    ----------
    adj : network
        For sensors pass the reversed network, so that distances run from the sensor
        candidates to the states.
    fixed : array-like of int
        Nodes of the matching-based configuration (kept).
    r_max : float, optional
        Add nodes one at a time until the maximal relative order is at most ``r_max``.
    n_add : int, optional
        Add exactly ``n_add`` nodes (used if ``r_max`` is None).
    n_iter, n_runs : int
        Annealing iterations per run and independent runs per number of added nodes.

    Returns
    -------
    nodes : ndarray of int
        Best configuration found (sorted).
    history : list of dict
        For every number of added nodes :math:`K^+`: best cost, maximal and mean
        relative order and the configuration.
    """
    rng = check_random_state(random_state)
    D = _prepare(adj)
    n = D.shape[0]
    fixed = np.asarray(fixed, dtype=int)
    c0, mx0, mean0 = placement_cost(D, fixed, beta) if fixed.size else (np.inf, np.inf, np.inf)
    history = [{"n_added": 0, "cost": c0, "max_order": mx0, "mean_order": mean0, "nodes": np.sort(fixed)}]
    if r_max is None and n_add is None:
        raise ValueError("give r_max or n_add")
    targets = [n_add] if r_max is None else range(1, n - fixed.size + 1)
    if r_max is not None and mx0 <= r_max:
        return np.sort(fixed), history
    for k in targets:
        best = None
        for _ in range(n_runs):
            nodes, cost = anneal(D, fixed, k, method=method, beta=beta, n_iter=n_iter, rng=rng)
            if best is None or cost < best[1]:
                best = (nodes, cost)
        c, mx, mean = placement_cost(D, best[0], beta)
        history.append(
            {"n_added": k, "cost": c, "max_order": mx, "mean_order": mean, "nodes": np.sort(best[0])}
        )
        if r_max is not None and mx <= r_max:
            break
    return history[-1]["nodes"], history
