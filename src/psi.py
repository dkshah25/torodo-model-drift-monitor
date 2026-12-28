"""Population Stability Index (PSI) with reference-based binning and NaN handling."""
from __future__ import annotations

import numpy as np


def psi(reference, current, bins: int = 10, eps: float = 1e-6) -> float:
    """Compute Population Stability Index of `current` against `reference`.

    - Drops NaN/inf values safely.
    - Uses quantile bin edges computed on `reference` with (-inf, +inf) outer bounds.
    - Smooths zero-count bins with `eps` for numerical stability.
    """
    ref = np.asarray(reference, dtype=float)
    cur = np.asarray(current, dtype=float)
    ref = ref[np.isfinite(ref)]
    cur = cur[np.isfinite(cur)]
    if len(ref) == 0 or len(cur) == 0:
        return float("nan")

    quantiles = np.linspace(0, 1, bins + 1)
    edges = np.quantile(ref, quantiles)
    edges = np.unique(edges)
    if len(edges) < 2:
        return 0.0
    edges[0] = -np.inf
    edges[-1] = np.inf

    ref_counts, _ = np.histogram(ref, bins=edges)
    cur_counts, _ = np.histogram(cur, bins=edges)

    ref_share = np.clip(ref_counts / len(ref), eps, None)
    cur_share = np.clip(cur_counts / len(cur), eps, None)
    ref_share = ref_share / ref_share.sum()
    cur_share = cur_share / cur_share.sum()

    return float(np.sum((cur_share - ref_share) * np.log(cur_share / ref_share)))
