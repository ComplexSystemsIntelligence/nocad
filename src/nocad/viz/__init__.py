# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
r"""Visualization of controllability and observability analysis.

Layout algorithms (:mod:`nocad.viz.layouts`) and the views built on them:

* :func:`plot_scc_hierarchy` -- the condensation level by level, source and sink
  components shaded (accessibility);
* :func:`plot_bipartite_matching` -- the bipartite representation with matched edges
  horizontal and edge classes (no-dilation condition, non-uniqueness);
* :func:`plot_control_cacti` -- stems and buds of a design (Lin's cactus certificate);
* :func:`plot_structure_matrix` -- the zero pattern of the system matrix in
  block-triangular order with the transversal of the matching;
* :func:`plot_depth_map`, :func:`plot_distance_matrix` -- control and observation depth,
  regions of the drivers and sensors (relative order);
* :func:`plot_operability_plane` -- every state by its control and observation depth;
* :func:`plot_node_roles`, :func:`plot_edge_classes`, :func:`plot_robustness_map`;
* :func:`plot_control_profiles`, :func:`plot_dynamics_heatmap`,
  :func:`plot_placement_history`, :func:`plot_operability_summary`.
"""

from .layouts import bipartite_layout, cactus_layout, control_cacti, cycle_order, hierarchy_layout
from .maps import (
    depth_colormap,
    plot_annotation,
    plot_depth_map,
    plot_distance_matrix,
    plot_edge_classes,
    plot_node_roles,
    plot_operability_plane,
    plot_robustness_map,
)
from .structure import plot_bipartite_matching, plot_control_cacti, plot_scc_hierarchy, plot_structure_matrix
from .studies import (
    plot_control_profiles,
    plot_dynamics_heatmap,
    plot_operability_summary,
    plot_placement_history,
)

__all__ = [
    "hierarchy_layout",
    "control_cacti",
    "cactus_layout",
    "bipartite_layout",
    "cycle_order",
    "plot_scc_hierarchy",
    "plot_bipartite_matching",
    "plot_control_cacti",
    "plot_structure_matrix",
    "depth_colormap",
    "plot_depth_map",
    "plot_distance_matrix",
    "plot_operability_plane",
    "plot_node_roles",
    "plot_edge_classes",
    "plot_robustness_map",
    "plot_annotation",
    "plot_control_profiles",
    "plot_dynamics_heatmap",
    "plot_placement_history",
    "plot_operability_summary",
]
