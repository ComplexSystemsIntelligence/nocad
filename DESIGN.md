# nocad — design contract

This document is the single source of truth for notation, API conventions and
code organisation. Every module, docstring, example and book chapter follows it.
The visual identity and the book conventions are shared with the sister project
`fuzzyclust` (ComplexSystemsIntelligence).

## 1. Unified notation (docstrings, Sphinx and the book)

| Symbol | Meaning | Code name |
|---|---|---|
| $N$ | number of state variables (nodes) | `n_states` |
| $M$ | number of inputs (actuators) | `n_inputs` |
| $K$ | number of outputs (sensors) | `n_outputs` |
| $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u},\; \mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u}$ | linear time-invariant state-space model | `A, B, C, D` |
| $\mathbf{A}\in\mathbb{R}^{N\times N}$ | state-transition matrix, $a_{ij}\neq 0$ iff $x_j$ appears in $\dot x_i$ | `A` |
| $\mathbf{W} = \mathbf{A}^{\mathsf T}$ | adjacency matrix of the network, $w_{ji}\neq0$ iff edge $x_j\to x_i$ | `adj` |
| $\mathcal{G}=(\mathcal{V},\mathcal{E})$ | network of the state variables; edge $(x_j\to x_i)\in\mathcal{E}$ iff $a_{ij}\neq0$ | `adj` |
| $\mathcal{G}^{\mathsf T}$ | reversed network (edges flipped), used for observability | `adj.T` |
| $\mathcal{M}\subseteq\mathcal{E}$ | matching: no two edges share a start or an end node | `Matching` |
| $x_i^{+}$, $x_i^{-}$ | out-copy and in-copy of $x_i$ in the bipartite representation | — |
| matched node | node with an incoming matched edge | `Matching.matched` |
| $\mathcal{D}$, $N_D$ | set and number of driver nodes (nodes receiving an input) | `driver_nodes_`, `n_drivers_` |
| $\mathcal{S}$, $N_S$ | set and number of sensor nodes (nodes measured by an output) | `sensor_nodes_`, `n_sensors_` |
| $\mathcal{C}_1,\dots,\mathcal{C}_p$ | strongly connected components (SCCs) | `component labels` |
| source (root) SCC | SCC without incoming edges from other SCCs | `source_components` |
| sink (top) SCC | SCC without outgoing edges to other SCCs | `sink_components` |
| $\ell_{ij}$ | geodesic distance: number of edges of the shortest path $x_i\leadsto x_j$ ($\infty$ if none) | `geodesic_distances(adj)[i, j]` |
| $r_{kl}=\ell_{d_l s_k}+1$ | relative degree of output $y_k$ with respect to input $u_l$ (classical, $\mathbf{c}_k\mathbf{A}^{r-1}\mathbf{b}_l\neq0$) | `relative_degree_matrix` |
| $\rho_i^{C}=\min_{d\in\mathcal{D}}\ell_{d i}$ | control depth of state $x_i$ | `control_depth` |
| $\rho_i^{O}=\min_{s\in\mathcal{S}}\ell_{i s}$ | observation depth of state $x_i$ | `observation_depth` |
| $\beta\in[0,1]$ | weight of the worst case in the placement cost | `beta` |
| $\mathbf{R}_C$, $\mathbf{R}_O$ | reachability matrices for control and observation | `reach_c`, `reach_o` |

Conventions:
* **Index $i,j$ runs over states (nodes), $k$ over outputs, $l$ over inputs.**
* Code is 0-based; the book prints nodes as $x_1,\dots,x_N$ (1-based) and says so once.
* The network is always the network of the *state variables*: the adjacency matrix
  is the transpose of $\mathbf{A}$, exactly as in the MATLAB NOCAD toolbox.
* Distances are *network* distances (number of edges). The classical relative
  degree is the network distance plus one; the placement cost of the NOCAD papers
  is written in network distances (it is minimized by the same configurations).
* Driver nodes are the unmatched nodes of a maximum matching of $\mathcal{G}$;
  sensor nodes are the unmatched nodes of a maximum matching of $\mathcal{G}^{\mathsf T}$.

## 2. API contract

### Inputs
* A network is accepted as a dense `numpy` array, a `scipy.sparse` matrix/array,
  a `networkx.DiGraph` or a square `pandas.DataFrame` (labels kept). The helper
  `nocad.as_adjacency` converts any of these to a boolean `scipy.sparse.csr_array`.
* Functions that take a *network* take `adj` (rows = start node). Functions that take a
  *system* take `A` (and `B`, `C`), the transpose. Names say which: `driver_nodes(adj)`
  but `is_controllable(A, B)`.
* Never mutate inputs.

### Functions (NOCAD-compatible core)
* Module 1 (network mapping): `maximum_matching`, `maximum_matching_pf`, `maximum_matching_ss`,
  `generate_matrices(adj, method)`, `driver_nodes`, `sensor_nodes`.
* Module 2 (system characterisation): `nocad.measures.*` and `system_measures` (nested
  dict, the `matricesToStruct` structure) / `measures_tables` (pandas DataFrames).
* Module 3 (improvement and robustness): `nocad.placement.*`, `nocad.robustness.*`.

### Estimators (scikit-learn style, no scikit-learn dependency)
```
InputOutputDesign(method="path_finding")            .fit(adj) -> self
Placement(kind="sensors", method="gdfcmsa", r_max=None, n_add=None,
          beta=0.5, n_iter=500, n_runs=10, random_state=None)   .fit(adj) -> self
```
* No validation in `__init__`; fitted attributes end with `_`.
* `get_params()` / `set_params()` and a readable `repr`.
* Randomness only through `rng = nocad._utils.check_random_state(random_state)`
  (an `int`, a `numpy.random.Generator`, a legacy `RandomState` or `None`).

### Plotting
* `nocad.plotting.plot_*` and `nocad.viz.plot_*` take `ax=None`, return the `Axes`
  (or a dict of axes for multi-panel figures) and never call `plt.show()`.
* Fixed role colors: driver/input = blue `#0072B2`, sensor/output = vermilion
  `#D55E00`, driver and sensor = purple `#CC79A7`, matched edge = green `#009E73`,
  other states gray. Categorical palette = Okabe–Ito (`nocad.plotting.PALETTE`).
* Layout algorithms return node positions as an `(N, 2)` ndarray so that they can be
  reused across panels (`pos=` argument everywhere).

### Datasets
* `nocad.datasets.load_network(name)` returns a `Bunch` with `.adj` (sparse), `.name`,
  `.group` ("I", "II", "III"), `.DESCR` and optional `.positions`, `.labels`.
* Generators `make_*` accept `random_state` and return a `Bunch` with `.adj` and metadata.

## 3. Package layout
```
src/nocad/
  __init__.py          public re-exports, __version__
  _utils.py            check_random_state, Bunch, small helpers
  _graph.py            as_adjacency, node labels, conversions A <-> adj
  matching.py          maximum matching (Hopcroft-Karp), matching-invariant node roles and edge classes
  components.py        SCCs, condensation, source/sink components, topological order
  design.py            path finding, signal sharing, exact minimum dedicated I/O, InputOutputDesign
  structural.py        generic rank, Lin's test, Kalman/PBH, controllable subspace, control centrality
  profiles.py          driver/sensor types, control profiles
  connection.py        connection types, adding node/edge dynamics, dynamics heat maps
  distances.py         geodesic distances, relative degree, control/observation depth, regions
  measures/            network, centrality, similarity, reachability, system_measures
  placement/           set covering, centrality-based, mCLASA, GDFCMSA, Placement estimator
  robustness.py        node-removal robustness of configurations
  datasets.py          bundled networks (sets I and III, C. elegans 131, dolphins) and generators
  plotting.py          palette, network drawing primitives
  viz/                 visualization algorithms: SCC hierarchy layout, bipartite view,
                       control cacti, structure matrix, depth maps, operability plane,
                       roles, profiles, heat maps, placement and robustness plots
examples/              sphinx-gallery scripts plot_<nn>_<topic>.py (ONE source for docs, notebooks, book)
tests/                 pytest; brute-force cross-checks on small graphs
docs/                  Sphinx (pydata theme, numpydoc, sphinx-gallery)
book/                  LaTeX book; figures and listings pulled from examples/
```

## 4. Docstring template (numpydoc)
Summary line, idea in plain words, Parameters, Returns/Attributes, Notes (equations in
the unified notation), References (`.. [1]`), Examples (doctest that runs).

## 5. Example script template
As in fuzzyclust: reST title, idea, *why this network exposes the property*, a final cell
that varies the main parameter, a **Take-away** paragraph, `random_state=0`, < 30 s,
title on every axes, `# [snippet:tag]` markers for the book.

## 6. Code style
Python >= 3.10, type hints on public signatures, ruff clean, no prints. Sparse matrices
inside, dense only where N is small or the algorithm requires it.
