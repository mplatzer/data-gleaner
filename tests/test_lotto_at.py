"""Regression test: rebuilding from the archived files must reproduce the committed history."""
import importlib.util
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("lotto_at", ROOT / "lotto-at" / "lotto-at.py")
lotto_at = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lotto_at)

LAST_ARCHIVED_YEAR = 2025


def fetch_archived(year: int) -> pd.DataFrame:
    path = lotto_at.ORIG_DIR / f"NN_W2D_STAT_Lotto_{year}.csv.gz"
    if not path.exists():
        raise lotto_at.YearNotPublished(year)
    return pd.read_csv(path, encoding="latin-1", sep=";", dtype="str")


@pytest.fixture(scope="module")
def rebuilt(tmp_path_factory):
    out = tmp_path_factory.mktemp("out") / "lotto-history.csv"
    lotto_at.generate(out, fetch=fetch_archived, end_year=LAST_ARCHIVED_YEAR)
    return pd.read_csv(out, dtype=str)


def test_matches_committed_history(rebuilt):
    committed = pd.read_csv(lotto_at.DEFAULT_OUTPUT, dtype=str)
    # The archived 2025 file is a snapshot from September 2025, so compare up to its last draw.
    committed = committed[committed["Datum"] <= rebuilt["Datum"].max()].reset_index(drop=True)
    pd.testing.assert_frame_equal(rebuilt, committed)


def test_sanity(rebuilt):
    assert rebuilt["Datum"].is_unique
    assert rebuilt["Datum"].is_monotonic_decreasing
    numbers = rebuilt[[f"Zahl {i}" for i in range(1, 7)]].astype(int)
    assert numbers.min().min() >= 1 and numbers.max().max() <= 45
    assert (numbers.diff(axis=1).iloc[:, 1:] > 0).all().all(), "numbers must be sorted and distinct"


def test_unpublished_current_year_is_skipped(tmp_path):
    out = tmp_path / "lotto-history.csv"
    lotto_at.generate(out, fetch=fetch_archived, end_year=LAST_ARCHIVED_YEAR + 1)
    assert pd.read_csv(out)["Datum"].max() <= f"{LAST_ARCHIVED_YEAR}-12-31"
