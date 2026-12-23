> Release history of nocad: new methods, changes and fixes in every version.

Source: https://complexsystemsintelligence.github.io/nocad/changelog.html

# Changelog

## Changelog

### 1.0.2 (2026-12-23)

- Fixed: `load_network("ecoli")` and `load_network("celegans131")` returned the networks with reversed edges. `adj[i,j]` is now the edge from cause to effect in every bundled network: from the regulator to the regulated operon (at most 72 targets) and from the presynaptic to the postsynaptic neuron (ASHL to AVAL, AVBL, AVDL).

- Results that change: for these two networks driver and sensor nodes, control and observation measures, control profiles, node roles and depths are exchanged or different. The number of driver nodes stays 314 and 12. **Remove any transposition of these two networks from your own code.** All other networks are unchanged.

- The documentation of `nocad.datasets` states the direction of the edges of every network, and that `mna_1`–`mna_5`, `peec` and `tline` are descriptor systems of which only the pattern of the state matrix is bundled.

- Book: the *C. elegans* and *E. coli* examples of chapters 2, 5, 6 and 9 follow the corrected networks.

### 1.0.1 (2026-11-29)

- First release archived on Zenodo, with a DOI.

- Documentation and web book: program links (Colab, Binder, downloads, GitHub sources) open in a new tab.

### 1.0 (2026-11-28) — first release of the Python toolbox

- Python successor of the NOCAD toolbox for MATLAB and Octave (Leitold, Vathy-Fogarassy, Abonyi, 2017–2019): all functions of its three modules (network mapping, system characterisation, improvement and robustness).

- Exact structural tests (Lin’s theorem) instead of the structural rank of the numerical Kalman matrix; control centrality as the generic dimension of the controllable subspace.

- New: the exact minimum of dedicated inputs (`method="minimum"`), node roles and edge classes across all maximum matchings, control profiles, edge-removal robustness.

- New visualization module `nocad.viz`: SCC hierarchy layout, bipartite matching view, control and observation cacti, block-triangular system matrix, control/observation depth maps and regions, operability plane, profile triangles, heat maps, placement curves and an operability dashboard.

- Data exchange (`nocad.io`, `nocad.annotation`): NetworkX, igraph, pandas, state-space and python-control conversions; GraphML, GEXF, GML, Cytoscape JSON, node-link JSON, DOT, Pajek, edge list, CSV, Excel, MATLAB and NumPy files; node and edge tables with the role of every element, carried as attributes by every export and restored on import; node names flow through designs, tables and figures; NetworkX layouts and `pos` dictionaries in all views.

- Driver and sensor types also detect internal dilations that the MATLAB closure test misses (Kőnig’s theorem).

- Bundled networks of the NOCAD study (sets I–III), the C. elegans frontal network, generators of water tanks and heat exchanger networks.

- 29 gallery examples, Sphinx documentation and the companion book (PDF, EPUB and web edition) *Network-Based Controllability and Observability Analysis in Python*.
