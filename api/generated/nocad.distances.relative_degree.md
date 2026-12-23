> Relative degree (order) of a configuration (MATLAB degreeRel). r=max_kmin_l ell_d_l s_k: every sensor is assigned to its closest driver and the worst sensor decides.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.relative_degree.html

# nocad.distances.relative_degree

nocad.distances.relative_degree(*adj*, *drivers*, *sensors*, *classical=False*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/distances.html#relative_degree)

Relative degree (order) of a configuration (MATLAB `degreeRel`).

$r=\max_k\min_l \ell_{d_l s_k}$: every sensor is assigned to its closest driver and the worst sensor decides. Sensors that no driver reaches are ignored, as in the MATLAB toolbox. With `classical=True` one is added.

Examples

```
>>> relative_degree([[0, 1, 0], [0, 0, 1], [0, 0, 0]], drivers=[0], sensors=[2])
2.0

```
