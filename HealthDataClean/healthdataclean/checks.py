"""Data-quality checks. These functions flag issues and do not mutate input data."""

from __future__ import annotations

from typing import Iterable, Any
import pandas as pd


def find_duplicate_rows(data: pd.DataFrame) -> pd.DataFrame:
    """Return rows that are exact duplicates of an earlier row."""
    return data.loc[data.duplicated(keep="first")].copy()


def missing_values_summary(data: pd.DataFrame) -> pd.DataFrame:
    """Return missing count and percentage for each column."""
    counts = data.isna().sum()
    total = len(data)
    percentages = (counts / total * 100).round(2) if total else counts.astype(float)
    return pd.DataFrame({
        "missing_count": counts,
        "missing_percent": percentages,
    })


def validate_required_columns(
    data: pd.DataFrame, required_columns: Iterable[str]
) -> list[str]:
    """Return names of required columns that are absent from the dataset."""
    return [column for column in required_columns if column not in data.columns]


def validate_categories(
    data: pd.DataFrame, column: str, allowed_values: Iterable[Any]
) -> pd.DataFrame:
    """Return rows with non-missing values outside the allowed category list."""
    if column not in data.columns:
        raise KeyError(f"Column not found: {column}")
    allowed = set(allowed_values)
    mask = data[column].notna() & ~data[column].isin(allowed)
    result = data.loc[mask].copy()
    result["__issue"] = f"Unexpected category in '{column}'"
    return result


def validate_numeric_range(
    data: pd.DataFrame, column: str, minimum: float, maximum: float
) -> pd.DataFrame:
    """Return numeric values outside a user-defined inclusive range.

    Non-numeric, non-missing values are also flagged. Missing values are handled
    separately by missing_values_summary().
    """
    if column not in data.columns:
        raise KeyError(f"Column not found: {column}")
    numeric = pd.to_numeric(data[column], errors="coerce")
    non_numeric = data[column].notna() & numeric.isna()
    out_of_range = numeric.notna() & ((numeric < minimum) | (numeric > maximum))
    result = data.loc[non_numeric | out_of_range].copy()
    result["__issue"] = f"Expected numeric value from {minimum} to {maximum} in '{column}'"
    return result


def quality_report(data: pd.DataFrame) -> dict[str, Any]:
    """Return a compact summary of common data-quality indicators."""
    return {
        "row_count": int(len(data)),
        "column_count": int(len(data.columns)),
        "duplicate_row_count": int(data.duplicated().sum()),
        "columns_with_missing_values": int((data.isna().sum() > 0).sum()),
        "total_missing_cells": int(data.isna().sum().sum()),
    }
