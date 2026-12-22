# GRC Assessment: NIST CSF 2.0 Gap Analysis, Risk Register and AI Privacy Review

**A governance, risk and compliance (GRC) assessment of a fictional 40-person Canadian analytics firm whose IT environment is built from my own home labs.**

![NIST CSF 2.0](https://img.shields.io/badge/Framework-NIST%20CSF%202.0-1F3864) ![SP 800-30](https://img.shields.io/badge/Risk%20Method-NIST%20SP%20800--30-1F3864) ![PIPEDA](https://img.shields.io/badge/Privacy-PIPEDA-1F3864) ![Excel](https://img.shields.io/badge/Tools-Excel%20%7C%20Power%20BI-217346)

> **Disclaimer:** Tidewater Analytics Inc. is fictional. Its environment is modelled on my IAM lab (Active Directory + Entra ID) and my SOC lab (Wazuh, Grafana, NetAlertX, and a Python script that sends alerts to a third-party LLM for summaries). Some evidence and interviews are simulated; every assumption is listed in the [scope document](docs/01-scope.md). This is a learning project, not legal advice.

## Why this project
Most small organizations have security tools but no governance around them. My own SOC lab created a realistic example: an **AI alert summarizer** that sends security logs (usernames, IPs, hostnames, file paths) to an external, US-hosted AI service. That single script raises cybersecurity, privacy, vendor and AI-governance questions at once, so it is the centre of this assessment.

## Key Findings

| | Result |
|---|---|
| CSF 2.0 categories assessed | **22** across all 6 Functions |
| Average maturity, current -> target | **0.9 -> 3.0** (0-5 scale) |
| Weakest Function | **Govern (0.5)**: tools exist, governance does not |
| Strongest Function | **Detect (2.0)**: Wazuh monitoring is in place |
| Risks identified | **12** (1 Critical, 8 High, 3 Moderate) |
| Planned risk reduction | **57%** of total risk score (157 -> 67) after treatment |
| Privacy verdict on AI summarizer | **Not compliant as built**; approvable with 5 conditions |

**Top 5 risks**
1. **R05 (Critical, 20)** Shared, over-privileged Domain Admin accounts
2. **R01 (High, 16)** Personal information sent to an LLM provider with no PIA, contract or minimization
3. **R06 (High, 16)** MFA not enforced for all cloud accounts
4. **R08 (High, 15)** No documented or tested incident response plan
5. **R09 (High, 15)** Single domain controller with no tested restore

**Top recommendations (first 30 days):** rotate and vault the LLM API key, enforce MFA and block legacy authentication, remove shared admin accounts, and send only **redacted** alerts to the LLM until the PIA conditions are met. Full roadmap in the [gap assessment](docs/03-gap-assessment.md#roadmap).

## Repository Contents

| # | Deliverable | File |
|---|---|---|
| 1 | Scope: organization, systems, data flow, assumptions | [docs/01-scope.md](docs/01-scope.md) |
| 2 | Methodology: SP 800-30 + CSF 2.0 | [docs/02-methodology.md](docs/02-methodology.md) |
| 3 | NIST CSF 2.0 gap assessment (current vs target profile) | [docs/03-gap-assessment.md](docs/03-gap-assessment.md) |
| 4 | Risk register (12 risks, owners, treatment, residual) | [docs/04-risk-register.md](docs/04-risk-register.md) |
| 5 | Privacy impact assessment (PIPEDA) of the AI summarizer | [docs/05-privacy-impact-assessment.md](docs/05-privacy-impact-assessment.md) |
| 6 | Third-party risk assessment of the LLM provider | [docs/06-third-party-risk-assessment.md](docs/06-third-party-risk-assessment.md) |
| 7 | AI acceptable use policy | [policies/ai-acceptable-use-policy.md](policies/ai-acceptable-use-policy.md) |
| 8 | Access control policy (tied to the IAM lab) | [policies/access-control-policy.md](policies/access-control-policy.md) |
| 9 | Incident response playbook | [incident-response/ir-playbook-ai-data-exposure.md](incident-response/ir-playbook-ai-data-exposure.md) |
| 10 | Tabletop exercise (CISA CTEP format) | [incident-response/tabletop-exercise.md](incident-response/tabletop-exercise.md) |
| 11 | Excel workbook: gap assessment, risk register, heat map, summary | [workbook/GRC_Assessment_Tidewater.xlsx](workbook/GRC_Assessment_Tidewater.xlsx) |
| 12 | Blank reusable template | [workbook/GRC_Assessment_Blank_Template.xlsx](workbook/GRC_Assessment_Blank_Template.xlsx) |
| 13 | Power BI dashboard guide + data | [dashboard/](dashboard/powerbi-build-guide.md) |
| 14 | Python scripts that generate the workbook, CSVs and findings tables from one data file | [scripts/](scripts/data.py) |

To regenerate after changing ratings: `cd scripts && python build_workbook.py && python gen_docs.py` (requires `openpyxl`), then open the workbook in Excel so formulas recalculate.

## Methodology (summary)

```
Prepare -> Current & Target Profile -> Risk Assessment -> Treatment & Reporting
(scope)    (CSF 2.0, 22 categories,    (SP 800-30, L x I,   (owner, plan, residual,
           0-5 maturity)               1-25 score)          roadmap, dashboard)
```

- **NIST CSF 2.0** is the control framework: what capabilities should exist. Each category was rated on a 0-5 maturity scale for current and target state.
- **NIST SP 800-30 Rev. 1** is the risk method: each gap became a cause -> event -> consequence risk rated on 1-5 likelihood and impact.
- Every risk is **linked to the CSF category** that causes it, so the roadmap shows which fixes reduce which risks.
- Privacy was assessed against **PIPEDA's 10 fair information principles**; the vendor against a tiered **third-party risk** questionnaire, with OSFI B-10 as a benchmark.

Details: [docs/02-methodology.md](docs/02-methodology.md)

## Challenges
- **Choosing a maturity scale.** CSF 2.0 Implementation Tiers describe a whole program, not individual categories, so I used a 0-5 category maturity scale for the gap analysis and kept Tiers for the overall rating. Keeping the two separate took some reading.
- **Scoring without false precision.** SP 800-30 is qualitative. Converting levels to 1-5 numbers made the register sortable and chartable in Excel and Power BI, but it can suggest more accuracy than exists. I documented the bands and used scores to rank, not to measure.
- **Is a security log "personal information"?** Usernames, IPs and file paths are. PIPEDA's coverage of employee data is limited for provincially regulated employers, but client customer data in the same logs is fully covered, so the PIA applies PIPEDA principles to the whole pipeline.
- **Changing law.** Bill C-36 (proposed Protecting Privacy and Consumer Data Act) was introduced in 2026 to replace Part 1 of PIPEDA. I assessed against PIPEDA, the law in force, and noted where C-36 would add requirements (e.g., assessing risk before transferring data outside Canada).
- **Assessing an AI system.** Standard control frameworks do not directly cover prompt injection or over-reliance on AI output, so I treated them as risks in their own right and addressed them in the AI policy and IR playbook.

## Lessons Learned
1. **Governance is the gap, not tools.** My labs had working AD, Entra ID and Wazuh, yet scored lowest on Govern. CSF 2.0's new Govern function made that visible.
2. **One convenient script can be the biggest risk.** The AI summarizer touched more CSF categories than any other system.
3. **Linking risks to controls makes recommendations defensible.** Tying every risk to a CSF category turned a list of problems into a prioritised roadmap.
4. **Privacy and security overlap but are not the same.** A secure pipeline (TLS, access control) can still be non-compliant if it collects too much or lacks transparency.
5. **Write for the reader.** Executives need the heat map and top 5; engineers need the detailed findings. I built both views from one data source.

## Related Projects
- **IAM Home Lab:** Active Directory + Entra ID (basis for systems S1-S2 and the Access Control Policy)
- **AI SOC Home Lab:** Wazuh, Grafana, NetAlertX, Python AI alert summaries (basis for systems S3-S6) - in progress
- **OWASP Juice Shop penetration test report** - in progress

## References
- NIST Cybersecurity Framework 2.0 (CSWP 29, 2024): https://www.nist.gov/cyberframework
- NIST SP 800-30 Rev. 1, Guide for Conducting Risk Assessments: https://csrc.nist.gov/pubs/sp/800/30/r1/final
- NIST SP 800-61 Rev. 3, Incident Response Recommendations: https://csrc.nist.gov/pubs/sp/800/61/r3/final
- PIPEDA and the fair information principles, Office of the Privacy Commissioner of Canada: https://www.priv.gc.ca
- OPC, Principles for responsible, trustworthy and privacy-protective generative AI technologies (2023)
- Government of Canada, Privacy Impact Assessment template (canada.ca)
- OSFI Guideline B-10, Third-Party Risk Management (benchmark only)
- CISA Tabletop Exercise Packages: https://www.cisa.gov/resources-tools/services/cisa-tabletop-exercise-packages

## Author
**Ukshit Prajapati** - Bachelor of Applied Computer Science (Minor in Business), Dalhousie University, 2027 | CompTIA Security+ | Google Cybersecurity Certificate
