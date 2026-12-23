> Compare the five placement methods for drivers and sensors (MATLAB extendData). maximal and mean relative order, structural controllability (observability) of the configuration and the node list.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.improve_configuration.html

# nocad.placement.improve_configuration

nocad.placement.improve_configuration(*adj*, *r_max*, *beta=0.5*, *n_iter=500*, *n_runs=10*, *methods=('set_cover','retrofit','centrality','mclasa','gdfcmsa')*, *random_state=0*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/placement.html#improve_configuration)

Compare the five placement methods for drivers and sensors (MATLAB `extendData`).

Returns:

**table**`DataFrame``with``one``row``per` (`kind`, `method`): `number``of``nodes`, `added``nodes`, cost,

maximal and mean relative order, structural controllability (observability) of the configuration and the node list.

## Examples using `nocad.placement.improve_configuration`

!

[Comparing the five placement methods](https://complexsystemsintelligence.github.io/nocad/auto_examples/06_placement/plot_04_method_comparison.html)

Comparing the five placement methods
