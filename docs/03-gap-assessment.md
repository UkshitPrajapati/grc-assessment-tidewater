# 03 - NIST CSF 2.0 Gap Assessment

**Organization:** Tidewater Analytics Inc. (fictional)  
**Framework:** NIST Cybersecurity Framework 2.0, all 6 Functions and 22 Categories  
**Scale:** 0 Not performed, 1 Initial, 2 Repeatable, 3 Defined, 4 Managed, 5 Optimized (see [methodology](02-methodology.md))  
**Full working file:** [`workbook/GRC_Assessment_Tidewater.xlsx`](../workbook/GRC_Assessment_Tidewater.xlsx)

## Summary by Function

| Function | Categories | Avg Current | Avg Target | Avg Gap | High-priority gaps |
|---|---|---|---|---|---|
| Govern | 6 | 0.5 | 2.8 | 2.3 | 4 |
| Identify | 3 | 0.7 | 2.7 | 2.0 | 0 |
| Protect | 5 | 1.4 | 3.2 | 1.8 | 3 |
| Detect | 2 | 2.0 | 3.5 | 1.5 | 1 |
| Respond | 4 | 0.8 | 3.0 | 2.2 | 2 |
| Recover | 2 | 0.0 | 2.5 | 2.5 | 1 |
| **Overall** | **22** | **0.9** | **3.0** | **2.1** | **11** |

## Key Observations

1. **Govern is the weakest Function (avg 0.5).** Tidewater has tools (Wazuh, AD, Entra ID) but almost no governance around them: no risk method, no named privacy officer, no vendor process. This matches the CSF 2.0 design choice of putting Govern at the centre: tooling without governance does not produce a managed program.
2. **The AI summarizer was adopted outside any process.** It touches four categories at once (GV.SC, PR.DS, DE.AE, RS.CO). One analyst's productivity tool created the organization's largest privacy exposure.
3. **Detect is the strongest Function (avg 2.0)** because the SOC lab gives real monitoring capability. The gap is in how alerts are analysed, not whether they are collected.
4. **Recover is at 0.** There is no tested way to restore the single domain controller, which is the single point of failure for every user sign-in.
5. **Targets are deliberately modest (avg 3.0, 'Defined').** For a 40-person firm, documented and followed practices are a realistic 12-month goal; 'Managed' (4) is targeted only where risk is highest (PR.AA, DE.CM).

## Current vs Target Profile (all 22 Categories)

| CSF ID | Category | Current | Target | Gap | Priority | Linked Risks |
|---|---|---|---|---|---|---|
| GV.OC | Organizational Context | 1 | 3 | 2 | Medium | R01 |
| GV.RM | Risk Management Strategy | 0 | 3 | 3 | High | R01, R02, R04 |
| GV.RR | Roles, Responsibilities, and Authorities | 1 | 3 | 2 | High | R01, R04 |
| GV.PO | Policy | 1 | 3 | 2 | High | R04, R05, R12 |
| GV.OV | Oversight | 0 | 2 | 2 | Medium | R04 |
| GV.SC | Cybersecurity Supply Chain Risk Management | 0 | 3 | 3 | High | R01, R02 |
| ID.AM | Asset Management | 1 | 3 | 2 | Medium | R10 |
| ID.RA | Risk Assessment | 1 | 3 | 2 | Medium | R02, R03 |
| ID.IM | Improvement | 0 | 2 | 2 | Low | R08 |
| PR.AA | Identity Management, Authentication, and Access Control | 2 | 4 | 2 | High | R05, R06 |
| PR.AT | Awareness and Training | 1 | 3 | 2 | Medium | R12 |
| PR.DS | Data Security | 1 | 3 | 2 | High | R01, R07 |
| PR.PS | Platform Security | 2 | 3 | 1 | Medium | R07 |
| PR.IR | Technology Infrastructure Resilience | 1 | 3 | 2 | High | R09 |
| DE.CM | Continuous Monitoring | 2 | 4 | 2 | Medium | R10, R11 |
| DE.AE | Adverse Event Analysis | 2 | 3 | 1 | High | R03, R04 |
| RS.MA | Incident Management | 1 | 3 | 2 | High | R08 |
| RS.AN | Incident Analysis | 1 | 3 | 2 | Medium | R08 |
| RS.CO | Incident Response Reporting and Communication | 0 | 3 | 3 | High | R01, R08 |
| RS.MI | Incident Mitigation | 1 | 3 | 2 | Medium | R07, R08 |
| RC.RP | Incident Recovery Plan Execution | 0 | 3 | 3 | High | R09 |
| RC.CO | Incident Recovery Communication | 0 | 2 | 2 | Low | R08 |

## Detailed Findings and Recommendations

### Govern

**GV.OC Organizational Context** (Current 1 -> Target 3, Priority: Medium)

- *Observation:* Mission and client obligations are understood informally. Legal and contractual cybersecurity and privacy requirements (PIPEDA, client contracts) are not recorded in one place.
- *Recommendation:* Document a one-page cybersecurity context statement: mission, critical services, stakeholders, and a register of legal, regulatory and contractual requirements.

**GV.RM Risk Management Strategy** (Current 0 -> Target 3, Priority: High)

- *Observation:* No defined risk appetite, scoring method or risk register before this assessment.
- *Recommendation:* Adopt the SP 800-30 scoring method and risk register from this project; have the CEO approve a risk appetite statement and review the register quarterly.

**GV.RR Roles, Responsibilities, and Authorities** (Current 1 -> Target 3, Priority: High)

- *Observation:* IT Manager handles security by default. No named privacy officer, no RACI for security or AI decisions.
- *Recommendation:* Name a Privacy Officer (PIPEDA Principle 1 - Accountability), define a security RACI, and assign an owner to every risk.

**GV.PO Policy** (Current 1 -> Target 3, Priority: High)

- *Observation:* An outdated IT acceptable use policy exists. No access control, AI use, incident response or privacy policy.
- *Recommendation:* Approve and publish the AI Acceptable Use Policy and Access Control Policy in this repo; set an annual review cycle.

**GV.OV Oversight** (Current 0 -> Target 2, Priority: Medium)

- *Observation:* Leadership receives no regular security reporting.
- *Recommendation:* Report the risk register heat map and top 5 risks to the CEO quarterly (Power BI dashboard).

**GV.SC Cybersecurity Supply Chain Risk Management** (Current 0 -> Target 3, Priority: High)

- *Observation:* The LLM provider was adopted by an analyst with a personal API account. No due diligence, contract review or vendor inventory.
- *Recommendation:* Run third-party risk assessments before onboarding any vendor that processes Tidewater or client data; keep a vendor inventory with risk tiers.

### Identify

**ID.AM Asset Management** (Current 1 -> Target 3, Priority: Medium)

- *Observation:* No authoritative asset inventory. NetAlertX discovered devices IT did not know about. No data inventory or classification.
- *Recommendation:* Use NetAlertX plus AD computer objects to build a hardware/software inventory; create a data inventory with a 4-level classification scheme.

**ID.RA Risk Assessment** (Current 1 -> Target 3, Priority: Medium)

- *Observation:* Vulnerabilities are reviewed ad hoc through Wazuh. No formal risk assessment had been done before this project.
- *Recommendation:* Repeat this risk assessment annually and whenever a new system or vendor is introduced (e.g., any new AI tool).

**ID.IM Improvement** (Current 0 -> Target 2, Priority: Low)

- *Observation:* No lessons-learned process after incidents or tests.
- *Recommendation:* Hold an after-action review after every tabletop and real incident; track actions in the risk register.

### Protect

**PR.AA Identity Management, Authentication, and Access Control** (Current 2 -> Target 4, Priority: High)

- *Observation:* AD and Entra ID are in place with security groups. MFA is not enforced for all users, two shared admin accounts exist, and access reviews are not performed.
- *Recommendation:* Enforce MFA through Conditional Access, block legacy authentication, remove shared admin accounts, separate admin accounts, and run quarterly access reviews.

**PR.AT Awareness and Training** (Current 1 -> Target 3, Priority: Medium)

- *Observation:* Onboarding includes a short security talk. No phishing simulation and no AI-use training.
- *Recommendation:* Deliver annual security awareness training plus a 30-minute AI acceptable use module; track completion.

**PR.DS Data Security** (Current 1 -> Target 3, Priority: High)

- *Observation:* Disk encryption on laptops. Security logs containing usernames, IP addresses and hostnames are sent to the LLM API without minimization. The API key is stored in plain text in the script.
- *Recommendation:* Redact or pseudonymize personal information before any LLM call; move the API key to a secrets store; define log retention.

**PR.PS Platform Security** (Current 2 -> Target 3, Priority: Medium)

- *Observation:* Windows updates are applied by policy. No secure configuration baseline; scripts are deployed without code review.
- *Recommendation:* Adopt CIS Benchmark baselines (Wazuh SCA module), require peer review for scripts that touch production data.

**PR.IR Technology Infrastructure Resilience** (Current 1 -> Target 3, Priority: High)

- *Observation:* Single domain controller. Backups exist for file shares only; AD and the Wazuh manager are not backed up.
- *Recommendation:* Add a second domain controller or a documented AD restore procedure; back up the Wazuh manager configuration and indexer snapshots.

### Detect

**DE.CM Continuous Monitoring** (Current 2 -> Target 4, Priority: Medium)

- *Observation:* Wazuh agents cover the domain controller and most workstations; some endpoints and network devices are not monitored. Grafana dashboards exist.
- *Recommendation:* Deploy agents to all endpoints, forward firewall logs, and alert on new devices found by NetAlertX.

**DE.AE Adverse Event Analysis** (Current 2 -> Target 3, Priority: High)

- *Observation:* High-severity Wazuh alerts are summarized by the LLM. Summaries are not checked against the raw alert, and log fields are passed to the model unfiltered.
- *Recommendation:* Require analysts to validate AI summaries against the raw alert before closing; treat log content as untrusted input to the model and strip instructions from it.

### Respond

**RS.MA Incident Management** (Current 1 -> Target 3, Priority: High)

- *Observation:* Incidents are handled by the IT Manager with no written plan, severity scale or escalation path.
- *Recommendation:* Approve the incident response playbook in this repo and test it twice a year with a tabletop exercise.

**RS.AN Incident Analysis** (Current 1 -> Target 3, Priority: Medium)

- *Observation:* Wazuh data supports investigation, but no documented triage or evidence-handling steps.
- *Recommendation:* Add triage and evidence-preservation steps to the playbook; keep timeline notes for each incident.

**RS.CO Incident Response Reporting and Communication** (Current 0 -> Target 3, Priority: High)

- *Observation:* No process to decide whether a breach must be reported to the Privacy Commissioner or clients.
- *Recommendation:* Add a PIPEDA breach decision step (real risk of significant harm test, breach record kept 24 months) and client notification templates.

**RS.MI Incident Mitigation** (Current 1 -> Target 3, Priority: Medium)

- *Observation:* Containment actions (disable account, isolate host) are known but not documented.
- *Recommendation:* Document containment actions, including revoking and rotating the LLM API key.

### Recover

**RC.RP Incident Recovery Plan Execution** (Current 0 -> Target 3, Priority: High)

- *Observation:* No recovery plan and no restore testing.
- *Recommendation:* Write recovery procedures for AD, M365 and the SOC stack; test a restore twice a year.

**RC.CO Incident Recovery Communication** (Current 0 -> Target 2, Priority: Low)

- *Observation:* No plan for communicating recovery status to staff and clients.
- *Recommendation:* Add recovery communication templates and a named spokesperson to the playbook.

## Roadmap

| Horizon | Actions | CSF Categories |
|---|---|---|
| 0-30 days (quick wins) | Rotate and vault the LLM API key; enforce MFA and block legacy auth; remove shared admin accounts; pause sending unredacted logs to the LLM until the PIA is complete | PR.DS, PR.AA, GV.SC |
| 30-90 days | Name a Privacy Officer; approve AI Acceptable Use, Access Control and IR policies; finish PIA and vendor assessment; add log redaction | GV.RR, GV.PO, GV.SC, RS.MA, RS.CO |
| 3-6 months | Asset and data inventory; second DC or tested AD restore; Wazuh coverage to all endpoints; first tabletop exercise | ID.AM, PR.IR, RC.RP, DE.CM |
| 6-12 months | Quarterly risk reporting to CEO via dashboard; access reviews; AI summary accuracy KPI; repeat assessment | GV.OV, GV.RM, ID.IM, DE.AE |
