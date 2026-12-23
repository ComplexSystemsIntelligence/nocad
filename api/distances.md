> Network distances, relative degree, control and observation depth. For a linear system the relative degree r_kl of output y_k with respect to input u_l is the smallest r with c_kA^r-1b_l≠0: the number of integrations between the…

Source: https://complexsystemsintelligence.github.io/nocad/api/distances.html

# Distances and relative degree

Network distances, relative degree, control and observation depth.

For a linear system the relative degree $r_{kl}$ of output $y_k$ with respect to input $u_l$ is the smallest $r$ with $\mathbf{c}_k\mathbf{A}^{r-1}\mathbf{b}_l\neq0$: the number of integrations between the input and the output. In the network of the state variables it is (generically) the length of the shortest path from the driver node of $u_l$ to the sensor node of $y_k$ plus one. NOCAD works with the network distance itself, the *relative order* of the papers, and reduces it by adding driver and sensor nodes.

Two node-level quantities summarize how quickly a state is reached:

- control depth $\rho^C_i=\min_{d\in\mathcal{D}}\ell_{di}$: the distance from the nearest driver node;

- observation depth $\rho^O_i=\min_{s\in\mathcal{S}}\ell_{is}$: the distance to the nearest sensor node.

The nearest driver (sensor) of every node defines a partition of the network into *control regions* (*observation regions*), the network Voronoi cells of the drivers.

Geodesic distances, relative degree, control and observation depth and regions, placement cost.

## Functions

| [`geodesic_distances`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.geodesic_distances.html#nocad.distances.geodesic_distances)(adj[, weighted]) | Matrix of shortest-path lengths $\ell_{ij}$from $x_i$to $x_j$. |
|---|---|
| [`all_shortest_paths`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.all_shortest_paths.html#nocad.distances.all_shortest_paths)(adj) | MATLAB `allShortestPaths` (weighted Dijkstra on the given weights). |
| [`diameter`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.diameter.html#nocad.distances.diameter)(adj) | Longest finite geodesic distance (MATLAB `diam`). |
| [`relative_degree`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.relative_degree.html#nocad.distances.relative_degree)(adj, drivers, sensors[, ...]) | Relative degree (order) of a configuration (MATLAB `degreeRel`). |
| [`relative_degree_matrix`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.relative_degree_matrix.html#nocad.distances.relative_degree_matrix)(adj, drivers, sensors) | Relative degrees $r_{kl}$ between every sensor (row) and driver (column). |
| [`control_depth`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.control_depth.html#nocad.distances.control_depth)(adj, drivers) | Distance $\rho^C_i$ of every state from the nearest driver node (`inf` if not reachable). |
| [`observation_depth`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.observation_depth.html#nocad.distances.observation_depth)(adj, sensors) | Distance $\rho^O_i$ of every state to the nearest sensor node (`inf` if it cannot reach one). |
| [`control_regions`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.control_regions.html#nocad.distances.control_regions)(adj, drivers) | Nearest driver node of every state (`-1` if unreachable): network Voronoi cells. |
| [`observation_regions`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.observation_regions.html#nocad.distances.observation_regions)(adj, sensors) | Nearest sensor node of every state (`-1` if it reaches none). |
| [`placement_cost`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.placement_cost.html#nocad.distances.placement_cost)(dist, nodes[, beta]) | Cost of a driver or sensor configuration (MATLAB `getCost`). |
| [`control_distance_matrix`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.control_distance_matrix.html#nocad.distances.control_distance_matrix)(A, B) | MATLAB `clusterControl`: number of derivations $\ell+1$ needed by driver $j$ (column) to influence state $i$ (row); zero for non-drivers and unreachable states. |
| [`observation_distance_matrix`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.observation_distance_matrix.html#nocad.distances.observation_distance_matrix)(A, C) | MATLAB `clusterObserve`: derivations $\ell+1$ needed by sensor $j$ (column) to observe state $i$ (row); zero for non-sensors and states it cannot see. |
