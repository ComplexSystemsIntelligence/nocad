# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Benchmark networks and generators of networks of state variables.

Bundled networks (from the MATLAB NOCAD toolbox and the study of Leitold,
Vathy-Fogarassy and Abonyi 2017):

* **Set I** -- networks used in controllability studies whose dynamics can be
  interpreted (neural, regulatory, power-grid networks): ``celegans``, ``ecoli``,
  ``mac71``, ``mac95``, ``s208``, ``s420``, ``s838``, ``yeast``;
* **Set II** (small members only) -- networks without system dynamics: ``dolphins``,
  ``freeman2``, ``grass``, ``ythan``;
* **Set III** -- zero patterns of the state-transition matrices of real dynamical
  systems from the model-reduction benchmark collection of Chahlaoui and Van Dooren:
  ``beam``, ``build``, ``cdplayer``, ``eady``, ``fom``, ``heatcont``, ``heatdisc``, ``iss``,
  ``mna_1`` ... ``mna_5``, ``orrsom``, ``pde``, ``peec``, ``random``, ``tline``;
* ``celegans131`` -- the 131 frontal neurons of *C. elegans* with positions and labels
  (Kaiser and Hilgetag 2006), used in the NOCAD software paper.

**Direction of the edges.** ``Bunch.adj[i, j]`` is the edge :math:`i\to j`, from cause to
effect, in every network:

* ``ecoli`` and ``yeast``: from the regulator to the regulated operon or gene. The hubs are
  regulators with many targets (at most 72 and 71 outgoing edges). The source file of
  ``ecoli`` stores the reverse direction and is transposed by :func:`load_network`.
* ``celegans131``: from the presynaptic to the postsynaptic neuron; for example, the sensory
  neuron ASHL projects to the command interneurons AVAL, AVBL and AVDL. The source file
  stores the reverse direction and is transposed by :func:`load_network`.
* ``celegans``: from the presynaptic to the postsynaptic neuron, as in the source file (the
  neuron with the most connections, 134, receives them).
* ``s208``, ``s420``, ``s838``: from the driving to the driven gate, as in the source files
  (the 10, 18 and 34 inputs of the circuits are the nodes without incoming edges, and the
  single output is the node without outgoing edges).
* ``mac71``, ``mac95`` and set II: as in the source files; there is no node label to check the
  direction against.
* Set III: the source files hold the state-transition matrix :math:`\mathbf{A}`, in which
  :math:`a_{ij}` is the effect of :math:`x_j` on :math:`x_i`, so the network is its transpose.

The systems ``mna_1`` ... ``mna_5``, ``peec`` and ``tline`` are descriptor systems,
:math:`\mathbf{E}\dot{\mathbf{x}}=\mathbf{A}\mathbf{x}+\mathbf{B}\mathbf{u}`. Only the
pattern of :math:`\mathbf{A}` is bundled, which is not the network of their state variables
as long as :math:`\mathbf{E}` is not the identity; interpret their driver nodes accordingly.

Up to version 1.0.1, ``ecoli`` and ``celegans131`` were returned with reversed edges, which
exchanged the roles of their driver and sensor nodes.
"""

from __future__ import annotations

from importlib import resources

import numpy as np
import scipy.sparse as sp

from ._graph import as_adjacency
from ._utils import Bunch, check_random_state

__all__ = [
    "NETWORKS",
    "list_networks",
    "load_network",
    "load_nocad_example",
    "load_four_node_example",
    "make_random_network",
    "make_water_tanks",
    "make_heat_exchanger_network",
    "make_hen_case_study",
    "make_cycle_example",
    "make_competing_cycles",
]

_SET = {
    "I": ["celegans", "ecoli", "mac71", "mac95", "s208", "s420", "s838", "yeast"],
    "II": ["dolphins", "freeman2", "grass", "ythan"],
    "III": [
        "beam",
        "build",
        "cdplayer",
        "eady",
        "fom",
        "heatcont",
        "heatdisc",
        "iss",
        "mna_1",
        "mna_2",
        "mna_3",
        "mna_4",
        "mna_5",
        "orrsom",
        "pde",
        "peec",
        "random",
        "tline",
    ],
    "celegans131": ["celegans131"],
}

_DESCR = {
    "celegans": "C. elegans neural network (Watts and Strogatz 1998).",
    "ecoli": "Transcriptional regulation network of E. coli (Shen-Orr et al. 2002).",
    "mac71": "Macaque monkey visual cortex, 71 areas (Young 1993).",
    "mac95": "Macaque monkey visual cortex, 94 areas (Kaiser and Hilgetag 2006).",
    "s208": "Electronic circuit s208 of the ISCAS'89 benchmark (Milo et al. 2004).",
    "s420": "Electronic circuit s420 of the ISCAS'89 benchmark (Milo et al. 2004).",
    "s838": "Electronic circuit s838 of the ISCAS'89 benchmark (Milo et al. 2004).",
    "yeast": "Transcriptional/protein interaction network of yeast (Milo et al. 2002).",
    "dolphins": "Social network of bottlenose dolphins (Lusseau et al. 2003).",
    "freeman2": "Intra-organization network of EIES researchers (Freeman and Freeman 1979).",
    "grass": "Food web of a grassland (Dunne et al. 2002).",
    "ythan": "Food web of the Ythan estuary (Dunne et al. 2002).",
    "beam": "Clamped beam model (Chahlaoui and Van Dooren 2002).",
    "build": "Motion problem of a building (Chahlaoui and Van Dooren 2002).",
    "cdplayer": "Classical CD player model (Chahlaoui and Van Dooren 2002).",
    "eady": "Model of an atmospheric storm track (Chahlaoui and Van Dooren 2002).",
    "fom": "Example of Penzl (2006).",
    "heatcont": "Heat equation in a thin rod, continuous time (Chahlaoui and Van Dooren 2002).",
    "heatdisc": "Heat equation in a thin rod, discretized (Chahlaoui and Van Dooren 2002).",
    "iss": "Component 1r of the International Space Station (Chahlaoui and Van Dooren 2002).",
    "mna_1": "Modified nodal analysis model 1 (Chahlaoui and Van Dooren 2002).",
    "mna_2": "Modified nodal analysis model 2 (Chahlaoui and Van Dooren 2002).",
    "mna_3": "Modified nodal analysis model 3 (Chahlaoui and Van Dooren 2002).",
    "mna_4": "Modified nodal analysis model 4 (Chahlaoui and Van Dooren 2002).",
    "mna_5": "Modified nodal analysis model 5 (Chahlaoui and Van Dooren 2002).",
    "orrsom": "Orr-Sommerfeld operator for Couette flow (Chahlaoui and Van Dooren 2002).",
    "pde": "Discretized partial differential equation (Chahlaoui and Van Dooren 2002).",
    "peec": "Partial element equivalent circuit model (Chahlaoui and Van Dooren 2002).",
    "random": "Random example of the benchmark collection (Chahlaoui and Van Dooren 2002).",
    "tline": "Transmission line model (Chahlaoui and Van Dooren 2002).",
    "celegans131": (
        "Frontal neural network of C. elegans, 131 neurons with 2-D positions (Kaiser and Hilgetag 2006)."
    ),
}

# stored against the direction of influence in the source files (see the module docstring)
_REVERSED = ("ecoli", "celegans131")

NETWORKS = {name: group for group, names in _SET.items() for name in names}
_CACHE: dict = {}


def list_networks(group: str | None = None) -> list[str]:
    """Names of the bundled networks, optionally of one group (``"I"``, ``"II"``, ``"III"``).

    Examples
    --------
    >>> list_networks("I")[:3]
    ['celegans', 'ecoli', 'mac71']
    """
    if group is None:
        return list(NETWORKS)
    return list(_SET[group])


def _archive():
    if "npz" not in _CACHE:
        with resources.files("nocad.data").joinpath("networks.npz").open("rb") as fh:
            data = np.load(fh, allow_pickle=False)
            _CACHE["npz"] = {k: data[k] for k in data.files}
    return _CACHE["npz"]


def load_network(name: str) -> Bunch:
    """Load a bundled network.

    Returns
    -------
    data : Bunch with ``adj`` (boolean CSR adjacency matrix of the state variables),
        ``name``, ``group``, ``n_states``, ``n_edges``, ``DESCR`` and, for ``celegans131``,
        ``positions`` (131, 2) and ``labels``.

    Examples
    --------
    >>> net = load_network("celegans131")
    >>> net.adj.shape, net.n_edges
    ((131, 131), 764)
    """
    key = name.lower()
    if key not in NETWORKS:
        raise ValueError(f"unknown network {name!r}; available: {', '.join(NETWORKS)}")
    d = _archive()
    n = int(d[f"{key}__n"])
    M = sp.csr_array(
        (np.ones(d[f"{key}__row"].size, dtype=bool), (d[f"{key}__row"], d[f"{key}__col"])), shape=(n, n)
    )
    group = NETWORKS[key]
    adj = sp.csr_array(M.T) if group == "III" or key in _REVERSED else M
    adj = as_adjacency(adj)
    out = Bunch(adj=adj, name=key, group=group, n_states=n, n_edges=int(adj.nnz), DESCR=_DESCR[key])
    if key == "celegans131":
        out.positions = d["celegans131__positions"]
        out.labels = [str(s) for s in d["celegans131__labels"]]
    return out


def load_nocad_example() -> Bunch:
    r"""The nine-state example network of the NOCAD manual (``toolboxExample.m``).

    Examples
    --------
    >>> load_nocad_example().adj.nnz
    15
    """
    rows = [
        [0, 1, 0, 0, 0, 0, 0, 0, 0],
        [1, 0, 1, 0, 0, 0, 0, 0, 0],
        [1, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 1, 1, 0, 0],
        [0, 1, 0, 1, 0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
    ]
    adj = as_adjacency(rows)
    return Bunch(
        adj=adj,
        n_states=9,
        labels=[f"x{i}" for i in range(1, 10)],
        DESCR="Example network of the MATLAB NOCAD manual: 9 state variables, 15 edges.",
    )


def load_four_node_example() -> Bunch:
    """Four-node example of the NOCAD manual (a 3-cycle with a tail): ``x1->x2->x3->x1``, ``x3->x4``."""
    adj = as_adjacency([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 1], [0, 0, 0, 0]])
    return Bunch(
        adj=adj, n_states=4, labels=["x1", "x2", "x3", "x4"], DESCR="Four-node example of the NOCAD manual."
    )


def make_random_network(
    n_states: int = 50,
    mean_degree: float = 2.0,
    kind: str = "erdos_renyi",
    exponent: float = 2.5,
    self_loops: float = 0.0,
    random_state=None,
) -> Bunch:
    r"""Random directed network.

    Parameters
    ----------
    n_states : int
    mean_degree : float
        Expected number of outgoing (and incoming) edges per node.
    kind : {"erdos_renyi", "scale_free"}
        Erdős--Rényi graph, or a static-model scale-free graph with in- and out-degree
        exponent ``exponent`` (Goh et al. 2001 weights :math:`w_i\propto i^{-1/(\gamma-1)}`).
    self_loops : float
        Probability of a self-loop on every node.

    Examples
    --------
    >>> make_random_network(20, 2.0, random_state=0).adj.shape
    (20, 20)
    """
    rng = check_random_state(random_state)
    n = n_states
    m = int(round(mean_degree * n))
    if kind == "erdos_renyi":
        p = min(1.0, mean_degree / max(n - 1, 1))
        M = rng.random((n, n)) < p
        np.fill_diagonal(M, False)
    elif kind == "scale_free":
        alpha = 1.0 / (exponent - 1.0)
        w = np.arange(1, n + 1, dtype=float) ** (-alpha)
        w_out, w_in = rng.permutation(w), rng.permutation(w)
        w_out /= w_out.sum()
        w_in /= w_in.sum()
        M = np.zeros((n, n), dtype=bool)
        tries = 0
        while M.sum() < m and tries < 50 * m:
            i = rng.choice(n, p=w_out)
            j = rng.choice(n, p=w_in)
            if i != j:
                M[i, j] = True
            tries += 1
    else:
        raise ValueError("kind must be 'erdos_renyi' or 'scale_free'")
    if self_loops > 0:
        M[np.diag_indices(n)] = rng.random(n) < self_loops
    return Bunch(adj=as_adjacency(M), n_states=n, kind=kind, DESCR=f"Random {kind} network")


def make_water_tanks(n_tanks: int = 3, topology: str = "branch", connection: str = "physical") -> Bunch:
    r"""Networks of water tanks with different connection types.

    Parameters
    ----------
    n_tanks : int, default=3
    topology : {"branch", "cascade"}
        ``"branch"``: tank 1 feeds all the others (the example of Leitold et al. 2017);
        ``"cascade"``: tank :math:`i` feeds tank :math:`i+1`.
    connection : {"physical", "free_outflow", "connected"}
        ``"physical"``: one edge per pipe (type a); ``"free_outflow"``: the outflow of every
        tank depends on its own level, so every state has a self-loop (type d);
        ``"connected"``: connected vessels, the flow depends on the level difference,
        so every pipe gives a symmetric pair of edges and every tank a self-loop (type g).

    Returns
    -------
    data : Bunch with ``adj``, ``labels`` (``h1``, ``h2``, ...) and ``pipes`` (edge list).

    Examples
    --------
    >>> make_water_tanks(3, "branch", "physical").adj.toarray().astype(int)
    array([[0, 1, 1],
           [0, 0, 0],
           [0, 0, 0]])
    """
    if topology == "branch":
        pipes = [(0, i) for i in range(1, n_tanks)]
    elif topology == "cascade":
        pipes = [(i, i + 1) for i in range(n_tanks - 1)]
    else:
        raise ValueError("topology must be 'branch' or 'cascade'")
    M = np.zeros((n_tanks, n_tanks), dtype=bool)
    for j, i in pipes:
        M[j, i] = True
    if connection in ("free_outflow", "connected"):
        np.fill_diagonal(M, True)
    if connection == "connected":
        M = M | M.T
    elif connection not in ("physical", "free_outflow"):
        raise ValueError("connection must be 'physical', 'free_outflow' or 'connected'")
    return Bunch(
        adj=as_adjacency(M),
        labels=[f"h{i + 1}" for i in range(n_tanks)],
        pipes=pipes,
        topology=topology,
        connection=connection,
    )


def make_heat_exchanger_network(hot_streams, cold_streams, coolers=(), heaters=(), names=None) -> Bunch:
    r"""Network of the state variables of a heat exchanger network (HEN).

    Every heat exchanger cell is a lumped unit with two state variables, the hot and the
    cold outlet temperatures,

    .. math::
        \dot T_{ho}=\frac{v_h}{V_h}(T_{hi}-T_{ho})+\frac{UA}{c_{ph}\rho_hV_h}(T_{co}-T_{ho}),\qquad
        \dot T_{co}=\frac{v_c}{V_c}(T_{ci}-T_{co})+\frac{UA}{c_{pc}\rho_cV_c}(T_{ho}-T_{co}),

    so both states have a self-loop and influence each other (connection type g). A
    utility cooler (heater) has one state, the outlet temperature of its process stream.
    Along every stream the outlet temperature of a unit is the inlet temperature of the
    next unit on that stream: an edge from the upstream state to the downstream state
    of the same side.

    Parameters
    ----------
    hot_streams, cold_streams : list of list of str
        For every stream the units it passes, in flow order. A unit name used in a hot
        and a cold stream is a heat exchanger cell; a name used only in a hot stream must
        be listed in ``coolers`` and only in a cold stream in ``heaters``.
    coolers, heaters : iterable of str

    Returns
    -------
    data : Bunch with ``adj``, ``labels`` (e.g. ``"E1.h"``, ``"E1.c"``, ``"C1"``), ``units``,
        ``side`` (``"hot"``/``"cold"`` per state) and ``n_exchangers``.

    Examples
    --------
    >>> hen = make_heat_exchanger_network([["E1", "C1"]], [["E1"]], coolers=["C1"])
    >>> hen.labels, int(hen.adj.nnz)
    (['E1.h', 'E1.c', 'C1'], 6)
    """
    coolers, heaters = set(coolers), set(heaters)
    hot_units = [u for s in hot_streams for u in s]
    cold_units = [u for s in cold_streams for u in s]
    exchangers = [u for u in dict.fromkeys(hot_units) if u in set(cold_units)]
    labels, side, index = [], [], {}
    for u in exchangers:
        index[(u, "hot")] = len(labels)
        labels.append(f"{u}.h")
        side.append("hot")
        index[(u, "cold")] = len(labels)
        labels.append(f"{u}.c")
        side.append("cold")
    for u in dict.fromkeys(hot_units):
        if u not in exchangers:
            if u not in coolers:
                raise ValueError(f"unit {u!r} is only on hot streams but is not a cooler")
            index[(u, "hot")] = len(labels)
            labels.append(u)
            side.append("hot")
    for u in dict.fromkeys(cold_units):
        if u not in exchangers:
            if u not in heaters:
                raise ValueError(f"unit {u!r} is only on cold streams but is not a heater")
            index[(u, "cold")] = len(labels)
            labels.append(u)
            side.append("cold")
    n = len(labels)
    M = np.zeros((n, n), dtype=bool)
    np.fill_diagonal(M, True)
    for u in exchangers:
        h, c = index[(u, "hot")], index[(u, "cold")]
        M[h, c] = M[c, h] = True
    for streams, s in ((hot_streams, "hot"), (cold_streams, "cold")):
        for stream in streams:
            for a, b in zip(stream[:-1], stream[1:], strict=True):
                M[index[(a, s)], index[(b, s)]] = True
    units = list(dict.fromkeys(hot_units + cold_units))
    return Bunch(
        adj=as_adjacency(M),
        labels=labels,
        side=side,
        units=units,
        n_exchangers=len(exchangers),
        hot_streams=hot_streams,
        cold_streams=cold_streams,
    )


def make_hen_case_study() -> Bunch:
    r"""A heat exchanger network with 6 hot and 2 cold streams, 10 exchanger cells and 2 coolers.

    The composition (22 state variables, 56 edges) equals that of the case study of
    Leitold, Vathy-Fogarassy and Abonyi (Sensors, 2018); the match structure is a
    plausible design written for this package, not the published one.

    Examples
    --------
    >>> hen = make_hen_case_study()
    >>> hen.adj.shape, int(hen.adj.nnz)
    ((22, 22), 56)
    """
    hot = [["E1", "E2"], ["E3", "C1"], ["E4", "E5"], ["E6", "E7", "C2"], ["E8"], ["E9", "E10"]]
    cold = [["E10", "E8", "E5", "E2", "E1"], ["E9", "E7", "E6", "E4", "E3"]]
    out = make_heat_exchanger_network(hot, cold, coolers=["C1", "C2"])
    out.DESCR = "Synthetic HEN: 6 hot and 2 cold streams, 10 exchanger cells, 2 utility coolers."
    return out


def make_cycle_example() -> Bunch:
    r"""Two-node cycle :math:`x_1\leftrightarrow x_2` feeding a chain: the path-finding example.

    The signal sharing method needs two driver nodes, path finding only one
    (Figure S1 of Leitold et al. 2017).
    """
    adj = as_adjacency([[0, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]])
    return Bunch(adj=adj, labels=["x1", "x2", "x3", "x4"], n_states=4)


def make_competing_cycles() -> Bunch:
    r"""Two source cycles competing for the same unmatched node.

    Cycle :math:`\{x_1,x_2\}` points to :math:`x_5` and :math:`x_6`, cycle
    :math:`\{x_3,x_4\}` only to :math:`x_5`. Greedy path finding may open both cycles
    towards :math:`x_5`; the exact minimum uses two dedicated inputs.
    """
    M = np.zeros((6, 6), dtype=bool)
    for j, i in [(0, 1), (1, 0), (2, 3), (3, 2), (0, 4), (0, 5), (2, 4)]:
        M[j, i] = True
    return Bunch(adj=as_adjacency(M), labels=[f"x{i}" for i in range(1, 7)], n_states=6)
