"""Convert the benchmark networks of the MATLAB NOCAD toolbox to one compressed npz file.

Usage: python tools/convert_matlab_networks.py <path to the MATLAB NOCAD folder>

Writes src/nocad/data/networks.npz with, for every network ``name``, the arrays
``name__row``, ``name__col`` (edge list of the adjacency matrix, int32) and
``name__n`` (number of nodes); for the 131-neuron C. elegans network also
``celegans131__positions`` and ``celegans131__labels``.
"""

import pathlib
import sys

import numpy as np
import scipy.io as sio
import scipy.sparse as sp

SETS = {
    "set_I_bench_dyn": ["celegans", "ecoli", "mac71", "mac95", "s208", "s420", "s838", "yeast"],
    "set_II_bench_oth": ["dolphins", "freeman2", "grass", "ythan"],
    "set_III_dynamical": [
        "beam",
        "build",
        "CDplayer",
        "eady",
        "fom",
        "heatCont",
        "heatDisc",
        "iss",
        "MNA_1",
        "MNA_2",
        "MNA_3",
        "MNA_4",
        "MNA_5",
        "orrSom",
        "pde",
        "peec",
        "random",
        "tline",
    ],
}


def matrix(path):
    d = sio.loadmat(path, spmatrix=False)
    vals = [v for k, v in d.items() if not k.startswith("__")]
    return sp.coo_array(vals[0])


def main(root):
    root = pathlib.Path(root)
    out = {}
    for folder, names in SETS.items():
        for name in names:
            M = matrix(root / "networks" / folder / f"{name}.mat")
            M.sum_duplicates()
            keep = M.data != 0
            key = name.lower()
            out[f"{key}__row"] = M.row[keep].astype(np.int32)
            out[f"{key}__col"] = M.col[keep].astype(np.int32)
            out[f"{key}__n"] = np.int32(M.shape[0])
    d = sio.loadmat(root / "celegans131.mat")
    M = sp.coo_array(d["celegans131matrix"])
    out["celegans131__row"] = M.row.astype(np.int32)
    out["celegans131__col"] = M.col.astype(np.int32)
    out["celegans131__n"] = np.int32(M.shape[0])
    out["celegans131__positions"] = np.asarray(d["celegans131positions"], dtype=float)
    out["celegans131__labels"] = np.array(
        [str(x[0][0]) if np.size(x[0]) else "" for x in d["celegans131labels"]]
    )
    target = pathlib.Path(__file__).resolve().parents[1] / "src" / "nocad" / "data" / "networks.npz"
    np.savez_compressed(target, **out)
    print(target, target.stat().st_size, "bytes")


if __name__ == "__main__":
    main(sys.argv[1])
