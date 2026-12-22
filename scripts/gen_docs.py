import sys, csv
sys.path.insert(0, ".")
import data as D

ROOT = ".."
FUNCS = ["Govern", "Identify", "Protect", "Detect", "Respond", "Recover"]
cat_fn = {g[0]: g[1] for g in D.GAP}

# ---------- CSVs for Power BI ----------
with open(f"{ROOT}/dashboard/data/gap_assessment.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["CSF_ID", "Function", "Category", "Current", "Target", "Gap", "Priority", "Linked_Risks"])
    for g in D.GAP:
        w.writerow([g[0], g[1], g[2], g[3], g[4], g[4] - g[3], g[7], g[8]])
with open(f"{ROOT}/dashboard/data/risk_register.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Risk_ID", "Title", "CSF_Category", "CSF_Function", "Owner", "Likelihood", "Impact",
                "Inherent_Score", "Inherent_Rating", "Treatment", "Residual_Likelihood", "Residual_Impact",
                "Residual_Score", "Residual_Rating", "Status", "Target_Date"])
    for r in D.RISKS:
        inh, res = r[5] * r[6], r[9] * r[10]
        w.writerow([r[0], r[1], r[3], cat_fn[r[3]], r[4], r[5], r[6], inh, D.band(inh), r[7], r[9], r[10],
                    res, D.band(res), r[11], r[12]])

# ---------- Gap assessment markdown ----------
def avg(xs): return sum(xs) / len(xs)
lines = ["# 03 - NIST CSF 2.0 Gap Assessment", "",
         f"**Organization:** {D.COMPANY}  ",
         "**Framework:** NIST Cybersecurity Framework 2.0, all 6 Functions and 22 Categories  ",
         "**Scale:** 0 Not performed, 1 Initial, 2 Repeatable, 3 Defined, 4 Managed, 5 Optimized (see [methodology](02-methodology.md))  ",
         "**Full working file:** [`workbook/GRC_Assessment_Tidewater.xlsx`](../workbook/GRC_Assessment_Tidewater.xlsx)", "",
         "## Summary by Function", "",
         "| Function | Categories | Avg Current | Avg Target | Avg Gap | High-priority gaps |",
         "|---|---|---|---|---|---|"]
for fn in FUNCS:
    gs = [g for g in D.GAP if g[1] == fn]
    lines.append(f"| {fn} | {len(gs)} | {avg([g[3] for g in gs]):.1f} | {avg([g[4] for g in gs]):.1f} | "
                 f"{avg([g[4]-g[3] for g in gs]):.1f} | {sum(1 for g in gs if g[7]=='High')} |")
lines.append(f"| **Overall** | **{len(D.GAP)}** | **{avg([g[3] for g in D.GAP]):.1f}** | **{avg([g[4] for g in D.GAP]):.1f}** | "
             f"**{avg([g[4]-g[3] for g in D.GAP]):.1f}** | **{sum(1 for g in D.GAP if g[7]=='High')}** |")
lines += ["", "## Key Observations", "",
          "1. **Govern is the weakest Function (avg 0.5).** Tidewater has tools (Wazuh, AD, Entra ID) but almost no governance around them: no risk method, no named privacy officer, no vendor process. This matches the CSF 2.0 design choice of putting Govern at the centre: tooling without governance does not produce a managed program.",
          "2. **The AI summarizer was adopted outside any process.** It touches four categories at once (GV.SC, PR.DS, DE.AE, RS.CO). One analyst's productivity tool created the organization's largest privacy exposure.",
          "3. **Detect is the strongest Function (avg 2.0)** because the SOC lab gives real monitoring capability. The gap is in how alerts are analysed, not whether they are collected.",
          "4. **Recover is at 0.** There is no tested way to restore the single domain controller, which is the single point of failure for every user sign-in.",
          "5. **Targets are deliberately modest (avg 3.0, 'Defined').** For a 40-person firm, documented and followed practices are a realistic 12-month goal; 'Managed' (4) is targeted only where risk is highest (PR.AA, DE.CM).", "",
          "## Current vs Target Profile (all 22 Categories)", "",
          "| CSF ID | Category | Current | Target | Gap | Priority | Linked Risks |",
          "|---|---|---|---|---|---|---|"]
for g in D.GAP:
    lines.append(f"| {g[0]} | {g[2]} | {g[3]} | {g[4]} | {g[4]-g[3]} | {g[7]} | {g[8].replace(';', ', ')} |")
lines += ["", "## Detailed Findings and Recommendations", ""]
for fn in FUNCS:
    lines += [f"### {fn}", ""]
    for g in [x for x in D.GAP if x[1] == fn]:
        lines += [f"**{g[0]} {g[2]}** (Current {g[3]} -> Target {g[4]}, Priority: {g[7]})", "",
                  f"- *Observation:* {g[5]}", f"- *Recommendation:* {g[6]}", ""]
lines += ["## Roadmap", "",
          "| Horizon | Actions | CSF Categories |", "|---|---|---|",
          "| 0-30 days (quick wins) | Rotate and vault the LLM API key; enforce MFA and block legacy auth; remove shared admin accounts; pause sending unredacted logs to the LLM until the PIA is complete | PR.DS, PR.AA, GV.SC |",
          "| 30-90 days | Name a Privacy Officer; approve AI Acceptable Use, Access Control and IR policies; finish PIA and vendor assessment; add log redaction | GV.RR, GV.PO, GV.SC, RS.MA, RS.CO |",
          "| 3-6 months | Asset and data inventory; second DC or tested AD restore; Wazuh coverage to all endpoints; first tabletop exercise | ID.AM, PR.IR, RC.RP, DE.CM |",
          "| 6-12 months | Quarterly risk reporting to CEO via dashboard; access reviews; AI summary accuracy KPI; repeat assessment | GV.OV, GV.RM, ID.IM, DE.AE |", ""]
open(f"{ROOT}/docs/03-gap-assessment.md", "w").write("\n".join(lines))

# ---------- Risk register markdown ----------
inh = [r[5]*r[6] for r in D.RISKS]; res = [r[9]*r[10] for r in D.RISKS]
cnt = lambda xs, b: sum(1 for x in xs if D.band(x) == b)
lines = ["# 04 - Risk Register", "",
         f"**Organization:** {D.COMPANY}  ",
         "**Method:** NIST SP 800-30 Rev. 1, qualitative likelihood and impact mapped to 1-5; score = L x I (1-25)  ",
         "**Bands:** Critical 20-25 | High 12-19 | Moderate 6-11 | Low 1-5  ",
         "**Full working file:** [`workbook/GRC_Assessment_Tidewater.xlsx`](../workbook/GRC_Assessment_Tidewater.xlsx) (Risk Register and Heat Map tabs)", "",
         "## Summary", "",
         "| Rating | Inherent | Residual (after treatment) |", "|---|---|---|"]
for b in ["Critical", "High", "Moderate", "Low"]:
    lines.append(f"| {b} | {cnt(inh, b)} | {cnt(res, b)} |")
lines += [f"| **Total score** | **{sum(inh)}** | **{sum(res)}** ({(1-sum(res)/sum(inh))*100:.0f}% reduction) |", "",
          "## Register", "",
          "| ID | Risk | CSF | Owner | L | I | Inherent | Treatment | Res. L | Res. I | Residual | Target |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r, a, b in zip(D.RISKS, inh, res):
    lines.append(f"| {r[0]} | {r[1]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {a} {D.band(a)} | {r[7]} | {r[9]} | {r[10]} | {b} {D.band(b)} | {r[12]} |")
lines += ["", "## Risk Details", ""]
for r, a, b in zip(D.RISKS, inh, res):
    lines += [f"### {r[0]} - {r[1]}", "",
              f"- **Scenario:** {r[2]}",
              f"- **CSF category:** {r[3]} ({cat_fn[r[3]]}) | **Owner:** {r[4]}",
              f"- **Inherent:** L{r[5]} x I{r[6]} = {a} ({D.band(a)})",
              f"- **Treatment ({r[7]}):** {r[8]}",
              f"- **Residual:** L{r[9]} x I{r[10]} = {b} ({D.band(b)}) | **Target date:** {r[12]}", ""]
lines += ["## Notes on Scoring", "",
          "- Residual scores are *planned* values that assume the treatment is fully implemented. They must be re-rated with evidence once each action closes.",
          "- Impact was rated on the worst credible outcome for Tidewater **and** for the individuals whose information is involved, as PIPEDA requires organizations to consider harm to individuals, not only business impact.",
          "- R05 is the only Critical risk: shared Domain Admin credentials combine high likelihood (phishing is common) with maximum impact (full domain control)."]
open(f"{ROOT}/docs/04-risk-register.md", "w").write("\n".join(lines) + "\n")
print("docs generated")
