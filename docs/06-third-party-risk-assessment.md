# 06 - Third-Party Risk Assessment: LLM API Provider

| | |
|---|---|
| **Vendor** | Third-party LLM API provider (generic, US-hosted) |
| **Service** | Text generation API used by the AI Alert Summarizer |
| **Business owner** | SOC Lead |
| **Assessment date** | December 2026 |
| **CSF 2.0 link** | GV.SC (Cybersecurity Supply Chain Risk Management) |
| **Benchmark** | OSFI Guideline B-10 (Third-Party Risk Management) used as a good-practice reference; Tidewater is not OSFI-regulated |

## 1. Third-Party Risk Lifecycle

```
Planning & tiering -> Due diligence -> Contracting -> Onboarding -> Ongoing monitoring -> Offboarding
      (Sec 2)           (Sec 3-4)        (Sec 5)                      (Sec 6)            (Sec 7)
```

The provider was onboarded **without** any of these steps (an analyst used a personal account and card). This assessment is retroactive.

## 2. Inherent Risk Tiering

| Factor | Answer | Points |
|---|---|---|
| Accesses personal information? | Yes (employee and some client customer data) | 3 |
| Data volume | 50-150 records/day | 2 |
| Data leaves Canada? | Yes (US) | 3 |
| Criticality to operations | Medium (manual triage is possible if it fails) | 2 |
| Network or system access to Tidewater? | No (outbound API only) | 0 |
| Substitutability | High (several providers) | 0 |
| AI/automated decision component | Yes | 2 |
| **Total** | | **12 / 16** |

**Tiering scale:** 0-5 Low, 6-10 Medium, 11-16 High. **Result: Tier 1 - High inherent risk.** Full due diligence and a negotiated contract are required.

## 3. Due-Diligence Questionnaire

Status reflects typical **consumer vs enterprise** API terms. "Needs evidence" means Tidewater must obtain proof before approval.

| # | Domain | Question | Consumer/default tier | Enterprise tier | Status |
|---|---|---|---|---|---|
| 1 | Certifications | Current SOC 2 Type II report? ISO/IEC 27001? ISO/IEC 42001 (AI management)? | Not provided to individual users | Typically available under NDA | Needs evidence |
| 2 | Data use | Are prompts or outputs used to train models? | May be used unless opted out | Not used by default | **Gap on current tier** |
| 3 | Retention | How long are prompts and outputs retained? Is zero data retention available? | Retained for a period for abuse monitoring | Shorter or zero retention options | **Gap** |
| 4 | Location | Where is data processed and stored? Canadian or regional option? | US | Regional options sometimes offered | Gap (cross-border) |
| 5 | Sub-processors | Is there a published sub-processor list with change notification? | Not contractual | Usually contractual | Needs evidence |
| 6 | Encryption | TLS 1.2+ in transit, encryption at rest? | Yes | Yes | Likely met |
| 7 | Access control | SSO, role-based access, admin console, audit logs of API usage? | Limited | Available | Gap |
| 8 | Key management | Scoped/project API keys, usage limits, key rotation? | Basic | Available | Partially met |
| 9 | Breach notification | Contractual notice period for security incidents? | None committed | Typically defined in DPA | **Gap** |
| 10 | Incident history | Public breaches or major outages in the last 24 months? | Check status page and news | Same | Needs evidence |
| 11 | AI safety | Documented model limitations, misuse policy, prompt-injection guidance? | Published docs | Same | Met |
| 12 | Availability | Uptime SLA? | None | Usually 99.5-99.9% | Gap (low criticality) |
| 13 | Exit | Data deletion on termination, with confirmation? | Account deletion | Contractual | Gap |
| 14 | Legal | Governing law; response to government data requests; transparency report? | US law | US law; may publish transparency report | Accept with disclosure |
| 15 | Financial / concentration | Vendor viability; does Tidewater depend on one AI vendor? | n/a | n/a | Low concern (substitutable) |

## 4. Findings

| ID | Finding | Severity | Linked risk |
|---|---|---|---|
| TP-1 | Service used under consumer terms with a personal account: no DPA, no breach notice, possible training on inputs | High | R01, R02 |
| TP-2 | No independent assurance (SOC 2 / ISO 27001) reviewed | High | R02 |
| TP-3 | Personal information processed in the US without disclosure to employees | Medium | R01 |
| TP-4 | API key unmanaged, no usage limits, no audit log | Medium | R07 |
| TP-5 | No exit plan or data deletion confirmation | Low | R02 |
| TP-6 | No vendor inventory: other unapproved SaaS/AI tools likely exist | Medium | R12 |

## 5. Required Contract Terms

Before continued use, the contract or DPA must include:

1. No use of Tidewater inputs or outputs to train or improve models.
2. Zero data retention, or retention no longer than 30 days, for abuse monitoring only.
3. Security incident notification to Tidewater within **72 hours** (matches Tidewater's client contracts).
4. Published sub-processor list and advance notice of changes.
5. Annual SOC 2 Type II report (or ISO/IEC 27001 certificate) on request.
6. Data deletion on termination with written confirmation.
7. Commitment to notify Tidewater of government data requests where legally allowed.
8. Right to audit or to receive equivalent assurance.

## 6. Ongoing Monitoring

| Activity | Frequency | Owner |
|---|---|---|
| Review SOC 2 report and bridge letter | Annually | IT Manager |
| Review terms of service / DPA changes | Quarterly | Privacy Officer |
| API usage and cost anomaly review | Monthly | SOC Lead |
| Check status page and security advisories | Monthly | SOC Lead |
| Re-tier vendor | Annually or on change of data sent | IT Manager |

## 7. Exit Plan

The summarizer is non-critical: on exit, triage reverts to manual review of Wazuh alerts. Alternate options: another hosted LLM provider with Canadian data residency, or a small self-hosted open-weight model on internal hardware (removes the cross-border transfer at the cost of quality and maintenance).

## 8. Decision

| Option | Result |
|---|---|
| ☐ Approve | |
| ☑ **Approve with conditions** | Continue only with redacted alerts (PIA condition 1) until the enterprise contract (Section 5) is signed and a SOC 2 Type II report is reviewed. Target: 60 days. |
| ☐ Reject | |

**Residual risk after conditions:** Medium -> reviewed annually.

## 9. Vendor Inventory Entry

| Vendor | Service | Tier | Data | Location | Contract | Assurance | Next review |
|---|---|---|---|---|---|---|---|
| LLM API provider | Alert summaries | 1 - High | Employee + client PI (pseudonymized after fix) | US | Enterprise DPA (pending) | SOC 2 Type II (pending) | Dec 2027 |
| Microsoft | M365 / Entra ID | 1 - High | All business data | Canada region | Enterprise agreement | SOC 2 / ISO 27001 | Dec 2027 |
