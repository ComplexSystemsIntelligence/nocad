> Visualization of controllability and observability analysis. Layout algorithms (nocad.viz.layouts) and the views built on them: plot_scc_hierarchy() – the condensation level by level, source and sink components shaded…

Source: https://complexsystemsintelligence.github.io/nocad/api/viz.html

# Visualization

Visualization of controllability and observability analysis.

Layout algorithms (`nocad.viz.layouts`) and the views built on them:

- [`plot_scc_hierarchy()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_scc_hierarchy.html#nocad.viz.plot_scc_hierarchy) – the condensation level by level, source and sink components shaded (accessibility);

- [`plot_bipartite_matching()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_bipartite_matching.html#nocad.viz.plot_bipartite_matching) – the bipartite representation with matched edges horizontal and edge classes (no-dilation condition, non-uniqueness);

- [`plot_control_cacti()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_control_cacti.html#nocad.viz.plot_control_cacti) – stems and buds of a design (Lin’s cactus certificate);

- [`plot_structure_matrix()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_structure_matrix.html#nocad.viz.plot_structure_matrix) – the zero pattern of the system matrix in block-triangular order with the transversal of the matching;

- [`plot_depth_map()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_depth_map.html#nocad.viz.plot_depth_map), [`plot_distance_matrix()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_distance_matrix.html#nocad.viz.plot_distance_matrix) – control and observation depth, regions of the drivers and sensors (relative order);

- [`plot_operability_plane()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_operability_plane.html#nocad.viz.plot_operability_plane) – every state by its control and observation depth;

- [`plot_node_roles()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_node_roles.html#nocad.viz.plot_node_roles), [`plot_edge_classes()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_edge_classes.html#nocad.viz.plot_edge_classes), [`plot_robustness_map()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_robustness_map.html#nocad.viz.plot_robustness_map);

- [`plot_control_profiles()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_control_profiles.html#nocad.viz.plot_control_profiles), [`plot_dynamics_heatmap()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_dynamics_heatmap.html#nocad.viz.plot_dynamics_heatmap), [`plot_placement_history()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_placement_history.html#nocad.viz.plot_placement_history), [`plot_operability_summary()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_operability_summary.html#nocad.viz.plot_operability_summary).

Layout algorithms and views of controllability and observability.

## Functions

| [`hierarchy_layout`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.hierarchy_layout.html#nocad.viz.hierarchy_layout)(adj[, direction, ...]) | Layered layout of the condensation of a network. |
|---|---|
| [`control_cacti`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.control_cacti.html#nocad.viz.control_cacti)(adj[, method, matching, shared]) | Decompose a controllability certificate into stems and buds (Lin's cacti). |
| [`cactus_layout`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.cactus_layout.html#nocad.viz.cactus_layout)(cacti, n_states[, node_gap, ...]) | Positions for drawing control cacti (see [`control_cacti()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.control_cacti.html#nocad.viz.control_cacti)). |
| [`bipartite_layout`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.bipartite_layout.html#nocad.viz.bipartite_layout)(adj[, matching, gap]) | Two-column layout of the bipartite representation with matched edges horizontal. |
| [`cycle_order`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.cycle_order.html#nocad.viz.cycle_order)(adj, members) | Order the nodes of a strongly connected component along a greedy walk over its edges, so that consecutive nodes on the circle are mostly joined by edges. |
| [`plot_scc_hierarchy`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_scc_hierarchy.html#nocad.viz.plot_scc_hierarchy)(adj[, drivers, sensors, ...]) | Draw the network level by level on its condensation (see [`hierarchy_layout()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.hierarchy_layout.html#nocad.viz.hierarchy_layout)). |
| [`plot_bipartite_matching`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_bipartite_matching.html#nocad.viz.plot_bipartite_matching)(adj[, matching, ...]) | Bipartite representation with a maximum matching and the edge classes. |
| [`plot_control_cacti`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_control_cacti.html#nocad.viz.plot_control_cacti)(adj[, method, kind, ax, ...]) | Draw the control (observation) cacti of a design (see [`control_cacti()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.control_cacti.html#nocad.viz.control_cacti)). |
| [`plot_structure_matrix`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_structure_matrix.html#nocad.viz.plot_structure_matrix)(adj[, B, C, matching, ...]) | Zero pattern of the system matrix $\left[\begin{smallmatrix}\mathbf{A}&\mathbf{B}\\ \mathbf{C}&\mathbf{0}\end{smallmatrix}\right]$ in block-triangular order. |
| [`depth_colormap`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.depth_colormap.html#nocad.viz.depth_colormap)(max_depth[, kind]) | Discrete sequential colormap for depths 0..max_depth (blues for control, oranges for observation). |
| [`plot_depth_map`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_depth_map.html#nocad.viz.plot_depth_map)(adj, nodes[, kind, pos, ax, ...]) | Network colored by control depth $\rho^C_i$ (or observation depth $\rho^O_i$). |
| [`plot_distance_matrix`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_distance_matrix.html#nocad.viz.plot_distance_matrix)(adj, nodes[, kind, ax, ...]) | Distances between the configured nodes (columns) and the states (rows). |
| [`plot_operability_plane`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_operability_plane.html#nocad.viz.plot_operability_plane)(adj, drivers, sensors) | Every state in the plane of its control depth and observation depth. |
| [`plot_node_roles`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_node_roles.html#nocad.viz.plot_node_roles)(adj[, pos, ax, labels, ...]) | Network colored by the role of every node across all maximum matchings. |
| [`plot_edge_classes`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_edge_classes.html#nocad.viz.plot_edge_classes)(adj[, pos, ax, labels, ...]) | Network with every edge colored by its class across all maximum matchings. |
| [`plot_robustness_map`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_robustness_map.html#nocad.viz.plot_robustness_map)(adj, result[, kind, ...]) | Network with the critical nodes of a configuration (from `nocad.node_removal_robustness()`). |
| [`plot_annotation`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_annotation.html#nocad.viz.plot_annotation)(adj, column[, annotation, ...]) | Network with every node colored by a column of the annotation table. |
| [`plot_control_profiles`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_control_profiles.html#nocad.viz.plot_control_profiles)(profiles[, groups, ...]) | Control profiles $(\eta_s,\eta_e,\eta_i)$ in a ternary diagram (Ruths and Ruths 2014). |
| [`plot_dynamics_heatmap`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_dynamics_heatmap.html#nocad.viz.plot_dynamics_heatmap)(result[, axes, title]) | Heat maps of the driver and sensor counts of `nocad.dynamics_heatmap()`. |
| [`plot_placement_history`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_placement_history.html#nocad.viz.plot_placement_history)(histories[, ax, ...]) | Relative order (or cost) against the number of added nodes for several methods. |
| [`plot_operability_summary`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.viz.plot_operability_summary.html#nocad.viz.plot_operability_summary)(adj[, method, pos, ...]) | Four panels that summarize the operability of a network. |
