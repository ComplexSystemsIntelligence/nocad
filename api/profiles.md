> Why is a node a driver (sensor) node? Driver types and control profiles. Ruths and Ruths (2014) explain the driver nodes of a network by three structures: source nodes (no incoming edge, they must be driven directly), external…

Source: https://complexsystemsintelligence.github.io/nocad/api/profiles.html

# Driver types and control profiles

Why is a node a driver (sensor) node? Driver types and control profiles.

Ruths and Ruths (2014) explain the driver nodes of a network by three structures: *source nodes* (no incoming edge, they must be driven directly), *external dilations* (a surplus of sink nodes over source nodes) and *internal dilations* (a branching inside the network, where one path must split into several). The *control profile*$(\eta_s,\eta_e,\eta_i)$ gives the share of each class among the driver nodes and places a network in a triangle; the *observation profile* is the same on the reversed network.

Source nodes, external and internal dilations.

## Functions

| [`driver_types`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.profiles.driver_types.html#nocad.profiles.driver_types)(A, B) | Type of every driver node (MATLAB `driverType`). |
|---|---|
| [`sensor_types`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.profiles.sensor_types.html#nocad.profiles.sensor_types)(A, C) | Type of every sensor node (MATLAB `sensorType`): driver types of the dual system. |
| [`control_profile`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.profiles.control_profile.html#nocad.profiles.control_profile)(adj) | Control profile $(\eta_s,\eta_e,\eta_i)$ of a network (Ruths and Ruths 2014). |
| [`observation_profile`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.profiles.observation_profile.html#nocad.profiles.observation_profile)(adj) | Observation profile: the control profile of the reversed network. |

## Constants

| [`DRIVER_TYPES`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.profiles.DRIVER_TYPES.html#nocad.profiles.DRIVER_TYPES) | Built-in immutable sequence. |
|---|---|
