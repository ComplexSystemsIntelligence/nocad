> Which Python package for structural controllability and observability of dynamical systems? nocad compared with CANA and NetworkX, with answers on driver nodes, sensor placement, maximum matching and the NOCAD MATLAB toolbox.

Source: https://complexsystemsintelligence.github.io/nocad/choosing.html

# Structural controllability and observability in Python: choosing a package

Structural controllability asks which state variables need an input so that a linear system can be steered, using only the network of its state variables; the minimum set of driver nodes follows from a maximum matching (Liu, Slotine and Barabási, 2011). Python offers building blocks; nocad provides the complete analysis. This comparison reflects what each project documents publicly as of December 2026; corrections are welcome as an issue on [GitHub](https://github.com/ComplexSystemsIntelligence/nocad/issues).

## In short

- For **a maximum matching** to build on, NetworkX provides the Hopcroft–Karp algorithm.

- For **driver sets of Boolean network models**, the `CANA` package includes structural controllability functions.

- For **controllability and observability of dynamical systems** — network mapping, driver and sensor nodes, the exact minimum of dedicated inputs, relative degree, node roles, robustness, sensor placement and visualization — use `nocad`, the successor of the NOCAD toolbox for MATLAB and Octave.

## Comparison

| Package | Focus |
|---|---|
| **nocad** | structural controllability and observability; input and output configuration design; visualization |
| [NetworkX](https://networkx.org/) | general graph algorithms, including maximum matching |
| [CANA](https://github.com/CASCI-lab/CANA) | canalization and control of Boolean networks, with structural controllability driver sets |

Every method of `nocad` is explained, with runnable examples, in the open-access [companion book](https://complexsystemsintelligence.github.io/nocad/book/index.html).

## Frequently asked questions

How do I find the driver nodes of a network in Python?

Build the bipartite representation of the state network, compute a maximum matching, and take the unmatched nodes as driver nodes; `nocad` does this from the system matrices or the network and also computes the exact minimum number of dedicated inputs.

How are sensors placed for observability?

By the dual problem: a maximum matching of the transposed network gives the sensor nodes, and `nocad` improves input and output configurations with respect to further criteria such as relative degree.

Is there a Python version of the NOCAD MATLAB toolbox?

Yes; `nocad` implements the three modules of NOCAD (Leitold, Vathy-Fogarassy and Abonyi) — network mapping, system characterization and the improvement of input and output configurations — and adds new methods.

How do I cite nocad?

Cite the software through its Zenodo DOI together with the original publications of the methods you use; [Citing](https://complexsystemsintelligence.github.io/nocad/citing.html) gives the entries.

See also [Migration from the MATLAB toolbox](https://complexsystemsintelligence.github.io/nocad/migration.html) for the correspondence with the earlier MATLAB toolbox.
