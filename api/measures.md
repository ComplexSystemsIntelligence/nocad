> System characterisation: network, node and edge measures (NOCAD module 2). Network, node and edge measures of NOCAD module 2. closeness_centrality (adj)

Source: https://complexsystemsintelligence.github.io/nocad/api/measures.html

# System characterisation

System characterisation: network, node and edge measures (NOCAD module 2).

Network, node and edge measures of NOCAD module 2.

## Functions

| [`closeness_centrality`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.closeness_centrality.html#nocad.measures.closeness_centrality)(adj) | Out-, in- and total closeness of every node (MATLAB `closenessCentrality`). |
|---|---|
| [`degree`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree.html#nocad.measures.degree)(adj) | Total degree (in + out), self-loops excluded. |
| [`degree_correlation`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree_correlation.html#nocad.measures.degree_correlation)(adj) | Mean degree of the neighbors of every node (MATLAB `degreeCorrel`). |
| [`degree_freeman`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree_freeman.html#nocad.measures.degree_freeman)(adj) | Freeman's degree centralization $\sum_i(d_{\max}-d_i)/((N-1)(N-2))$. |
| [`degree_in`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree_in.html#nocad.measures.degree_in)(adj) | In-degree of every node, self-loops excluded. |
| [`degree_out`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree_out.html#nocad.measures.degree_out)(adj) | Out-degree of every node, self-loops excluded. |
| [`degree_scott`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree_scott.html#nocad.measures.degree_scott)(adj) | Scott's normalized degree $d_i/(2(N-1))$ for directed networks. |
| [`degree_variance`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree_variance.html#nocad.measures.degree_variance)(adj) | Population variance of the total degrees. |
| [`density`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.density.html#nocad.measures.density)(adj) | Density $\|\mathcal{E}\|/N^2$ (self-loops are possible edges). |
| [`edge_betweenness`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.edge_betweenness.html#nocad.measures.edge_betweenness)(adj[, normalized]) | Edge betweenness as a sparse matrix aligned with the adjacency matrix. |
| [`node_betweenness`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.node_betweenness.html#nocad.measures.node_betweenness)(adj[, normalized]) | Betweenness of every node: the number of shortest paths that pass through it. |
| [`num_edges`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.num_edges.html#nocad.measures.num_edges)(adj) | Number of edges $\|\mathcal{E}\|$ (self-loops included). |
| [`num_nodes`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.num_nodes.html#nocad.measures.num_nodes)(adj) | Number of state variables $N$. |
| [`pagerank`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.pagerank.html#nocad.measures.pagerank)(adj[, alpha]) | PageRank in percent, as in MATLAB `pageRank`. |
| [`pearson_dir`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.pearson_dir.html#nocad.measures.pearson_dir)(adj[, kind]) | Degree assortativity of a directed network (Pearson correlation over the edges). |
| [`percent_loop_sym`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.percent_loop_sym.html#nocad.measures.percent_loop_sym)(adj) | Percentage of nodes with a self-loop and of edges whose reverse edge also exists. |
| [`driver_similarity`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.driver_similarity.html#nocad.measures.driver_similarity)(A, B) | Similarity of every pair of driver nodes (MATLAB `driverSimilarity`). |
| [`edge_similarity`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.edge_similarity.html#nocad.measures.edge_similarity)(adj) | Similarity of every pair of edges (MATLAB `similarity`). |
| [`endpoint_similarity`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.endpoint_similarity.html#nocad.measures.endpoint_similarity)(adj) | Endpoint similarity of every edge (MATLAB `endpointSim`). |
| [`jaccard`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.jaccard.html#nocad.measures.jaccard)(set1, set2) | Jaccard similarity of two sets given as boolean (or 0/1) vectors; 0 if both are empty. |
| [`reach_c`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.reach_c.html#nocad.measures.reach_c)(A) | MATLAB `reachC`: row $i$ marks the states that node $i$ can influence, computed from the state-transition matrix. |
| [`reach_o`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.reach_o.html#nocad.measures.reach_o)(A) | MATLAB `reachO`: row $i$ marks the states that node $i$ can observe. |
| [`reachability`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.reachability.html#nocad.measures.reachability)(adj) | Reachability matrix: `R[i,j]` is True iff $x_j$ can be reached from $x_i$ (every node reaches itself). |
| [`sensor_similarity`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.sensor_similarity.html#nocad.measures.sensor_similarity)(A, C) | Similarity of every pair of sensor nodes (MATLAB `sensorSimilarity`). |
| [`sim_weighting`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.sim_weighting.html#nocad.measures.sim_weighting)(dist1, dist2) | Agreement of the distances of two nodes to their common states (MATLAB `simWeighting`). |
| [`get_config`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.get_config.html#nocad.measures.get_config)(**overrides) | Which measures [`system_measures()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.system_measures.html#nocad.measures.system_measures) computes (MATLAB `getConfig`); all by default. |
| [`measures_tables`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.measures_tables.html#nocad.measures.measures_tables)(A, B, C[, D, labels, ...]) | The measures of [`system_measures()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.system_measures.html#nocad.measures.system_measures) as pandas DataFrames. |
| [`system_measures`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.system_measures.html#nocad.measures.system_measures)(A, B, C[, D, config, ...]) | Compute the measures of the system characterisation module. |
