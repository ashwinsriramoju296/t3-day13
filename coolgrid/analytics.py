"""Cooling-load analytics for Kuwait villa electricity consumption.

Source: MDPI Sustainability 2025, "Energy Subsidies and Potential Reforms in the
Gulf Region: Investigating Villa Residents' Electricity Consumption ... in Kuwait"
(https://www.mdpi.com/2071-1050/17/10/4578). Average monthly electricity
consumption of Kuwait villas, 2018-2023 (kWh).
"""
from __future__ import annotations
import csv
from pathlib import Path


def load_rows(path: str | Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r["month"].strip()]


def peak_month(rows: list[dict]) -> dict:
    return max(rows, key=lambda r: int(r["avg_monthly_kwh"]))


def cooling_ratio(rows: list[dict]) -> float:
    vals = [int(r["avg_monthly_kwh"]) for r in rows if int(r["avg_monthly_kwh"]) > 0]
    peak = max(vals)
    baseline = min(vals)
    return round(peak / baseline, 2)


def annual_total(rows: list[dict]) -> int:
    return sum(int(r["avg_monthly_kwh"]) for r in rows)


def cooling_index(rows: list[dict]) -> list[dict]:
    total = annual_total(rows)
    avg = total / len([r for r in rows if int(r["avg_monthly_kwh"]) > 0])
    out = []
    for r in rows:
        v = int(r["avg_monthly_kwh"])
        idx = round((v / avg) * 100, 1) if v > 0 and avg else 0.0
        out.append({"month": r["month"], "kwh": v, "index": idx})
    return out
