"""Yachting economy analytics for Monaco (IMSEE 2025).

Source: IMSEE, "Maritime economy & Yachting" 2025 focus
(https://imsee.mc/en/thematics/economy/indicators-per-sector/maritime-economy-yachting).
Maritime economy: 734 establishments, EUR 1.7 bn revenue, 3,316 jobs.
Yachting sub-sector: 475 establishments, EUR 659.7 M revenue, 1,495 jobs.
"""
from __future__ import annotations
import csv
from pathlib import Path


def load_rows(path: str | Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def share(rows: list[dict], metric: str) -> float:
    total = next(r for r in rows if r["sector"] == "Maritime total")
    yacht = next(r for r in rows if r["sector"] == "Yachting")
    t = float(total[metric])
    y = float(yacht[metric])
    return round(y / t * 100, 1)


def yachting_establishment_share(rows: list[dict]) -> float:
    return share(rows, "establishments")


def yachting_revenue_share(rows: list[dict]) -> float:
    return share(rows, "revenue_meur")


def yachting_job_share(rows: list[dict]) -> float:
    return share(rows, "jobs")
