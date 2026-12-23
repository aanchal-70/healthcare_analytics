# Healthcare Patient & Hospital Analytics | Findings

## Executive summary

The simulated 2025 inpatient dataset contains 5,300 admissions across six departments and 4,200 unique adults. The analysis examines admissions, patient demographics, length of stay, bed occupancy, a project-specific readmission indicator and gross billed charges.

| KPI | Full-year result |
|---|---:|
| Admissions | 5,300 |
| Unique patients | 4,200 |
| Average length of stay | 5.69 days |
| Bed occupancy | 49.64% |
| Eligible 30-day readmission rate | 13.10% (606/4,626) |
| Gross billed charges | ₹27.89 crore |
| Average billed amount per encounter | ₹52,618 |
| Covered share of total charges | 53.26% |

## Key findings and follow-up questions

1. **Volume concentration.** General Medicine has 1,434 admissions (27.1% of total), more than any other department. This is the first area to review for admission workflow and monthly capacity planning.
2. **Seasonality.** August has the highest admission volume (570) and February the lowest (355); August is 60.6% higher. Compare daily inpatient arrivals, discharge timing and occupancy by month before considering changes to staffing. The dataset deliberately includes simulated seasonal variation.
3. **Readmission differences.** Cardiology has the highest simulated 30-day readmission rate, 18.13% (147/811 eligible discharges), followed by Pulmonology at 16.93% (96/567). Start by examining diagnosis mix, discharge pathway and follow-up availability. These are unadjusted, synthetic rates; they cannot establish actual quality of care or causation.
4. **Stay length.** Neurology has the longest average stay, 7.14 days, compared with 5.69 days overall. Review the distribution and diagnosis mix instead of interpreting the longer stay as inefficiency.
5. **Bed utilisation.** Cardiology has the highest weighted occupancy (58.47%) and Pulmonology the lowest (38.86%). The hospital-wide rate is 49.64% (29,898 occupied bed-days / 60,225 staffed bed-days). Examine day-level peaks and variation before considering resource reallocations. Capacity figures are simulated and no clinical staffing standard is implied.
6. **Billing concentration.** Cardiology accounts for ₹7.46 crore of billed charges, 26.8% of the total, despite 18.0% of admissions. Analyse cost/charge mix and length of stay for context; billed charges are not net revenue, collections or profit.

## Department metrics

| Department | Admissions | Average LOS (days) | 30-day rate | Eligible | Bed occupancy | Gross billing (₹ cr) |
|---|---:|---:|---:|---:|---:|---:|
| General Medicine | 1,434 | 5.21 | 13.87% | 1,262 | 56.61% | 3.95 |
| Cardiology | 955 | 6.38 | 18.13% | 811 | 58.47% | 7.46 |
| Orthopedics | 832 | 5.40 | 7.32% | 738 | 49.11% | 4.21 |
| General Surgery | 742 | 4.57 | 6.38% | 658 | 40.20% | 4.11 |
| Neurology | 675 | 7.14 | 15.59% | 590 | 50.56% | 5.20 |
| Pulmonology | 662 | 5.86 | 16.93% | 567 | 38.86% | 2.95 |

## Validation and caveats

- Primary and foreign keys checked; no duplicate, invalid date, overlapping patient stay, or out-of-capacity records.
- 95 missing home-city values mapped to Unknown in the analytical view.
- Gross billing reconciles to covered charges plus patient responsibility in every encounter. Daily census reconciles independently against overlapping inpatient stays.
- Readmission flags use the next encounter in each patient's chronological history before dashboard filters. The denominator excludes discharges without complete 30-day observation and non-home outcomes. December reporting naturally has no eligible admission cohort.
- All patient records, bed capacities, outcomes and billing are generated for this portfolio. The analysis describes patterns in simulation only. Findings are not evidence about a real hospital.
