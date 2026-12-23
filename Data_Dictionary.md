# Healthcare Patient and Hospital Analytics | Synthetic practice data

All records are fictional and generated for educational analytics. No real patient identifiers, hospital records, clinical benchmarks, or Indian hospital cost estimates are represented. Patterns (including department differences, seasonality and repeat admissions) are intentionally simulated. Do not present them as real-world findings.

Scope: one fictional adult inpatient hospital in India, six departments, admissions from 1 Jan to 31 Dec 2025. Some stays end in January 2026. Charges are illustrative Indian rupees, not actual revenue or expenses.

## Files
- Patients.csv (4,200 rows): one row per fictional patient. PatientID is a synthetic key. AgeAtStartOf2025 is an age snapshot, not age at encounter; Gender is fictional; HomeCity has intentional blanks (treat as unknown).
- Encounters.csv (5,300 rows): one row per inpatient stay. EncounterID is unique; PatientID and DepartmentID are foreign keys. AdmissionDate/DischargeDate use ISO dates. AdmissionType is Emergency, Elective or Urgent. PrimaryDiagnosis is a simplified category, not a coded clinical diagnosis. DischargeOutcome is Home, Transfer or In-hospital death. PayerType indicates payment arrangement. BilledAmountINR is gross billed charge; InsurerShareINR is the illustrative covered share, and PatientResponsibilityINR is the residual share (not a payment collection record).
- Departments.csv (6 rows): one row per department.
- BedCensus.csv (2,190 rows): one row per department per census date in 2025. StaffedBeds is simulated fixed capacity; OccupiedBeds reconciles to encounters admitted on/before that date and discharged after it.
- Calendar.csv: one row per day, covering all encounter dates. Sort MonthName by MonthNumber, and use YearMonth for monthly trends.

## Data model
Create one-to-many relationships from Patients[PatientID] and Departments[DepartmentID] to Encounters. Also connect Departments[DepartmentID] to BedCensus, and Calendar[Date] to Encounters[AdmissionDate] and BedCensus[CensusDate]. Use single-direction filtering from dimensions to facts. DischargeDate can be an inactive date relationship or an explicit filter/measure. Do not join Encounters directly to BedCensus or combine raw fact rows; this would duplicate records. Use admission date for admission and billing cohort trends. Patient filters should not be expected to filter department-wide bed census.

## KPI definitions (project-specific, not formal clinical quality benchmarks)
- Admissions: count of encounter IDs by admission date.
- Unique patients: distinct patient IDs in encounters (not count of patient dimension rows under encounter filters).
- Length of stay: DischargeDate minus AdmissionDate in calendar days; take the mean per encounter. Stays can cross year-end.
- Bed occupancy: sum of occupied bed-days divided by sum of staffed bed-days. Use 2025 census dates only. Do not average department occupancy percentages.
- Illustrative 30-day unplanned readmission rate: among encounters discharged home by 1 Dec 2025 (full 30-day follow-up available), count those with a next admission for the same patient within 1–30 days, if its admission type is Emergency or Urgent, divided by eligible home discharges. Attribute the rate to the index encounter's department/admission cohort. Compute using all encounter history before applying display slicers. No external-hospital visits are captured.
- Total billing: sum of billed charges for the admission cohort.
- Average billed charge per encounter: total billing divided by admissions.
- Covered share: sum of InsurerShareINR divided by total billing, not a coverage rate among patients or collected cash.
- Patient responsibility: gross billed charge less covered share.
- Outcome distribution: count of encounters by discharge outcome; synthetic data are unsuitable for assessing actual quality of care.

## Starting workflow
1. Extract the ZIP. Load five CSVs in Power BI or your SQL environment.
2. Profile row counts, primary/foreign keys, dates, missing values and billing reconciliation.
3. Set data types, clean optional missing HomeCity values to Unknown, and build the relationships.
4. Calculate KPIs and validate them before constructing the report pages.
5. Record assumptions, queries, dashboard screenshots, and findings in your GitHub project.
