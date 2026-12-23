"""
Heat maps of node and edge dynamics
===================================

How quickly do the driver and sensor nodes disappear as self-influence and
interactions are added? :func:`nocad.dynamics_heatmap` adds a share of the missing
self-loops and of the missing reverse edges at random, repeats this for every point of
a grid and records the mean numbers of driver and sensor nodes (MATLAB ``heatmaps``).
The C. elegans frontal network and the dolphin social network reproduce the pattern
of the NOCAD study: the counts fall in both directions, much faster along the
interaction axis, because a reverse edge gives every source node a parent.
"""

# %%
# C. elegans, 131 frontal neurons
# -------------------------------
import matplotlib.pyplot as plt

import nocad
from nocad.datasets import load_network
from nocad.viz import plot_dynamics_heatmap

# [snippet:heatmap]
net = load_network("celegans131")
result = nocad.dynamics_heatmap(net.adj, levels=11, n_repeats=3, method="minimum", random_state=0)
axes = plot_dynamics_heatmap(result, title="C. elegans frontal network (131 neurons)")
# [/snippet:heatmap]

# %%
# Parameter study: a network without dynamics
# -------------------------------------------
# The dolphin network is stored, as in the NOCAD study, with one direction per tie and
# without self-loops: a network without system dynamics. Interactions alone already
# bring the counts close to one input and one output.
dolph = nocad.dynamics_heatmap(load_network("dolphins").adj, levels=11, n_repeats=3, method="minimum",
                               random_state=0)
plot_dynamics_heatmap(dolph, title="dolphin social network (62 nodes)")
plt.show()

# %%
# **Take-away.** Each self-loop and each interaction can only reduce the number of
# driver and sensor nodes; with both dynamics everywhere, one input and one output per
# connected component remain.
