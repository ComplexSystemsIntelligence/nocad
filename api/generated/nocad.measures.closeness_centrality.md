> Out-, in- and total closeness of every node (MATLAB closenessCentrality). with R^out_i the nodes reachable from x_i; in-closeness uses the nodes that reach x_i, and the total closeness is their sum.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.closeness_centrality.html

# nocad.measures.closeness_centrality

nocad.measures.closeness_centrality(*adj*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/network.html#closeness_centrality)

Out-, in- and total closeness of every node (MATLAB `closenessCentrality`).

$$
C^{out}_i=\frac{|R^{out}_i|}{N-1}\cdot\frac{|R^{out}_i|}{\sum_{j\in R^{out}_i}\ell_{ij}},
$$

with $R^{out}_i$ the nodes reachable from $x_i$; in-closeness uses the nodes that reach $x_i$, and the total closeness is their sum.
