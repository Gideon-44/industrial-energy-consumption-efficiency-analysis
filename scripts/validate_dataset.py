
from pathlib import Path
import sys

import numpy as np
import pandas as pd


# --------------------------------------------------
# 1. Define project paths and validation settings
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CSV_PATH = PROJECT_ROOT / "data" / "industrial_energy_dataset.csv"

DATE_COLUMN = "date"

NUMERIC_COLUMNS = [
    "milk_processed_litres",
    "electricity_kwh",
    "diesel_litres",
    "diesel_energy_input_kwh",
    "total_energy_input_kwh",
]

EXPECTED_DATES = pd.date_range(
    start="2024-01-01",
    periods=24,
    freq="MS",
)


# --------------------------------------------------
# 2. Main validation function
# --------------------------------------------------

def main():

    failures = []

    def report(label, passed, details=""):
        """Print a validation result and record failures."""

        status = "PASS" if passed else "FAIL"
        suffix = f" - {details}" if details else ""

        print(f"{status}: {label}{suffix}")

        if not passed:
            failures.append(label)

    print("=" * 60)
    print("INDUSTRIAL ENERGY DATASET VALIDATION")
    print("=" * 60)

    # --------------------------------------------------
    # 3. Load the dataset
    # --------------------------------------------------

    try:
        data = pd.read_csv(CSV_PATH)

        report(
            "CSV file loaded successfully",
            True,
            str(CSV_PATH),
        )

    except (OSError, UnicodeDecodeError, pd.errors.ParserError) as exc:

        report(
            "CSV file loaded successfully",
            False,
            str(exc),
        )

        print("\nValidation stopped because the dataset could not be loaded.")
        return 1

    # --------------------------------------------------
    # 4. Check required columns
    # --------------------------------------------------

    required_columns = [DATE_COLUMN] + NUMERIC_COLUMNS

    missing_columns = [
        column
        for column in required_columns
        if column not in data.columns
    ]

    report(
        "All required columns are present",
        len(missing_columns) == 0,
        (
            f"Missing columns: {missing_columns}"
            if missing_columns
            else ""
        ),
    )

    # --------------------------------------------------
    # 5. Check number of records
    # --------------------------------------------------

    report(
        "Dataset contains exactly 24 monthly records",
        len(data) == 24,
        f"Records found: {len(data)}",
    )

    # --------------------------------------------------
    # 6. Validate dates
    # --------------------------------------------------

    if DATE_COLUMN in data.columns:

        dates = pd.to_datetime(
            data[DATE_COLUMN],
            errors="coerce",
        )

        invalid_dates = int(dates.isna().sum())

        duplicate_dates = int(
            dates.loc[dates.notna()].duplicated().sum()
        )

        dates_are_valid = (
            invalid_dates == 0
            and duplicate_dates == 0
        )

        report(
            "Dates are valid, present and unique",
            dates_are_valid,
            (
                f"Invalid or missing: {invalid_dates}; "
                f"duplicates: {duplicate_dates}"
            ),
        )

        dates_match_expected = (
            dates.reset_index(drop=True).equals(
                pd.Series(EXPECTED_DATES)
            )
        )

        report(
            "Dates cover January 2024 to December 2025 in order",
            dates_match_expected,
            (
                "Expected 24 consecutive monthly dates "
                "from January 2024 to December 2025"
                if not dates_match_expected
                else ""
            ),
        )

    else:

        report(
            "Dates are valid, present and unique",
            False,
            f"Column '{DATE_COLUMN}' is missing",
        )

        report(
            "Dates cover January 2024 to December 2025 in order",
            False,
            "Date column is unavailable",
        )

    # --------------------------------------------------
    # 7. Check missing values
    # --------------------------------------------------

    missing_values = int(data.isna().sum().sum())

    report(
        "Dataset contains no missing values",
        missing_values == 0,
        f"Missing values found: {missing_values}",
    )

    # --------------------------------------------------
    # 8. Validate numeric fields
    # --------------------------------------------------

    numeric_data = {}

    for column in NUMERIC_COLUMNS:

        if column not in data.columns:

            report(
                f"{column} contains positive numeric values",
                False,
                "Required column is missing",
            )

            continue

        values = pd.to_numeric(
            data[column],
            errors="coerce",
        )

        numeric_data[column] = values

        all_numeric = values.notna().all()

        all_finite = np.isfinite(values).all()

        all_positive = values.gt(0).all()

        passed = (
            all_numeric
            and all_finite
            and all_positive
        )

        report(
            f"{column} contains positive numeric values",
            passed,
            (
                "Contains missing, non-numeric, "
                "non-finite or non-positive values"
                if not passed
                else ""
            ),
        )

    # --------------------------------------------------
    # 9. Validate total energy calculation
    # --------------------------------------------------

    balance_columns = [
        "electricity_kwh",
        "diesel_energy_input_kwh",
        "total_energy_input_kwh",
    ]

    if all(
        column in numeric_data
        for column in balance_columns
    ):

        electricity = numeric_data["electricity_kwh"]

        diesel_energy = numeric_data["diesel_energy_input_kwh"]

        total_energy = numeric_data["total_energy_input_kwh"]

        can_compare = (
            np.isfinite(electricity).all()
            and np.isfinite(diesel_energy).all()
            and np.isfinite(total_energy).all()
        )

        if can_compare:

            calculated_total = electricity + diesel_energy

            matches = np.isclose(
                total_energy,
                calculated_total,
                rtol=1e-9,
                atol=0.01,
            ).all()

            report(
                "Total energy equals electricity plus diesel energy",
                matches,
                (
                    "One or more records differ beyond the "
                    "allowed numerical tolerance"
                    if not matches
                    else ""
                ),
            )

        else:

            report(
                "Total energy equals electricity plus diesel energy",
                False,
                "Cannot compare because some values are invalid",
            )

    else:

        report(
            "Total energy equals electricity plus diesel energy",
            False,
            "One or more required energy columns are missing",
        )

    # --------------------------------------------------
    # 10. Print final validation summary
    # --------------------------------------------------

    print("\n" + "=" * 60)

    if failures:

        print(
            f"VALIDATION FAILED: {len(failures)} check(s) failed."
        )

        print("\nFailed checks:")

        for failure in failures:
            print(f"- {failure}")

        print("=" * 60)

        return 1

    print("ALL VALIDATION CHECKS PASSED")
    print("=" * 60)

    return 0


# --------------------------------------------------
# 11. Run the validation function
# --------------------------------------------------

if __name__ == "__main__":
    sys.exit(main())
