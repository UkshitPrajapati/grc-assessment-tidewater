# 02 - Methodology

This assessment uses two NIST publications together:

- **NIST SP 800-30 Rev. 1** (*Guide for Conducting Risk Assessments*) as the **risk method**: how to identify threats and vulnerabilities, and rate likelihood and impact.
- **NIST CSF 2.0** as the **control framework**: what good looks like, organised into 6 Functions and 22 Categories.

SP 800-30 answers *"how bad is this?"*; CSF 2.0 answers *"which capability is missing?"*. Every risk in the register is linked to the CSF category whose weakness causes it, so fixing a category reduces specific, named risks.

## Process

```
1. Prepare          2. Profile                 3. Assess risk              4. Treat & report
-----------         --------------------       ---------------------       ---------------------
Scope, systems,     Rate current maturity      Identify threat events      Treatment option +
assumptions,        for 22 CSF categories;     from gaps; rate L and I;    owner + date; residual
stakeholders        set target profile         score and band              rating; roadmap;
(SP 800-30 Step 1)  (CSF Organizational        (SP 800-30 Step 2)          dashboard
                    Profiles)                                              (SP 800-30 Steps 3-4)
```

### Step 1 - Prepare
Defined purpose, scope, assumptions and the risk model (see [01-scope.md](01-scope.md)). Documented the data flow of the AI summarizer because it crosses an organizational and national boundary.

### Step 2 - Current and Target Profiles (CSF 2.0)
CSF 2.0 introduces **Organizational Profiles**: a *Current Profile* (what is achieved today) and a *Target Profile* (what is needed). Each of the 22 categories was rated on a 0-5 maturity scale:

| Level | Label | Meaning |
|---|---|---|
| 0 | Not performed | No activity or evidence |
| 1 | Initial | Ad hoc, depends on individuals |
| 2 | Repeatable | Consistent by habit, not documented |
| 3 | Defined | Documented, approved, followed |
| 4 | Managed | Measured and reviewed on a schedule |
| 5 | Optimized | Continuously improved |

> CSF 2.0 also defines **Implementation Tiers** (1 Partial to 4 Adaptive). Tiers describe the rigour of the overall program, not single categories, so a category-level maturity scale was used for the gap analysis and the overall program was judged to be **Tier 1 (Partial)** today with a target of **Tier 2 (Risk Informed)**.

Evidence sources: configuration review of the labs (AD users and groups, Entra ID authentication methods, Wazuh agent list, the summarizer source code) and simulated interviews for governance topics.

Targets were set by asking *"what does a 40-person firm handling client personal information reasonably need within 12 months?"* rather than defaulting to the maximum.

### Step 3 - Risk Assessment (SP 800-30)
For each significant gap, a risk was written as **cause -> event -> consequence** and rated:

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Very Low: < once per 10 years | Negligible |
| 2 | Low: once per 3-10 years | Limited, no reportable breach |
| 3 | Moderate: once per 1-3 years | Serious; client complaint, short outage |
| 4 | High: about once per year | Severe; personal information exposed, possible reportable breach |
| 5 | Very High: several times per year | Catastrophic; large breach, regulator action, client loss |

**Risk score = Likelihood x Impact (1-25).** Bands: Critical 20-25, High 12-19, Moderate 6-11, Low 1-5. SP 800-30 itself uses qualitative levels (Very Low to Very High) and a lookup table; mapping them to numbers is a common simplification that makes sorting, charting and Power BI reporting possible. The trade-off is false precision, so scores are used to **rank** risks, not to claim exact values.

Impact considers harm to **individuals** as well as to Tidewater, because PIPEDA's breach rules turn on "real risk of significant harm" to the people affected.

### Step 4 - Treatment and Reporting
Each risk has an owner, a treatment option (Mitigate / Transfer / Avoid / Accept), a concrete plan, a target date and a **planned residual** rating. Residual ratings must be re-scored with evidence when actions close. The workbook's Summary and Heat Map tabs, and the Power BI dashboard, report the results to leadership.

### Add-on methods
| Deliverable | Method / source |
|---|---|
| Privacy impact assessment | PIPEDA Schedule 1 (10 fair information principles); Office of the Privacy Commissioner (OPC) PIA guidance; Government of Canada PIA template structure |
| Third-party risk assessment | Inherent-risk tiering, due-diligence questionnaire, contract requirements; CSF 2.0 GV.SC; OSFI B-10 used as a benchmark |
| Policies | Purpose / scope / roles / statements / exceptions / enforcement / review, each mapped to CSF categories |
| Incident response | NIST SP 800-61 Rev. 3 (aligned to CSF 2.0); CISA Tabletop Exercise Package (CTEP) structure |

## Tools
- **Excel** workbook (formulas, data validation, conditional formatting, heat map)
- **Power BI** for the executive dashboard (CSV data in `dashboard/data/`)
- **Markdown / GitHub** for documentation and version control
