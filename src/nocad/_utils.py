# SPDX-License-Identifier: MIT
# Copyright (c) 2026 János Abonyi, Dániel Leitold, Ágnes Vathy-Fogarassy
"""Small helpers shared by all modules (random state, Bunch, parameter handling)."""

from __future__ import annotations

import inspect
import numbers

import numpy as np

__all__ = ["Bunch", "check_random_state", "BaseEstimator", "as_index_array"]


class Bunch(dict):
    """Dictionary with attribute access (as :class:`sklearn.utils.Bunch`).

    Examples
    --------
    >>> b = Bunch(name="tank", n_states=3)
    >>> b.name, b["n_states"]
    ('tank', 3)
    """

    def __init__(self, **kwargs):
        super().__init__(kwargs)

    def __getattr__(self, key):
        try:
            return self[key]
        except KeyError as exc:  # pragma: no cover - mirrors sklearn
            raise AttributeError(key) from exc

    def __setattr__(self, key, value):
        self[key] = value

    def __dir__(self):
        return list(self.keys())


def check_random_state(seed) -> np.random.Generator:
    """Turn ``seed`` into a :class:`numpy.random.Generator`.

    Parameters
    ----------
    seed : None, int, numpy.random.Generator or numpy.random.RandomState
        ``None`` gives a fresh generator; an ``int`` a seeded one; a generator is
        returned unchanged; a legacy ``RandomState`` is wrapped.

    Examples
    --------
    >>> rng = check_random_state(0)
    >>> int(rng.integers(10))
    8
    """
    if seed is None:
        return np.random.default_rng()
    if isinstance(seed, np.random.Generator):
        return seed
    if isinstance(seed, numbers.Integral):
        return np.random.default_rng(int(seed))
    if isinstance(seed, np.random.RandomState):
        return np.random.default_rng(seed.randint(0, 2**31 - 1))
    raise ValueError(f"{seed!r} cannot be used to seed a numpy.random.Generator")


def as_index_array(nodes, n: int | None = None) -> np.ndarray:
    """Convert a node selection (indices or boolean mask) to a sorted int array."""
    if nodes is None:
        return np.zeros(0, dtype=int)
    arr = np.asarray(nodes)
    if arr.dtype == bool:
        if n is not None and arr.size != n:
            raise ValueError("boolean node mask has the wrong length")
        return np.flatnonzero(arr)
    arr = np.unique(arr.astype(int).ravel())
    if n is not None and arr.size and (arr.min() < 0 or arr.max() >= n):
        raise ValueError("node index out of range")
    return arr


class BaseEstimator:
    """Minimal scikit-learn style base class: ``get_params``, ``set_params``, ``repr``."""

    @classmethod
    def _param_names(cls):
        sig = inspect.signature(cls.__init__)
        return [p.name for p in sig.parameters.values() if p.name != "self" and p.kind != p.VAR_KEYWORD]

    def get_params(self, deep: bool = True) -> dict:
        return {name: getattr(self, name) for name in self._param_names()}

    def set_params(self, **params):
        valid = set(self._param_names())
        for key, value in params.items():
            if key not in valid:
                raise ValueError(f"invalid parameter {key!r} for {type(self).__name__}")
            setattr(self, key, value)
        return self

    def __repr__(self) -> str:
        defaults = {
            p.name: p.default
            for p in inspect.signature(type(self).__init__).parameters.values()
            if p.name != "self"
        }
        changed = []
        for name, value in self.get_params().items():
            default = defaults.get(name, inspect.Parameter.empty)
            same = default is value
            if not same:
                try:
                    same = bool(default == value)
                except Exception:  # noqa: BLE001 - arrays etc.
                    same = False
            if not same:
                changed.append(f"{name}={value!r}")
        return f"{type(self).__name__}({', '.join(changed)})"

    def _check_fitted(self, attr: str):
        if not hasattr(self, attr):
            raise RuntimeError(f"{type(self).__name__} is not fitted yet; call fit() first")
