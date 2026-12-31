from pathlib import Path
from coolgrid.analytics import (
    load_rows, peak_month, cooling_ratio, annual_total, cooling_index,
)

DATA = Path(__file__).parent / "data" / "kuwait_villa_consumption.csv"


def test_load_rows():
    rows = load_rows(DATA)
    assert len(rows) == 12


def test_peak_month_is_june():
    rows = load_rows(DATA)
    p = peak_month(rows)
    assert p["month"] == "June"
    assert int(p["avg_monthly_kwh"]) == 15019


def test_cooling_ratio():
    rows = load_rows(DATA)
    assert cooling_ratio(rows) == 4.42


def test_annual_total():
    rows = load_rows(DATA)
    assert annual_total(rows) == 3398+3738+5415+9017+13927+15019+6612+12806+4772+3401


def test_cooling_index_peak_above_100():
    rows = load_rows(DATA)
    idx = {r["month"]: r["index"] for r in cooling_index(rows)}
    assert idx["June"] > 100
    assert idx["January"] < 100
