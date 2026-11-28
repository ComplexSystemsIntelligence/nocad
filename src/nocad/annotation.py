# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Label every node and edge of a network by its role in controllability and observability.

:func:`annotate` collects, in two tables, everything the toolbox knows about a network
and an input/output configuration: the role of every state variable (driver or sensor
node, critical / intermittent / redundant across all maximum matchings, driver and
sensor type), its place in the structure (strongly connected component, source or sink
component, level of the hierarchy, stem or bud of a control cactus) and its distances
(control and observation depth, nearest driver and sensor); for every edge whether it
is matched, its class across all maximum matchings, its part in the cacti and its
connection type. The tables are the basis of every export of :mod:`nocad.io`: they
become node and edge attributes in GraphML, GEXF, Cytoscape JSON, DOT and CSV files, so
that other tools (Gephi, Cytoscape, Graphviz, yEd, spreadsheets) can filter and style
the network by the same roles.

Conventions: unreachable distances are ``-1``; levels count strongly connected
components from the source components (``control_level``) or to the sink components
(``observation_level``); the ``classes`` column joins the categorical roles into one
space-separated string (the CSS-like classes of Cytoscape.js).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import scipy.sparse as sp

from ._graph import as_adjacency, edge_list, node_labels
from ._utils import Bunch
from .components import condensation
from .connection import connection_type
from .design import InputOutputDesign, input_matrix, output_matrix
from .distances import control_depth, control_regions, observation_depth, observation_regions
from .matching import edge_classes, node_roles
from .profiles import driver_types, sensor_types

__all__ = ["annotate", "node_table", "edge_table", "component_levels", "NODE_COLUMNS", "EDGE_COLUMNS"]

#: Columns of the node table and their meaning.
NODE_COLUMNS = {
    "label": "node name",
    "driver": "receives an input",
    "sensor": "is measured by an output",
    "io_role": "driver, sensor, driver+sensor or state",
    "inputs": "names of the inputs acting on the node (u1, u2, ...)",
    "outputs": "names of the outputs reading the node (y1, y2, ...)",
    "control_role": "critical, intermittent or redundant across all maximum matchings",
    "observation_role": "the same on the reversed network",
    "driver_type": "source, external, internal or inaccessible (drivers only)",
    "sensor_type": "the same for sensors",
    "scc": "strongly connected component (topological index)",
    "scc_size": "number of nodes of its component",
    "source_component": "its component has no incoming edge",
    "sink_component": "its component has no outgoing edge",
    "control_level": "components on the longest chain from a source component",
    "observation_level": "components on the longest chain to a sink component",
    "control_depth": "distance from the nearest driver node (-1: unreachable)",
    "observation_depth": "distance to the nearest sensor node (-1: none reached)",
    "control_region": "nearest driver node",
    "observation_region": "nearest sensor node",
    "control_cactus": "stem, bud or unattached in the control cacti",
    "control_cactus_input": "input of the cactus the node belongs to",
    "observation_cactus": "stem, bud or unattached in the observation cacti",
    "in_degree": "number of parents (self-loop excluded)",
    "out_degree": "number of children (self-loop excluded)",
    "self_loop": "has a self-loop",
    "classes": "space-separated categorical roles",
}

#: Columns of the edge table and their meaning.
EDGE_COLUMNS = {
    "source": "label of the start node",
    "target": "label of the end node",
    "control_matched": "in the control matching of the design",
    "observation_matched": "in the observation matching of the design",
    "control_class": "critical, ordinary or redundant across all maximum matchings",
    "observation_class": "the same on the reversed network",
    "control_cactus": "stem, bud, attach or other",
    "observation_cactus": "stem, bud, attach or other (in the original direction)",
    "connection_type": "a-g, the pattern of the two connected states",
    "within_scc": "both ends in one strongly connected component",
    "self_loop": "start and end coincide",
    "classes": "space-separated categorical roles",
}


def component_levels(adj) -> tuple[np.ndarray, np.ndarray]:
    """Longest-path levels of the strongly connected components.

    Returns
    -------
    control_level, observation_level : ndarray of int, one value per node
        Number of components on the longest chain from a source component to the node's
        component, and from it to a sink component (0 on sources and sinks).

    Examples
    --------
    >>> component_levels([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    (array([0, 1, 2]), array([2, 1, 0]))
    """
    cond = condensation(as_adjacency(adj))
    p = cond.n_components
    dag = sp.csr_array(cond.dag)
    dagT = sp.csr_array(dag.T)
    down = np.zeros(p, dtype=int)
    for c in range(p):  # labels are topological
        preds = dagT.indices[dagT.indptr[c] : dagT.indptr[c + 1]]
        down[c] = down[preds].max() + 1 if preds.size else 0
    up = np.zeros(p, dtype=int)
    for c in range(p - 1, -1, -1):
        succ = dag.indices[dag.indptr[c] : dag.indptr[c + 1]]
        up[c] = up[succ].max() + 1 if succ.size else 0
    return down[cond.labels], up[cond.labels]


def _names(prefix, k):
    return [f"{prefix}{j + 1}" for j in range(k)]


def _cactus_parts(adj, matching, shared, io_matrix_rows, input_names):
    """Node and edge parts of the cacti of one direction (control on ``adj``)."""
    from .viz.layouts import control_cacti

    n = adj.shape[0]
    cacti = control_cacti(adj, matching=matching, shared=shared)
    node_part = np.full(n, "", dtype=object)
    node_input = np.full(n, "", dtype=object)
    edge_part = {}
    stem_input = []
    for stem in cacti.stems:
        names = [input_names[k] for k in io_matrix_rows.get(stem[0], [])]
        stem_input.append(",".join(names))
        for v in stem:
            node_part[v] = "stem"
            node_input[v] = stem_input[-1]
        for a, b in zip(stem[:-1], stem[1:], strict=True):
            edge_part[(a, b)] = "stem"
    for b, cyc in enumerate(cacti.buds):
        attached = b not in cacti.unattached
        owner = cacti.owner[b]
        for v in cyc:
            node_part[v] = "bud" if attached else "unattached"
            node_input[v] = (
                (stem_input[owner] if 0 <= owner < len(stem_input) else input_names[0]) if attached else ""
            )
        for k, v in enumerate(cyc):
            edge_part[(v, cyc[(k + 1) % len(cyc)])] = "bud"
        u, v = cacti.attach[b]
        if u >= 0:
            edge_part[(u, v)] = "attach"
    return node_part, node_input, edge_part


def annotate(
    adj,
    design=None,
    *,
    method: str = "path_finding",
    drivers=None,
    sensors=None,
    labels=None,
    centrality: bool = False,
    robustness: bool = False,
) -> Bunch:
    r"""Node and edge tables with the controllability and observability role of every element.

    Parameters
    ----------
    adj : network
        Adjacency matrix, sparse matrix, ``networkx.DiGraph`` or ``pandas.DataFrame``;
        node names of graphs and data frames become the labels.
    design : InputOutputDesign, optional
        A fitted design; designed with ``method`` when omitted.
    method : str, default="path_finding"
        Design method if ``design`` is None (see :class:`~nocad.InputOutputDesign`).
    drivers, sensors : array-like of int, optional
        Configuration to annotate instead of the design's nodes (for example the result
        of a :class:`~nocad.placement.Placement`); matchings and cacti still come from the
        design.
    labels : list of str, optional
        Node names (default: names of the input graph, else ``x1, x2, ...``).
    centrality : bool, default=False
        Add ``control_centrality`` and ``observe_centrality`` (generic ranks).
    robustness : bool, default=False
        Add ``control_critical`` / ``observe_critical``: the loss of the node destroys
        structural controllability / observability of the configuration.

    Returns
    -------
    result : Bunch with ``nodes`` and ``edges`` (pandas DataFrames, columns described in
        :data:`NODE_COLUMNS` and :data:`EDGE_COLUMNS`), ``graph`` (dict of network-level
        values) and ``design``.

    Examples
    --------
    >>> from nocad.datasets import load_nocad_example
    >>> ann = annotate(load_nocad_example().adj)
    >>> ann.nodes.loc[ann.nodes.driver, ["label", "control_role", "driver_type"]].values.tolist()
    [['x8', 'critical', 'source']]
    >>> ann.edges.query("control_cactus == 'stem'")[["source", "target"]].values.tolist()
    [['x6', 'x7'], ['x7', 'x9'], ['x8', 'x6']]
    """
    labels = [str(v) for v in labels] if labels is not None else node_labels(adj)
    A = as_adjacency(adj)
    n = A.shape[0]
    if design is None:
        design = InputOutputDesign(method).fit(A)
    if drivers is None:
        drivers, B = design.driver_nodes_, design.B_
    else:
        drivers = np.unique(np.asarray(drivers, dtype=int))
        B = input_matrix(n, drivers)
    if sensors is None:
        sensors, C = design.sensor_nodes_, design.C_
    else:
        sensors = np.unique(np.asarray(sensors, dtype=int))
        C = output_matrix(n, sensors)
    B, C = sp.csr_array(B), sp.csr_array(C)
    u_names, y_names = _names("u", B.shape[1]), _names("y", C.shape[0])
    rows_b = {int(i): sorted(set(B.indices[B.indptr[i] : B.indptr[i + 1]].tolist())) for i in range(n)}
    Ct = sp.csr_array(C.T)
    rows_c = {int(i): sorted(set(Ct.indices[Ct.indptr[i] : Ct.indptr[i + 1]].tolist())) for i in range(n)}

    is_d = np.zeros(n, dtype=bool)
    is_d[drivers] = True
    is_s = np.zeros(n, dtype=bool)
    is_s[sensors] = True
    io_role = np.where(
        is_d & is_s, "driver+sensor", np.where(is_d, "driver", np.where(is_s, "sensor", "state"))
    )
    AT = sp.csr_array(A.T)  # state matrix structure
    dt = driver_types(AT, B) if drivers.size else {}
    st = sensor_types(AT, C) if sensors.size else {}

    def type_of(types, i):
        for name in ("source", "external", "internal", "inaccessible"):
            if name in types and types[name][i]:
                return name
        return ""

    cond = condensation(A)
    lv_c, lv_o = component_levels(A)
    rc, ro = control_depth(A, drivers), observation_depth(A, sensors)
    rgc, rgo = control_regions(A, drivers), observation_regions(A, sensors)
    off = A.copy().tolil()
    off.setdiag(False)
    off = sp.csr_array(off)
    loops = np.asarray(A.diagonal()).astype(bool)

    c_part, c_input, c_edges = _cactus_parts(
        A, design.control_matching_, design.shared_driver_nodes_, rows_b, u_names
    )
    o_part, _, o_edges_rev = _cactus_parts(
        sp.csr_array(A.T), design.observation_matching_, design.shared_sensor_nodes_, rows_c, y_names
    )
    nodes = pd.DataFrame(
        {
            "label": labels,
            "driver": is_d,
            "sensor": is_s,
            "io_role": io_role,
            "inputs": [",".join(u_names[k] for k in rows_b[i]) for i in range(n)],
            "outputs": [",".join(y_names[k] for k in rows_c[i]) for i in range(n)],
            "control_role": node_roles(A),
            "observation_role": node_roles(sp.csr_array(A.T)),
            "driver_type": [type_of(dt, i) for i in range(n)],
            "sensor_type": [type_of(st, i) for i in range(n)],
            "scc": cond.labels.astype(int),
            "scc_size": cond.sizes[cond.labels].astype(int),
            "source_component": np.isin(cond.labels, cond.sources),
            "sink_component": np.isin(cond.labels, cond.sinks),
            "control_level": lv_c,
            "observation_level": lv_o,
            "control_depth": np.where(np.isfinite(rc), rc, -1).astype(int),
            "observation_depth": np.where(np.isfinite(ro), ro, -1).astype(int),
            "control_region": [labels[r] if r >= 0 else "" for r in rgc],
            "observation_region": [labels[r] if r >= 0 else "" for r in rgo],
            "control_cactus": c_part,
            "control_cactus_input": c_input,
            "observation_cactus": o_part,
            "in_degree": np.asarray(off.sum(axis=0)).ravel().astype(int),
            "out_degree": np.asarray(off.sum(axis=1)).ravel().astype(int),
            "self_loop": loops,
        }
    )
    if centrality:
        from .structural import control_centrality, observe_centrality

        nodes["control_centrality"] = control_centrality(AT).astype(int)
        nodes["observe_centrality"] = observe_centrality(AT).astype(int)
    if robustness:
        from .robustness import node_removal_robustness

        r = node_removal_robustness(A, drivers=drivers, sensors=sensors)
        nodes["control_critical"] = ~r.controllable
        nodes["observe_critical"] = ~r.observable
    tags = []
    for row in nodes.itertuples(index=False):
        t = [row.io_role.replace("+", " ")] if row.io_role != "state" else ["state"]
        t.append(f"control-{row.control_role}")
        t.append(f"observation-{row.observation_role}")
        if row.driver_type:
            t.append(f"driver-{row.driver_type}")
        if row.sensor_type:
            t.append(f"sensor-{row.sensor_type}")
        if row.source_component:
            t.append("source-component")
        if row.sink_component:
            t.append("sink-component")
        if row.control_cactus:
            t.append(f"cactus-{row.control_cactus}")
        tags.append(" ".join(dict.fromkeys(t)))
    nodes["classes"] = tags

    E = edge_list(A)
    cm, om = design.control_matching_, design.observation_matching_
    ec_c = edge_classes(A, cm)
    ec_o_rev = edge_classes(sp.csr_array(A.T), om)
    rows = []
    for j, i in E:
        j, i = int(j), int(i)
        c_match = bool(cm.matched_by[i] == j)
        o_match = bool(om.matched_by[j] == i)
        rec = {
            "source": labels[j],
            "target": labels[i],
            "control_matched": c_match,
            "observation_matched": o_match,
            "control_class": ec_c.get((j, i), ""),
            "observation_class": ec_o_rev.get((i, j), ""),
            "control_cactus": c_edges.get((j, i), "other"),
            "observation_cactus": o_edges_rev.get((i, j), "other"),
            "connection_type": connection_type(A, j, i) if j != i else "loop",
            "within_scc": bool(cond.labels[j] == cond.labels[i]),
            "self_loop": j == i,
        }
        t = [f"control-{rec['control_class']}", f"observation-{rec['observation_class']}"]
        if rec["control_matched"]:
            t.append("control-matched")
        if rec["observation_matched"]:
            t.append("observation-matched")
        if rec["control_cactus"] != "other":
            t.append(f"cactus-{rec['control_cactus']}")
        t.append("within-scc" if rec["within_scc"] else "between-scc")
        rec["classes"] = " ".join(t)
        rows.append(rec)
    edges = pd.DataFrame(rows, columns=list(EDGE_COLUMNS))
    edges["source_index"] = E[:, 0] if E.size else np.zeros(0, int)
    edges["target_index"] = E[:, 1] if E.size else np.zeros(0, int)
    from . import __version__

    graph = {
        "generator": f"nocad {__version__}",
        "method": getattr(design, "method", method),
        "n_states": int(n),
        "n_edges": int(A.nnz),
        "n_inputs": int(B.shape[1]),
        "n_outputs": int(C.shape[0]),
        "n_drivers": int(is_d.sum()),
        "n_sensors": int(is_s.sum()),
        "n_components": int(cond.n_components),
        "max_control_depth": int(nodes.control_depth.max()) if n else 0,
        "max_observation_depth": int(nodes.observation_depth.max()) if n else 0,
    }
    return Bunch(nodes=nodes, edges=edges, graph=graph, design=design, B=B, C=C)


def node_table(adj, **kwargs) -> pd.DataFrame:
    """Node table of :func:`annotate`."""
    return annotate(adj, **kwargs).nodes


def edge_table(adj, **kwargs) -> pd.DataFrame:
    """Edge table of :func:`annotate`."""
    return annotate(adj, **kwargs).edges
