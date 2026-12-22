# 04 - Risk Register

**Organization:** Tidewater Analytics Inc. (fictional)  
**Method:** NIST SP 800-30 Rev. 1, qualitative likelihood and impact mapped to 1-5; score = L x I (1-25)  
**Bands:** Critical 20-25 | High 12-19 | Moderate 6-11 | Low 1-5  
**Full working file:** [`workbook/GRC_Assessment_Tidewater.xlsx`](../workbook/GRC_Assessment_Tidewater.xlsx) (Risk Register and Heat Map tabs)

## Summary

| Rating | Inherent | Residual (after treatment) |
|---|---|---|
| Critical | 1 | 0 |
| High | 8 | 0 |
| Moderate | 3 | 8 |
| Low | 0 | 4 |
| **Total score** | **157** | **67** (57% reduction) |

## Register

| ID | Risk | CSF | Owner | L | I | Inherent | Treatment | Res. L | Res. I | Residual | Target |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | Personal information sent to LLM provider without assessment | PR.DS | Privacy Officer | 4 | 4 | 16 High | Mitigate | 2 | 3 | 6 Moderate | 2027-03-31 |
| R02 | LLM provider retains, trains on, or stores data outside Canada | GV.SC | IT Manager | 3 | 4 | 12 High | Mitigate | 2 | 3 | 6 Moderate | 2027-03-31 |
| R03 | Prompt injection through attacker-controlled log fields | DE.AE | SOC Lead | 3 | 4 | 12 High | Mitigate | 2 | 3 | 6 Moderate | 2027-04-30 |
| R04 | Over-reliance on AI alert summaries | GV.RR | SOC Lead | 3 | 4 | 12 High | Mitigate | 2 | 3 | 6 Moderate | 2027-02-28 |
| R05 | Shared and over-privileged administrator accounts | PR.AA | IT Manager | 4 | 5 | 20 Critical | Mitigate | 2 | 4 | 8 Moderate | 2027-01-31 |
| R06 | MFA not enforced for all cloud accounts | PR.AA | IT Manager | 4 | 4 | 16 High | Mitigate | 1 | 4 | 4 Low | 2027-01-31 |
| R07 | LLM API key stored in plain text | PR.DS | SOC Lead | 3 | 3 | 9 Moderate | Mitigate | 1 | 3 | 3 Low | 2027-01-15 |
| R08 | No documented or tested incident response plan | RS.MA | IT Manager | 3 | 5 | 15 High | Mitigate | 2 | 4 | 8 Moderate | 2027-03-31 |
| R09 | Single domain controller and untested backups | PR.IR | IT Manager | 3 | 5 | 15 High | Mitigate | 2 | 3 | 6 Moderate | 2027-04-30 |
| R10 | Incomplete asset inventory | ID.AM | IT Manager | 3 | 3 | 9 Moderate | Mitigate | 2 | 2 | 4 Low | 2027-02-28 |
| R11 | Monitoring coverage and log retention gaps | DE.CM | SOC Lead | 3 | 3 | 9 Moderate | Mitigate | 2 | 2 | 4 Low | 2027-03-31 |
| R12 | Shadow AI use by staff | PR.AT | Privacy Officer | 4 | 3 | 12 High | Mitigate | 2 | 3 | 6 Moderate | 2027-02-28 |

## Risk Details

### R01 - Personal information sent to LLM provider without assessment

- **Scenario:** Wazuh alerts containing usernames, IP addresses, hostnames and email addresses are sent to a third-party LLM API with no PIA, contract or minimization, which could cause an unauthorized disclosure and PIPEDA non-compliance.
- **CSF category:** PR.DS (Protect) | **Owner:** Privacy Officer
- **Inherent:** L4 x I4 = 16 (High)
- **Treatment (Mitigate):** Complete the PIA; redact/pseudonymize PI before API calls; sign enterprise terms with a data processing agreement; update privacy notice.
- **Residual:** L2 x I3 = 6 (Moderate) | **Target date:** 2027-03-31

### R02 - LLM provider retains, trains on, or stores data outside Canada

- **Scenario:** The provider's default terms allow retention of prompts and storage in the United States, which could expose client data and creates cross-border transfer obligations.
- **CSF category:** GV.SC (Govern) | **Owner:** IT Manager
- **Inherent:** L3 x I4 = 12 (High)
- **Treatment (Mitigate):** Choose an enterprise tier with zero data retention and no training on inputs; document cross-border transfer in the privacy notice; review the provider's SOC 2 Type II report annually.
- **Residual:** L2 x I3 = 6 (Moderate) | **Target date:** 2027-03-31

### R03 - Prompt injection through attacker-controlled log fields

- **Scenario:** An attacker places instructions in fields that end up in logs (user agent, hostname, file name). The LLM follows them and produces a misleading summary, so a real attack is dismissed.
- **CSF category:** DE.AE (Detect) | **Owner:** SOC Lead
- **Inherent:** L3 x I4 = 12 (High)
- **Treatment (Mitigate):** Treat log fields as untrusted; strip or encode them; use a fixed system prompt; show raw severity next to the summary; never let model output close an alert automatically.
- **Residual:** L2 x I3 = 6 (Moderate) | **Target date:** 2027-04-30

### R04 - Over-reliance on AI alert summaries

- **Scenario:** Analysts accept inaccurate or incomplete AI summaries without checking the raw alert, so true positives are missed.
- **CSF category:** GV.RR (Govern) | **Owner:** SOC Lead
- **Inherent:** L3 x I4 = 12 (High)
- **Treatment (Mitigate):** Human-in-the-loop rule in the AI Acceptable Use Policy; monthly sample review of 20 summaries for accuracy; track a summary error rate KPI.
- **Residual:** L2 x I3 = 6 (Moderate) | **Target date:** 2027-02-28

### R05 - Shared and over-privileged administrator accounts

- **Scenario:** Two shared Domain Admin accounts and daily-use accounts with admin rights mean a single phished password could give full domain control with no accountability.
- **CSF category:** PR.AA (Protect) | **Owner:** IT Manager
- **Inherent:** L4 x I5 = 20 (Critical)
- **Treatment (Mitigate):** Remove shared accounts; create named, separate admin accounts; apply least privilege and an admin tier model; quarterly access reviews.
- **Residual:** L2 x I4 = 8 (Moderate) | **Target date:** 2027-01-31

### R06 - MFA not enforced for all cloud accounts

- **Scenario:** MFA is optional in Entra ID and legacy authentication is allowed, so password spraying or phishing could compromise M365 mailboxes and files.
- **CSF category:** PR.AA (Protect) | **Owner:** IT Manager
- **Inherent:** L4 x I4 = 16 (High)
- **Treatment (Mitigate):** Conditional Access policy requiring MFA for all users, block legacy authentication, phishing-resistant MFA for admins.
- **Residual:** L1 x I4 = 4 (Low) | **Target date:** 2027-01-31

### R07 - LLM API key stored in plain text

- **Scenario:** The API key is hard-coded in the Python summarizer and was committed to a repository. If leaked, it allows misuse of the account, unexpected charges and access to request history.
- **CSF category:** PR.DS (Protect) | **Owner:** SOC Lead
- **Inherent:** L3 x I3 = 9 (Moderate)
- **Treatment (Mitigate):** Rotate the key; move it to environment variables or a secrets manager; enable secret scanning; set usage limits and alerts at the provider.
- **Residual:** L1 x I3 = 3 (Low) | **Target date:** 2027-01-15

### R08 - No documented or tested incident response plan

- **Scenario:** Without a plan, severity scale or breach-reporting process, response to an incident would be slow and could miss PIPEDA reporting obligations.
- **CSF category:** RS.MA (Respond) | **Owner:** IT Manager
- **Inherent:** L3 x I5 = 15 (High)
- **Treatment (Mitigate):** Approve the IR playbook; run the tabletop exercise twice a year; add breach-reporting decision steps and templates.
- **Residual:** L2 x I4 = 8 (Moderate) | **Target date:** 2027-03-31

### R09 - Single domain controller and untested backups

- **Scenario:** Failure or ransomware encryption of the only domain controller would stop sign-in for all staff, and AD and Wazuh have no tested restore path.
- **CSF category:** PR.IR (Protect) | **Owner:** IT Manager
- **Inherent:** L3 x I5 = 15 (High)
- **Treatment (Mitigate):** Add a second DC or document and test an AD restore; back up Wazuh configuration and snapshots; keep one offline backup copy.
- **Residual:** L2 x I3 = 6 (Moderate) | **Target date:** 2027-04-30

### R10 - Incomplete asset inventory

- **Scenario:** Unknown devices on the network (found by NetAlertX) are unpatched and unmonitored and could be used as an entry point.
- **CSF category:** ID.AM (Identify) | **Owner:** IT Manager
- **Inherent:** L3 x I3 = 9 (Moderate)
- **Treatment (Mitigate):** Reconcile NetAlertX, AD and Wazuh agent lists monthly; alert on new devices; remove or register unknown devices.
- **Residual:** L2 x I2 = 4 (Low) | **Target date:** 2027-02-28

### R11 - Monitoring coverage and log retention gaps

- **Scenario:** Some endpoints and the firewall do not send logs to Wazuh and retention is not defined, so an intrusion could go undetected or evidence could be lost.
- **CSF category:** DE.CM (Detect) | **Owner:** SOC Lead
- **Inherent:** L3 x I3 = 9 (Moderate)
- **Treatment (Mitigate):** Deploy agents to all endpoints; forward firewall logs; set 12-month retention (90 days hot); review coverage monthly.
- **Residual:** L2 x I2 = 4 (Low) | **Target date:** 2027-03-31

### R12 - Shadow AI use by staff

- **Scenario:** Staff paste client data into free consumer AI tools because there is no AI policy or approved tool list, which could disclose client personal information.
- **CSF category:** PR.AT (Protect) | **Owner:** Privacy Officer
- **Inherent:** L4 x I3 = 12 (High)
- **Treatment (Mitigate):** Publish the AI Acceptable Use Policy with an approved tool list; deliver AI training; block unapproved AI sites at the web filter where practical.
- **Residual:** L2 x I3 = 6 (Moderate) | **Target date:** 2027-02-28

## Notes on Scoring

- Residual scores are *planned* values that assume the treatment is fully implemented. They must be re-rated with evidence once each action closes.
- Impact was rated on the worst credible outcome for Tidewater **and** for the individuals whose information is involved, as PIPEDA requires organizations to consider harm to individuals, not only business impact.
- R05 is the only Critical risk: shared Domain Admin credentials combine high likelihood (phishing is common) with maximum impact (full domain control).
