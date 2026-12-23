> Control profile (eta_s,eta_e,eta_i) of a network (Ruths and Ruths 2014). where N_t is the number of sink nodes and N_D=max(N-|M^ast|,1) the minimum number of driver nodes.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.profiles.control_profile.html

# nocad.profiles.control_profile

nocad.profiles.control_profile(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/profiles.html#control_profile)

Control profile $(\eta_s,\eta_e,\eta_i)$ of a network (Ruths and Ruths 2014).

$$
N_s=\#\text{sources},\quad N_e=\max(0,N_t-N_s),\quad N_i=N_D-N_s-N_e,\quad
\eta_\ast=N_\ast/N_D,
$$

where $N_t$ is the number of sink nodes and $N_D=\max(N-|\mathcal{M}^\ast|,1)$ the minimum number of driver nodes.

Returns:

**profile**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)`with``keys``eta_s`, `eta_e`, `eta_i`, `n_s`, `n_e`, `n_i`, `n_d`.

References

[1]

J. Ruths, D. Ruths, “Control profiles of complex networks”, Science 343 (2014) 1373–1376.

Examples

```
>>> p = control_profile([[0, 1, 1], [0, 0, 0], [0, 0, 0]])
>>> p["n_d"], p["eta_s"], p["eta_e"]
(2, 0.5, 0.5)

```
