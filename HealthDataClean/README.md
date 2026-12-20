# HealthDataClean

An open-source Python toolkit for checking, cleaning, and validating healthcare and biomedical research datasets.

> **Early-stage project:** This is a starter toolkit for general data-quality checks. It is not a clinical decision system, and it does not establish that a dataset is medically valid or suitable for clinical use.

## Features

- Find exact duplicate rows
- Summarize missing values by column
- Validate required columns
- Check values against configurable allowed categories
- Flag values outside user-defined numeric ranges
- Export a concise data-quality report
- Keep source data unchanged unless you explicitly choose to create a cleaned copy

## Installation

Requires Python 3.9 or newer.

```bash
pip install -r requirements.txt
```

## Quick start

```python
import pandas as pd
from healthdataclean import quality_report, validate_required_columns

data = pd.read_csv("examples/sample_health_data.csv")

report = quality_report(data)
print(report)

issues = validate_required_columns(data, ["record_id", "age", "sex"])
print(issues)
```

## Example checks

```python
from healthdataclean import (
    find_duplicate_rows,
    missing_values_summary,
    validate_categories,
    validate_numeric_range,
)

duplicates = find_duplicate_rows(data)
missing = missing_values_summary(data)
category_issues = validate_categories(data, "sex", ["Female", "Male", "Unknown"])
age_issues = validate_numeric_range(data, "age", minimum=0, maximum=120)
```

Functions return results for review; they do not silently overwrite your dataset.

## Privacy and responsible use

- Use synthetic or properly de-identified data in examples, tests, and public issues.
- Do not upload patient-identifiable or confidential data to this repository.
- This package performs basic data-quality checks only. Users are responsible for defining appropriate rules and reviewing flagged records.

## Contributing

Contributions are welcome. Please:
1. Open an issue describing the proposed change.
2. Keep changes focused and add tests.
3. Run `pytest` before submitting a pull request.
4. Never include real patient data in tests or examples.

## License

MIT. See [LICENSE](LICENSE).
