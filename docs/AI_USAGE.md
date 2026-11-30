# AI-Assisted Development and Quality Control

## 1. Purpose

AI coding assistance was used during the development of this project to support Python scripting and improve the data validation workflow.

The AI tool was used as an assistant, not as a substitute for understanding, reviewing, testing or validating the code.

## 2. Tool Used

- **Tool:** GitHub Copilot Chat in Visual Studio Code
- **Model:** GPT-6 (as displayed in the Copilot interface during the interaction)
- **Project:** Industrial Energy Consumption and Efficiency Analysis

## 3. AI-Assisted Task

GitHub Copilot was asked to help develop a separate Python validation script:

`scripts/validate_dataset.py`

The task was to create a script that independently checks:

- Successful CSV loading.
- Required dataset columns.
- Expected number of monthly records.
- Valid, unique and sequential dates.
- Missing values.
- Positive and finite numeric measurements.
- Consistency of total energy calculations.

The script uses pandas, NumPy and pathlib.

## 4. Human Review and Improvements

The generated code was reviewed before being saved.

The date validation was strengthened to check that the dataset contains exactly 24 consecutive monthly dates from January 2024 to December 2025, in the expected order.

The file path handling, numerical checks, error handling and validation logic were also reviewed.

## 5. Testing and Independent Verification

The validation script was tested against the exported synthetic dataset.

### Test 1: Valid dataset

Command:

```powershell
python scripts/validate_dataset.py
```

Result:

- All 12 validation checks passed.
- No missing values were detected.
- No duplicate or invalid dates were detected.
- Energy balance calculations were consistent.

### Test 2: Deliberately incorrect dataset

A temporary copy of the dataset was created with an intentionally incorrect total energy value.

The validation script was run against this temporary file.

Result:

- The energy balance validation correctly failed.
- The script returned a non-zero exit status.
- The expected error was identified.

The temporary test file was subsequently deleted.

### Test 3: Original dataset revalidation

The original dataset was tested again after the negative test.

Result:

- All 12 validation checks passed.
- The original dataset remained unchanged.

## 6. Quality Control Approach

The following practices were applied when using AI-generated code:

1. Review the proposed code before accepting it.
2. Check whether the code matches the actual dataset structure.
3. Understand the purpose of each validation step.
4. Run the code against the original dataset.
5. Introduce a controlled error to test whether the validation catches it.
6. Remove temporary test data.
7. Re-run the checks against the original dataset.

## 7. Limitations

Passing validation checks confirms structural consistency and selected calculation relationships. It does not establish that synthetic assumptions represent actual industrial operating conditions.

The results still require engineering judgement, appropriate benchmarks and real facility measurements before being used for operational decisions.

## 8. Conclusion

GitHub Copilot assisted with developing the validation script. The resulting code was reviewed, improved and tested independently.

This workflow demonstrates the use of AI coding assistance alongside human oversight, reproducible testing and data quality control.