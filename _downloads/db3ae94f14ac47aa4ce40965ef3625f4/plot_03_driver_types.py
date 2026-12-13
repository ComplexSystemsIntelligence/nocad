"""
Driver and sensor types of a design
===================================

The MATLAB toolbox classifies every driver node of a design as a *source* (no incoming
edge), *external* (no outgoing edge), *internal* (it belongs to an internal dilation:
a set of parents with more children than parents) or *inaccessible* (none of these:
it is there for accessibility only);
sensor nodes are classified on the reversed network. The classification explains a
design node by node, while the control profile summarizes a whole network.
"""

# %%
# Types on the NOCAD example and a random network
# -----------------------------------------------
import matplotlib.pyplot as plt
import numpy as np

import nocad
from nocad.datasets import load_nocad_example, make_random_network

for name, adj in (("NOCAD example", load_nocad_example().adj),
                  ("random network", make_random_network(60, 1.5, random_state=0).adj)):
    # [snippet:types]
    A, B, C, D = nocad.generate_matrices(adj)
    dt = nocad.driver_types(A, B)
    st = nocad.sensor_types(A, C)
    # [/snippet:types]
    print(name, {k: (np.flatnonzero(v) + 1).tolist() for k, v in dt.items()})

# %%
# Parameter study: types against density
# --------------------------------------
# Counts of the four driver types of path-finding designs on Erdős--Rényi networks
# (N = 200; an isolated node is both a source and an external driver). Source drivers
# dominate at every density; external drivers matter only in very sparse networks, and
# internal dilations peak around mean degree 1.5. No driver of the inaccessible type
# appears: source components that are cycles, where path finding places such drivers,
# are rare in Erdős--Rényi networks. The total falls with the density.
degrees = np.linspace(0.5, 5, 10)
counts = {k: [] for k in nocad.profiles.DRIVER_TYPES}
for k in degrees:
    tot = {t: 0 for t in counts}
    for s in range(3):
        A, B, C, D = nocad.generate_matrices(make_random_network(200, k, random_state=s).adj)
        for t, v in nocad.driver_types(A, B).items():
            tot[t] += v.sum() / 3
    for t in counts:
        counts[t].append(tot[t] / 200)
fig, ax = plt.subplots(figsize=(5.2, 3.4))
ax.stackplot(degrees, *counts.values(), labels=list(counts), colors=nocad.plotting.PALETTE[:4], alpha=0.85)
ax.set_xlabel(r"mean degree $\langle k\rangle$")
ax.set_ylabel("driver nodes / N")
ax.set_title("driver types of path-finding designs (N = 200)", fontsize=10)
ax.legend(frameon=False, fontsize=8)
ax.set_xlim(degrees[0], degrees[-1])
fig.tight_layout()

# %%
# **Take-away.** Source drivers cannot be avoided, external and internal ones can be
# traded for more connections; the type of each driver node shows which structural
# change would save an input.
