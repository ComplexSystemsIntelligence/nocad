# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Plots of studies over networks: control profiles, dynamics heat maps, placement, summaries."""

from __future__ import annotations

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.patches import Polygon

from .._graph import as_adjacency, resolve_labels, resolve_pos
from ..design import InputOutputDesign
from ..plotting import PALETTE, ROLE_COLORS, _ax, default_layout

__all__ = [
    "plot_control_profiles",
    "plot_dynamics_heatmap",
    "plot_placement_history",
    "plot_operability_summary",
]


def _tern(p):
    """Barycentric (s, e, i) -> plane: sources on top, external bottom-left, internal bottom-right."""
    s, e, i = p
    return np.array([0.5 * s + 1.0 * i, np.sqrt(3) / 2 * s])


def plot_control_profiles(
    profiles: dict, groups: dict | None = None, ax=None, annotate: bool = True, title=None
):
    r"""Control profiles :math:`(\eta_s,\eta_e,\eta_i)` in a ternary diagram (Ruths and Ruths 2014).

    Parameters
    ----------
    profiles : dict mapping a network name to the dict of :func:`nocad.control_profile`
    groups : dict mapping a name to a group label (color), optional
    """
    ax = _ax(ax, figsize=(5.0, 4.5))
    ax.set_aspect("equal")
    ax.axis("off")
    corners = np.array([_tern((1, 0, 0)), _tern((0, 1, 0)), _tern((0, 0, 1))])
    ax.add_patch(Polygon(corners, closed=True, fill=False, ec="0.35", lw=1.0))
    for t in np.linspace(0.2, 0.8, 4):
        for a, b in (
            ((t, 1 - t, 0), (t, 0, 1 - t)),
            ((1 - t, t, 0), (0, t, 1 - t)),
            ((1 - t, 0, t), (0, 1 - t, t)),
        ):
            pa, pb = _tern(a), _tern(b)
            ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color="0.88", lw=0.7, zorder=0)
    ax.text(*(corners[0] + [0, 0.05]), "source nodes $\\eta_s$", ha="center", va="bottom", fontsize=8)
    ax.text(
        *(corners[1] + [-0.02, -0.05]), "external\ndilations $\\eta_e$", ha="center", va="top", fontsize=8
    )
    ax.text(*(corners[2] + [0.02, -0.05]), "internal\ndilations $\\eta_i$", ha="center", va="top", fontsize=8)
    glist = sorted(set(groups.values())) if groups else []
    for name, prof in profiles.items():
        p = _tern((prof["eta_s"], prof["eta_e"], prof["eta_i"]))
        g = groups.get(name) if groups else None
        col = PALETTE[glist.index(g) % len(PALETTE)] if g is not None else ROLE_COLORS["brand"]
        ax.scatter(*p, s=42, color=col, edgecolors="white", linewidths=0.8, zorder=3)
        if annotate:
            ax.annotate(name, p, xytext=(4, 3), textcoords="offset points", fontsize=6.5, color="0.25")
    if glist:
        for k, g in enumerate(glist):
            ax.scatter([], [], s=42, color=PALETTE[k % len(PALETTE)], label=g)
        ax.legend(frameon=False, fontsize=7, loc="upper right")
    ax.set_xlim(-0.12, 1.12)
    ax.set_ylim(-0.18, 1.0)
    if title:
        ax.set_title(title, fontsize=10)
    return ax


def plot_dynamics_heatmap(result, axes=None, title=None):
    r"""Heat maps of the driver and sensor counts of :func:`nocad.dynamics_heatmap`.

    Rows: share of the missing self-loops added (self-influence); columns: share of the
    missing reverse edges added (interactions). The axes are labeled with the final
    percentages of self-loops and symmetric edges.

    Returns
    -------
    axes : array of two Axes
    """
    if axes is None:
        fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.5), constrained_layout=True)
    n = result.n_states
    for ax, key, cmap, word in (
        (axes[0], "drivers", "Blues", "driver"),
        (axes[1], "sensors", "Oranges", "sensor"),
    ):
        Z = result[key] / n * 100
        im = ax.imshow(Z, origin="lower", cmap=cmap, aspect="auto", vmin=0)
        k = len(result.levels)
        ticks = np.unique(np.linspace(0, k - 1, min(k, 6)).round().astype(int))
        ax.set_xticks(ticks)
        ax.set_xticklabels([f"{result.sym_percent[t]:.0f}" for t in ticks], fontsize=7)
        ax.set_yticks(ticks)
        ax.set_yticklabels([f"{result.loop_percent[t]:.0f}" for t in ticks], fontsize=7)
        ax.set_xlabel("symmetric edges (%) — interactions", fontsize=8)
        ax.set_ylabel("self-loops (%) — self-influence", fontsize=8)
        ax.set_title(f"{word} nodes (% of states)", fontsize=9)
        for a in range(k):
            for b in range(k):
                if k <= 11:
                    ax.text(
                        b,
                        a,
                        f"{Z[a, b]:.0f}",
                        ha="center",
                        va="center",
                        fontsize=5.5,
                        color="white" if Z[a, b] > 0.6 * Z.max() else "0.2",
                    )
        cb = ax.figure.colorbar(im, ax=ax, fraction=0.05, pad=0.02)
        cb.ax.tick_params(labelsize=6)
        cb.outline.set_visible(False)
    if title:
        axes[0].figure.suptitle(title, fontsize=10)
    return axes


def plot_placement_history(histories: dict, ax=None, value: str = "max_order", title=None):
    """Relative order (or cost) against the number of added nodes for several methods.

    Parameters
    ----------
    histories : dict mapping a method name to the ``history_`` DataFrame of a
        :class:`nocad.placement.Placement`
    value : {"max_order", "mean_order", "cost"}
    """
    ax = _ax(ax, figsize=(5.0, 3.4), grid=True)
    markers = "osD^v"
    for k, (name, h) in enumerate(histories.items()):
        ax.plot(
            h["n_added"],
            h[value],
            marker=markers[k % len(markers)],
            ms=4,
            lw=1.4,
            color=PALETTE[k % len(PALETTE)],
            label=name,
        )
    ax.set_xlabel("additional nodes $K^+$", fontsize=8)
    ax.set_ylabel(
        {"max_order": "maximal relative order", "mean_order": "mean relative order", "cost": "cost"}[value],
        fontsize=8,
    )
    ax.tick_params(labelsize=7)
    ax.legend(frameon=False, fontsize=7)
    if title:
        ax.set_title(title, fontsize=10)
    return ax


def plot_operability_summary(adj, method: str = "path_finding", pos=None, labels=None, title=None):
    r"""Four panels that summarize the operability of a network.

    SCC hierarchy with the designed inputs and outputs, control depth map, observation
    depth map and the operability plane.

    Returns
    -------
    fig : matplotlib Figure
    """
    from .maps import plot_depth_map, plot_operability_plane
    from .structure import plot_scc_hierarchy

    A = as_adjacency(adj)
    labels = resolve_labels(adj, labels)
    d = InputOutputDesign(method).fit(A)
    pos = default_layout(A) if pos is None else resolve_pos(adj, pos)
    fig = plt.figure(figsize=(11, 8.2))
    gs = fig.add_gridspec(2, 2, wspace=0.25, hspace=0.25)
    ax1 = fig.add_subplot(gs[0, 0])
    plot_scc_hierarchy(
        A,
        d.driver_nodes_,
        d.sensor_nodes_,
        ax=ax1,
        labels=labels,
        legend=False,
        title=f"SCC hierarchy: {d.n_drivers_} driver, {d.n_sensors_} sensor nodes",
    )
    ax2 = fig.add_subplot(gs[0, 1])
    plot_depth_map(A, d.driver_nodes_, "control", pos=pos, ax=ax2, labels=labels, title="control depth")
    ax3 = fig.add_subplot(gs[1, 0])
    plot_depth_map(
        A, d.sensor_nodes_, "observation", pos=pos, ax=ax3, labels=labels, title="observation depth"
    )
    sub = gs[1, 1].subgridspec(2, 2, width_ratios=(4, 1), height_ratios=(1, 4), wspace=0.05, hspace=0.05)
    main = fig.add_subplot(sub[1, 0])
    top = fig.add_subplot(sub[0, 0], sharex=main)
    right = fig.add_subplot(sub[1, 1], sharey=main)
    plot_operability_plane(
        A,
        d.driver_nodes_,
        d.sensor_nodes_,
        labels=labels,
        axes={"main": main, "top": top, "right": right},
        title="operability plane",
    )
    if title:
        fig.suptitle(title, fontsize=11)
    return fig
