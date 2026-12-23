> Agreement of the distances of two nodes to their common states (MATLAB simWeighting). with zero entries meaning “not in the set”.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.sim_weighting.html

# nocad.measures.sim_weighting

nocad.measures.sim_weighting(*dist1*, *dist2*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/similarity.html#sim_weighting)

Agreement of the distances of two nodes to their common states (MATLAB `simWeighting`).

$$
w=1-\frac{\sum_{i\in X\cap Y}|d_{i1}-d_{i2}|}{|X\cap Y|\,\max(d)}
$$

with zero entries meaning “not in the set”.
