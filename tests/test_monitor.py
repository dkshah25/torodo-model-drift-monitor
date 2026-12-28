"""Automated tests for PSI and production drift monitor."""
from pathlib import Path
import numpy as np
import pandas as pd
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from psi import psi
from monitor import level, run_monitor


def test_same_distribution_with_a_few_blanks_gives_small_psi():
    rng = np.random.default_rng(1)
    reference = rng.lognormal(-1.2, 0.2, 3000)
    current = rng.lognormal(-1.2, 0.2, 500)
    current[::50] = np.nan
    value = psi(reference, current)
    assert np.isfinite(value)
    assert value < 0.10


def test_doubled_amplitude_is_a_finite_alert():
    rng = np.random.default_rng(2)
    reference = rng.lognormal(-1.2, 0.2, 3000)
    current = 2 * rng.lognormal(-1.2, 0.2, 500)
    value = psi(reference, current)
    assert np.isfinite(value)
    assert value > 0.25


def test_level_thresholds():
    assert level(0.05) == "OK"
    assert level(0.15) == "watch"
    assert level(0.30) == "alarm"


def test_zero_variance_reference_is_finite():
    ref = np.ones(100)
    cur = np.ones(50)
    assert np.isfinite(psi(ref, cur))


def test_monitor_week13_outputs(tmp_path):
    out_md = tmp_path / "w13.md"
    out_csv = tmp_path / "w13.csv"
    rc = run_monitor(
        ROOT / "data" / "reference_window.csv",
        ROOT / "data" / "incoming_week13.csv",
        out_md,
        out_csv,
        ROOT / "data" / "loom_register.csv",
    )
    assert rc == 0
    assert out_md.exists() and out_csv.exists()
    df = pd.read_csv(out_csv)
    assert set(df["hall"].unique()) == {"A", "B", "C"}
