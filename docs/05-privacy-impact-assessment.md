# 05 - Privacy Impact Assessment: AI Alert Summarizer

| | |
|---|---|
| **Program / activity** | Sending Wazuh security alerts to a third-party LLM API for plain-language summaries |
| **Organization** | Tidewater Analytics Inc. (fictional) |
| **Legislation** | PIPEDA, Part 1 and Schedule 1; Breach of Security Safeguards Regulations |
| **PIA owner** | Privacy Officer (to be named) |
| **Prepared by** | Ukshit Prajapati |
| **Status** | Draft for approval, December 2026 |

> Structure adapted from the Government of Canada PIA template and Office of the Privacy Commissioner of Canada (OPC) and BC OIPC private-sector PIA guidance. Not legal advice.

## 1. Executive Summary

The AI Alert Summarizer sends raw security alerts to a US-hosted LLM provider. Those alerts contain **personal information** about employees and, occasionally, client customers. The activity started without a PIA, a contract with privacy terms, or notice to employees.

**Conclusion:** The purpose (faster detection of security incidents) is legitimate and reasonable under PIPEDA, but the current implementation is **not compliant** with the Accountability, Limiting Collection, Openness and Safeguards principles. Overall privacy risk is **High**. It can be reduced to **Moderate/Low** with five conditions (Section 8). Until conditions 1-3 are met, the summarizer should run only on **redacted** alerts.

## 2. Description of the Activity

- **What:** A Python script queries the Wazuh API every 5 minutes for alerts at level 10 or higher, sends each alert's JSON to the LLM API with a prompt asking for a summary and suggested next steps, and displays the result to the analyst.
- **Why:** One part-time analyst cannot read every raw alert; summaries cut triage time.
- **Who:** The Security Analyst operates it. The LLM provider processes the data. About 40 employees are affected; client customers are affected only when their data appears in file paths or logs.
- **Volume:** About 50-150 alerts per day.

### Data flow
| Step | From | To | Data | Location |
|---|---|---|---|---|
| 1 | Endpoints, DC | Wazuh manager | Full event logs | Canada (Tidewater) |
| 2 | Wazuh | Summarizer script | High-severity alert JSON | Canada (Tidewater) |
| 3 | Summarizer | **LLM provider API** | Alert JSON + prompt | **United States** |
| 4 | LLM provider | Summarizer | Summary text | US -> Canada |
| 5 | Summarizer | Analyst / Grafana | Summary | Canada |

## 3. Personal Information Inventory

| Data element | Example | Whose | Personal information? | Sensitivity |
|---|---|---|---|---|
| Usernames / UPNs | `j.smith@tidewater.ca` | Employees | Yes, directly identifies | Medium |
| Source/destination IP addresses | `10.0.4.23`, home IP of remote worker | Employees | Yes when linkable to a person | Medium |
| Hostnames | `TW-LT-JSMITH` | Employees | Yes, often contains a name | Low-Medium |
| Command lines and process names | `powershell.exe -enc ...` | Employees | Can reveal behaviour | Medium |
| File paths and names | `C:\Users\jsmith\Clients\LoyaltyExport_Nov.csv` | Employees, client customers | Yes; may reveal client data or personal matters | Medium-High |
| Web URLs / DNS queries | Browsing destinations | Employees | Yes; can reveal health, religion, etc. | **High** |
| Authentication events | Failed logins, times, locations | Employees | Yes; reveals work patterns | Medium |

Monitoring logs are **employee personal information**. Under PIPEDA, federal-work employee data is covered; for provincially regulated employers like Tidewater, employee data is generally outside PIPEDA, **but** client customer data that appears in alerts is within it. Tidewater will apply PIPEDA principles to all data in the pipeline as a matter of policy, which is the more defensible position and what clients expect.

## 4. Analysis Against PIPEDA's 10 Fair Information Principles

| # | Principle | Current state | Compliant? | Gap / risk |
|---|---|---|---|---|
| 1 | **Accountability** | No named privacy officer. No contract with the LLM provider beyond click-through consumer terms. | No | PIPEDA keeps Tidewater accountable for information transferred to a third party for processing; it must use contractual or other means to ensure comparable protection. |
| 2 | **Identifying Purposes** | Purpose (security monitoring) is clear internally but not documented. | Partial | Document the purpose in the privacy notice and this PIA. |
| 3 | **Consent** | Employees were not told logs go to an external AI service. | Partial | Monitoring for security is within reasonable expectations, but **transfer to a foreign processor requires notice**. Update the employee privacy notice. |
| 4 | **Limiting Collection** | Entire alert JSON sent, including fields the model does not need. | No | Send only fields needed for a summary; pseudonymize identifiers. |
| 5 | **Limiting Use, Disclosure, Retention** | Provider's default terms may retain prompts and use them to improve services. Tidewater has no retention rule for summaries. | No | Require zero/limited retention and no training on inputs; set retention for summaries (90 days). |
| 6 | **Accuracy** | AI summaries may be wrong; decisions could be made about an employee based on an inaccurate summary. | Partial | Human validation required before any action affecting an individual (see AI Acceptable Use Policy). |
| 7 | **Safeguards** | TLS in transit. API key in plain text in the script and a repository. No access logging on the script. | No | Vault the key, restrict who can run the script, log every API call, review the provider's security attestations. |
| 8 | **Openness** | No public or internal statement about AI use. | No | Mention AI-assisted security monitoring and foreign processing in the privacy notice. |
| 9 | **Individual Access** | No process to tell an employee what data about them was processed. | Partial | Route access requests through the Privacy Officer; keep a record of what is sent (redacted log). |
| 10 | **Challenging Compliance** | No complaint process. | Partial | Privacy Officer contact in the privacy notice. |

## 5. Cross-Border Transfer

The provider processes data in the United States. Under OPC guidance on cross-border processing, a transfer for processing is a *use* of the information, not a disclosure requiring new consent, but Tidewater must:

- remain accountable and protect the information by contract;
- be **transparent** that information may be processed in another country and may be accessible to that country's courts, law enforcement and national security authorities.

**Upcoming change:** Bill C-36, the proposed *Protecting Privacy and Consumer Data Act* (tabled 2026, not yet law at the time of writing), would require organizations to assess privacy risks and apply mitigation **before** transferring personal information outside Canada. Completing this PIA now positions Tidewater for that requirement.

## 6. AI-Specific Privacy Risks

Drawing on the OPC's *Principles for responsible, trustworthy and privacy-protective generative AI technologies* (2023):

| Risk | Description |
|---|---|
| Model training on inputs | Prompts could be used to train or improve the provider's models, making employee or client data part of a system Tidewater does not control. |
| Prompt injection | An attacker can put text in a log field that instructs the model to hide or downplay activity (see risk R03). |
| Inference | Combining many alerts about one user lets the model or provider infer sensitive patterns (working hours, browsing habits). |
| Hallucination | A summary may state something false about an employee (e.g., "user ran malware") that is acted on. |
| Function creep | Summaries could later be used for productivity or performance monitoring, a new purpose employees did not expect. |

## 7. Privacy Risk Rating

| Risk | Likelihood | Impact | Inherent | With conditions met |
|---|---|---|---|---|
| Unauthorized disclosure via provider retention/training | 3 | 4 | 12 High | 2 x 3 = 6 Moderate |
| Over-collection (full alert JSON) | 5 | 3 | 15 High | 2 x 2 = 4 Low |
| Lack of transparency to employees | 5 | 2 | 10 Moderate | 1 x 2 = 2 Low |
| Inaccurate summary affects an individual | 3 | 3 | 9 Moderate | 2 x 2 = 4 Low |
| Function creep into employee monitoring | 2 | 4 | 8 Moderate | 1 x 3 = 3 Low |

These feed risks **R01, R02, R04** and **R12** in the [risk register](04-risk-register.md).

## 8. Recommendations (Conditions of Approval)

| # | Condition | Owner | Due |
|---|---|---|---|
| 1 | **Data minimization and pseudonymization:** before the API call, replace usernames, emails and hostnames with tokens (e.g., `USER_017`) and drop URL, file-path and command-line fields unless the analyst opts in per alert. Keep the token map in Canada. | SOC Lead | 30 days |
| 2 | **Enterprise contract:** move to the provider's business/enterprise terms with a data processing agreement: no training on inputs, zero or minimal retention, breach notification within 72 hours, sub-processor list, SOC 2 Type II report. | IT Manager | 60 days |
| 3 | **Transparency:** update the employee privacy notice to describe AI-assisted security monitoring and processing in the US. | Privacy Officer | 30 days |
| 4 | **Purpose limitation:** the AI Acceptable Use Policy forbids using summaries for performance management. | Privacy Officer | 30 days |
| 5 | **Safeguards and records:** vault the API key, log every request (redacted), keep summaries 90 days, and include the pipeline in the breach response playbook (RROSH assessment, 24-month breach record). | SOC Lead | 60 days |

## 9. Breach Response Link

If personal information is exposed through this pipeline, the [IR playbook](../incident-response/ir-playbook-ai-data-exposure.md) applies. Under the Breach of Security Safeguards Regulations, Tidewater must report to the Privacy Commissioner and notify affected individuals as soon as feasible if the breach creates a **real risk of significant harm**, and must keep a record of **every** breach of security safeguards for **24 months**.

## 10. Approval

| Role | Decision | Date |
|---|---|---|
| Privacy Officer | ☐ Approved with conditions ☐ Not approved | |
| IT Manager | | |
| CEO (risk acceptance for residual risk) | | |

**Review:** annually, or when the provider, model, data fields sent, or law (e.g., Bill C-36) changes.
