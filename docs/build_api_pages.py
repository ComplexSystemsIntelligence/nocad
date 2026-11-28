"""Generate docs/api/*.rst (autosummary stubs) from the public API of every module."""

from __future__ import annotations

import importlib
import inspect
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent / "api"
ROOT.mkdir(exist_ok=True)

SECTIONS = [
    ("nocad.design", "Input and output design",
     "Maximum matching corrected by path finding or signal sharing, the exact minimum of dedicated inputs, "
     "state-space matrices and the InputOutputDesign estimator."),
    ("nocad.matching", "Matchings, node roles and edge classes",
     "Maximum matching of a directed network and what all maximum matchings share."),
    ("nocad.components", "Strongly connected components", "SCCs, the condensation, source and sink components."),
    ("nocad.structural", "Controllability and observability tests",
     "Lin's structural test, Kalman and PBH tests, generic controllable subspace, control centrality."),
    ("nocad.profiles", "Driver types and control profiles", "Source nodes, external and internal dilations."),
    ("nocad.distances", "Distances and relative degree",
     "Geodesic distances, relative degree, control and observation depth and regions, placement cost."),
    ("nocad.connection", "Connection types", "Self-influence, interactions and the dynamics heat maps."),
    ("nocad.measures", "System characterisation", "Network, node and edge measures of NOCAD module 2."),
    ("nocad.placement", "Placement of additional inputs and outputs",
     "Set covering, centrality-based retrofit, mCLASA and GDFCMSA (NOCAD module 3)."),
    ("nocad.robustness", "Robustness", "Node- and edge-removal robustness of configurations."),
    ("nocad.annotation", "Role annotations",
     "Node and edge tables with the controllability and observability role of every element."),
    ("nocad.io", "Import and export",
     "NetworkX, igraph, pandas, state-space and python-control conversions; GraphML, GEXF, GML, Cytoscape, "
     "DOT, Pajek, CSV, Excel, MATLAB and NumPy files."),
    ("nocad.viz", "Visualization", "Layout algorithms and views of controllability and observability."),
    ("nocad.plotting", "Plotting primitives", "Network drawing, role colors and layouts."),
    ("nocad.datasets", "Data sets", "Bundled benchmark networks and generators."),
]


def kind(obj):
    if inspect.isclass(obj):
        return "class"
    if callable(obj):
        return "function"
    return "data"


def main():
    index = ["API reference", "=" * 13, "",
             "The public API of ``nocad`` by module. Functions that take a network take its adjacency "
             "matrix ``adj`` (rows are start nodes); functions that take a system take the state matrix "
             "``A`` (its transpose). The notation is the one of the :doc:`book <../book>`.", "",
             ".. toctree::", "   :maxdepth: 1", ""]
    for modname, title, blurb in SECTIONS:
        mod = importlib.import_module(modname)
        names = list(getattr(mod, "__all__", []))
        classes = [n for n in names if kind(getattr(mod, n)) == "class"]
        funcs = [n for n in names if kind(getattr(mod, n)) == "function"]
        data = [n for n in names if kind(getattr(mod, n)) == "data"]
        slug = modname.split(".")[-1]
        lines = [f"{title}", "=" * len(title), "", f".. currentmodule:: {modname}", "",
                 f".. automodule:: {modname}", "   :no-members:", "", blurb, ""]
        for heading, items, tmpl in [("Classes", classes, "autosummary/class.rst"),
                                     ("Functions", funcs, "autosummary/function.rst"), ("Constants", data, None)]:
            if not items:
                continue
            lines += [heading, "-" * len(heading), "", ".. autosummary::", "   :toctree: generated/"]
            if tmpl:
                lines.append(f"   :template: {tmpl}")
            lines.append("")
            lines += [f"   {n}" for n in items]
            lines.append("")
        (ROOT / f"{slug}.rst").write_text("\n".join(lines))
        index.append(f"   {slug}")
    (ROOT / "index.rst").write_text("\n".join(index) + "\n")
    print("api pages written")


if __name__ == "__main__":
    main()
