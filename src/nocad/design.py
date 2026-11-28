# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Input and output configurations that make a network controllable and observable.

The *network mapping* module of NOCAD turns the network of the state variables into a
state-space model :math:`(\mathbf{A},\mathbf{B},\mathbf{C},\mathbf{D})` with
:math:`\mathbf{A}=\mathbf{W}^{\mathsf T}` and input and output matrices chosen so that
the system is structurally controllable and observable with few inputs and outputs.

Four methods are available:

``"matching"``
    The unmatched nodes of a maximum matching (Liu, Slotine and Barabási 2011). It
    ignores source strongly connected components that are perfectly matched
    internally, so the system may be uncontrollable; kept for comparison.
``"signal_sharing"``
    Every unmatched node gets its own input, and every perfectly matched source SCC
    receives the signal of an existing input (Liu et al. 2013). The columns of
    :math:`\mathbf{B}` may contain several non-zeros.
``"path_finding"``
    The method of Leitold, Vathy-Fogarassy and Abonyi (2017): a perfectly matched source
    SCC is opened by exchanging one matched edge, so that the stem of its driver node
    continues through the SCC into an unmatched node outside; otherwise one matched
    edge inside the SCC is removed. Every input drives exactly one node.
``"minimum"``
    The minimum number of *dedicated* inputs (every input drives one node), computed
    exactly as :math:`N+\beta-\nu(\mathcal{G}')`, where :math:`\beta` is the number of
    source SCCs and :math:`\nu(\mathcal{G}')` the size of a maximum matching of the
    bipartite graph extended by one slack vertex per source SCC. The count agrees with
    Commault and Dion (2013) and Pequito, Kar and Aguiar (2016); path finding attains it
    whenever its greedy choices do not compete for the same unmatched node.

Observability is the dual problem on the reversed network :math:`\mathcal{G}^{\mathsf T}`:
sensor nodes are the driver nodes of the reversed network.
"""

from __future__ import annotations

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import maximum_bipartite_matching

from ._graph import as_adjacency, node_labels
from ._utils import BaseEstimator
from .components import condensation
from .matching import Matching, maximum_matching

__all__ = [
    "METHODS",
    "maximum_matching_pf",
    "maximum_matching_ss",
    "maximum_matching_min",
    "control_matching",
    "driver_nodes",
    "sensor_nodes",
    "n_driver_nodes",
    "generate_matrices",
    "generate_matrices_pf",
    "generate_matrices_ss",
    "input_matrix",
    "output_matrix",
    "InputOutputDesign",
]

METHODS = ("path_finding", "signal_sharing", "minimum", "matching")
_ALIASES = {"pf": "path_finding", "ss": "signal_sharing", "min": "minimum", "liu": "matching"}


def _method(method: str) -> str:
    m = _ALIASES.get(method, method)
    if m not in METHODS:
        raise ValueError(f"unknown method {method!r}; choose one of {METHODS}")
    return m


def _scc_boundary(A: sp.csr_array, AT: sp.csr_array, members: np.ndarray, in_scc: np.ndarray):
    """Nodes outside an SCC with an edge into it, and nodes outside it reached from it."""
    preds = np.unique(np.concatenate([AT.indices[AT.indptr[v] : AT.indptr[v + 1]] for v in members]))
    succs = np.unique(np.concatenate([A.indices[A.indptr[v] : A.indptr[v + 1]] for v in members]))
    return preds[~in_scc[preds]], succs[~in_scc[succs]]


def maximum_matching_pf(adj):
    r"""Maximum matching corrected by the path-finding method (MATLAB ``maximumMatchingPF``).

    Parameters
    ----------
    adj : array-like or sparse, shape (N, N)

    Returns
    -------
    matched : ndarray
        Nodes with an incoming matched edge.
    unmatched : ndarray
        Driver nodes (one dedicated input each).
    matched_by : ndarray of shape (N,)
        ``matched_by[i] = j`` if :math:`x_j\to x_i` is matched, ``-1`` otherwise.
    removable : scipy.sparse.csr_array of shape (N, N)
        Matched edges removed from the maximum matching to open source SCCs.

    Notes
    -----
    For every nontrivial strongly connected component without incoming edges whose
    nodes are all matched (a *matched source SCC*, covered by cycles of the matching):

    * if it points to an unmatched node :math:`x_k` through an edge
      :math:`x_j\to x_k`, the matched edge :math:`x_j\to x_i` inside the SCC is exchanged
      for :math:`x_j\to x_k`; :math:`x_i` becomes the driver node and the stem continues
      through the SCC into :math:`x_k` (the number of drivers does not change);
    * otherwise one matched edge inside the SCC is removed (one more driver node).

    The SCCs are processed one after the other (greedily), as in the MATLAB toolbox.

    References
    ----------
    .. [1] D. Leitold, Á. Vathy-Fogarassy, J. Abonyi, "Controllability and observability
       in complex networks -- the effect of connection types", Scientific Reports 7
       (2017) 151.

    Examples
    --------
    >>> adj = [[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 1], [0, 0, 0, 0]]
    >>> matched, unmatched, matched_by, removable = maximum_matching_pf(adj)
    >>> unmatched, matched_by
    (array([0]), array([-1,  0,  1,  2]))
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    AT = sp.csr_array(A.T)
    mb = maximum_matching(A).matched_by.copy()
    removable = sp.lil_array((n, n), dtype=bool)
    cond = condensation(A)
    for c in range(cond.n_components):
        if not cond.nontrivial[c]:
            continue
        members = cond.members[c]
        in_scc = np.zeros(n, dtype=bool)
        in_scc[members] = True
        incoming, outgoing = _scc_boundary(A, AT, members, in_scc)
        has_input = incoming.size > 0 or bool((mb[members] < 0).any())
        if has_input:
            continue  # types 0 and 2 of the MATLAB code: no intervention
        if outgoing.size and np.isin(mb[outgoing], members).any():
            _cut(mb, removable, members[0])  # the SCC already continues outward
            continue
        uncontrolled = outgoing[mb[outgoing] < 0]
        if uncontrolled.size:
            k = uncontrolled[0]
            parents = AT.indices[AT.indptr[k] : AT.indptr[k + 1]]
            candidates = parents[in_scc[parents]]
            j = int(candidates[0])
            i = int(np.flatnonzero(mb == j)[0])  # x_j -> x_i matched inside the SCC
            removable[j, i] = True
            mb[i] = -1
            mb[k] = j
        else:
            _cut(mb, removable, members[0])
    m = Matching(mb)
    return m.matched, m.unmatched, mb, sp.csr_array(removable)


def _cut(mb: np.ndarray, removable, node: int):
    j = mb[node]
    if j >= 0:
        removable[j, node] = True
    mb[node] = -1


def maximum_matching_ss(adj):
    r"""Maximum matching with signal sharing (MATLAB ``maximumMatchingSS``).

    Returns
    -------
    matched, unmatched : ndarray
    unmatched_scc : ndarray
        One node of every matched source SCC; it receives a shared input signal.
    matched_by : ndarray of shape (N,)

    Examples
    --------
    >>> adj = [[0, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 0], [0, 0, 1, 0]]
    >>> maximum_matching_ss(adj)[2]
    array([0])
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    AT = sp.csr_array(A.T)
    m = maximum_matching(A)
    mb = m.matched_by.copy()
    shared = []
    cond = condensation(A)
    for c in range(cond.n_components):
        if not cond.nontrivial[c]:
            continue
        members = cond.members[c]
        in_scc = np.zeros(n, dtype=bool)
        in_scc[members] = True
        incoming, _ = _scc_boundary(A, AT, members, in_scc)
        if incoming.size == 0 and not (mb[members] < 0).any():
            shared.append(int(members[0]))
    matched = np.setdiff1d(m.matched, shared)
    return matched, m.unmatched, np.asarray(shared, dtype=int), mb


def maximum_matching_min(adj):
    r"""Matching whose unmatched nodes are a minimum set of dedicated driver nodes.

    Returns
    -------
    matched, unmatched : ndarray
    matched_by : ndarray of shape (N,)
    removable : scipy.sparse.csr_array
        Matched edges removed to open source SCCs that no unmatched node reaches.

    Notes
    -----
    Let :math:`\beta` be the number of source SCCs. Extend the bipartite graph by a slack
    out-vertex :math:`s_k` per source SCC :math:`\mathcal{C}_k`, joined to the in-copies
    of its nodes. A maximum matching :math:`\mathcal{M}'` of the extended graph selects a
    matching of :math:`\mathcal{G}` and, for as many source SCCs as possible, a distinct
    node of the SCC left unmatched by it. The unmatched nodes plus one node of every
    source SCC that is still not hit form a set of dedicated driver nodes of size

    .. math::
        N_D^{\min} = N + \beta - |\mathcal{M}'|,

    which is minimal: any valid driver set contains the unmatched nodes of some matching
    (no dilation) and a node of every source SCC (accessibility). In the unhit SCCs one
    matched edge is removed, so that every driver node is the start of a stem.

    Examples
    --------
    >>> # two cycles feeding a sink: path finding uses 2 drivers, so does the optimum
    >>> adj = [[0, 1, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 0, 1, 0], [0, 0, 1, 0, 1], [0, 0, 0, 0, 0]]
    >>> maximum_matching_min(adj)[1]
    array([0, 2])
    """
    A = as_adjacency(adj)
    n = A.shape[0]
    cond = condensation(A)
    beta = cond.sources.size
    C = sp.coo_array(A)
    rows = [C.row]
    cols = [C.col]
    for k, comp in enumerate(cond.sources):
        members = cond.members[comp]
        rows.append(np.full(members.size, n + k))
        cols.append(members)
    rows = np.concatenate(rows) if rows else np.zeros(0, int)
    cols = np.concatenate(cols) if cols else np.zeros(0, int)
    G = sp.csr_array((np.ones(rows.size, dtype=np.int8), (rows, cols)), shape=(n + beta, n))
    removable = sp.lil_array((n, n), dtype=bool)
    if n == 0:
        return np.zeros(0, int), np.zeros(0, int), np.zeros(0, int), sp.csr_array(removable)
    perm = np.asarray(maximum_bipartite_matching(G, perm_type="row"), dtype=int)
    mb = np.where(perm < n, perm, -1)
    hit = np.zeros(beta, dtype=bool)
    hit[perm[perm >= n] - n] = True
    for k in np.flatnonzero(~hit):
        members = cond.members[cond.sources[k]]
        _cut(mb, removable, int(members[0]))
    m = Matching(mb)
    return m.matched, m.unmatched, mb, sp.csr_array(removable)


def control_matching(adj, method: str = "path_finding") -> tuple[Matching, np.ndarray]:
    """Control matching and the nodes receiving a *shared* input signal.

    Returns
    -------
    matching : Matching
        Its unmatched nodes are the nodes with a dedicated input.
    shared : ndarray
        Nodes that receive the signal of an existing input (signal sharing only).
    """
    method = _method(method)
    A = as_adjacency(adj)
    if method == "path_finding":
        _, _, mb, _ = maximum_matching_pf(A)
        return Matching(mb), np.zeros(0, dtype=int)
    if method == "minimum":
        _, _, mb, _ = maximum_matching_min(A)
        return Matching(mb), np.zeros(0, dtype=int)
    if method == "signal_sharing":
        _, _, shared, mb = maximum_matching_ss(A)
        return Matching(mb), shared
    m = maximum_matching(A)
    return m, np.zeros(0, dtype=int)


def _inputs(adj, method):
    method = _method(method)
    A = as_adjacency(adj)
    n = A.shape[0]
    m, shared = control_matching(A, method)
    dedicated = m.unmatched
    if method in ("matching", "signal_sharing") and dedicated.size == 0 and n > 0:
        if method == "matching" or shared.size == 0:
            dedicated = np.array([0])  # Liu's convention: N_D = max(N - |M|, 1)
    return dedicated, shared


def driver_nodes(adj, method: str = "path_finding") -> np.ndarray:
    """Driver nodes of a network (nodes that receive an input signal).

    Parameters
    ----------
    adj : array-like or sparse, shape (N, N)
    method : {"path_finding", "signal_sharing", "minimum", "matching"}

    Returns
    -------
    drivers : ndarray of int (sorted), including the nodes of shared signals.

    Examples
    --------
    >>> adj = [[0, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]  # x1 <-> x2 -> x3 -> x4
    >>> driver_nodes(adj), driver_nodes(adj, "signal_sharing")
    (array([0]), array([0, 2]))
    """
    dedicated, shared = _inputs(adj, method)
    return np.union1d(dedicated, shared).astype(int)


def sensor_nodes(adj, method: str = "path_finding") -> np.ndarray:
    """Sensor nodes of a network: the driver nodes of the reversed network.

    Examples
    --------
    >>> sensor_nodes([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    array([2])
    """
    A = as_adjacency(adj)
    return driver_nodes(sp.csr_array(A.T), method)


def n_driver_nodes(adj, method: str = "path_finding") -> int:
    """Number of driver nodes :math:`N_D`."""
    return int(driver_nodes(adj, method).size)


def _like(M, template):
    return M if sp.issparse(template) else M.toarray()


def input_matrix(n_states: int, dedicated, shared=()) -> sp.csr_array:
    r"""Input matrix :math:`\mathbf{B}`: one column per dedicated driver node; shared nodes
    receive the signal of the first input."""
    dedicated = np.asarray(dedicated, dtype=int)
    shared = np.asarray(shared, dtype=int)
    m = max(dedicated.size, 1 if shared.size else 0)
    B = sp.lil_array((n_states, m))
    for col, i in enumerate(dedicated):
        B[i, col] = 1.0
    for i in shared:
        B[i, 0] = 1.0
    return sp.csr_array(B)


def output_matrix(n_states: int, dedicated, shared=()) -> sp.csr_array:
    r"""Output matrix :math:`\mathbf{C}`: one row per dedicated sensor node; shared nodes are
    added to the first output."""
    return sp.csr_array(input_matrix(n_states, dedicated, shared).T)


def generate_matrices(adj, method: str = "path_finding"):
    r"""State-space matrices of a controllable and observable system on a network.

    Parameters
    ----------
    adj : array-like or sparse, shape (N, N)
        Adjacency matrix; numeric weights are kept in :math:`\mathbf{A}=\mathbf{W}^{\mathsf T}`.
    method : {"path_finding", "signal_sharing", "minimum", "matching"}

    Returns
    -------
    A, B, C, D : arrays (sparse if ``adj`` is sparse)
        :math:`\mathbf{D}` is a zero matrix of shape (K, M).

    Examples
    --------
    >>> A, B, C, D = generate_matrices([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    >>> B.ravel(), C.ravel(), D.shape
    (array([1., 0., 0.]), array([0., 0., 1.]), (1, 1))
    """
    W = as_adjacency(adj, weighted=True)
    n = W.shape[0]
    A = sp.csr_array(W.T)
    d_ded, d_sh = _inputs(W, method)
    s_ded, s_sh = _inputs(sp.csr_array(W.T), method)
    B = input_matrix(n, d_ded, d_sh)
    C = output_matrix(n, s_ded, s_sh)
    D = sp.csr_array((C.shape[0], B.shape[1]))
    return tuple(_like(M, adj) for M in (A, B, C, D))


def generate_matrices_pf(adj):
    """MATLAB ``generateMatricesPF``: :func:`generate_matrices` with path finding."""
    return generate_matrices(adj, "path_finding")


def generate_matrices_ss(adj):
    """MATLAB ``generateMatricesSS``: :func:`generate_matrices` with signal sharing."""
    return generate_matrices(adj, "signal_sharing")


class InputOutputDesign(BaseEstimator):
    r"""Design inputs and outputs that make a network controllable and observable.

    Parameters
    ----------
    method : {"path_finding", "signal_sharing", "minimum", "matching"}, default="path_finding"
        How perfectly matched source (sink) SCCs are handled; see the module docstring.

    Attributes
    ----------
    adj_ : scipy.sparse.csr_array of shape (N, N)
        Boolean adjacency matrix of the network.
    labels_ : list of str
        Node names (networkx node names or DataFrame index of the input, else ``x1, x2, ...``).
    A_, B_, C_, D_ : scipy.sparse.csr_array
        State-space matrices, :math:`\mathbf{A}=\mathbf{W}^{\mathsf T}` (weights kept).
    control_matching_ : Matching
        Matching of :math:`\mathcal{G}` whose unmatched nodes have dedicated inputs.
    observation_matching_ : Matching
        Matching of :math:`\mathcal{G}^{\mathsf T}` whose unmatched nodes have dedicated outputs.
    driver_nodes_, sensor_nodes_ : ndarray of int
        All nodes receiving an input / measured by an output (shared ones included).
    shared_driver_nodes_, shared_sensor_nodes_ : ndarray of int
        Nodes on a shared signal (signal sharing only).
    n_inputs_, n_outputs_, n_drivers_, n_sensors_ : int

    Examples
    --------
    >>> from nocad.datasets import load_nocad_example
    >>> design = InputOutputDesign().fit(load_nocad_example().adj)
    >>> design.driver_nodes_, design.sensor_nodes_
    (array([7]), array([0, 8]))
    """

    def __init__(self, method: str = "path_finding"):
        self.method = method

    def fit(self, adj, y=None):
        method = _method(self.method)
        W = as_adjacency(adj, weighted=True)
        self.adj_ = as_adjacency(W)
        self.labels_ = node_labels(adj)
        n = W.shape[0]
        self.n_states_ = n
        self.A_ = sp.csr_array(W.T)
        cm, d_sh = control_matching(self.adj_, method)
        om, s_sh = control_matching(sp.csr_array(self.adj_.T), method)
        d_ded, d_sh = _inputs(self.adj_, method)
        s_ded, s_sh = _inputs(sp.csr_array(self.adj_.T), method)
        self.control_matching_ = cm
        self.observation_matching_ = om
        self.dedicated_driver_nodes_ = d_ded
        self.dedicated_sensor_nodes_ = s_ded
        self.shared_driver_nodes_ = d_sh
        self.shared_sensor_nodes_ = s_sh
        self.driver_nodes_ = np.union1d(d_ded, d_sh).astype(int)
        self.sensor_nodes_ = np.union1d(s_ded, s_sh).astype(int)
        self.B_ = input_matrix(n, d_ded, d_sh)
        self.C_ = output_matrix(n, s_ded, s_sh)
        self.D_ = sp.csr_array((self.C_.shape[0], self.B_.shape[1]))
        self.n_inputs_ = self.B_.shape[1]
        self.n_outputs_ = self.C_.shape[0]
        self.n_drivers_ = int(self.driver_nodes_.size)
        self.n_sensors_ = int(self.sensor_nodes_.size)
        return self

    def matrices(self, dense: bool = True):
        """``(A, B, C, D)`` as dense arrays (default) or sparse arrays."""
        self._check_fitted("A_")
        out = (self.A_, self.B_, self.C_, self.D_)
        return tuple(M.toarray() for M in out) if dense else out

    def is_controllable(self) -> bool:
        """Structural controllability of the designed system (Lin's theorem)."""
        from .structural import is_structurally_controllable

        self._check_fitted("A_")
        return is_structurally_controllable(self.A_, self.B_)

    def is_observable(self) -> bool:
        """Structural observability of the designed system."""
        from .structural import is_structurally_observable

        self._check_fitted("A_")
        return is_structurally_observable(self.A_, self.C_)

    def annotate(self, **kwargs):
        """Node and edge tables of the design (:func:`nocad.annotation.annotate`)."""
        from .annotation import annotate

        self._check_fitted("A_")
        return annotate(self.adj_, design=self, labels=self.labels_, **kwargs)

    def to_networkx(self, **kwargs):
        """Annotated NetworkX digraph of the design (:func:`nocad.io.to_networkx`)."""
        from .io import to_networkx

        self._check_fitted("A_")
        return to_networkx(self, **kwargs)

    def write(self, path, **kwargs):
        """Write the annotated design to a file; the format follows the extension (:func:`nocad.io.write`)."""
        from .io import write

        self._check_fitted("A_")
        return write(self, path, **kwargs)
