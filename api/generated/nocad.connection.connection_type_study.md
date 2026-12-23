> Share of driver and sensor nodes when every edge is turned into each connection type. sensors, driver_share, sensor_share. The seven connection types

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.connection.connection_type_study.html

# nocad.connection.connection_type_study

nocad.connection.connection_type_study(*networks*, *method='path_finding'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/connection.html#connection_type_study)

Share of driver and sensor nodes when every edge is turned into each connection type.

Parameters:

**networks**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)`mapping``a``name``to``a``network`

Returns:

**table**`DataFrame``with``one``row``per` (`network`, [`type`](https://docs.python.org/3/builtins/functions.html#type)): `n_states`, `drivers`,

`sensors`, `driver_share`, `sensor_share`.

## Examples using `nocad.connection.connection_type_study`

!

[The seven connection types](https://complexsystemsintelligence.github.io/nocad/auto_examples/04_connection_types/plot_01_connection_types.html)

The seven connection types
