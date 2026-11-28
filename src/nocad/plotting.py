# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Drawing primitives for networks of state variables.

All functions accept an optional ``ax`` and return the :class:`~matplotlib.axes.Axes`
they drew on; they never call ``plt.show()``. Roles have fixed colors in every figure
of the package and the book: driver nodes and inputs blue, sensor nodes and outputs
vermilion, nodes that are both purple, matched edges green, other states gray
(Okabe--Ito palette).
"""

from __future__ import annotations

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyArrowPatch

from ._graph import as_adjacency, edge_list, node_labels, resolve_labels, resolve_pos

__all__ = [
    "PALETTE",
    "ROLE_COLORS",
    "default_layout",
    "LAYOUTS",
    "as_pos_dict",
    "draw_network",
    "plot_network",
    "role_colors",
    "legend_handles",
]

#: Okabe–Ito color-blind-safe palette, fixed assignment order.
PALETTE = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#F0E442", "#000000"]

#: Fixed colors of node roles and edge kinds.
ROLE_COLORS = {
    "driver": "#0072B2",
    "sensor": "#D55E00",
    "both": "#CC79A7",
    "state": "#AEB8C2",
    "matched": "#009E73",
    "edge": "#8A96A3",
    "attach": "#E69F00",
    "critical": "#D55E00",
    "ink": "#1F2A36",
    "brand": "#285780",
}


def _ax(ax, figsize=(5.5, 4.5), grid=False):
    if ax is None:
        _, ax = plt.subplots(figsize=figsize)
    if grid:
        ax.grid(True, color="0.9", linewidth=0.6)
        ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    return ax


def _clean(ax):
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_aspect("equal")


#: Layouts accepted by :func:`default_layout`.
LAYOUTS = (
    "auto",
    "kamada_kawai",
    "spring",
    "spectral",
    "circular",
    "shell",
    "multipartite",
    "hierarchy",
    "observation_hierarchy",
)


def default_layout(adj, random_state=0, scale: float = 1.0, method: str = "auto") -> np.ndarray:
    """Node positions for a network drawing.

    Parameters
    ----------
    adj : network
    random_state : int
        Seed of the spring layout.
    scale : float
        Half-width of the bounding box of the result.
    method : str, default="auto"
        ``"auto"`` (Kamada--Kawai up to 80 nodes, spring above, disconnected parts side by
        side); a NetworkX layout (``"kamada_kawai"``, ``"spring"``, ``"spectral"``,
        ``"circular"``, ``"shell"``); ``"multipartite"`` (NetworkX multipartite layout with
        the levels of the SCC hierarchy as layers); ``"hierarchy"`` and
        ``"observation_hierarchy"`` (:func:`nocad.viz.hierarchy_layout`). ``"default"`` is
        an alias of ``"auto"``.

    Returns
    -------
    pos : ndarray of shape (N, 2); :func:`as_pos_dict` turns it into a NetworkX ``pos``.
    """
    import networkx as nx

    A = as_adjacency(adj)
    n = A.shape[0]
    if n == 0:
        return np.zeros((0, 2))
    method = "auto" if method in (None, "default") else method
    if method not in LAYOUTS:
        raise ValueError(f"unknown layout {method!r}; use one of {LAYOUTS}")
    if method in ("hierarchy", "observation_hierarchy"):
        from .viz.layouts import hierarchy_layout

        P = hierarchy_layout(A, direction="control" if method == "hierarchy" else "observation").pos
        return _normalize(P, scale)
    if method != "auto":
        D = nx.DiGraph()
        D.add_nodes_from(range(n))
        D.add_edges_from((int(a), int(b)) for a, b in edge_list(A) if a != b)
        U = D.to_undirected()
        if method == "multipartite":
            from .annotation import component_levels

            lv = component_levels(A)[0]
            for i in range(n):
                D.nodes[i]["level"] = int(lv[i])
            p = nx.multipartite_layout(D, subset_key="level", align="horizontal")
            P = np.array([p[i] for i in range(n)], dtype=float)
            P[:, 1] = -lv.astype(float)  # sources on top
        elif method == "spring":
            p = nx.spring_layout(U, seed=random_state, iterations=200)
            P = np.array([p[i] for i in range(n)], dtype=float)
        else:
            fn = getattr(nx, f"{method}_layout")
            p = fn(U)
            P = np.array([p[i] for i in range(n)], dtype=float)
        return _normalize(P, scale)
    G = nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from((int(a), int(b)) for a, b in edge_list(A) if a != b)
    pos = np.zeros((n, 2))
    comps = sorted(nx.connected_components(G), key=lambda c: (-len(c), min(c)))
    x0 = 0.0
    for comp in comps:
        nodes = sorted(comp)
        H = G.subgraph(nodes)
        if len(nodes) == 1:
            p = {nodes[0]: np.zeros(2)}
        elif len(nodes) <= 80:
            p = nx.kamada_kawai_layout(H)
        else:
            p = nx.spring_layout(H, seed=random_state, iterations=200)
        P = np.array([p[v] for v in nodes], dtype=float)
        P -= P.mean(axis=0)
        r = np.abs(P).max() if np.abs(P).max() > 0 else 1.0
        size = np.sqrt(len(nodes))
        P = P / r * 0.5 * size
        width = P[:, 0].max() - P[:, 0].min() if len(nodes) > 1 else 0.0
        P[:, 0] += x0 - P[:, 0].min()
        pos[nodes] = P
        x0 += width + 0.8
    return _normalize(pos, scale)


def _normalize(pos, scale):
    pos = np.asarray(pos, dtype=float)
    pos = pos - pos.mean(axis=0)
    span = np.abs(pos).max() if pos.size else 0.0
    return pos / span * scale if span > 0 else pos


def as_pos_dict(pos, G=None) -> dict:
    """NetworkX-style ``pos`` dictionary from an ``(N, 2)`` array.

    Keys are the nodes of ``G`` if it is a networkx graph, the labels of ``G`` if it is a
    DataFrame, otherwise the integer indices.

    Examples
    --------
    >>> as_pos_dict([[0, 0], [1, 0]])
    {0: (0.0, 0.0), 1: (1.0, 0.0)}
    """
    P = np.asarray(pos, dtype=float)
    if G is not None and type(G).__module__.startswith("networkx"):
        keys = list(G.nodes())
    elif G is not None and hasattr(G, "columns"):
        keys = node_labels(G)
    else:
        keys = list(range(P.shape[0]))
    return {k: (float(P[i, 0]), float(P[i, 1])) for i, k in enumerate(keys)}


def role_colors(n: int, drivers=(), sensors=(), base=None) -> list:
    """Node colors by role (driver, sensor, both, other)."""
    d = np.zeros(n, bool)
    s = np.zeros(n, bool)
    d[np.asarray(drivers, dtype=int)] = True
    s[np.asarray(sensors, dtype=int)] = True
    out = []
    for i in range(n):
        if d[i] and s[i]:
            out.append(ROLE_COLORS["both"])
        elif d[i]:
            out.append(ROLE_COLORS["driver"])
        elif s[i]:
            out.append(ROLE_COLORS["sensor"])
        else:
            out.append(ROLE_COLORS["state"] if base is None else base[i])
    return out


def _node_radius_data(ax, size_pt2: float) -> float:
    """Approximate radius in data units of a scatter marker of area ``size_pt2`` (points^2)."""
    fig = ax.figure
    fig.canvas.draw_idle()
    bbox = ax.get_window_extent()
    x0, x1 = ax.get_xlim()
    pts_per_unit = bbox.width / max(abs(x1 - x0), 1e-9) / fig.dpi * 72
    return np.sqrt(size_pt2) / 2 / pts_per_unit


def draw_network(
    adj,
    pos,
    ax=None,
    *,
    node_color=None,
    node_size=260,
    labels=None,
    label_color="white",
    font_size=7.5,
    edge_color=None,
    edge_width=0.9,
    edge_alpha=0.85,
    highlight=None,
    drivers=(),
    sensors=(),
    io_stubs=True,
    io_labels=True,
    arrow_size=9,
    zorder=2,
    curved_symmetric=True,
    draw_loops="ring",
    node_edgecolor="white",
    stub_length=0.16,
    input_labels=None,
    output_labels=None,
    shared=(),
):
    r"""Draw a directed network with arrows, self-loops and input/output stubs.

    Parameters
    ----------
    adj : network
    pos : ndarray of shape (N, 2) or dict
        Positions; a NetworkX-style dictionary (node to coordinates) is accepted.
    node_color : color or list of colors, optional
        Default: colors by role (driver / sensor / both / other).
    labels : list of str or False, optional
        Node labels (default: the node names of a networkx graph or DataFrame, else
        ``x1, x2, ...``); ``False`` hides them.
    highlight : dict mapping (start, end) to a dict of FancyArrowPatch keyword arguments,
        e.g. ``{(0, 1): {"color": "#009E73", "lw": 2.2}}``; other edges use ``edge_color``.
    drivers, sensors : array-like of int
        Drawn with input arrows :math:`u_l\to x_i` (blue) and output arrows
        :math:`x_i\to y_k` (vermilion) when ``io_stubs`` is True.

    Returns
    -------
    ax : matplotlib Axes
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    pos = resolve_pos(adj, pos)
    ax = _ax(ax)
    _clean(ax)
    if node_color is None:
        node_color = role_colors(n, drivers, sensors)
    edge_color = ROLE_COLORS["edge"] if edge_color is None else edge_color
    highlight = highlight or {}
    lim_pad = 0.25 + stub_length
    ax.set_xlim(pos[:, 0].min() - lim_pad, pos[:, 0].max() + lim_pad)
    ax.set_ylim(pos[:, 1].min() - lim_pad, pos[:, 1].max() + lim_pad)
    r_node = np.sqrt(node_size) / 2  # points
    E = edge_list(A)
    eset = {(int(a), int(b)) for a, b in E}
    center = pos.mean(axis=0) if n else np.zeros(2)
    r_data = _node_radius_data(ax, node_size)
    loops_ring = []
    for a, b in E:
        a, b = int(a), int(b)
        style = {"color": edge_color, "lw": edge_width, "alpha": edge_alpha}
        style.update(highlight.get((a, b), {}))
        if a == b:
            if not draw_loops:
                continue
            if draw_loops == "ring":
                loops_ring.append((a, style))
                continue
            v = pos[a] - center
            nv = np.linalg.norm(v)
            v = v / nv if nv > 1e-9 else np.array([0.0, 1.0])
            c = pos[a] + v * r_data * 1.55
            ax.add_patch(
                Circle(
                    c,
                    r_data * 0.75,
                    fill=False,
                    ec=style["color"],
                    lw=style["lw"],
                    alpha=style.get("alpha", 1.0),
                    zorder=zorder - 0.5,
                )
            )
            continue
        rad = 0.18 if (curved_symmetric and (b, a) in eset) else 0.0
        arr = FancyArrowPatch(
            pos[a],
            pos[b],
            arrowstyle="-|>",
            mutation_scale=arrow_size,
            shrinkA=r_node + 1,
            shrinkB=r_node + 1.5,
            connectionstyle=f"arc3,rad={rad}",
            zorder=zorder - 0.5,
            color=style.pop("color"),
            lw=style.pop("lw"),
            **style,
        )
        ax.add_patch(arr)
    if loops_ring:
        idx = [a for a, _ in loops_ring]
        ring_col = [st["color"] for _, st in loops_ring]
        ax.scatter(
            pos[idx, 0],
            pos[idx, 1],
            s=node_size * 1.75,
            facecolors="none",
            edgecolors=ring_col,
            linewidths=1.0,
            zorder=zorder - 0.2,
        )
    ax.scatter(
        pos[:, 0],
        pos[:, 1],
        s=node_size,
        c=node_color,
        edgecolors=node_edgecolor,
        linewidths=1.0,
        zorder=zorder,
    )
    if labels is not False:
        labels = resolve_labels(adj, labels)
        for i in range(n):
            fs = font_size if len(labels[i]) <= 3 else font_size * (0.82 if len(labels[i]) <= 4 else 0.7)
            ax.text(
                pos[i, 0],
                pos[i, 1],
                labels[i],
                ha="center",
                va="center",
                fontsize=fs,
                color=label_color,
                zorder=zorder + 0.1,
                fontweight="bold",
            )
    if io_stubs:
        _draw_stubs(
            ax,
            pos,
            drivers,
            sensors,
            center,
            r_node,
            stub_length,
            io_labels,
            zorder,
            arrow_size,
            input_labels,
            output_labels,
            shared,
        )
    return ax


def _direction(p, center, angle):
    v = p - center
    nv = np.linalg.norm(v)
    v = v / nv if nv > 1e-9 else np.array([0.0, 1.0])
    c, s = np.cos(angle), np.sin(angle)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def _draw_stubs(
    ax,
    pos,
    drivers,
    sensors,
    center,
    r_node,
    length,
    io_labels,
    zorder,
    arrow_size,
    input_labels=None,
    output_labels=None,
    shared=(),
):
    drivers = list(np.asarray(drivers, dtype=int))
    sensors = list(np.asarray(sensors, dtype=int))
    shared = list(np.asarray(shared, dtype=int))
    in_lab = (
        list(input_labels) if input_labels is not None else [f"$u_{{{k + 1}}}$" for k in range(len(drivers))]
    )
    in_lab += ["$u_{1}$"] * len(shared)
    out_lab = (
        list(output_labels)
        if output_labels is not None
        else [f"$y_{{{k + 1}}}$" for k in range(len(sensors))]
    )
    for k, i in enumerate(drivers + shared):
        d = _direction(pos[i], center, 0.55)
        start = pos[i] + d * length * 1.9
        ax.add_patch(
            FancyArrowPatch(
                start,
                pos[i],
                arrowstyle="-|>",
                mutation_scale=arrow_size,
                shrinkA=0,
                shrinkB=r_node + 1.5,
                color=ROLE_COLORS["driver"],
                lw=1.4,
                ls=":" if k >= len(drivers) else "-",
                zorder=zorder + 0.2,
            )
        )
        if io_labels:
            ax.text(
                *(start + d * 0.05),
                in_lab[k],
                color=ROLE_COLORS["driver"],
                fontsize=8,
                ha="center",
                va="center",
                zorder=zorder + 0.3,
            )
    for k, i in enumerate(sensors):
        d = _direction(pos[i], center, -0.55)
        end = pos[i] + d * length * 1.9
        ax.add_patch(
            FancyArrowPatch(
                pos[i],
                end,
                arrowstyle="-|>",
                mutation_scale=arrow_size,
                shrinkA=r_node + 1,
                shrinkB=0,
                color=ROLE_COLORS["sensor"],
                lw=1.4,
                zorder=zorder + 0.2,
            )
        )
        if io_labels:
            ax.text(
                *(end + d * 0.06),
                out_lab[k],
                color=ROLE_COLORS["sensor"],
                fontsize=8,
                ha="center",
                va="center",
                zorder=zorder + 0.3,
            )


def legend_handles(kinds=("driver", "sensor", "both", "state", "matched")) -> list:
    """Legend entries for the role colors."""
    names = {
        "driver": "driver node",
        "sensor": "sensor node",
        "both": "driver and sensor",
        "state": "state",
        "matched": "matched edge",
        "attach": "attaching edge",
        "critical": "critical",
    }
    out = []
    for k in kinds:
        if k in ("matched", "attach"):
            out.append(Line2D([0], [0], color=ROLE_COLORS[k], lw=2.2, label=names[k]))
        else:
            out.append(
                Line2D(
                    [0],
                    [0],
                    marker="o",
                    ls="",
                    markersize=8,
                    markerfacecolor=ROLE_COLORS[k],
                    markeredgecolor="white",
                    label=names[k],
                )
            )
    return out


def plot_network(
    adj,
    drivers=(),
    sensors=(),
    matching=None,
    pos=None,
    ax=None,
    labels=None,
    title=None,
    legend=True,
    **kwargs,
):
    """Draw a network with its driver and sensor nodes and, optionally, a matching.

    Parameters
    ----------
    matching : Matching, optional
        Its edges are drawn thick and green.

    Examples
    --------
    >>> import matplotlib
    >>> matplotlib.use("Agg")
    >>> from nocad.datasets import load_nocad_example
    >>> ax = plot_network(load_nocad_example().adj, drivers=[7], sensors=[0, 8])
    """
    A = as_adjacency(adj)
    labels = resolve_labels(adj, labels)
    pos = default_layout(A) if pos is None else resolve_pos(adj, pos)
    hl = {}
    if matching is not None:
        for a, b in matching.edges:
            hl[(int(a), int(b))] = {"color": ROLE_COLORS["matched"], "lw": 2.4, "alpha": 1.0}
    ax = draw_network(A, pos, ax=ax, drivers=drivers, sensors=sensors, highlight=hl, labels=labels, **kwargs)
    if title:
        ax.set_title(title, fontsize=10)
    if legend:
        kinds = ["driver", "sensor"]
        if len(set(np.asarray(drivers, int)) & set(np.asarray(sensors, int))):
            kinds.append("both")
        kinds.append("state")
        if matching is not None:
            kinds.append("matched")
        ax.legend(
            handles=legend_handles(kinds),
            frameon=False,
            fontsize=7,
            loc="upper left",
            bbox_to_anchor=(1.0, 1.0),
        )
    return ax
