# Power BI Executive Risk Dashboard - Build Guide

Data: [`data/risk_register.csv`](data/risk_register.csv) and [`data/gap_assessment.csv`](data/gap_assessment.csv) (generated from the workbook). Build time: about 2 hours in Power BI Desktop (free).

## 1. Load and model
1. **Get data > Text/CSV** for both files.
2. In Power Query, confirm types: scores and levels = Whole Number, `Target_Date` = Date.
3. Create a relationship: `risk_register[CSF_Category]` (many) -> `gap_assessment[CSF_ID]` (one).
4. Add a sort table for ratings (Enter Data):

| Rating | Order |
|---|---|
| Critical | 1 |
| High | 2 |
| Moderate | 3 |
| Low | 4 |

Relate `Rating` to `risk_register[Inherent_Rating]`, and set `Rating` to **Sort by column** `Order`.

## 2. DAX measures
```DAX
Total Risks = COUNTROWS(risk_register)

Critical + High Risks =
CALCULATE([Total Risks], risk_register[Inherent_Rating] IN {"Critical", "High"})

Total Inherent Score = SUM(risk_register[Inherent_Score])
Total Residual Score = SUM(risk_register[Residual_Score])

Planned Risk Reduction % =
DIVIDE([Total Inherent Score] - [Total Residual Score], [Total Inherent Score])

Avg Current Maturity = AVERAGE(gap_assessment[Current])
Avg Target Maturity  = AVERAGE(gap_assessment[Target])
Avg Gap = AVERAGE(gap_assessment[Gap])

Overdue Risks =
CALCULATE([Total Risks],
    risk_register[Status] <> "Closed",
    risk_register[Target_Date] < TODAY())
```

## 3. Page 1 - Executive Overview
| Visual | Fields | Purpose |
|---|---|---|
| 4 KPI cards | Total Risks, Critical + High Risks, Planned Risk Reduction %, Overdue Risks | Headline numbers for the CEO |
| **Heat map** (Matrix) | Rows: `Impact` (sort descending), Columns: `Likelihood`, Values: `Total Risks`; conditional formatting background by `Inherent_Score` (green -> red) | Where risk concentrates |
| Clustered bar | Axis: `Risk_ID`/`Title`, Values: Inherent_Score and Residual_Score | Before vs after treatment |
| Donut | Legend: `Owner`, Values: Total Risks | Accountability spread |
| Slicers | `CSF_Function`, `Owner`, `Status` | Filtering |

## 4. Page 2 - CSF 2.0 Maturity
| Visual | Fields |
|---|---|
| Clustered bar (or radar via AppSource visual) | Axis: `Function`; Values: Avg Current Maturity, Avg Target Maturity |
| Table | CSF_ID, Category, Current, Target, Gap, Priority; conditional formatting on Gap |
| Card | Avg Gap |

## 5. Page 3 - Risk Detail
Table of all risk columns with drill-through from the heat map and bar chart.

## 6. Design tips
- Use the same rating colours as the workbook: Critical `#C00000`, High `#F4B183`, Moderate `#FFE699`, Low `#C6E0B4`.
- Title each page with the question it answers ("Where is our risk?", "How mature are we?").
- Add a text box with the data date and "Fictional organization - portfolio project".
- Export screenshots to `dashboard/screenshots/` and a PDF export for the README.

## 7. Expected headline values
| Measure | Value |
|---|---|
| Total Risks | 12 |
| Critical + High Risks | 9 |
| Total Inherent / Residual Score | 157 / 67 |
| Planned Risk Reduction % | 57% |
| Avg Current / Target Maturity | 0.9 / 3.0 |

If your dashboard shows these values, the model is built correctly.
