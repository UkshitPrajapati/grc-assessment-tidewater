# AI Acceptable Use Policy

| | |
|---|---|
| **Policy ID** | TW-POL-007 |
| **Owner** | Privacy Officer (with IT Manager) |
| **Approved by** | CEO |
| **Version / effective** | 1.0 draft / [date of approval] |
| **Review** | Annually, or on a major change to AI tools, vendors or law |
| **CSF 2.0 mapping** | GV.PO, GV.RR, GV.SC, PR.AT, PR.DS, DE.AE |

## 1. Purpose
Tidewater wants staff to benefit from artificial intelligence (AI) tools while protecting client and employee information, meeting PIPEDA obligations and client contracts, and keeping humans accountable for decisions. This policy sets the rules for choosing and using AI tools.

## 2. Scope
Applies to all employees, contractors and interns, on any device, when using AI tools for Tidewater work. "AI tools" includes generative AI chat assistants, AI features in existing software (e.g., M365, browsers), code assistants, and AI APIs built into Tidewater scripts and systems (e.g., the AI Alert Summarizer).

## 3. Roles

| Role | Responsibility |
|---|---|
| CEO | Approves this policy; accepts residual AI risk |
| Privacy Officer | Owns this policy; reviews PIAs for AI use cases involving personal information |
| IT Manager | Maintains the Approved AI Tools list; runs third-party risk assessments of AI vendors |
| SOC Lead | Owns security-related AI systems; monitors their accuracy |
| All users | Follow this policy; report misuse or incidents |

## 4. Data Classification Rules

| Classification | Examples | Approved enterprise AI tool | Unapproved / consumer AI tool |
|---|---|---|---|
| **Public** | Published marketing content | Allowed | Allowed |
| **Internal** | Internal procedures, non-sensitive emails | Allowed | **Not allowed** |
| **Confidential** | Client data, contracts, financials, security logs, source code | Allowed **only** for use cases approved for that data, with minimization | **Not allowed** |
| **Restricted** | Client customer personal information in bulk, credentials, API keys, HR records | **Not allowed** unless a PIA approves the specific use | **Not allowed** |

## 5. Policy Statements

### 5.1 Approved tools
1. Only tools on the **Approved AI Tools list** (maintained by IT) may be used with Internal or higher data.
2. A new AI tool, plugin or API requires a request to IT, a third-party risk assessment, and a PIA if it will process personal information.
3. AI tools must be used with Tidewater-managed accounts (SSO where available), never personal accounts or personal payment cards.

### 5.2 Data protection
4. Never enter passwords, API keys, secrets or authentication tokens into any AI tool.
5. Minimize: remove or pseudonymize names, emails, account numbers and other identifiers before input whenever the task does not need them.
6. Automated pipelines that send data to AI services must redact personal information by default and log each request.

### 5.3 Human oversight and accuracy
7. **A human is accountable for every output used.** AI output must be reviewed for accuracy before it is sent to a client, used in a deliverable, or used to make a decision.
8. AI-generated security summaries must be checked against the raw alert before an alert is closed, escalated or dismissed. AI output may never close an alert automatically.
9. AI output must not be the sole basis for any decision about an individual (hiring, discipline, performance, access removal).
10. Treat content from outside Tidewater (logs, emails, web pages, documents) as **untrusted input**: it may contain instructions designed to manipulate an AI tool (prompt injection).

### 5.4 Prohibited uses
11. Using AI to monitor employee productivity or performance.
12. Generating content that impersonates a real person or misrepresents its origin to clients.
13. Uploading client data to train or fine-tune any model without written client permission.
14. Using AI tools to circumvent security controls.

### 5.5 Transparency
15. Disclose AI assistance to clients where the contract requires it or when content is presented as original analysis.
16. Tidewater's privacy notice describes AI use that involves personal information, including processing outside Canada.

### 5.6 Intellectual property
17. Check that AI-generated code and content do not reproduce third-party copyrighted or licensed material before using them in deliverables.

## 6. Incidents
Report immediately to the IT Manager if confidential or restricted data was entered into an unapproved tool, an AI tool produced harmful or seriously wrong output that was acted on, or a prompt-injection attempt is suspected. These are handled under the [IR playbook](../incident-response/ir-playbook-ai-data-exposure.md).

## 7. Training
All staff complete a 30-minute AI acceptable use module at onboarding and annually. Completion is tracked by HR.

## 8. Exceptions
Exceptions require a written request with business justification, a risk assessment, compensating controls and an expiry date (maximum 12 months), approved by the Privacy Officer and IT Manager.

## 9. Enforcement
Violations may result in removal of access to AI tools and disciplinary action up to and including termination, in line with HR policy.

## 10. Metrics
| Metric | Target |
|---|---|
| Staff AI training completion | 100% within 30 days of hire / annually |
| AI tools in use that are on the approved list | 100% |
| AI security summaries sampled for accuracy | 20 per month; error rate < 5% |
| AI-related incidents | Tracked and reviewed quarterly |

## Appendix A - Approved AI Tools (example)
| Tool | Approved data | Conditions |
|---|---|---|
| Enterprise AI assistant (SSO, no training on data) | Up to Confidential | Minimize personal information |
| LLM API for AI Alert Summarizer | Confidential (pseudonymized security alerts only) | PIA conditions met; enterprise DPA signed |
| Consumer/free AI chat tools | Public only | No Tidewater data |
