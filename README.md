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
8. **Recommendations:** Development of practical energy management measures based on the analytical findings.

## 6. Key Findings

The synthetic dataset produced the following results:

- Diesel accounted for approximately 68% of total purchased energy input.
- Diesel contributed approximately 60% of total energy expenditure.
- Weighted specific energy consumption increased slightly from 369.54 kWh to 370.12 kWh per 1,000 litres between 2024 and 2025.
- The illustrative electricity end-use allocation identified refrigeration and cooling as the largest assumed electricity-consuming category.
- Boiler performance and refrigeration systems emerged as priority areas for further investigation.

### Illustrative Energy Efficiency Scenario

A hypothetical improvement scenario assumed an 8% reduction in electricity consumption and a 10% reduction in diesel consumption.

The resulting estimates were:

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

The exported dataset contains 24 records and 17 columns, with no missing values or duplicate dates.

## 8. Limitations

- The dataset is synthetic and does not represent actual facility measurements.
- Energy prices and fuel conversion assumptions are illustrative.
- Operational end-use allocations are assumed rather than measured.
- The efficiency scenario is hypothetical.
- Equipment-level energy consumption and operating-hour data are not available.
- No investment costs, payback periods or return on investment have been established.

The findings should therefore be treated as an analytical demonstration rather than a formal industrial energy audit.

## 9. Repository Structure

```text
project-2-industrial-energy-analysis/
│
├── data/
│   └── industrial_energy_dataset.csv
│
├── notebooks/
│   └── industrial_energy_analysis.ipynb
│
├── scripts/
│
├── docs/
│
├── README.md
└── .gitignore
```

## 10. How to Run the Project

1. Clone or download the repository.
2. Create and activate a Python virtual environment.
3. Install the required dependencies.
4. Open the Jupyter Notebook in Visual Studio Code or Jupyter.
5. Select the appropriate Python environment.
6. Restart the kernel and run all notebook cells.

## 11. Future Improvements

Potential extensions include:

- Incorporating actual industrial energy audit data.
- Adding equipment-level electricity and thermal energy measurements.
- Comparing performance against relevant industry benchmarks.
- Investigating production shifts and operating hours.
- Evaluating energy-saving investment costs and payback periods.
- Developing an interactive energy performance dashboard.

## 12. Project Status

**Analytical work completed.** Final documentation, quality assurance and GitHub publication are in progress.