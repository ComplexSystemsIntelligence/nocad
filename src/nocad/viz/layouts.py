# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Layout algorithms that expose the controllability and observability structure.

``hierarchy_layout``
    Places the strongly connected components on levels of the condensation: source
    components (which need an input) on the top level, every other component one level
    below its deepest predecessor (longest-path layering); for observability the
    levels are counted upward from the sink components. Components on a level are
    ordered by barycenter sweeps to reduce crossings, and the nodes of a component are
    put on a circle in the order of a cycle through it.

``cactus_layout``
    Draws the *control cacti* of a design: every input with its stem (the path of
    matched edges that starts at its driver node) on a horizontal lane, and every bud
    (a cycle of matched edges) hanging from the node whose edge attaches it. Lin's
    theorem says that a system is structurally controllable iff its graph is spanned
    by such cacti, so the layout is a picture of the proof of controllability.

``bipartite_layout``
    Out-copies on the left, in-copies on the right, the in-copy of every matched node
    level with the out-copy of its matching partner, so that matched edges are
    horizontal and the unmatched in-copies (the driver nodes) stand out.
"""

from __future__ import annotations

from collections import deque

import numpy as np
import scipy.sparse as sp

from .._graph import as_adjacency
from .._utils import Bunch
from ..components import condensation
from ..design import control_matching
from ..matching import Matching, maximum_matching

__all__ = ["hierarchy_layout", "control_cacti", "cactus_layout", "bipartite_layout", "cycle_order"]


def cycle_order(adj: sp.csr_array, members: np.ndarray) -> list[int]:
    """Order the nodes of a strongly connected component along a greedy walk over its edges,
    so that consecutive nodes on the circle are mostly joined by edges."""
    members = [int(v) for v in members]
    inside = set(members)
    if len(members) <= 2:
        return members
    order, seen = [], set()
    current = min(members)
    while len(order) < len(members):
        order.append(current)
        seen.add(current)
        succ = [
            int(w)
            for w in adj.indices[adj.indptr[current] : adj.indptr[current + 1]]
            if int(w) in inside and int(w) not in seen
        ]
        if succ:
            current = min(succ)
        else:
            rest = sorted(inside - seen)
            if not rest:
                break
            current = rest[0]
    return order


def hierarchy_layout(
    adj, direction: str = "control", level_gap: float = 1.25, node_gap: float = 0.7, n_sweeps: int = 12
) -> Bunch:
    r"""Layered layout of the condensation of a network.

    Parameters
    ----------
    adj : network
    direction : {"control", "observation"}
        ``"control"``: source components on top (level 0), edges point downward;
        ``"observation"``: sink components on the bottom level.
    level_gap, node_gap : float
        Vertical distance of levels and horizontal distance of trivial components.
    n_sweeps : int
        Barycenter sweeps for the order of the components on a level.

    Returns
    -------
    layout : Bunch with ``pos`` (N, 2), ``level`` (per component), ``center`` (p, 2),
        ``radius`` (p,), ``condensation`` and ``levels`` (list of component lists).
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    cond = condensation(A)
    p = cond.n_components
    dag = sp.csr_array(cond.dag)
    dagT = sp.csr_array(dag.T)
    level = np.zeros(p, dtype=int)
    if direction == "control":
        for c in range(p):  # labels are topological
            preds = dagT.indices[dagT.indptr[c] : dagT.indptr[c + 1]]
            level[c] = level[preds].max() + 1 if preds.size else 0
    elif direction == "observation":
        height = np.zeros(p, dtype=int)
        for c in range(p - 1, -1, -1):
            succ = dag.indices[dag.indptr[c] : dag.indptr[c + 1]]
            height[c] = height[succ].max() + 1 if succ.size else 0
        level = height.max() - height if p else height
    else:
        raise ValueError("direction must be 'control' or 'observation'")
    n_levels = int(level.max()) + 1 if p else 0
    levels = [[c for c in range(p) if level[c] == lv] for lv in range(n_levels)]
    radius = np.where(cond.sizes > 1, 0.22 + 0.17 * np.sqrt(cond.sizes), 0.0)
    halo = np.where(cond.sizes > 1, radius + 0.2, 0.2)  # drawn circle around a component
    width = np.maximum(2 * halo + 0.25, node_gap)
    # barycenter ordering
    rank = np.zeros(p)
    for lv in levels:
        for k, c in enumerate(lv):
            rank[c] = k
    for sweep in range(n_sweeps):
        rng = range(1, n_levels) if sweep % 2 == 0 else range(n_levels - 2, -1, -1)
        for lv in rng:
            comps = levels[lv]
            keys = []
            for c in comps:
                nb = (
                    dagT.indices[dagT.indptr[c] : dagT.indptr[c + 1]]
                    if sweep % 2 == 0
                    else dag.indices[dag.indptr[c] : dag.indptr[c + 1]]
                )
                keys.append(rank[nb].mean() if nb.size else rank[c])
            order = np.argsort(np.asarray(keys) + 1e-6 * np.arange(len(comps)), kind="stable")
            levels[lv] = [comps[i] for i in order]
            for k, c in enumerate(levels[lv]):
                rank[c] = k
    # x coordinates: pack, then pull towards the barycenter of the neighbors
    x = np.zeros(p)
    for lv in levels:
        cum = 0.0
        for c in lv:
            x[c] = cum + width[c] / 2
            cum += width[c]
        shift = cum / 2
        for c in lv:
            x[c] -= shift
    for _ in range(6):
        for lv in levels:
            if not lv:
                continue
            want = []
            for c in lv:
                nb = np.concatenate(
                    [
                        dagT.indices[dagT.indptr[c] : dagT.indptr[c + 1]],
                        dag.indices[dag.indptr[c] : dag.indptr[c + 1]],
                    ]
                )
                want.append(x[nb].mean() if nb.size else x[c])
            want = np.asarray(want)
            new = want.copy()
            for k in range(1, len(lv)):
                sep = (width[lv[k - 1]] + width[lv[k]]) / 2
                new[k] = max(new[k], new[k - 1] + sep)
            new += (want - new).mean()
            for k in range(len(lv) - 2, -1, -1):
                sep = (width[lv[k]] + width[lv[k + 1]]) / 2
                new[k] = min(new[k], new[k + 1] - sep)
            for k, c in enumerate(lv):
                x[c] = new[k]
    ylev = np.zeros(max(n_levels, 1))
    for lv in range(1, n_levels):
        above = max((halo[c] for c in levels[lv - 1]), default=0.2)
        below = max((halo[c] for c in levels[lv]), default=0.2)
        ylev[lv] = ylev[lv - 1] - max(level_gap, above + below + 0.55)
    center = np.column_stack([x, ylev[level] if p else np.zeros(0)]).astype(float)
    pos = np.zeros((n, 2))
    for c in range(p):
        mem = cond.members[c]
        if mem.size == 1:
            pos[mem[0]] = center[c]
            continue
        order = cycle_order(A, mem)
        ang = np.pi / 2 - 2 * np.pi * np.arange(len(order)) / len(order)
        for k, v in enumerate(order):
            pos[v] = center[c] + radius[c] * np.array([np.cos(ang[k]), np.sin(ang[k])])
    return Bunch(
        pos=pos,
        level=level,
        center=center,
        radius=radius,
        halo=halo,
        level_y=ylev,
        condensation=cond,
        levels=levels,
        direction=direction,
    )


def control_cacti(adj, method: str = "path_finding", matching: Matching | None = None, shared=()) -> Bunch:
    r"""Decompose a controllability certificate into stems and buds (Lin's cacti).

    Parameters
    ----------
    adj : network
    method : str, default="path_finding"
        Design method used to find the control matching when ``matching`` is None.
    matching : Matching, optional
        A matching whose unmatched nodes have dedicated inputs.
    shared : array-like of int
        Nodes that receive a shared input signal (signal sharing).

    Returns
    -------
    cacti : Bunch with

        * ``stems``: list of node lists; stem :math:`k` starts at the driver node of input
          :math:`u_{k+1}` and follows the matched edges;
        * ``buds``: list of node lists, the cycles of matched edges;
        * ``attach``: list of ``(u, v)`` per bud, the edge :math:`u\to v` from a stem or an
          earlier bud into the bud (``(-1, v)`` if the bud receives a shared input);
        * ``owner``: list, the stem (cactus) every bud belongs to (``-1`` if unattached);
        * ``depth``: list, number of buds between the bud and its stem;
        * ``unattached``: indices of buds that no stem reaches (uncontrollable part).

    Notes
    -----
    A *stem* is a directed path, a *bud* a directed cycle with an extra edge entering it
    (the distinguished edge); a *cactus* is a stem with buds attached recursively. A
    system is structurally controllable iff its graph is spanned by a disjoint union of
    cacti (Lin 1974). With the matching of a design the stems and cycles are fixed; the
    breadth-first search attaches every cycle through an edge from a node attached
    earlier, preferring stems, which keeps the cacti shallow.

    Examples
    --------
    >>> from nocad.datasets import load_nocad_example
    >>> c = control_cacti(load_nocad_example().adj)
    >>> c.stems, c.buds
    ([[7, 5, 6, 8]], [[0, 1, 2], [3, 4]])
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    if matching is None:
        matching, shared = control_matching(A, method)
    matches = matching.matches
    shared = set(int(v) for v in np.asarray(shared, dtype=int))
    on_stem = np.full(n, -1)
    stems = []
    for d in matching.unmatched:
        path = [int(d)]
        while matches[path[-1]] >= 0:
            path.append(int(matches[path[-1]]))
        for v in path:
            on_stem[v] = len(stems)
        stems.append(path)
    in_bud = np.full(n, -1)
    buds = []
    for v in range(n):
        if on_stem[v] >= 0 or in_bud[v] >= 0:
            continue
        cyc = [v]
        w = int(matches[v])
        while w != v and w >= 0:
            cyc.append(w)
            w = int(matches[w])
        k = cyc.index(min(cyc))
        cyc = cyc[k:] + cyc[:k]
        for u in cyc:
            in_bud[u] = len(buds)
        buds.append(cyc)
    owner = [-1] * len(buds)
    attach = [(-2, -2)] * len(buds)
    depth = [0] * len(buds)
    node_owner = on_stem.copy()
    node_depth = np.where(on_stem >= 0, 0, -1)
    AT = sp.csr_array(A.T)
    queue = deque()
    for b, cyc in enumerate(buds):
        hit = [v for v in cyc if v in shared]
        if hit:
            owner[b], attach[b], depth[b] = 0, (-1, hit[0]), 0
            for v in cyc:
                node_owner[v], node_depth[v] = 0, 0
            queue.append(b)
    changed = True
    while changed:
        changed = False
        best = None
        for b, cyc in enumerate(buds):
            if owner[b] >= 0:
                continue
            for v in cyc:
                for u in AT.indices[AT.indptr[v] : AT.indptr[v + 1]]:
                    u = int(u)
                    if node_owner[u] >= 0 and in_bud[u] != b:
                        key = (node_depth[u], u, v, b)
                        if best is None or key < best[0]:
                            best = (key, b, u, v)
        if best is not None:
            _, b, u, v = best
            owner[b] = int(node_owner[u])
            attach[b] = (u, v)
            depth[b] = int(node_depth[u]) + 1
            for w in buds[b]:
                node_owner[w], node_depth[w] = owner[b], depth[b]
            changed = True
    unattached = [b for b in range(len(buds)) if owner[b] < 0]
    for b in unattached:
        attach[b] = (-2, buds[b][0])
    return Bunch(
        stems=stems,
        buds=buds,
        attach=attach,
        owner=owner,
        depth=depth,
        unattached=unattached,
        matching=matching,
        shared=sorted(shared),
    )


def cactus_layout(cacti: Bunch, n_states: int, node_gap: float = 0.8, lane_gap: float = 0.45) -> Bunch:
    """Positions for drawing control cacti (see :func:`control_cacti`).

    The cacti are drawn as horizontal trees: the stem of every input is the spine of its
    tree (from x = 1, the input at x = 0); every bud is a child of the node whose edge
    attaches it, placed one step to the right of that node, and the first bud attached
    to a bud continues its row, further buds are stacked above and below. Subtrees are
    measured first, so siblings never overlap; the cacti are stacked vertically and
    unattached buds go to the bottom.

    Returns
    -------
    layout : Bunch with ``pos`` (N, 2), ``inputs`` (M, 2) input positions, ``bud_center``
        and ``bud_radius`` (per bud).
    """
    pos = np.full((n_states, 2), np.nan)
    nb = len(cacti.buds)
    bud_center = np.full((nb, 2), np.nan)
    bud_radius = np.array([0.16 + 0.085 * len(c) if len(c) > 1 else 0.0 for c in cacti.buds])
    stem_next = {}
    for stem in cacti.stems:
        for a, b in zip(stem[:-1], stem[1:], strict=True):
            stem_next[a] = b
    by_anchor: dict[int, list[int]] = {}
    for b, (u, _v) in enumerate(cacti.attach):
        if u >= 0:
            by_anchor.setdefault(u, []).append(b)

    def children(t):
        kind, k = t
        if kind == "s":
            out = [("s", stem_next[k])] if k in stem_next else []
            return out + [("b", b) for b in by_anchor.get(k, [])]
        return [("b", b) for w in cacti.buds[k] for b in by_anchor.get(w, [])]

    def half(t):
        return node_gap / 2 if t[0] == "s" else bud_radius[t[1]] + node_gap / 2

    memo = {}

    def extent(t):
        """Height above and below the row of t needed by t and its subtree."""
        if t in memo:
            return memo[t]
        ch = children(t)
        up, down = half(t), half(t)
        if ch:
            u0, d0 = extent(ch[0])
            up, down = max(up, u0), max(down, d0)
            side_up, side_down = up, down
            for j, c in enumerate(ch[1:]):
                cu, cd = extent(c)
                if j % 2 == 0:
                    side_up += cu + cd
                else:
                    side_down += cu + cd
            up, down = side_up, side_down
        memo[t] = (up, down)
        return memo[t]

    def place(t, x, y, toward):
        """Place t centered at (x, y); ``toward`` is the position of the node attaching it."""
        kind, k = t
        if kind == "s":
            pos[k] = (x, y)
        else:
            cyc = cacti.buds[k]
            r = bud_radius[k]
            bud_center[k] = (x, y)
            v = cacti.attach[k][1]
            k0 = cyc.index(v) if v in cyc else 0
            d = np.asarray(toward, float) - np.array([x, y])
            base = np.arctan2(d[1], d[0]) if np.linalg.norm(d) > 1e-9 else np.pi
            m = len(cyc)
            for j in range(m):
                ang = base - 2 * np.pi * j / m
                pos[cyc[(k0 + j) % m]] = (x + r * np.cos(ang), y + r * np.sin(ang)) if m > 1 else (x, y)
        ch = children(t)
        if not ch:
            return
        up, down = half(t), half(t)
        first = True
        alt = 0
        for c in ch:
            cx = x + half(t) + half(c)
            cu, cd = extent(c)
            if first:
                cy = y
                up, down = max(up, cu), max(down, cd)
                first = False
            elif alt % 2 == 0:
                cy = y + up + cd
                up += cu + cd
                alt += 1
            else:
                cy = y - down - cu
                down += cu + cd
                alt += 1
            anchor = pos[k] if kind == "s" else pos[cacti.attach[c[1]][0]]
            place(c, cx, cy, anchor)

    inputs = []
    y = 0.0
    shared_buds = [b for b, (u, _v) in enumerate(cacti.attach) if u == -1]
    for k, stem in enumerate(cacti.stems):
        root = ("s", stem[0])
        up, down = extent(root)
        extra = sum(sum(extent(("b", b))) for b in shared_buds) if k == 0 else 0.0
        y_row = y - up
        place(root, node_gap, y_row, (0.0, y_row))
        inputs.append([0.0, y_row])
        yb = y_row - down
        if k == 0:
            for b in shared_buds:
                bu, bd = extent(("b", b))
                place(("b", b), node_gap, yb - bu, (0.0, y_row))
                yb -= bu + bd
        y = yb - lane_gap if extra else y_row - down - lane_gap
    x = node_gap
    for b in cacti.unattached:
        bu, bd = extent(("b", b))
        place(("b", b), x + bud_radius[b], y - bu, (x - 1.0, y - bu))
        x += 2 * bud_radius[b] + 2 * node_gap
    return Bunch(
        pos=pos,
        inputs=np.asarray(inputs, dtype=float).reshape(-1, 2),
        bud_center=bud_center,
        bud_radius=bud_radius,
    )


def bipartite_layout(adj, matching: Matching | None = None, gap: float = 1.0) -> Bunch:
    r"""Two-column layout of the bipartite representation with matched edges horizontal.

    Returns
    -------
    layout : Bunch with ``out_pos`` and ``in_pos`` (N, 2): positions of :math:`x_j^+` and
        :math:`x_i^-`, and the ``matching`` used.
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    m = matching if matching is not None else maximum_matching(A)
    out_y = -np.arange(n, dtype=float)
    in_y = np.full(n, np.nan)
    for i in m.matched:
        in_y[i] = out_y[m.matched_by[i]]
    free_rows = sorted(set(range(n)) - {int(m.matched_by[i]) for i in m.matched})
    for i, r in zip(m.unmatched, free_rows, strict=False):
        in_y[i] = out_y[r]
    return Bunch(
        out_pos=np.column_stack([np.zeros(n), out_y]),
        in_pos=np.column_stack([np.full(n, gap), in_y]),
        matching=m,
    )
