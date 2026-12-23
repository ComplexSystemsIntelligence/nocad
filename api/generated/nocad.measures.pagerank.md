> PageRank in percent, as in MATLAB pageRank. Solves (D-alphaW^mathsf T)z=1, p=Dz with D_ii=max(d^out_i,1) and returns 100,p/Σ_i p_i.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.pagerank.html

# nocad.measures.pagerank

nocad.measures.pagerank(*adj*, *alpha=0.85*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/network.html#pagerank)

PageRank in percent, as in MATLAB `pageRank`.

Solves $(\mathbf{D}-\alpha\mathbf{W}^{\mathsf T})\mathbf{z}=\mathbf{1}$, $\mathbf{p}=\mathbf{D}\mathbf{z}$ with $D_{ii}=\max(d^{out}_i,1)$ and returns $100\,\mathbf{p}/\sum_i p_i$.
