> Distance ρ^O_i of every state to the nearest sensor node (inf if it cannot reach one).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.distances.observation_depth.html

# nocad.distances.observation_depth

nocad.distances.observation_depth(*adj*, *sensors*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/distances.html#observation_depth)

Distance $\rho^O_i$ of every state to the nearest sensor node (`inf` if it cannot reach one).

Examples

```
>>> observation_depth([[0, 1, 0], [0, 0, 1], [0, 0, 0]], [2])
array([2., 1., 0.])

```
