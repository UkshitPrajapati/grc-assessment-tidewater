# Incident Response Playbook: AI Pipeline Data Exposure and API Key Compromise

| | |
|---|---|
| **Playbook ID** | TW-IR-PB-02 |
| **Owner** | IT Manager (Incident Commander) |
| **Framework** | NIST SP 800-61 Rev. 3 (incident response aligned to CSF 2.0) |
| **CSF 2.0 mapping** | RS.MA, RS.AN, RS.CO, RS.MI, RC.RP, RC.CO |
| **Version** | 1.0 draft, December 2026 |

## 1. Scenarios Covered

| ID | Scenario | Example trigger |
|---|---|---|
| A | **LLM API key compromised** | Key found in a public repository; provider usage spike; unexpected bill |
| B | **Personal information sent to the LLM without redaction** | Redaction filter fails; analyst sends raw client export to a chat tool |
| C | **LLM provider security incident** | Provider notifies customers of a breach affecting prompt logs |
| D | **Prompt injection / manipulated summary** | Summary says "benign" for an alert later confirmed malicious |

## 2. Roles

| Role | Person | Duties |
|---|---|---|
| Incident Commander (IC) | IT Manager | Leads response, decides severity, approves containment |
| Technical Lead | SOC Lead | Investigation, containment, evidence |
| Privacy Officer | Privacy Officer | Breach assessment (RROSH), regulator and individual notification |
| Executive | CEO | Client communication approval, resource decisions |
| Communications | CEO or delegate | Staff and client messages |

## 3. Severity Levels

| Severity | Criteria | Response time | Notify |
|---|---|---|---|
| **SEV-1 Critical** | Confirmed exposure of client customer personal information, or active attacker in the environment | Start within 1 hour | CEO, Privacy Officer immediately |
| **SEV-2 High** | Confirmed key compromise or exposure of employee personal information | Within 4 hours | CEO same day |
| **SEV-3 Medium** | Suspected exposure, no evidence of access; manipulated summary without harm | Within 1 business day | IT Manager |
| **SEV-4 Low** | Policy violation with no data exposure | Within 5 business days | Manager |

## 4. Response Phases

### 4.1 Detect and Analyse (RS.MA, RS.AN)
1. Open an incident ticket; record time of detection, reporter and initial facts. Start a timeline.
2. Assign severity (Section 3). Notify the IC.
3. **Scenario A:** check provider usage dashboard and billing for unusual volume, IPs or models; search repositories and paste sites for the key; check when and where the key was last rotated.
4. **Scenario B:** identify exactly what data was sent: query the summarizer's request log for the time window; list the fields and number of individuals affected.
5. **Scenario C:** obtain the provider's notice; determine the dates affected and whether Tidewater data was in scope; ask the provider for specifics in writing.
6. **Scenario D:** compare the AI summary with the raw Wazuh alert; search other alerts for the same injected text; re-triage all alerts summarized from the affected source.
7. Preserve evidence: export relevant Wazuh alerts, summarizer logs, provider usage reports and screenshots to the restricted incident folder. Record hashes and who collected them.

### 4.2 Contain (RS.MI)
| Action | Scenario | Owner |
|---|---|---|
| **Revoke the API key** at the provider and issue a new key stored in the secrets store | A, C | SOC Lead |
| **Stop the summarizer service** (`systemctl stop ai-summarizer`) | A, B, C, D | SOC Lead |
| Remove the key from the repository and rewrite history; enable secret scanning | A | SOC Lead |
| Request deletion of submitted data from the provider, in writing | B, C | Privacy Officer |
| Block the unapproved AI site at the web filter | B | IT Manager |
| Isolate any host linked to injected log content (Wazuh active response) | D | SOC Lead |

### 4.3 Eradicate and Recover (RC.RP)
1. Fix the root cause (redaction filter bug, key storage, input sanitisation for prompt injection).
2. Test the fix in a non-production copy with sample alerts containing personal information and injection strings.
3. Restart the summarizer with redaction confirmed; monitor usage and output closely for 7 days.
4. IC declares recovery complete.

### 4.4 Breach Assessment and Notification (RS.CO)
The Privacy Officer completes this for any incident involving personal information:

```
Was personal information under Tidewater's control involved?
 |-- No  -> Internal record only.
 |-- Yes -> Was there a breach of security safeguards (loss, unauthorized access or disclosure)?
            |-- No  -> Internal record only.
            |-- Yes -> Record the breach (keep 24 months).
                      Is there a REAL RISK OF SIGNIFICANT HARM (RROSH)?
                      Consider: sensitivity of the information + probability of misuse
                      |-- No  -> Record reasoning. Notify clients if contract requires.
                      |-- Yes -> Report to the Privacy Commissioner of Canada and notify
                                 affected individuals as soon as feasible; notify other
                                 organizations that can reduce harm; notify clients
                                 within 72 hours (contract).
```

Significant harm includes humiliation, damage to reputation or relationships, financial loss, identity theft, and negative effects on credit record, among others.

### 4.5 Post-Incident (ID.IM, RC.CO)
1. Communicate recovery status to staff and affected clients (templates in Section 6).
2. Hold an after-action review within 10 business days: what happened, what worked, what didn't, actions with owners.
3. Update the risk register, this playbook and the PIA as needed.

## 5. Checklists

**First hour (SEV-1/2)**
- [ ] Ticket opened, timeline started
- [ ] Severity assigned, IC notified
- [ ] API key revoked (if involved)
- [ ] Summarizer stopped
- [ ] Evidence preserved
- [ ] Privacy Officer engaged (if personal information involved)

**First 72 hours**
- [ ] Scope of data and individuals determined
- [ ] RROSH assessment documented
- [ ] Clients notified per contract
- [ ] OPC report and individual notices sent (if RROSH)
- [ ] Root cause identified

## 6. Communication Templates

**Internal (staff):**
> We are investigating a security incident affecting [system]. As a precaution, [action, e.g., the AI alert summarizer is offline]. Do not discuss this externally. Questions to [IC]. Next update by [time].

**Client notification:**
> On [date], Tidewater identified an incident in which [description] may have affected [type of data] relating to [client]. We [containment actions taken]. We are assessing the impact and will provide an update by [date]. Contact: [Privacy Officer, email, phone].

## 7. Contacts

| Contact | Details |
|---|---|
| Incident Commander | [IT Manager, phone] |
| Privacy Officer | [name, phone] |
| LLM provider security contact | [from contract / trust centre] |
| Office of the Privacy Commissioner of Canada | Breach report form at priv.gc.ca |
| Canadian Centre for Cyber Security | Incident reporting at cyber.gc.ca |
