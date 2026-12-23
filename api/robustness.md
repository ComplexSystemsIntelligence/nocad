> Robustness of input and output configurations against the loss of a state variable.

Source: https://complexsystemsintelligence.github.io/nocad/api/robustness.html

# Robustness

Robustness of input and output configurations against the loss of a state variable.

A configuration is evaluated by removing one state variable at a time (with its edges and, if it is a driver or sensor node, its input or output) and testing whether the damaged system is still structurally controllable (observable). The share of removals the configuration survives is its robustness; the nodes whose loss destroys controllability (observability) are its *critical nodes* (MATLAB `robust`).

Node- and edge-removal robustness of configurations.

## Functions

| [`node_removal_robustness`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.robustness.node_removal_robustness.html#nocad.robustness.node_removal_robustness)(adj[, drivers, sensors]) | Controllability and observability after the removal of every single state variable. |
|---|---|
| [`robustness_table`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.robustness.robustness_table.html#nocad.robustness.robustness_table)(adj, configurations[, labels]) | Robustness of several configurations (MATLAB `robust` over the five methods). |
| [`edge_removal_robustness`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.robustness.edge_removal_robustness.html#nocad.robustness.edge_removal_robustness)(adj[, drivers, sensors]) | Controllability and observability after the removal of every single edge. |
