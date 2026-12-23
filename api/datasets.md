> Benchmark networks and generators of networks of state variables. Bundled networks (from the MATLAB NOCAD toolbox and the study of Leitold, Vathy-Fogarassy and Abonyi 2017):

Source: https://complexsystemsintelligence.github.io/nocad/api/datasets.html

# Data sets

Benchmark networks and generators of networks of state variables.

Bundled networks (from the MATLAB NOCAD toolbox and the study of Leitold, Vathy-Fogarassy and Abonyi 2017):

- **Set I** – networks used in controllability studies whose dynamics can be interpreted (neural, regulatory, power-grid networks): `celegans`, `ecoli`, `mac71`, `mac95`, `s208`, `s420`, `s838`, `yeast`;

- **Set II** (small members only) – networks without system dynamics: `dolphins`, `freeman2`, `grass`, `ythan`;

- **Set III** – zero patterns of the state-transition matrices of real dynamical systems from the model-reduction benchmark collection of Chahlaoui and Van Dooren: `beam`, `build`, `cdplayer`, `eady`, `fom`, `heatcont`, `heatdisc`, `iss`, `mna_1` … `mna_5`, `orrsom`, `pde`, `peec`, `random`, `tline`;

- `celegans131` – the 131 frontal neurons of *C. elegans* with positions and labels (Kaiser and Hilgetag 2006), used in the NOCAD software paper.

**Direction of the edges.**`Bunch.adj[i,j]` is the edge $i\to j$, from cause to effect, in every network:

- `ecoli` and `yeast`: from the regulator to the regulated operon or gene. The hubs are regulators with many targets (at most 72 and 71 outgoing edges). The source file of `ecoli` stores the reverse direction and is transposed by [`load_network()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_network.html#nocad.datasets.load_network).

- `celegans131`: from the presynaptic to the postsynaptic neuron; for example, the sensory neuron ASHL projects to the command interneurons AVAL, AVBL and AVDL. The source file stores the reverse direction and is transposed by [`load_network()`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_network.html#nocad.datasets.load_network).

- `celegans`: from the presynaptic to the postsynaptic neuron, as in the source file (the neuron with the most connections, 134, receives them).

- `s208`, `s420`, `s838`: from the driving to the driven gate, as in the source files (the 10, 18 and 34 inputs of the circuits are the nodes without incoming edges, and the single output is the node without outgoing edges).

- `mac71`, `mac95` and set II: as in the source files; there is no node label to check the direction against.

- Set III: the source files hold the state-transition matrix $\mathbf{A}$, in which $a_{ij}$ is the effect of $x_j$ on $x_i$, so the network is its transpose.

The systems `mna_1` … `mna_5`, `peec` and `tline` are descriptor systems, $\mathbf{E}\dot{\mathbf{x}}=\mathbf{A}\mathbf{x}+\mathbf{B}\mathbf{u}$. Only the pattern of $\mathbf{A}$ is bundled, which is not the network of their state variables as long as $\mathbf{E}$ is not the identity; interpret their driver nodes accordingly.

Up to version 1.0.1, `ecoli` and `celegans131` were returned with reversed edges, which exchanged the roles of their driver and sensor nodes.

Bundled benchmark networks and generators.

## Functions

| [`list_networks`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.list_networks.html#nocad.datasets.list_networks)([group]) | Names of the bundled networks, optionally of one group (`"I"`, `"II"`, `"III"`). |
|---|---|
| [`load_network`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_network.html#nocad.datasets.load_network)(name) | Load a bundled network. |
| [`load_nocad_example`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_nocad_example.html#nocad.datasets.load_nocad_example)() | The nine-state example network of the NOCAD manual (`toolboxExample.m`). |
| [`load_four_node_example`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.load_four_node_example.html#nocad.datasets.load_four_node_example)() | Four-node example of the NOCAD manual (a 3-cycle with a tail): `x1->x2->x3->x1`, `x3->x4`. |
| [`make_random_network`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_random_network.html#nocad.datasets.make_random_network)([n_states, mean_degree, ...]) | Random directed network. |
| [`make_water_tanks`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_water_tanks.html#nocad.datasets.make_water_tanks)([n_tanks, topology, connection]) | Networks of water tanks with different connection types. |
| [`make_heat_exchanger_network`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_heat_exchanger_network.html#nocad.datasets.make_heat_exchanger_network)(hot_streams, ...) | Network of the state variables of a heat exchanger network (HEN). |
| [`make_hen_case_study`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_hen_case_study.html#nocad.datasets.make_hen_case_study)() | A heat exchanger network with 6 hot and 2 cold streams, 10 exchanger cells and 2 coolers. |
| [`make_cycle_example`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_cycle_example.html#nocad.datasets.make_cycle_example)() | Two-node cycle $x_1\leftrightarrow x_2$ feeding a chain: the path-finding example. |
| [`make_competing_cycles`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_competing_cycles.html#nocad.datasets.make_competing_cycles)() | Two source cycles competing for the same unmatched node. |

## Constants

| [`NETWORKS`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.NETWORKS.html#nocad.datasets.NETWORKS) |  |
|---|---|
