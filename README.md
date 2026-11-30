# Industrial Energy Consumption and Efficiency Analysis

## 1. Project Overview

This project presents an energy consumption and efficiency analysis of a hypothetical medium-sized dairy processing plant over a 24-month period from January 2024 to December 2025.

The analysis examines electricity consumption, diesel-fired boiler fuel use, production output and energy expenditure. It applies data analysis techniques to identify consumption patterns, evaluate energy performance, investigate cost drivers and assess potential energy efficiency improvements.

**Data disclaimer:** This project uses synthetic data generated for analytical and demonstration purposes. It does not represent measurements, audit findings or verified performance from an actual dairy processing facility.

## 2. Project Objectives

The objectives are to:

- Analyse electricity and diesel consumption patterns.
- Evaluate energy consumption relative to milk production.
- Calculate specific energy consumption (SEC).
- Examine energy expenditure and cost intensity.
- Investigate major energy-consuming operations.
- Assess potential energy efficiency opportunities.
- Estimate potential energy and financial savings under an illustrative improvement scenario.
- Develop practical energy management recommendations.
- Demonstrate reproducible data validation and quality control using Python.

## 3. Project Scope

| Parameter | Description |
|---|---|
| Industry | Dairy processing |
| Facility | Hypothetical medium-sized dairy processing plant |
| Analysis period | January 2024 – December 2025 |
| Data frequency | Monthly |
| Production output | Litres of milk processed |
| Energy sources | Electricity and diesel |
| Boiler efficiency assumption | 85% |
| Diesel calorific value assumption | 10 kWh/litre |
| Data type | Synthetic |

## 4. Tools and Technologies

- Python 3.14
- pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Visual Studio Code
- Git and GitHub
- GitHub Copilot

## 5. Methodology

The analysis follows these stages:

1. **Data generation and preparation:** Creation of a reproducible 24-month synthetic dataset covering milk production, electricity consumption and diesel use.
2. **Data quality assessment:** Checks for missing values, duplicate dates, invalid values and consistency of derived indicators.
3. **Energy calculations:** Conversion of diesel consumption into energy input and estimation of useful boiler heat.
4. **Energy performance analysis:** Calculation of electricity, diesel and total specific energy consumption per 1,000 litres of milk processed.
5. **Cost analysis:** Estimation of monthly and annual electricity and diesel expenditure using illustrative energy prices.
6. **Trend analysis and visualisation:** Comparison of monthly and annual consumption, energy intensity and expenditure.
7. **Efficiency assessment:** Identification of potential operational improvement areas and development of an illustrative energy-saving scenario.
8. **Automated validation:** Development of a Python script to independently check dataset structure, completeness, date consistency, positive measurements and energy balance calculations.
9. **AI-assisted development and quality control:** Use of GitHub Copilot to assist with validation script development, followed by human review and independent testing.
10. **Recommendations:** Development of practical energy management measures based on the analytical findings.

## 6. Key Findings

The synthetic dataset produced the following results:

- Diesel accounted for approximately 68% of total purchased energy input.
- Diesel contributed approximately 60% of total energy expenditure.
- Weighted specific energy consumption increased slightly from 369.54 kWh to 370.12 kWh per 1,000 litres between 2024 and 2025.
- The illustrative electricity end-use allocation identified refrigeration and cooling as the largest assumed electricity-consuming category.
- Boiler performance and refrigeration systems emerged as priority areas for further investigation.

### Illustrative Energy Efficiency Scenario

A hypothetical improvement scenario assumed an 8% reduction in electricity consumption and a 10% reduction in diesel consumption.

The resulting estimated annual savings were:

| Indicator | Estimated annual savings |
|---|---:|
| Electricity | 42,432.65 kWh |
| Diesel | 11,259.61 litres |
| Total purchased energy | 155,028.72 kWh |
| Total energy cost | KSh 3,087,545.63 |

The scenario represents an estimated 9.36% reduction in purchased energy and a 9.21% reduction in annual energy expenditure.

**Important:** These are scenario-based estimates, not measured or guaranteed savings.

## 7. Data Quality and Validation

The analysis includes checks for:

- Completeness of the generated dataset.
- Duplicate monthly records.
- Positive production and energy consumption values.
- Consistency of energy conversion calculations.
- Accuracy of specific energy consumption calculations.
- Accuracy of energy expenditure calculations.
- Successful export and re-import of the processed dataset.
- Reproducibility through restarting the notebook and running all cells.

An additional validation script, `scripts/validate_dataset.py`, independently checks:

- Required dataset columns.
- The expected 24 monthly records.
- Valid, unique and sequential dates from January 2024 to December 2025.
- Missing values.
- Positive and finite numeric measurements.
- Consistency of total energy input with electricity and diesel energy input.

The script was tested against the original dataset and a temporary dataset containing a deliberately incorrect energy balance. It successfully detected the introduced error.

The original exported dataset contains 24 records and 17 columns, with no missing values or duplicate dates.

## 8. AI-Assisted Development and Quality Control

GitHub Copilot Chat was used to assist with developing the independent Python dataset validation script.

The generated code was reviewed, improved and tested rather than accepted without verification.

The quality-control process included:

- Reviewing the proposed code and its assumptions.
- Checking the validation logic against the actual dataset.
- Running the script against the original dataset.
- Introducing a controlled calculation error to test error detection.
- Confirming that the script reported the expected failure.
- Removing the temporary test dataset and revalidating the original data.

Further details are documented in `docs/AI_USAGE.md`.

## 9. Limitations

- The dataset is synthetic and does not represent actual facility measurements.
- Energy prices and fuel conversion assumptions are illustrative.
- Operational end-use allocations are assumed rather than measured.
- The efficiency scenario is hypothetical.
- Equipment-level energy consumption and operating-hour data are not available.
- No investment costs, payback periods or return on investment have been established.

The findings should therefore be treated as an analytical demonstration rather than a formal industrial energy audit.

## 10. Repository Structure

```text
industrial-energy-consumption-efficiency-analysis/
│
├── data/
│   └── industrial_energy_dataset.csv
│
├── notebooks/
│   └── industrial_energy_analysis.ipynb
│
├── scripts/
│   └── validate_dataset.py
│
├── docs/
│   └── AI_USAGE.md
│
├── README.md
├── requirements.txt
└── .gitignore
```

## 11. How to Run the Project

### Prerequisites

- Python 3.14
- Git
- Visual Studio Code or Jupyter Notebook

### Setup

Clone the repository:

```bash
git clone https://github.com/Gideon-44/industrial-energy-consumption-efficiency-analysis.git
```

Navigate into the project folder:

```bash
cd industrial-energy-consumption-efficiency-analysis
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### Run the analysis

Open `notebooks/industrial_energy_analysis.ipynb` in Visual Studio Code or Jupyter Notebook.

Select the project Python environment, restart the kernel and run all cells.

### Run dataset validation

From the project root, execute:

```bash
python scripts/validate_dataset.py
```

The script prints individual PASS or FAIL messages and returns a non-zero exit status if any validation check fails.

## 12. Future Improvements

Potential extensions include:

- Incorporating actual industrial energy audit data.
- Adding equipment-level electricity and thermal energy measurements.
- Comparing performance against relevant industry benchmarks.
- Investigating production shifts and operating hours.
- Evaluating energy-saving investment costs and payback periods.
- Developing an interactive energy performance dashboard.

## 13. Project Status

**Completed and published.**

The project includes a reproducible synthetic dataset, industrial energy analysis notebook, automated data validation script, AI-assisted development documentation and GitHub repository.

All notebook cells were executed successfully, and the original exported dataset passed all automated validation checks.