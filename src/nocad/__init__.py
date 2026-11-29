# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
"""nocad: network-based observability and controllability analysis of dynamical systems.

Python successor of the NOCAD toolbox for MATLAB and Octave (Leitold, Vathy-Fogarassy,
Abonyi). The network of the state variables of a linear system has an edge
:math:`x_j\\to x_i` whenever :math:`a_{ij}\\neq0`; its adjacency matrix is
:math:`\\mathbf{A}^{\\mathsf T}`.

Main entry points
-----------------
* :func:`maximum_matching`, :func:`driver_nodes`, :func:`sensor_nodes`,
  :func:`generate_matrices`, :class:`InputOutputDesign` -- network mapping;
* :func:`is_controllable`, :func:`is_observable`, :mod:`nocad.measures` -- system
  characterisation;
* :class:`nocad.placement.Placement`, :mod:`nocad.robustness` -- improvement and robustness;
* :mod:`nocad.viz` -- visualization of controllability and observability.
"""

from . import annotation, datasets, io, measures, placement, plotting, viz
from ._graph import (
    adjacency_to_state_matrix,
    as_adjacency,
    edge_list,
    node_labels,
    resolve_labels,
    resolve_pos,
    state_matrix_to_adjacency,
)
from ._utils import Bunch, check_random_state
from .annotation import annotate, edge_table, node_table
from .components import (
    condensation,
    sink_components,
    source_components,
    strongly_connected_components,
    topological_order,
)
from .connection import (
    CONNECTION_TYPES,
    add_edge_dynamics,
    add_node_dynamics,
    apply_connection_type,
    connection_type,
    dynamics_heatmap,
)
from .design import (
    InputOutputDesign,
    driver_nodes,
    generate_matrices,
    generate_matrices_pf,
    generate_matrices_ss,
    maximum_matching_min,
    maximum_matching_pf,
    maximum_matching_ss,
    n_driver_nodes,
    sensor_nodes,
)
from .distances import (
    control_depth,
    control_regions,
    geodesic_distances,
    observation_depth,
    observation_regions,
    placement_cost,
    relative_degree,
    relative_degree_matrix,
)
from .io import from_networkx, from_state_space, to_networkx
from .io import read as read_network
from .io import write as write_network
from .matching import Matching, all_maximum_matchings, edge_classes, maximum_matching, node_roles
from .profiles import control_profile, driver_types, observation_profile, sensor_types
from .robustness import node_removal_robustness, robustness_table
from .structural import (
    control_centrality,
    controllable_subspace_dimension,
    is_controllable,
    is_observable,
    is_structurally_controllable,
    is_structurally_observable,
    observe_centrality,
    structural_rank,
)

__version__ = "1.0.1"

__all__ = [
    "annotation",
    "io",
    "datasets",
    "measures",
    "placement",
    "plotting",
    "viz",
    "__version__",
    "Bunch",
    "check_random_state",
    "as_adjacency",
    "adjacency_to_state_matrix",
    "state_matrix_to_adjacency",
    "edge_list",
    "node_labels",
    "resolve_labels",
    "resolve_pos",
    "to_networkx",
    "from_networkx",
    "from_state_space",
    "read_network",
    "write_network",
    "annotate",
    "node_table",
    "edge_table",
    "condensation",
    "strongly_connected_components",
    "source_components",
    "sink_components",
    "topological_order",
    "Matching",
    "maximum_matching",
    "node_roles",
    "edge_classes",
    "all_maximum_matchings",
    "InputOutputDesign",
    "driver_nodes",
    "sensor_nodes",
    "n_driver_nodes",
    "generate_matrices",
    "generate_matrices_pf",
    "generate_matrices_ss",
    "maximum_matching_pf",
    "maximum_matching_ss",
    "maximum_matching_min",
    "is_controllable",
    "is_observable",
    "is_structurally_controllable",
    "is_structurally_observable",
    "structural_rank",
    "controllable_subspace_dimension",
    "control_centrality",
    "observe_centrality",
    "driver_types",
    "sensor_types",
    "control_profile",
    "observation_profile",
    "CONNECTION_TYPES",
    "connection_type",
    "apply_connection_type",
    "add_node_dynamics",
    "add_edge_dynamics",
    "dynamics_heatmap",
    "geodesic_distances",
    "relative_degree",
    "relative_degree_matrix",
    "control_depth",
    "observation_depth",
    "control_regions",
    "observation_regions",
    "placement_cost",
    "node_removal_robustness",
    "robustness_table",
]
