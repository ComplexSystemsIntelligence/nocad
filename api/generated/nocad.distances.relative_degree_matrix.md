> Relative degrees r_kl between every sensor (row) and driver (column). Return ell_d_l s_k+1 (the classical relative degree); with False the network distance ell_d_l s_k (the relative order of the NOCAD papers).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.relative_degree_matrix.html

# nocad.distances.relative_degree_matrix

nocad.distances.relative_degree_matrix(*adj*, *drivers*, *sensors*, *classical=True*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/distances.html#relative_degree_matrix)

Relative degrees $r_{kl}$ between every sensor (row) and driver (column).

Parameters:

**classical**[bool](https://docs.python.org/3/builtins/stdtypes.html#bltin-boolean-values), default=True

Return $\ell_{d_l s_k}+1$ (the classical relative degree); with `False` the network distance $\ell_{d_l s_k}$ (the relative order of the NOCAD papers). `inf` where the sensor cannot be reached from the driver.
