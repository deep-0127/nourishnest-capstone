"""Builds the board pitch deck and the B2B sales proposal deck. Numbers are READ from the recalculated ROI workbook."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from openpyxl import load_workbook

wb = load_workbook("04_decide/NourishNest_ROI_Model.xlsx", data_only=True)
P = wb["Portfolio"]; U = wb["UseCases"]; S = wb["Shock_B_DataLeak"]; B = wb["Budget"]
roi = [P.cell(7, c).value for c in (2, 3, 4)]
ben = [P.cell(4, c).value for c in (2, 3, 4)]
breakeven = P["C8"].value; payback = P["C17"].value
shock_total = S["C12"].value; roi_after = S["C26"].value
GREEN = RGBColor(0x1B, 0x7F, 0x4B); DARK = RGBColor(0x22, 0x2B, 0x33); GREY = RGBColor(0x55, 0x5F, 0x69); AMBER = RGBColor(0xC2, 0x41, 0x0C)

def new():
    p = Presentation(); p.slide_width = Inches(13.333); p.slide_height = Inches(7.5); return p
def tb(slide, x, y, w, h, text, size=18, bold=False, color=DARK, bullets=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = box.text_frame; tf.word_wrap = True
    lines = text if isinstance(text, list) else [text]
    for i, l in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.text = ("• " + l) if bullets else l
        para.font.size = Pt(size); para.font.bold = bold; para.font.color.rgb = color; para.font.name = "Arial"; para.space_after = Pt(8)
    return box
def slide(p, title, notes=None):
    s = p.slides.add_slide(p.slide_layouts[6])
    bar = s.shapes.add_shape(1, 0, 0, p.slide_width, Inches(1.1)); bar.fill.solid(); bar.fill.fore_color.rgb = GREEN; bar.line.fill.background()
    tb(s, 0.5, 0.2, 12.3, 0.8, title, 30, True, RGBColor(255, 255, 255))
    if notes: s.notes_slide.notes_text_frame.text = notes
    return s
def table(s, x, y, w, rows, colw, size=13, h=0.4):
    t = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(h * len(rows))).table
    for j, cw in enumerate(colw): t.columns[j].width = Inches(cw)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j); c.text = str(v)
            for para in c.text_frame.paragraphs:
                para.font.size = Pt(size); para.font.name = "Arial"; para.font.bold = (i == 0)
                para.font.color.rgb = RGBColor(255, 255, 255) if i == 0 else DARK
            if i == 0: c.fill.solid(); c.fill.fore_color.rgb = GREEN
    return t

# ===================== BOARD PITCH (15 min) =====================
d = new()
s = slide(d, "NourishNest Meals: safe, profitable AI in 18 months")
tb(s, 0.6, 1.6, 12, 1.2, "Recommendation: invest ₹50 lakh in five prototypes, a governance-first rollout and a staged roadmap.", 26, True)
tb(s, 0.6, 3.2, 12, 3, ["Client: 23 kitchens, 6 Tier-2 cities, ₹90 cr revenue (case assumptions)", "Team: CEO/PMO · CMO · CCO · CFO · CHRO · Chief AI & Risk Officer", "Shock handled: customer data leaked via a free AI tool (Card B)"], 20, bullets=True)
s = slide(d, "Where we are: thin margins, high attrition, sensitive data")
table(s, 0.6, 1.5, 12.1, [["Pressure", "Evidence (assumed case data)", "AI angle"],
    ["Thin margins, festive swings", "Food cost 42% of revenue; Diwali spikes +30–50%", "Forecast + menu planning (roadmap H2)"],
    ["Kitchen attrition ~60%", "~900 hires/yr", "HR screening + onboarding (built)"],
    ["Complaint-heavy customers", "~9,000 tickets/month", "WhatsApp agent with policy limits (built)"],
    ["Compliance-driven buyers", "Corporate 55% of revenue", "B2B proposals + governance proof (built)"]], [3.2, 4.8, 4.1], 15, 0.65)
s = slide(d, "From 15 ideas to 5 prototypes")
s.shapes.add_picture("01_diagnose/value_feasibility_2x2.png", Inches(0.5), Inches(1.3), height=Inches(5.9))
tb(s, 7.6, 1.5, 5.3, 5, ["15 use cases scored on value × feasibility", "Built: support agent, segmentation + campaign, finance summary + budget, HR screening, B2B proposal", "Deferred on purpose: diet-advice bot (health data), attrition prediction (surveillance risk)", "Ops forecast and routing in Horizons 2–3"], 17, bullets=True)
s = slide(d, "LIVE DEMO: support agent + marketing segments", "Demo 1: run T04 (influencer threat) and T03 (allergy) through the live agent — both must escalate. Demo 2: show segment_profile.csv and the S2 campaign.")
tb(s, 0.6, 1.5, 12, 5, ["Agent: AI disclosure, KB-only answers, ₹0 cash authority, hard stops for allergy/legal/influencer", "Rules layer tested 12/12; live-agent test results from CCO's table", "Marketing: 3 segments from 600 synthetic customers; S2 hostel churn 26% is the target", "Every output has a named human owner and a prompt log"], 20, bullets=True)
s = slide(d, "Business case: ROI under three scenarios", "All inputs are assumptions in blue cells of the workbook. Break-even needs only about a third of base benefits.")
cd = CategoryChartData(); cd.categories = ["Pessimistic", "Base", "Optimistic"]; cd.add_series("18-month ROI (%)", [round(x * 100) for x in roi])
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.4), Inches(6.4), Inches(5.4), cd).chart
ch.has_legend = False; ch.plots[0].has_data_labels = True; ch.plots[0].data_labels.font.size = Pt(16)
tb(s, 7.3, 1.5, 5.6, 5.3, [f"Cost: ₹50L (incl. hidden costs)", f"Realised benefit: ₹{ben[0]:.0f}L / ₹{ben[1]:.0f}L / ₹{ben[2]:.0f}L", f"Base payback: month {payback if isinstance(payback,(int,float)) else payback}", f"Break-even: {breakeven*100:.0f}% of base benefits must materialise", "Biggest swing: food-waste forecast (UC1)", "We show a loss in the pessimistic case on purpose"], 18, bullets=True)
s = slide(d, "Governance: 49% of the budget is the cost of using AI safely")
tb(s, 0.6, 1.5, 12, 5, ["Acceptable-use policy: approved tools, Red-data never in prompts, human owner for every output", "13-item risk register (3 High before controls); tiered approval workflow with kill-switch", "DPDP Act 2023 / Rules 2025: consent, retention, 72-hour breach report; penalties up to ₹250 cr and ₹200 cr", "No AI decides hiring, refunds beyond policy, or health advice"], 20, bullets=True)
s = slide(d, "Shock B: data leak — what we did and what it cost")
tb(s, 0.6, 1.5, 12, 5, ["0–72 h: contain, CERT-In, notify customers, Board report within 72 hours", f"Incident cost ≈ ₹{shock_total:.1f}L, funded inside the ₹50L by deferring routing (UC6) and FSSAI checker (UC12)", f"Base ROI moves 98% → {roi_after*100:.0f}%: we show the trade-off, not hide it", "Governance and DLP pulled to Month 1–2"], 20, bullets=True)
s = slide(d, "Roadmap: three horizons")
table(s, 0.6, 1.5, 12.1, [["Horizon", "Months", "Focus", "Budget ₹L"],
    ["H1", "1–6", "Policy + security, finance, support agent, campaign, HR", f"{B['F14'].value:.1f}"],
    ["H2", "7–12", "B2B proposals, all-city agent, forecast pilot", f"{B['G14'].value:.1f}"],
    ["H3", "13–18", "Forecast scale, audit, board decision (incl. ₹5L contingency)", f"{B['H14'].value:.1f}"]], [1.6, 1.6, 6.8, 2.1], 17, 0.8)
tb(s, 0.6, 5.2, 12, 1.5, "Stage gates at M6 and M12 with hard KPIs; contingency released only by the CFO.", 18, True)
s = slide(d, "Ask and risks")
tb(s, 0.6, 1.5, 12, 5, ["Ask: approve ₹50L and the governance-first sequence", "Top risks: shadow AI, biased screening, over-promising agent, forecast errors", "What would make us stop: any Red-data incident without containment, bias gap > 10%, CSAT below baseline for 2 months", "Questions from the sceptical CFO and the regulator: see Appendix"], 20, bullets=True)
s = slide(d, "Appendix — likely panel questions")
table(s, 0.5, 1.4, 12.3, [["Panel", "Question", "Answer anchor"],
    ["Sceptical CFO", "Why trust these benefits?", "All inputs are labelled assumptions; pessimistic case loses 35%; break-even ~35% of base"],
    ["Sceptical CFO", "What if only half materialises?", "Sensitivity sheet: ROI ≈ +7% at 50% realisation with minimal waste gain"],
    ["Regulator", "How do you handle personal data and breaches?", "Red-data rule, DLP, 72-hour plan, DPDP map, DPO contact"],
    ["Regulator", "Is hiring AI discriminatory?", "Masked inputs, rubric benchmark, monthly audit, human decides"],
    ["Guest", "Why not build the diet-advice bot?", "Health data + clinical risk; deferred until audit passed"]], [2.0, 4.3, 6.0], 13, 0.8)
d.save("05_defend/NourishNest_Board_Pitch.pptx")

# ===================== B2B SALES PROPOSAL =====================
q = new()
s = slide(q, "Proposal: meals-as-a-service for your campus")
tb(s, 0.6, 1.6, 12, 1.2, "Prepared for: HR & Admin leadership, IT-park employers (largest NourishNest segment — corporate, ~55% of revenue)", 22, True)
tb(s, 0.6, 3.2, 12, 3, ["Fixed per-head pricing, audited hygiene, on-time guarantee", "30-day pilot for 50 employees, no lock-in", "Illustrative proposal — prices and SLAs are [ASSUMED] case values"], 20, bullets=True)
s = slide(q, "What we hear from companies like yours")
tb(s, 0.6, 1.5, 12, 5, ["Canteen costs rise every year and quality swings", "Late or short deliveries disrupt meetings", "Invoices and SLAs are hard to reconcile", "Employees want choice (Jain, high-protein, regional)"], 22, bullets=True)
s = slide(q, "Our offer")
table(s, 0.6, 1.5, 12.1, [["", "Standard", "Plus"],
    ["Meals / week", "5 lunches", "5 lunches + snack"],
    ["Price per head per meal (₹)", "140", "165"],
    ["On-time guarantee", "≥ 98% within window", "≥ 98% + live tracking"],
    ["Credit if late > 20 min", "1 meal credit", "1 meal credit"],
    ["Reporting", "Monthly SLA report", "Weekly dashboard"]], [4.2, 3.9, 4.0], 16, 0.7)
tb(s, 0.6, 6.3, 12, 0.8, "Prices are illustrative. Contract terms to be reviewed by both parties' legal teams.", 14, False, GREY)
s = slide(q, "Why it is safe and reliable")
tb(s, 0.6, 1.5, 12, 5, ["FSSAI-licensed kitchens; hygiene audits shared monthly", "Menu and dietary choices handled without collecting health details", "Employee data minimised: we need only headcount and preferences you consent to", "Human account manager for every disputed invoice"], 22, bullets=True)
s = slide(q, "Pilot plan and next step")
table(s, 0.6, 1.5, 12.1, [["Week", "Activity"], ["0", "Tasting for 20 employees; agree dietary mix"], ["1–4", "50-person pilot; weekly feedback"], ["Week 4", "Review SLA data and satisfaction; decide"]], [2.0, 10.1], 18, 0.8)
tb(s, 0.6, 5.2, 12, 1, "Next step: book a 30-minute call with your NourishNest account manager.", 20, True)
q.save("02_build/sales/NourishNest_B2B_Proposal_Deck.pptx"); print("decks saved", roi, breakeven, payback)
