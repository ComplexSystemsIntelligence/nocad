# C The example gallery

> Every method of the toolbox has at least one runnable example script. The scripts generate or load their own networks, explain the method in their comments, and end with a study of the main parameters.

Source: https://complexsystemsintelligence.github.io/nocad/book/c-the-example-gallery.html

## Appendix C
The example gallery

Every method of the toolbox has at least one runnable example script. The scripts generate or load their own networks, explain the method in their comments, and end with a study of the main parameters. The same scripts produce the gallery of the online documentation, the Jupyter notebooks, and every computed figure and code listing of this book. The tables below list them by folder of examples/, with the first figure of the book that each script produced.

### C.1 Networks, matchings, and input/output design

Folder examples/01_basics/. The methods are described in chapter [3](https://complexsystemsintelligence.github.io/nocad/book/03-maximum-matching-and-the-design.html#maximum-matching-and-the-design-of-inputs-and-outputs).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_state_space_network.py | From a state-space model to the network of its state variables | [2.3](https://complexsystemsintelligence.github.io/nocad/book/02-foundations-controllability-and-observability-of.html#three-readings-of-the-same-three-tanks) |
|  |  |  |
| plot_02_maximum_matching.py | Maximum matching and the minimum number of driver nodes | [3.2](https://complexsystemsintelligence.github.io/nocad/book/03-maximum-matching-and-the-design.html#a-maximum-matching-in-two-pictures) |
|  |  |  |
| plot_03_path_finding_signal_sharing.py | Source components: signal sharing, path finding and the exact minimum | [3.5](https://complexsystemsintelligence.github.io/nocad/book/03-maximum-matching-and-the-design.html#the-three-designs-of-a-cycle-with-a-tail-signal-sharing-feeds-the-matched-source-cycle-with-the-signal-of-the-input-at-x-dotted-path-finding-and-the-exact-minimum-open-the-cycle-into-a-stem-that-starts-at-x) |
|  |  |  |
| plot_04_structural_vs_numeric.py | Structural and numerical controllability | [2.5](https://complexsystemsintelligence.github.io/nocad/book/02-foundations-controllability-and-observability-of.html#a-star-driven-from-its-hub-is-not-structurally-controllable-left-a-dilation-with-selfloops-on-the-leaves-it-is-right) |
|  |  |  |
| plot_05_interoperability.py | Interoperability: NetworkX, files and role annotations | [2.7](https://complexsystemsintelligence.github.io/nocad/book/02-foundations-controllability-and-observability-of.html#the-annotated-process-network-drawn-by-networkx-alone-layers-from-the-controllevel-attribute-colors-from-iorole-matched-edges-green-selfloops-included-from-controlmatched) |
|  |  |  |
|  |

### C.2 Visualization of controllability and observability

Folder examples/02_visualization/. The methods are described in chapter [4](https://complexsystemsintelligence.github.io/nocad/book/04-visualizing-controllability-and-observability.html#visualizing-controllability-and-observability).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_scc_hierarchy.py | The SCC hierarchy: where inputs and outputs must go | [4.3](https://complexsystemsintelligence.github.io/nocad/book/04-visualizing-controllability-and-observability.html#control-view-of-the-scc-hierarchy-of-the-nocad-example-the-source-component-blue-halo-on-top-carries-the-driver-node-x-matched-edges-in-green) |
|  |  |  |
| plot_02_bipartite_view.py | The bipartite view: matchings, dilations and edge classes | [4.7](https://complexsystemsintelligence.github.io/nocad/book/04-visualizing-controllability-and-observability.html#bipartite-view-of-the-nocad-example-with-matched-edges-horizontal-left-and-the-edge-classes-on-the-network-right) |
|  |  |  |
| plot_03_control_cacti.py | Control cacti: a picture of why a system is controllable | [4.10](https://complexsystemsintelligence.github.io/nocad/book/04-visualizing-controllability-and-observability.html#control-cactus-of-the-nocad-example-the-stem-blue-starts-at-the-input-u-buds-green-cycles-hang-from-distinguished-edges-dashed-orange-the-other-edges-of-the-network-in-light-gray) |
|  |  |  |
| plot_04_structure_matrix.py | The system matrix in block-triangular order | [4.14](https://complexsystemsintelligence.github.io/nocad/book/04-visualizing-controllability-and-observability.html#zero-pattern-of-left-smallmatrix-a-b-c-smallmatrixright-of-the-nocad-example-in-natural-order-left-and-in-blocktriangular-scc-order-right-source-blocks-outlined-blue-sink-blocks-vermilion-matched-entries-ringed-green) |
|  |  |  |
| plot_05_depth_maps.py | Control and observation depth maps | [4.16](https://complexsystemsintelligence.github.io/nocad/book/04-visualizing-controllability-and-observability.html#control-depth-map-with-the-driver-x-left-and-observation-depth-map-with-the-sensors-x-and-x-right-shaded-hulls-are-the-regions) |
|  |  |  |
| plot_06_operability_plane.py | The operability plane | [4.19](https://complexsystemsintelligence.github.io/nocad/book/04-visualizing-controllability-and-observability.html#operability-plane-of-the-minimal-design-of-the-heat-exchanger-network-every-state-at-its-control-and-observation-depth-with-marginal-counts) |
|  |  |  |
| plot_07_dashboard.py | An operability dashboard | [4.21](https://complexsystemsintelligence.github.io/nocad/book/04-visualizing-controllability-and-observability.html#operability-dashboard-of-a-scalefree-network-with-states-scc-hierarchy-with-the-designed-inputs-and-outputs-control-and-observation-depth-maps-and-the-operability-plane) |
|  |  |  |
|  |

### C.3 Roles, profiles, and robustness

Folder examples/03_roles_robustness/. The methods are described in chapter [5](https://complexsystemsintelligence.github.io/nocad/book/05-node-roles-control-profiles-and.html#node-roles-control-profiles-and-robustness).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_node_roles.py | Node roles across all maximum matchings | [5.2](https://complexsystemsintelligence.github.io/nocad/book/05-node-roles-control-profiles-and.html#node-roles-of-a-random-network-with-nodes-critical-nodes-vermilion-need-an-input-in-every-minimum-design-intermittent-nodes-blue-in-some-redundant-nodes-gray-in-none) |
|  |  |  |
| plot_02_control_profiles.py | Control profiles of real and model networks | [5.4](https://complexsystemsintelligence.github.io/nocad/book/05-node-roles-control-profiles-and.html#control-profiles-of-the-bundled-networks-in-the-triangle-of-source-nodes-external-and-internal-dilations) |
|  |  |  |
| plot_03_driver_types.py | Driver and sensor types of a design | [5.6](https://complexsystemsintelligence.github.io/nocad/book/05-node-roles-control-profiles-and.html#driver-types-of-pathfinding-designs-of-erdosrenyi-networks-nodes-three-networks-per-point-against-the-mean-degree-relative-to-n-isolated-nodes-count-as-source-and-external) |
|  |  |  |
| plot_04_robustness.py | Robustness of input and output configurations | [5.7](https://complexsystemsintelligence.github.io/nocad/book/05-node-roles-control-profiles-and.html#robustness-maps-of-the-nocad-example-with-the-driver-x-left-and-the-drivers-x-x-right-nodes-whose-loss-destroys-controllability-critical-nodes-are-vermilion-nodes-whose-loss-is-tolerated-green-driver-nodes-are-ringed) |
|  |  |  |
|  |

### C.4 Connection types and system dynamics

Folder examples/04_connection_types/. The methods are described in chapter [6](https://complexsystemsintelligence.github.io/nocad/book/06-connection-types-and-system-dynamics.html#connection-types-and-system-dynamics).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_connection_types.py | The seven connection types | [6.2](https://complexsystemsintelligence.github.io/nocad/book/06-connection-types-and-system-dynamics.html#the-seven-connection-types-between-two-connected-states-xi-xj) |
|  |  |  |
| plot_02_network_sets.py | Networks with and without system dynamics | [6.4](https://complexsystemsintelligence.github.io/nocad/book/06-connection-types-and-system-dynamics.html#selfloops-of-the-nodes-and-symmetric-edges-of-the-edges-in-the-three-network-sets) |
|  |  |  |
| plot_03_dynamics_heatmap.py | Heat maps of node and edge dynamics | [6.6](https://complexsystemsintelligence.github.io/nocad/book/06-connection-types-and-system-dynamics.html#mean-numbers-of-driver-left-and-sensor-right-nodes-of-the-c-elegans-frontal-network-as-shares-of-the-missing-selfloops-rows-and-reverse-edges-columns-are-added) |
|  |  |  |
|  |

### C.5 System characterisation

Folder examples/05_measures/. The methods are described in chapter [7](https://complexsystemsintelligence.github.io/nocad/book/07-measures-for-system-characterization.html#measures-for-system-characterization).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_network_measures.py | System characterisation: network and node measures | [7.2](https://complexsystemsintelligence.github.io/nocad/book/07-measures-for-system-characterization.html#normalized-node-centralities-of-the-nocad-example-scotts-degree-closeness-betweenness-and-pagerank) |
|  |  |  |
| plot_02_control_centrality.py | Control centrality | [7.4](https://complexsystemsintelligence.github.io/nocad/book/07-measures-for-system-characterization.html#control-centrality-against-the-number-of-reachable-nodes-for-a-random-network-with-nodes-without-left-and-with-right-selfloops-on-every-node-the-dashed-line-is-equality) |
|  |  |  |
| plot_03_similarity.py | Similarity of drivers, sensors and edges | [7.5](https://complexsystemsintelligence.github.io/nocad/book/07-measures-for-system-characterization.html#driver-similarity-of-the-drivers-x-x-x-left-and-edge-similarity-of-all-edges-of-the-nocad-example-right) |
|  |  |  |
|  |

### C.6 Relative degree and placement

Folder examples/06_placement/. The methods are described in chapter [8](https://complexsystemsintelligence.github.io/nocad/book/08-placement-of-additional-drivers-and.html#placement-of-additional-drivers-and-sensors).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_relative_degree.py | Relative degree in the network | [8.2](https://complexsystemsintelligence.github.io/nocad/book/08-placement-of-additional-drivers-and.html#relative-degree-of-an-output-at-every-state-with-respect-to-the-input-at-x-network-distance-plus-one-blue-and-the-first-nonzero-markov-parameter-of-a-random-realization-green) |
|  |  |  |
| plot_02_heuristics.py | Set covering and centrality-based placement | [8.4](https://complexsystemsintelligence.github.io/nocad/book/08-placement-of-additional-drivers-and.html#observation-depth-maps-of-the-heat-exchanger-network-for-the-sensors-placed-by-grassroot-set-covering-retrofit-set-covering-and-centralitybased-retrofit-with-r-max) |
|  |  |  |
| plot_03_annealing.py | Simulated annealing: mCLASA and GDFCMSA | [8.6](https://complexsystemsintelligence.github.io/nocad/book/08-placement-of-additional-drivers-and.html#best-cost-left-and-largest-relative-order-right-of-five-annealing-runs-against-the-number-k-of-additional-sensors-of-the-heat-exchanger-network-the-curves-of-the-two-methods-coincide) |
|  |  |  |
| plot_04_method_comparison.py | Comparing the five placement methods | [8.8](https://complexsystemsintelligence.github.io/nocad/book/08-placement-of-additional-drivers-and.html#number-of-driver-and-sensor-nodes-found-by-the-five-methods-on-the-heat-exchanger-network-for-r-max-left-and-r-max-right) |
|  |  |  |
|  |

### C.7 Applications

Folder examples/07_applications/. The methods are described in chapter [9](https://complexsystemsintelligence.github.io/nocad/book/09-applications.html#applications).



|  |
|---|
| Script | Topic | Figure |
|  |
|  |  |  |
| plot_01_heat_exchanger_network.py | Heat exchanger networks | [9.3](https://complexsystemsintelligence.github.io/nocad/book/09-applications.html#scc-hierarchy-of-the-heat-exchanger-network-with-the-minimal-configuration-one-driver-on-the-source-component-three-sensors-on-the-sink-components) |
|  |  |  |
| plot_02_celegans.py | The frontal neural network of C. elegans | [9.5](https://complexsystemsintelligence.github.io/nocad/book/09-applications.html#scc-hierarchy-of-the-frontal-neural-network-of-c-elegans-source-neurons-on-top-the-core-of-neurons-sink-components-at-the-bottom) |
|  |  |  |
| plot_03_dynamical_benchmarks.py | State matrices of real dynamical systems | [9.7](https://complexsystemsintelligence.github.io/nocad/book/09-applications.html#driver-nodes-of-the-set-iii-models-as-recorded-and-after-applying-connection-type-g) |
|  |  |  |
|  |
