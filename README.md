# Healthcare Patient & Hospital Analytics

A SQL and interactive dashboard portfolio project by Aanchal Mishra.

## Business objective

Explore how an inpatient hospital can monitor admission volume, patient demographics, department performance, length of stay, bed utilisation, readmissions and billing. The project demonstrates relational data modelling, cleaning and validation, SQL window functions, KPI design, and data visualisation using a synthetic Indian hospital dataset.

## Dashboard

Open [index.html](index.html) in a browser for the complete, offline interactive dashboard. Four views: Hospital overview, Patient analytics, Hospital operations and Financial analytics. All views support department and month-range filtering, and filtered encounters can be exported to CSV.

## Dataset and architecture

- 4,200 fictional adult patients and 5,300 inpatient stays, admitted during 2025.
- Six departments, 2,190 department-day bed census records, and a calendar table.
- Source data: `data/` (CSV).
- SQLite database: `healthcare.sqlite`.
- Raw data remains unchanged; views derive cleaned categories, stay duration and longitudinal readmission flags.
- Fact tables: Encounters and BedCensus. Dimensions: Patients, Departments and Calendar. Facts are aggregated independently to avoid duplicate counts.
- SQL queries: `sql/` (schema, analytical views, ten analyses, validation).
- Offline HTML/JavaScript/CSS dashboard: `index.html`, generated from the SQLite model.
- Power BI implementation assets: `powerbi/` (analyzed encounter CSV, DAX measure definitions, theme and setup guide; no native PBIX).
- Findings and data dictionary: `docs/`.

## Reproduce

Python 3 and SQLite (Python standard library) are sufficient to rebuild the project. The source CSVs are included; run python src/generate_synthetic_data.py to regenerate the same synthetic dataset from its fixed seed.

```bash
python build_database.py
python build_dashboard.py
```

Open the generated dashboard locally. Open healthcare.sqlite in a SQLite client and run SQL queries in 03_analysis.sql and 04_validation.sql. The first two SQL scripts create the model and are already run by the build script.

For GitHub Pages, upload the contents of this project to the root of a GitHub repository and enable Pages from the main branch/root folder.

## Findings

Read [the findings report](docs/Findings.md) for validated metrics, department comparisons, investigation priorities and limitations. See [the data dictionary](docs/Data_Dictionary.md) for table grains, units and project-specific KPI definitions. [Power BI setup](powerbi/Setup.md) describes how to reproduce the dashboard with the prepared measures.

## Ethics and limitations

This project uses fictional, generated data with no real patient information. It is intended solely to demonstrate analytical capability. Diagnoses are simplified, readmission rates are not risk-adjusted or externally validated, and billing figures represent illustrative gross charges rather than real costs or revenue. No claims about clinical effectiveness or actual hospital performance should be inferred.
