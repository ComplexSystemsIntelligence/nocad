> Degree assortativity of a directed network (Pearson correlation over the edges). Degree of the start node and degree of the end node of every edge, as in MATLAB pearsonDir (types 1–4).

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.pearson_dir.html

# nocad.measures.pearson_dir

nocad.measures.pearson_dir(*adj*, *kind='out-in'*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/measures/network.html#pearson_dir)

Degree assortativity of a directed network (Pearson correlation over the edges).

Parameters:

**kind**{“in-in”, “in-out”, “out-out”, “out-in”}

Degree of the start node and degree of the end node of every edge, as in MATLAB `pearsonDir` (types 1–4). Degrees include self-loops here, as in the MATLAB code.

Returns:

**r**[`float`](https://docs.python.org/3/builtins/functions.html#float) (`nan``if``a`[`degree`](https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.measures.degree.html#nocad.measures.degree)[sequence](https://docs.python.org/3/glossary.html#term-sequence)`is``constant`)
