import pandas as pd
import pytest

from healthdataclean import (
    find_duplicate_rows,
    missing_values_summary,
    quality_report,
    validate_categories,
    validate_numeric_range,
    validate_required_columns,
)


@pytest.fixture
def sample():
    return pd.DataFrame({
        "record_id": ["A1", "A2", "A2"],
        "age": [25, 150, 150],
        "sex": ["Female", "Other", "Other"],
        "lab_value": [1.2, None, None],
    })


def test_duplicate_rows(sample):
    assert len(find_duplicate_rows(sample)) == 1


def test_missing_summary(sample):
    summary = missing_values_summary(sample)
    assert summary.loc["lab_value", "missing_count"] == 2
    assert summary.loc["lab_value", "missing_percent"] == pytest.approx(66.67, abs=0.01)


def test_required_columns(sample):
    assert validate_required_columns(sample, ["record_id", "site"]) == ["site"]


def test_category_validation(sample):
    flagged = validate_categories(sample, "sex", ["Female", "Male", "Unknown"])
    assert len(flagged) == 2


def test_numeric_range_validation(sample):
    flagged = validate_numeric_range(sample, "age", 0, 120)
    assert len(flagged) == 2


def test_quality_report(sample):
    report = quality_report(sample)
    assert report["row_count"] == 3
    assert report["column_count"] == 4
    assert report["duplicate_row_count"] == 1
    assert report["total_missing_cells"] == 2
