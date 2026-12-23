> A heat exchanger network with 6 hot and 2 cold streams, 10 exchanger cells and 2 coolers. The composition (22 state variables, 56 edges) equals that of the case study of Leitold, Vathy-Fogarassy and Abonyi (Sensors, 2018);

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_hen_case_study.html

# nocad.datasets.make_hen_case_study

nocad.datasets.make_hen_case_study()[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/datasets.html#make_hen_case_study)

A heat exchanger network with 6 hot and 2 cold streams, 10 exchanger cells and 2 coolers.

The composition (22 state variables, 56 edges) equals that of the case study of Leitold, Vathy-Fogarassy and Abonyi (Sensors, 2018); the match structure is a plausible design written for this package, not the published one.

Examples

```
>>> hen = make_hen_case_study()
>>> hen.adj.shape, int(hen.adj.nnz)
((22, 22), 56)

```

## Examples using `nocad.datasets.make_hen_case_study`

!

[Control cacti: a picture of why a system is controllable](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_03_control_cacti.html)

Control cacti: a picture of why a system is controllable

!

[The system matrix in block-triangular order](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_04_structure_matrix.html)

The system matrix in block-triangular order

!

[Control and observation depth maps](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_05_depth_maps.html)

Control and observation depth maps

!

[The operability plane](https://complexsystemsintelligence.github.io/nocad/auto_examples/02_visualization/plot_06_operability_plane.html)

The operability plane

!

[Robustness of input and output configurations](https://complexsystemsintelligence.github.io/nocad/auto_examples/03_roles_robustness/plot_04_robustness.html)

Robustness of input and output configurations

!

[Control centrality](https://complexsystemsintelligence.github.io/nocad/auto_examples/05_measures/plot_02_control_centrality.html)

Control centrality

!

[Set covering and centrality-based placement](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_02_heuristics.html)

Set covering and centrality-based placement

!

[Simulated annealing: mCLASA and GDFCMSA](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_03_annealing.html)

Simulated annealing: mCLASA and GDFCMSA

!

[Comparing the five placement methods](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_04_method_comparison.html)

Comparing the five placement methods
