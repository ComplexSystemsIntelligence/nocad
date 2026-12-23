> Grassroot set covering (MATLAB setCover): nodes whose r_max-step reach covers the network. Structural controllability is not guaranteed.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.placement.set_cover.html

# nocad.placement.set_cover

nocad.placement.set_cover(*adj*, *r_max*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/placement/heuristics.html#set_cover)

Grassroot set covering (MATLAB `setCover`): nodes whose $r_{\max}$-step reach covers the network. Structural controllability is not guaranteed.

Examples

```
>>> set_cover([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]], 1)
array([0, 2])

```
