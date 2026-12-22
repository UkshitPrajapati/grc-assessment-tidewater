import sys, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.comments import Comment
sys.path.insert(0, ".")
import data as D

F = "Arial"
HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(name=F, bold=True, color="FFFFFF", size=10)
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
BODY = Font(name=F, size=10)
BLUE = Font(name=F, size=10, color="0000FF")
TITLE = Font(name=F, size=14, bold=True, color="1F3864")
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="top", wrap_text=True)

RATING_COLORS = {"Critical": "C00000", "High": "F4B183", "Moderate": "FFE699", "Low": "C6E0B4"}


def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font, cell.fill, cell.alignment, cell.border = HDR_FONT, HDR_FILL, CENTER, BORDER
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[ws.cell(row=row, column=i).column_letter].width = w
    ws.freeze_panes = ws.cell(row=row + 1, column=3)


def rating_cf(ws, rng):
    for name, color in RATING_COLORS.items():
        font = Font(name=F, color="FFFFFF", bold=True) if name == "Critical" else Font(name=F, bold=True)
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{name}"'],
                                      fill=PatternFill("solid", fgColor=color), font=font))


def rating_formula(c):
    return f'=IF({c}="","",IF({c}>=20,"Critical",IF({c}>=12,"High",IF({c}>=6,"Moderate","Low"))))'


def build(path, blank=False):
    wb = Workbook()

    # ---------- Instructions ----------
    ws = wb.active
    ws.title = "Instructions"
    ws.column_dimensions["A"].width = 110
    lines = [
        ("NIST CSF 2.0 Gap Assessment and Risk Register", TITLE),
        (f"Organization: {'[Your organization]' if blank else D.COMPANY}", Font(name=F, size=11, bold=True)),
        ("Prepared by: Ukshit Prajapati  |  Method: NIST SP 800-30 Rev. 1 (risk) + NIST CSF 2.0 (controls)", BODY),
        ("", BODY),
        ("HOW TO USE", Font(name=F, bold=True, size=11)),
        ("1. Scales tab: maturity (0-5), likelihood (1-5) and impact (1-5) definitions. Rate against these, not gut feel.", BODY),
        ("2. Gap Assessment tab: for each of the 22 CSF 2.0 categories enter Current and Target maturity (yellow cells). Gap and labels calculate automatically.", BODY),
        ("3. Risk Register tab: enter each risk as cause -> event -> consequence. Enter Likelihood and Impact before and after treatment (yellow cells). Scores and ratings calculate automatically.", BODY),
        ("4. Summary and Heat Map tabs update from the other tabs. Do not type into them.", BODY),
        ("5. Power BI: export the Gap Assessment and Risk Register tabs (or use the CSVs in /dashboard/data) as the data source.", BODY),
        ("", BODY),
        ("LEGEND", Font(name=F, bold=True, size=11)),
        ("Yellow fill = input cell you edit.  Black text = formula, do not overwrite.  Blue text = hardcoded assessor judgement.", BODY),
        ("Risk score = Likelihood x Impact (1-25). Bands: Critical 20-25, High 12-19, Moderate 6-11, Low 1-5.", BODY),
        ("Note: SP 800-30 uses qualitative levels (Very Low to Very High). They are mapped to 1-5 here so scores can be sorted and charted; the band thresholds are an assessor choice.", BODY),
        ("", BODY),
        ("DISCLAIMER: Tidewater Analytics Inc. is fictional. Its environment is modelled on the author's home labs. Ratings are assessor judgements for a portfolio exercise.", Font(name=F, size=9, italic=True)),
    ]
    for i, (t, f) in enumerate(lines, 1):
        c = ws.cell(row=i, column=1, value=t)
        c.font, c.alignment = f, Alignment(wrap_text=True)

    # ---------- Scales ----------
    sc = wb.create_sheet("Scales")
    sc["A1"] = "Rating Scales"; sc["A1"].font = TITLE
    blocks = [("Maturity (CSF category)", D.MATURITY, 3), ("Likelihood (SP 800-30 adapted)", D.LIKELIHOOD, 12),
              ("Impact (SP 800-30 adapted)", D.IMPACT, 20)]
    for title, rows, start in blocks:
        sc.cell(row=start - 1, column=1, value=title).font = Font(name=F, bold=True, size=11)
        for j, h in enumerate(["Level", "Label", "Definition"], 1):
            c = sc.cell(row=start, column=j, value=h); c.font, c.fill, c.border = HDR_FONT, HDR_FILL, BORDER
        for k, (lvl, lab, de) in enumerate(rows, 1):
            for j, v in enumerate([lvl, lab, de], 1):
                c = sc.cell(row=start + k, column=j, value=v); c.font, c.border, c.alignment = BODY, BORDER, WRAP
    sc.cell(row=28, column=1, value="Risk bands (score = L x I)").font = Font(name=F, bold=True, size=11)
    for j, h in enumerate(["Min score", "Band", "Expected response"], 1):
        c = sc.cell(row=29, column=j, value=h); c.font, c.fill, c.border = HDR_FONT, HDR_FILL, BORDER
    resp = {"Critical": "Escalate to CEO within 48 hours; treat immediately.",
            "High": "Treatment plan with owner and date within 30 days.",
            "Moderate": "Treat within 6 months or formally accept.",
            "Low": "Accept and monitor; review annually."}
    for k, (t, n) in enumerate(D.BANDS, 30):
        for j, v in enumerate([t, n, resp[n]], 1):
            c = sc.cell(row=k, column=j, value=v); c.font, c.border, c.alignment = BODY, BORDER, WRAP
    rating_cf(sc, "B30:B33")
    sc.column_dimensions["A"].width = 12; sc.column_dimensions["B"].width = 16; sc.column_dimensions["C"].width = 90
    # maturity table range for lookups: A4:B9

    # ---------- Gap Assessment ----------
    g = wb.create_sheet("Gap Assessment")
    cols = ["CSF ID", "Function", "Category", "Current (0-5)", "Target (0-5)", "Gap", "Current Level",
            "Target Level", "Observation / Evidence", "Recommendation", "Priority", "Linked Risks"]
    header(g, 1, cols, [9, 11, 30, 10, 10, 7, 13, 13, 60, 60, 10, 14])
    for r, row in enumerate(D.GAP, 2):
        cid, fn, cat, cur, tgt, obs, rec, pri, links = row
        vals = [cid, fn, cat, None if blank else cur, None if blank else tgt, None, None, None,
                "" if blank else obs, "" if blank else rec, "" if blank else pri, "" if blank else links]
        for c, v in enumerate(vals, 1):
            cell = g.cell(row=r, column=c, value=v)
            cell.font, cell.border, cell.alignment = BODY, BORDER, WRAP
        g.cell(row=r, column=6, value=f'=IF(OR(D{r}="",E{r}=""),"",E{r}-D{r})').alignment = CENTER
        g.cell(row=r, column=7, value=f'=IF(D{r}="","",INDEX(Scales!$B$4:$B$9,MATCH(D{r},Scales!$A$4:$A$9,0)))')
        g.cell(row=r, column=8, value=f'=IF(E{r}="","",INDEX(Scales!$B$4:$B$9,MATCH(E{r},Scales!$A$4:$A$9,0)))')
        for c in (4, 5):
            g.cell(row=r, column=c).fill = INPUT_FILL
            g.cell(row=r, column=c).font = BLUE
            g.cell(row=r, column=c).alignment = CENTER
        for c in (9, 10, 11, 12):
            g.cell(row=r, column=c).fill = INPUT_FILL if blank else PatternFill()
    last_g = 1 + len(D.GAP)
    dv = DataValidation(type="whole", operator="between", formula1="0", formula2="5", allow_blank=True)
    g.add_data_validation(dv); dv.add(f"D2:E{last_g}")
    dvp = DataValidation(type="list", formula1='"High,Medium,Low"', allow_blank=True)
    g.add_data_validation(dvp); dvp.add(f"K2:K{last_g}")
    g.conditional_formatting.add(f"F2:F{last_g}", CellIsRule(operator="greaterThanOrEqual", formula=["3"],
                                 fill=PatternFill("solid", fgColor="F4B183")))
    g.conditional_formatting.add(f"F2:F{last_g}", CellIsRule(operator="equal", formula=["2"],
                                 fill=PatternFill("solid", fgColor="FFE699")))
    g.auto_filter.ref = f"A1:L{last_g}"
    g.cell(row=last_g + 2, column=1, value="Source: CSF categories from NIST CSF 2.0 (NIST CSWP 29, Feb 2024), https://www.nist.gov/cyberframework. Ratings: assessor judgement against the Scales tab.").font = Font(name=F, size=9, italic=True)

    # ---------- Risk Register ----------
    rr = wb.create_sheet("Risk Register")
    cols = ["Risk ID", "Risk Title", "Description (cause -> event -> consequence)", "CSF Category", "CSF Function",
            "Owner", "Likelihood", "Impact", "Inherent Score", "Inherent Rating", "Treatment", "Treatment Plan",
            "Residual Likelihood", "Residual Impact", "Residual Score", "Residual Rating", "Risk Reduction",
            "Status", "Target Date"]
    header(rr, 1, cols, [8, 30, 55, 10, 11, 14, 10, 9, 10, 11, 11, 55, 10, 9, 10, 11, 10, 11, 12])
    risks = D.RISKS[:1] if blank else D.RISKS
    n_rows = 25 if blank else len(risks)
    for i in range(n_rows):
        r = i + 2
        if i < len(risks):
            rid, title, desc, csf, owner, L, I, trt, plan, rl, ri, status, date = risks[i]
            if blank:
                title = "EXAMPLE: " + title
            vals = {1: rid, 2: title, 3: desc, 4: csf, 6: owner, 7: L, 8: I, 11: trt, 12: plan,
                    13: rl, 14: ri, 18: status, 19: datetime.date.fromisoformat(date)}
        else:
            vals = {}
        for c in range(1, 20):
            cell = rr.cell(row=r, column=c, value=vals.get(c))
            cell.font, cell.border, cell.alignment = BODY, BORDER, WRAP
        rr.cell(row=r, column=5, value=f'=IF(D{r}="","",IFERROR(INDEX(\'Gap Assessment\'!$B$2:$B${last_g},MATCH(D{r},\'Gap Assessment\'!$A$2:$A${last_g},0)),"Check ID"))')
        rr.cell(row=r, column=9, value=f'=IF(OR(G{r}="",H{r}=""),"",G{r}*H{r})').alignment = CENTER
        rr.cell(row=r, column=10, value=rating_formula(f"I{r}")).alignment = CENTER
        rr.cell(row=r, column=15, value=f'=IF(OR(M{r}="",N{r}=""),"",M{r}*N{r})').alignment = CENTER
        rr.cell(row=r, column=16, value=rating_formula(f"O{r}")).alignment = CENTER
        rr.cell(row=r, column=17, value=f'=IF(OR(I{r}="",O{r}=""),"",I{r}-O{r})').alignment = CENTER
        rr.cell(row=r, column=19).number_format = "yyyy-mm-dd"
        for c in (7, 8, 13, 14):
            rr.cell(row=r, column=c).fill = INPUT_FILL
            rr.cell(row=r, column=c).font = BLUE
            rr.cell(row=r, column=c).alignment = CENTER
    last_r = 1 + n_rows
    rating_cf(rr, f"J2:J{last_r}"); rating_cf(rr, f"P2:P{last_r}")
    for spec, rng in [(("whole", "1", "5"), f"G2:H{last_r}"), (("whole", "1", "5"), f"M2:N{last_r}")]:
        v = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
        rr.add_data_validation(v); v.add(rng)
    for lst, col in [('"Mitigate,Transfer,Avoid,Accept"', "K"), ('"Open,In Progress,Closed,Accepted"', "R"),
                     ('"CEO,IT Manager,Privacy Officer,SOC Lead"', "F")]:
        v = DataValidation(type="list", formula1=lst, allow_blank=True)
        rr.add_data_validation(v); v.add(f"{col}2:{col}{last_r}")
    v = DataValidation(type="list", formula1=f"='Gap Assessment'!$A$2:$A${last_g}", allow_blank=True)
    rr.add_data_validation(v); v.add(f"D2:D{last_r}")
    rr.auto_filter.ref = f"A1:S{last_r}"
    rr["I1"].comment = Comment("Likelihood x Impact (1-25). Bands on Scales tab.", "Assessor")

    # ---------- Summary ----------
    s = wb.create_sheet("Summary")
    s["A1"] = "Executive Summary"; s["A1"].font = TITLE
    hdr = ["Function", "Categories", "Avg Current", "Avg Target", "Avg Gap", "High-priority gaps"]
    for j, h in enumerate(hdr, 1):
        c = s.cell(row=3, column=j, value=h); c.font, c.fill, c.border, c.alignment = HDR_FONT, HDR_FILL, BORDER, CENTER
    GA = "'Gap Assessment'"
    for k, fn in enumerate(["Govern", "Identify", "Protect", "Detect", "Respond", "Recover"], 4):
        rng = f"{GA}!$B$2:$B${last_g}"
        vals = [fn, f"=COUNTIF({rng},A{k})",
                f'=IFERROR(AVERAGEIF({rng},A{k},{GA}!$D$2:$D${last_g}),"")',
                f'=IFERROR(AVERAGEIF({rng},A{k},{GA}!$E$2:$E${last_g}),"")',
                f'=IFERROR(C{k}-D{k}*-1-2*C{k}+D{k}-D{k},"")',
                f'=COUNTIFS({rng},A{k},{GA}!$K$2:$K${last_g},"High")']
        vals[4] = f'=IFERROR(D{k}-C{k},"")'
        for j, v in enumerate(vals, 1):
            c = s.cell(row=k, column=j, value=v); c.font, c.border, c.alignment = BODY, BORDER, CENTER
            if j in (3, 4, 5): c.number_format = "0.0"
    k = 10
    vals = ["Overall", "=SUM(B4:B9)", f'=AVERAGE({GA}!$D$2:$D${last_g})', f'=AVERAGE({GA}!$E$2:$E${last_g})',
            "=D10-C10", "=SUM(F4:F9)"]
    if blank:
        vals[2] = f'=IFERROR(AVERAGE({GA}!$D$2:$D${last_g}),"")'
        vals[3] = f'=IFERROR(AVERAGE({GA}!$E$2:$E${last_g}),"")'
        vals[4] = '=IFERROR(D10-C10,"")'
    for j, v in enumerate(vals, 1):
        c = s.cell(row=k, column=j, value=v); c.font, c.border, c.alignment = Font(name=F, bold=True, size=10), BORDER, CENTER
        if j in (3, 4, 5): c.number_format = "0.0"

    for j, h in enumerate(["Risk Rating", "Inherent (count)", "Residual (count)"], 1):
        c = s.cell(row=13, column=j, value=h); c.font, c.fill, c.border, c.alignment = HDR_FONT, HDR_FILL, BORDER, CENTER
    RR = "'Risk Register'"
    for k, n in enumerate(["Critical", "High", "Moderate", "Low"], 14):
        for j, v in enumerate([n, f"=COUNTIF({RR}!$J$2:$J${last_r},A{k})", f"=COUNTIF({RR}!$P$2:$P${last_r},A{k})"], 1):
            c = s.cell(row=k, column=j, value=v); c.font, c.border, c.alignment = BODY, BORDER, CENTER
    rating_cf(s, "A14:A17")
    for k, (lab, f) in enumerate([("Total risks", f'=COUNTA({RR}!$A$2:$A${last_r})'),
                                  ("Total inherent score", f"=SUM({RR}!$I$2:$I${last_r})"),
                                  ("Total residual score", f"=SUM({RR}!$O$2:$O${last_r})"),
                                  ("Planned risk reduction", '=IFERROR(1-C21/C20,"")')], 19):
        s.cell(row=k, column=1, value=lab).font = Font(name=F, bold=True, size=10)
        c = s.cell(row=k, column=3, value=f); c.font, c.alignment = BODY, CENTER
    s["C22"].number_format = "0.0%"
    s.column_dimensions["A"].width = 24
    for col in "BCDEF": s.column_dimensions[col].width = 16

    # ---------- Heat Map ----------
    h = wb.create_sheet("Heat Map")
    h["A1"] = "Inherent Risk Heat Map (count of risks)"; h["A1"].font = TITLE
    h["A3"] = "Impact \u2193 / Likelihood \u2192"; h["A3"].font = Font(name=F, bold=True, size=10)
    for j in range(1, 6):
        c = h.cell(row=3, column=j + 1, value=j); c.font, c.fill, c.alignment = HDR_FONT, HDR_FILL, CENTER
    for i, imp in enumerate(range(5, 0, -1), 4):
        c = h.cell(row=i, column=1, value=imp); c.font, c.fill, c.alignment = HDR_FONT, HDR_FILL, CENTER
        for j in range(1, 6):
            cell = h.cell(row=i, column=j + 1,
                          value=f'=COUNTIFS({RR}!$G$2:$G${last_r},{j},{RR}!$H$2:$H${last_r},{imp})')
            cell.font, cell.alignment, cell.border = Font(name=F, bold=True, size=12), CENTER, BORDER
            band = D.band(j * imp)
            cell.fill = PatternFill("solid", fgColor=RATING_COLORS[band])
            if band == "Critical": cell.font = Font(name=F, bold=True, size=12, color="FFFFFF")
        h.row_dimensions[i].height = 34
    h.column_dimensions["A"].width = 22
    for col in "BCDEF": h.column_dimensions[col].width = 12
    h["A10"] = "Cell colour = band of that Likelihood x Impact cell. Number = risks currently plotted there."
    h["A10"].font = Font(name=F, size=9, italic=True)

    wb.save(path)


if __name__ == "__main__":
    build("../workbook/GRC_Assessment_Tidewater.xlsx")
    build("../workbook/GRC_Assessment_Blank_Template.xlsx", blank=True)
    print("built")
