# 01 - Assessment Scope

| | |
|---|---|
| **Organization** | Tidewater Analytics Inc. (fictional) |
| **Assessor** | Ukshit Prajapati |
| **Assessment type** | Cybersecurity gap assessment and risk assessment, with privacy and third-party add-ons |
| **Frameworks** | NIST CSF 2.0 (control framework), NIST SP 800-30 Rev. 1 (risk method), PIPEDA (privacy) |
| **Version / date** | 1.0, December 2026 |

> **Disclaimer:** Tidewater Analytics is a fictional company. Its IT environment is modelled on the assessor's own home labs (an Active Directory + Entra ID identity lab and a Wazuh-based SOC lab with an AI alert summarizer). Interviews and some evidence are simulated; every assumption is listed in Section 6.

## 1. Purpose

Tidewater's IT Manager asked for an independent baseline of the company's cybersecurity program after an analyst began sending security alerts to a third-party large language model (LLM) to generate summaries. Leadership wants to know:

1. Where the security program stands today against a recognised framework, and what it should look like in 12 months.
2. Which risks matter most, who owns them, and what it will cost in effort to treat them.
3. Whether sending security logs to an external AI service is lawful and safe under Canadian privacy law.

## 2. Organization Profile

| Attribute | Detail |
|---|---|
| Industry | Data analytics and reporting services for retail and logistics clients in Atlantic Canada |
| Location | Halifax, Nova Scotia (single office plus remote staff) |
| Size | 40 employees; IT team of 2 (IT Manager, part-time Security Analyst/SOC Lead) |
| Data handled | Client sales and loyalty-program data that includes customer names, emails and purchase history (personal information); employee HR data; security logs |
| Regulatory context | **PIPEDA** applies, because Tidewater collects and uses personal information in commercial activity and Nova Scotia has no substantially similar private-sector privacy law. Client contracts require "reasonable security safeguards" and breach notification within 72 hours. |
| Not regulated by | OSFI (not a federally regulated financial institution). OSFI B-10 and B-13 are referenced only as good-practice benchmarks. |

## 3. Systems in Scope

| # | System | Description | Source lab |
|---|---|---|---|
| S1 | **On-premises Active Directory** | Windows Server domain controller (single DC), OUs, security groups, Group Policy, user and admin accounts | IAM Home Lab (built) |
| S2 | **Microsoft Entra ID / Microsoft 365** | Cloud identity, hybrid sync with AD, email and file storage | IAM Home Lab (built) |
| S3 | **Wazuh SIEM/XDR** | Manager, indexer and dashboard on Ubuntu; agents on the DC and workstations; file integrity monitoring, vulnerability detection, security configuration assessment | SOC Home Lab (in build) |
| S4 | **Grafana** | Security dashboards on top of Wazuh data | SOC Home Lab (in build) |
| S5 | **NetAlertX** | Network device discovery and new-device alerts | SOC Home Lab (in build) |
| S6 | **AI Alert Summarizer** | Python script that pulls high-severity Wazuh alerts through the Wazuh API, sends the alert JSON to a third-party LLM API, and posts a plain-language summary for the analyst | SOC Home Lab (in build) |
| S7 | **Third-party LLM provider** | External, US-hosted LLM API accessed with an API key (provider kept generic on purpose) | Vendor |
| S8 | Endpoints | ~45 Windows 11 laptops joined to the domain | Simulated |

### Data flow of concern (S3 -> S6 -> S7)

```
[Endpoints / DC] --agent--> [Wazuh Manager] --API--> [AI Summarizer (Python)]
                                                         |
                                     alert JSON (usernames, IPs, hostnames,
                                     emails, file paths, command lines)
                                                         v
                                        [Third-party LLM API - United States]
                                                         |
                                               summary text returned
                                                         v
                                            [Analyst / Grafana annotation]
```

## 4. Out of Scope

- Physical security of the office and data centre
- Client-side systems and client networks
- Software development practices for client deliverables (beyond the AI summarizer script)
- Payment card processing (Tidewater does not store card data, so PCI DSS is out of scope)
- Technical penetration testing (covered by a separate OWASP Juice Shop project)

## 5. Approach and Deliverables

| # | Deliverable | Method | File |
|---|---|---|---|
| 1 | Scope (this document) | Stakeholder goals, system inventory, assumptions | `docs/01-scope.md` |
| 2 | Methodology | NIST SP 800-30 + CSF 2.0 | `docs/02-methodology.md` |
| 3 | CSF 2.0 gap assessment | Current vs target profile, 22 categories, 0-5 maturity | `docs/03-gap-assessment.md`, workbook |
| 4 | Risk register | 12 risks, L x I scoring, owners, treatment, residual risk | `docs/04-risk-register.md`, workbook |
| 5 | Privacy impact assessment | PIPEDA 10 fair information principles | `docs/05-privacy-impact-assessment.md` |
| 6 | Third-party risk assessment | Vendor tiering + due-diligence questionnaire | `docs/06-third-party-risk-assessment.md` |
| 7 | AI acceptable use policy | Policy development | `policies/ai-acceptable-use-policy.md` |
| 8 | Access control policy | Policy development | `policies/access-control-policy.md` |
| 9 | IR playbook + tabletop | NIST SP 800-61 Rev. 3, CISA CTEP format | `incident-response/` |
| 10 | Executive dashboard | Power BI on the risk register | `dashboard/` |

## 6. Assumptions and Limitations

1. **Fictional organization.** Business details, headcount and client contracts are invented to make the assessment realistic.
2. **Lab = production.** The IAM lab and SOC lab are treated as Tidewater's production environment. Components still being built (Wazuh, Grafana, NetAlertX, AI summarizer) are assessed **as designed**.
3. **Simulated interviews.** Evidence for governance categories (policies, roles, reporting) is based on simulated interviews with the IT Manager and CEO, not on real documents.
4. **Deliberate weaknesses.** Some findings (shared admin accounts, plain-text API key, optional MFA) reflect common small-business conditions and were configured or assumed so the assessment has realistic gaps.
5. **Generic LLM vendor.** The LLM provider is not named. The third-party assessment uses typical enterprise vs consumer API terms. A real assessment would review the actual contract, data processing agreement and SOC 2 report.
6. **Point-in-time.** Ratings reflect December 2026. Canadian privacy law is changing: Bill C-36 (Protecting Privacy and Consumer Data Act) was tabled in 2026 to replace Part 1 of PIPEDA but had not passed when this was written, so PIPEDA is the law applied.
7. **Not legal advice.** Privacy conclusions are an assessor's analysis for a portfolio exercise.

## 7. Stakeholders (simulated)

| Role | Interest |
|---|---|
| CEO | Risk appetite, client trust, budget approval |
| IT Manager | Owns most technical risks; sponsor of the assessment |
| Security Analyst / SOC Lead | Runs Wazuh and the AI summarizer |
| Privacy Officer (to be named) | PIPEDA accountability; owner of the PIA |
| Clients | Expect their customers' personal information to be protected |
