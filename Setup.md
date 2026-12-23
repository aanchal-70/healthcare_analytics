# Power BI Desktop implementation

The standalone browser dashboard is complete and its underlying measures are calculated from the SQLite model. A native Power BI report (.pbix) is not included. The following assets allow the same report to be built in Power BI Desktop using the included data and DAX. The DAX is provided as measure definitions, not as an already-executed Power BI model.

## Load and prepare

Import `data/Patients.csv`, `data/Departments.csv`, `data/Calendar.csv`, `data/BedCensus.csv` and `powerbi/Encounters_Analyzed.csv`. Rename them Patients, Departments, Calendar, BedCensus and Encounters respectively. Do not import the raw Encounters CSV as a second fact table. The analyzed version includes the SQL-derived LOS and readmission flags and preserves the admission-level grain.

- IDs and labels: Text.
- AdmissionDate, DischargeDate, Date, CensusDate: Date.
- AgeAtStartOf2025, MonthNumber, Year, all bed-day counts, currency amounts, LOS and readmission flags: Whole number.
- Replace blank/null HomeCity entries with "Unknown"; create the Age Group calculated column from Measures.dax.
- Set YearMonth as text and MonthName sorted by MonthNumber.
- Mark Calendar as date table using Date.
- Use dates Jan–Dec 2025 for dashboard filters. The calendar includes 2026 discharge dates for completeness.

## Model

Create single-direction one-to-many relationships:

| One side | Many side | State |
|---|---|---|
| Patients[PatientID] | Encounters[PatientID] | Active |
| Departments[DepartmentID] | Encounters[DepartmentID] | Active |
| Departments[DepartmentID] | BedCensus[DepartmentID] | Active |
| Calendar[Date] | Encounters[AdmissionDate] | Active |
| Calendar[Date] | BedCensus[CensusDate] | Active |
| Calendar[Date] | Encounters[DischargeDate] | Inactive; optional |

Do not directly join the two fact tables. Bed occupancy is only filtered by calendar and department dimensions, not by patient demographics or payer.

## Measures and report pages

Create the measures in Measures.dax one at a time via Modeling > New measure. Format percentages as percentages (one decimal), currency in INR (no decimal places) and Average Length of Stay as decimal with one decimal place. Optionally import Hospital_Theme.json using View > Themes > Browse for themes.

**Page 1 — Hospital overview**
- Six cards: Total Admissions, Unique Patients, Average Length of Stay (Days), Bed Occupancy Rate, 30-Day Readmission Rate, Gross Billed INR.
- Clustered columns: Calendar[YearMonth] and Total Admissions.
- Horizontal bars: Departments[DepartmentName] and Total Admissions.
- Matrix: department, admissions, average LOS, eligible discharges, readmission rate, occupancy, gross billing.
- Department and admission/census date slicers.

**Page 2 — Patient analytics**
- Age group and gender bar charts: Unique Patients (measure).
- Top ten diagnosis categories: Total Admissions.
- Admission priority, home city, and discharge outcome: counts; city chart uses Unique Patients.
- Reuse department and date slicers.

**Page 3 — Hospital operations**
- Monthly Bed Occupancy Rate line chart.
- Department occupancy, LOS and readmission horizontal bars.
- Matrix: department, Readmissions within 30 Days, Eligible Discharges, rate, Occupied Bed-Days, Staffed Bed-Days, occupancy.

**Page 4 — Financial analytics**
- Gross Billed INR monthly trend and billing by department.
- Average Bill per Encounter by department.
- Two-part stacked chart: Covered Charges INR and Patient Responsibility INR.
- Matrix by payer: admissions, gross billed, covered amount, patient responsibility, covered share.

## Reconciliation targets

All departments and 2025 months:

- Admissions: 5,300
- Unique patients: 4,200
- Average length of stay: 5.69 days
- Eligible discharges: 4,626
- Readmissions: 606; rate 13.10%
- Occupied bed-days: 29,898; staffed bed-days: 60,225; occupancy 49.64%
- Gross billed: ₹278,874,700; average billed charge ₹52,618 (rounded)
- Covered share: 53.26%; billing reconciliation 0

Filter Cardiology: 955 admissions, 6.38 average LOS days, 18.13% readmission rate (147/811), 58.47% occupancy, ₹74,629,800 billed. Filter December alone: readmission rate should be blank because no home discharges qualify for the required observation window in that admission cohort.

## Data refresh

Rebuild the database using build_database.py followed by build_dashboard.py when the source CSVs change. The readmission observation cutoff is specific to the 2025 dataset; revise it if extending the study window. Refresh the Power BI imports. Retain original files and revalidate controls before presenting the results.
