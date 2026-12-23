> Improvement of input and output configurations (NOCAD module 3). Placement adds driver or sensor nodes to the matching-based configuration so that the relative order of the system does not exceed a bound, with five methods…

Source: https://complexsystemsintelligence.github.io/nocad/api/placement.html

# Placement of additional inputs and outputs

Improvement of input and output configurations (NOCAD module 3).

[`Placement`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement) adds driver or sensor nodes to the matching-based configuration so that the relative order of the system does not exceed a bound, with five methods: grassroot and retrofit set covering, the centrality-based retrofit, mCLASA and GDFCMSA. [`improve_configuration()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.improve_configuration.html#nocad.placement.improve_configuration) runs all of them for drivers and sensors and returns a comparison table (MATLAB `extendData`).

Set covering, centrality-based retrofit, mCLASA and GDFCMSA (NOCAD module 3).

## Classes

| [`Placement`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.Placement.html#nocad.placement.Placement)([kind, method, r_max, n_add, ...]) | Place additional driver or sensor nodes to bound the relative order. |
|---|---|

## Functions

| [`improve_configuration`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.improve_configuration.html#nocad.placement.improve_configuration)(adj, r_max[, beta, ...]) | Compare the five placement methods for drivers and sensors (MATLAB `extendData`). |
|---|---|
| [`anneal`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.anneal.html#nocad.placement.anneal)(D, fixed, n_add[, method, beta, ...]) | One simulated annealing run with `n_add` additional nodes. |
| [`annealing_placement`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.annealing_placement.html#nocad.placement.annealing_placement)(adj, fixed[, method, ...]) | Add nodes by mCLASA or GDFCMSA (MATLAB `mCLASArMax`, `GDFCMSArMax`, `...addMax`). |
| [`centrality_retrofit`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.centrality_retrofit.html#nocad.placement.centrality_retrofit)(adj, nodes, r_max[, ...]) | Centrality-based retrofit (MATLAB `analyseComponents`). |
| [`greedy_set_cover`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.greedy_set_cover.html#nocad.placement.greedy_set_cover)(sets[, universe, fixed]) | Greedy (Chvátal) set cover. |
| [`reach_within`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.reach_within.html#nocad.placement.reach_within)(adj, r_max) | Boolean matrix `R[i,j]`: $x_j$ is reachable from $x_i$ in at most $r_{\max}$ steps (every node reaches itself). |
| [`set_cover`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.set_cover.html#nocad.placement.set_cover)(adj, r_max) | Grassroot set covering (MATLAB `setCover`): nodes whose $r_{\max}$-step reach covers the network. |
| [`set_cover_except`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.set_cover_except.html#nocad.placement.set_cover_except)(adj, r_max, selected) | Retrofit set covering (MATLAB `setCoverExcept`): keep `selected` and cover the rest. |
| [`configuration_cost`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.configuration_cost.html#nocad.placement.configuration_cost)(adj, nodes[, kind, beta]) | Cost, maximal and mean relative order of a configuration (unreachable = N). |

## Constants

| [`PLACEMENT_METHODS`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.PLACEMENT_METHODS.html#nocad.placement.PLACEMENT_METHODS) | Built-in immutable sequence. |
|---|---|
