# Access Control Policy

| | |
|---|---|
| **Policy ID** | TW-POL-003 |
| **Owner** | IT Manager |
| **Approved by** | CEO |
| **Version / effective** | 1.0 draft / [date of approval] |
| **Review** | Annually |
| **CSF 2.0 mapping** | PR.AA (primary), GV.RR, GV.PO, DE.CM |

## 1. Purpose
Ensure only authorized people and systems can access Tidewater information and systems, with the minimum access needed, and that access is traceable to an individual.

## 2. Scope
All Tidewater systems and identities: on-premises Active Directory, Microsoft Entra ID and Microsoft 365, the Wazuh/Grafana/NetAlertX security stack, servers, endpoints, SaaS applications, and API keys or service accounts. Applies to employees, contractors, interns and vendors.

## 3. Principles
- **Least privilege:** access is limited to what a role needs.
- **Need to know:** access to confidential data requires a business reason.
- **Separation of duties:** no single person both requests and approves their own access.
- **Unique identity:** every action is attributable to one person or one documented service account.
- **Default deny:** access not explicitly granted is denied.

## 4. Policy Statements

### 4.1 Account management (joiner, mover, leaver)
1. Accounts are created only from an approved request by the user's manager, using the role-based security groups defined in AD/Entra ID (e.g., `GRP-Analysts`, `GRP-Finance`, `GRP-IT-Admins`).
2. Permissions are assigned to **groups**, not to individual users.
3. **Movers:** access from the previous role is removed within 5 business days of a role change.
4. **Leavers:** accounts are disabled on the last working day (immediately for involuntary terminations) and deleted after 90 days. Mailboxes and files are transferred to the manager.
5. Contractor and intern accounts have an expiry date no later than the contract end date.
6. Accounts inactive for 60 days are disabled automatically.

### 4.2 Authentication
7. **Multi-factor authentication (MFA) is required for all users** for Microsoft 365, VPN/remote access and all cloud applications, enforced by Entra ID Conditional Access.
8. **Phishing-resistant MFA** (FIDO2 security key or Windows Hello for Business) is required for administrator accounts.
9. Legacy authentication protocols are blocked.
10. Passwords/passphrases: minimum 14 characters; no forced periodic change unless compromise is suspected; checked against known-breached password lists. (Aligned with NIST SP 800-63B.)
11. Accounts lock after 10 failed attempts for 15 minutes.

### 4.3 Privileged access
12. **Shared administrator accounts are prohibited.** Each administrator has a personal standard account and a separate admin account (e.g., `adm-jsmith`).
13. Admin accounts are not used for email, web browsing or day-to-day work.
14. Domain Admin membership is limited to **2 named people** plus one break-glass account whose credentials are sealed, monitored and tested quarterly.
15. Administrative tiers are separated: Tier 0 (domain controllers, Entra ID global admin), Tier 1 (servers, security stack), Tier 2 (workstations). Tier 0 credentials are used only on Tier 0 systems.
16. Privileged group membership changes generate a Wazuh alert.

### 4.4 Service accounts and secrets
17. Service accounts are documented with an owner, purpose and expiry review date; interactive logon is denied.
18. API keys and secrets (including the LLM API key) are stored in an approved secrets store or protected environment variables, **never** in source code or repositories, and are rotated at least every 12 months and immediately after suspected exposure.

### 4.5 Access reviews
19. Managers review their team's access **quarterly**; privileged and service accounts are reviewed **monthly** by the IT Manager. Evidence of review is retained for 2 years.

### 4.6 Remote and third-party access
20. Vendors receive time-limited, named accounts with MFA, approved by the IT Manager; sessions are logged.

### 4.7 Logging and monitoring
21. Authentication events, privileged actions and group changes are logged to Wazuh and retained for 12 months.

## 5. Roles

| Role | Responsibility |
|---|---|
| IT Manager | Owns policy; administers AD/Entra ID; monthly privileged reviews |
| Managers | Request and approve access; quarterly reviews |
| HR | Notifies IT of joiners, movers and leavers on time |
| SOC Lead | Monitors access-related alerts |
| Users | Protect credentials; report suspected compromise |

## 6. Exceptions
Written request with justification, compensating controls and an expiry date (max 6 months for privileged exceptions), approved by the IT Manager and recorded in the risk register.

## 7. Enforcement
Violations may lead to removal of access and disciplinary action.

## 8. Metrics

| Metric | Target |
|---|---|
| Users with MFA enforced | 100% |
| Shared admin accounts | 0 |
| Leaver accounts disabled within 24 hours | 100% |
| Quarterly access reviews completed on time | 100% |
| Secrets found in code repositories | 0 |

## 9. Testing This Policy in the IAM Lab
The author's IAM Home Lab (Active Directory + Entra ID, built following the [Identity Frontline guide](https://identityfrontline.com/blog-post-2.html)) can be used to implement and verify these statements:

| Statement | How to verify in the lab |
|---|---|
| 1-2 Role-based groups | AD Users and Computers: permissions granted to groups, not users |
| 6 Inactive accounts | `Search-ADAccount -AccountInactive -TimeSpan 60.00:00:00 -UsersOnly` |
| 7-9 MFA, legacy auth | Entra ID > Conditional Access policies; sign-in logs |
| 10-11 Password and lockout | Default Domain Policy (Group Policy Management) |
| 12, 14 No shared admins | `Get-ADGroupMember "Domain Admins"` lists named accounts only |
| 16 Alert on group changes | Windows Event ID 4728/4732/4756 forwarded to Wazuh |
