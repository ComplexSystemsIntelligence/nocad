> Two source cycles competing for the same unmatched node. Cycle {x_1,x_2} points to x_5 and x_6, cycle {x_3,x_4} only to x_5. Greedy path finding may open both cycles towards x_5; the exact minimum uses two dedicated inputs.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.datasets.make_competing_cycles.html

# nocad.datasets.make_competing_cycles

nocad.datasets.make_competing_cycles()[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/datasets.html#make_competing_cycles)

Two source cycles competing for the same unmatched node.

Cycle $\{x_1,x_2\}$ points to $x_5$ and $x_6$, cycle $\{x_3,x_4\}$ only to $x_5$. Greedy path finding may open both cycles towards $x_5$; the exact minimum uses two dedicated inputs.

## Examples using `nocad.datasets.make_competing_cycles`

!

[Source components: signal sharing, path finding and the exact minimum](https://complexsystemsintelligence.github.io/nocad/auto_examples/01_basics/plot_03_path_finding_signal_sharing.html)

Source components: signal sharing, path finding and the exact minimum
