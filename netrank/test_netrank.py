from pathlib import Path
from netrank.analytics import (
    load_rows, rank_5g, top_operator, speed_gap_pct, avg_4g,
)

DATA = Path(__file__).parent / "data" / "bahrain_operator_speeds.csv"


def test_load_rows():
    rows = load_rows(DATA)
    assert len(rows) == 6


def test_top_5g_operator_is_stc():
    rows = load_rows(DATA)
    assert top_operator(rows) == "stc"


def test_top_5g_speed():
    rows = load_rows(DATA)
    r = rank_5g(rows)
    assert float(r[0]["download_mbps"]) == 325.14


def test_speed_gap_pct():
    rows = load_rows(DATA)
    assert speed_gap_pct(rows) == 32.4


def test_avg_4g():
    rows = load_rows(DATA)
    assert avg_4g(rows) == 75.56
