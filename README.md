# Healthcare Dataset Analysis

This project provides data analysis and reporting for a healthcare dataset. It includes scripts to process patient data, generate summary reports, and visualize key metrics.

## Project Structure

- `data/healthcare_dataset.csv`: Main dataset containing patient records.
- `scripts/process_healthcare.py`: Python script for data cleaning and analysis.
- `scripts/clean_healthcare.sh`: (To be converted to Python) Contains analysis logic for patient data.
- `reports/exports/`: Contains CSV reports generated from the analysis, such as:
  - `average_age_per_medical_condition.csv`
  - `how_many_patients_have_cancer_problem.csv`
  - `most_admissions_year_details.csv`
  - `normal_test_results_count.csv`
  - `top_5_medical_conditions.csv`
- `reports/powerbi_dashboard.pbix/Healthcare_Analysis_Report.png`: Power BI dashboard image for data visualization.

## How to Use

1. Place your healthcare dataset in the `data/` folder as `healthcare_dataset.csv`.
2. Run the analysis script (`process_healthcare.py`) to generate reports:
   ```bash
   python scripts/process_healthcare.py
   ```
3. Find the generated reports in the `reports/exports/` directory.
4. View the Power BI dashboard in `reports/powerbi_dashboard.pbix/` for visual insights.

## Key Analyses

- Number of patients with cancer
- Year with most admissions and details of those patients
- Top 5 most common medical conditions
- Average age per medical condition
- Number of patients with normal test results

## Requirements

- Python 3.x
- pandas

Install dependencies:
```bash
pip install pandas
```

## License

This project is for educational and analytical purposes.
