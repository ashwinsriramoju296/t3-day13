from pathlib import Path
from yachtops.analytics import (
    load_rows, yachting_establishment_share, yachting_revenue_share,
    yachting_job_share,
)

DATA = Path(__file__).parent / "data" / "monaco_maritime_economy.csv"


def test_load_rows():
    rows = load_rows(DATA)
    assert len(rows) == 2


def test_establishment_share():
    rows = load_rows(DATA)
    assert yachting_establishment_share(rows) == 64.7


def test_revenue_share():
    rows = load_rows(DATA)
    assert yachting_revenue_share(rows) == 38.8


def test_job_share():
    rows = load_rows(DATA)
    assert yachting_job_share(rows) == 45.1
