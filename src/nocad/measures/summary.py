# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""All measures of a system in one call (MATLAB ``matricesToStruct``)."""

from __future__ import annotations

import numpy as np
import pandas as pd
import scipy.sparse as sp

from .._graph import as_adjacency, edge_list, resolve_labels
from .._utils import Bunch
from ..distances import control_distance_matrix, diameter, observation_distance_matrix, relative_degree
from ..profiles import driver_types, sensor_types
from ..structural import control_centrality, is_controllable, is_observable, observe_centrality
from .network import (
    closeness_centrality,
    degree,
    degree_correlation,
    degree_freeman,
    degree_in,
    degree_out,
    degree_scott,
    degree_variance,
    density,
    edge_betweenness,
    node_betweenness,
    num_edges,
    num_nodes,
    pagerank,
    pearson_dir,
    percent_loop_sym,
)
from .similarity import (
    driver_similarity,
    edge_similarity,
    endpoint_similarity,
    reach_c,
    reach_o,
    sensor_similarity,
)

__all__ = ["get_config", "system_measures", "measures_tables"]

_ALL = (
    "controllable observable num_nodes num_edges density diameter degree_freeman degree_variance "
    "degree_relative pearson percent_loop_sym degree_in degree_out degree degree_scott closeness "
    "betweenness pagerank degree_correlation control_centrality observe_centrality driver_types "
    "sensor_types controlling observing driver_similarity sensor_similarity reach edge_betweenness "
    "edge_similarity endpoint_similarity"
).split()


def get_config(**overrides) -> dict[str, bool]:
    """Which measures :func:`system_measures` computes (MATLAB ``getConfig``); all by default.

    Examples
    --------
    >>> cfg = get_config(edge_similarity=False)
    >>> cfg["edge_similarity"], cfg["density"]
    (False, True)
    """
    cfg = {k: True for k in _ALL}
    for k, v in overrides.items():
        if k not in cfg:
            raise ValueError(f"unknown measure {k!r}")
        cfg[k] = bool(v)
    return cfg


def _dense(M):
    return M.toarray() if sp.issparse(M) else np.asarray(M, dtype=float)


def system_measures(A, B, C, D=None, config: dict | None = None, random_state=0) -> Bunch:
    r"""Compute the measures of the system characterisation module.

    Parameters
    ----------
    A, B, C, D : array-like or sparse
        State-space matrices; the network is :math:`\mathbf{W}=\mathbf{A}^{\mathsf T}`.
    config : dict, optional
        Output of :func:`get_config`; all measures by default.

    Returns
    -------
    data : Bunch with the nested structure of MATLAB ``matricesToStruct``:
        ``data.system.describe`` (matrices, effect graph), ``data.system.measure``
        (network-level values), ``data.node.centrality``, ``data.node.cluster`` and
        ``data.edge``.

    Examples
    --------
    >>> from nocad import generate_matrices
    >>> from nocad.datasets import load_nocad_example
    >>> A, B, C, D = generate_matrices(load_nocad_example().adj)
    >>> data = system_measures(A, B, C, D, get_config(edge_similarity=False))
    >>> data.system.measure.num_nodes, data.system.measure.num_edges, data.system.measure.diameter
    (9, 15, 4.0)
    """
    cfg = get_config() if config is None else {**get_config(), **config}
    A_, B_, C_ = _dense(A), np.atleast_2d(_dense(B)), np.atleast_2d(_dense(C))
    D_ = np.zeros((C_.shape[0], B_.shape[1])) if D is None else np.atleast_2d(_dense(D))
    adj = as_adjacency(A_.T)
    drivers = np.flatnonzero((B_ != 0).any(axis=1))
    sensors = np.flatnonzero((C_ != 0).any(axis=0))

    measure = Bunch()
    if cfg["controllable"]:
        measure.controllable = is_controllable(A_, B_)
    if cfg["observable"]:
        measure.observable = is_observable(A_, C_)
    if cfg["num_nodes"]:
        measure.num_nodes = num_nodes(adj)
    if cfg["num_edges"]:
        measure.num_edges = num_edges(adj)
    if cfg["density"]:
        measure.density = density(adj)
    if cfg["diameter"]:
        measure.diameter = diameter(adj)
    if cfg["degree_freeman"]:
        measure.degree_freeman = degree_freeman(adj)
    if cfg["degree_variance"]:
        measure.degree_variance = degree_variance(adj)
    if cfg["degree_relative"]:
        measure.degree_relative = relative_degree(adj, drivers, sensors)
    if cfg["pearson"]:
        for kind in ("in-in", "in-out", "out-out", "out-in"):
            measure["r_" + kind.replace("-", "_")] = pearson_dir(adj, kind)
    if cfg["percent_loop_sym"]:
        measure.percent_loops, measure.percent_sym = percent_loop_sym(adj)

    centrality = Bunch()
    if cfg["degree_in"]:
        centrality.degree_in = degree_in(adj)
    if cfg["degree_out"]:
        centrality.degree_out = degree_out(adj)
    if cfg["degree"]:
        centrality.degree = degree(adj)
    if cfg["degree_scott"]:
        centrality.degree_scott = degree_scott(adj)
    if cfg["closeness"]:
        cl = closeness_centrality(adj)
        centrality.in_closeness, centrality.out_closeness = cl["in"], cl["out"]
        centrality.closeness = cl["total"]
    if cfg["betweenness"]:
        centrality.betweenness = node_betweenness(adj)
    if cfg["pagerank"]:
        centrality.pagerank = pagerank(adj)
    if cfg["degree_correlation"]:
        for k, v in degree_correlation(adj).items():
            centrality[k.replace("-", "_") + "_correl"] = v
    if cfg["control_centrality"]:
        centrality.control = control_centrality(A_, B_, random_state=random_state)
    if cfg["observe_centrality"]:
        centrality.observe = observe_centrality(A_, C_, random_state=random_state)

    cluster = Bunch()
    n = A_.shape[0]
    cluster.driver_nodes = np.isin(np.arange(n), drivers)
    cluster.sensor_nodes = np.isin(np.arange(n), sensors)
    if cfg["driver_types"]:
        for k, v in driver_types(A_, B_).items():
            cluster["driver_" + k] = v
    if cfg["sensor_types"]:
        for k, v in sensor_types(A_, C_).items():
            cluster["sensor_" + k] = v
    if cfg["controlling"]:
        cluster.controlling = control_distance_matrix(A_, B_)
    if cfg["observing"]:
        cluster.observing = observation_distance_matrix(A_, C_)
    if cfg["driver_similarity"]:
        cluster.driver_similarity = driver_similarity(A_, B_)
    if cfg["sensor_similarity"]:
        cluster.sensor_similarity = sensor_similarity(A_, C_)
    if cfg["reach"]:
        cluster.Rc = reach_c(A_)
        cluster.Ro = reach_o(A_)

    edge = Bunch(edges=edge_list(adj))
    if cfg["edge_betweenness"]:
        edge.betweenness = edge_betweenness(adj)
    if cfg["edge_similarity"]:
        edge.similarity = edge_similarity(adj)[0]
    if cfg["endpoint_similarity"]:
        edge.endpoint_sim = endpoint_similarity(adj)

    describe = Bunch(A=A_, B=B_, C=C_, D=D_, effect_graph=adj.toarray().astype(int))
    return Bunch(
        system=Bunch(describe=describe, measure=measure),
        node=Bunch(centrality=centrality, cluster=cluster),
        edge=edge,
    )


def measures_tables(A, B, C, D=None, labels=None, config: dict | None = None, random_state=0) -> Bunch:
    """The measures of :func:`system_measures` as pandas DataFrames.

    Returns
    -------
    tables : Bunch with ``system`` (one row per scalar measure), ``nodes`` (one row per
        state variable) and ``edges`` (one row per edge).
    """
    data = system_measures(A, B, C, D, config=config, random_state=random_state)
    n = data.system.describe.A.shape[0]
    labels = resolve_labels(A, labels) if labels is not None or n else labels
    system = pd.DataFrame({"value": pd.Series(dict(data.system.measure), dtype=object)})
    cols = {k: v for k, v in data.node.centrality.items() if np.ndim(v) == 1}
    cols.update({k: v for k, v in data.node.cluster.items() if np.ndim(v) == 1})
    nodes = pd.DataFrame(cols, index=labels)
    E = data.edge.edges
    edges = pd.DataFrame({"start": [labels[j] for j in E[:, 0]], "end": [labels[i] for i in E[:, 1]]})
    if "betweenness" in data.edge:
        edges["betweenness"] = [data.edge.betweenness[j, i] for j, i in E]
    if "endpoint_sim" in data.edge:
        edges["endpoint_similarity"] = [data.edge.endpoint_sim[j, i] for j, i in E]
    return Bunch(system=system, nodes=nodes, edges=edges, data=data)
