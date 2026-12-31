"""Network benchmark analytics for Bahrain MNO 5G/4G speeds.

Source: MedUX Connectivity Observatory, Bahrain May 2025
(https://observatory.medux.com/asia/bahrain/bh-may-2025). Average download/upload
speeds per MNO, 79,920 samples (4G) and 4,815 samples (5G).
"""
from __future__ import annotations
import csv
from pathlib import Path


def load_rows(path: str | Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rank_5g(rows: list[dict]) -> list[dict]:
    fives = [r for r in rows if r["tech"] == "5G"]
    return sorted(fives, key=lambda r: float(r["download_mbps"]), reverse=True)


def top_operator(rows: list[dict]) -> str:
    return rank_5g(rows)[0]["operator"]


def speed_gap_pct(rows: list[dict]) -> float:
    r = rank_5g(rows)
    top = float(r[0]["download_mbps"])
    second = float(r[1]["download_mbps"])
    return round((top - second) / second * 100, 1)


def avg_4g(rows: list[dict]) -> float:
    fours = [float(r["download_mbps"]) for r in rows if r["tech"] == "4G"]
    return round(sum(fours) / len(fours), 2)
