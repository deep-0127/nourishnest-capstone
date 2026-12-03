"""NourishNest ROI model. Every number is an ASSUMED case input (blue). All results are formulas."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment
A=lambda **k: Font(name="Arial", size=10, **k)
BLUE=A(color="0000FF"); BLK=A(); BOLD=A(bold=True); HDR=PatternFill("solid", fgColor="1B7F4B"); HF=A(bold=True, color="FFFFFF")
wb=Workbook()
def hdr(ws,row,vals,col=1):
    for i,v in enumerate(vals):
        c=ws.cell(row=row,column=col+i,value=v); c.font=HF; c.fill=HDR; c.alignment=Alignment(wrap_text=True,vertical="center")
def put(ws,ref,v,font=BLK,fmt=None):
    ws[ref]=v; ws[ref].font=font
    if fmt: ws[ref].number_format=fmt

# ---------- Assumptions ----------
ws=wb.active; ws.title="Assumptions"
put(ws,"A1","NourishNest Meals — ROI model (₹ lakh unless stated). Blue = editable assumption. ALL inputs are [ASSUMED] case values.",BOLD)
hdr(ws,3,["Parameter","Pessimistic","Base","Optimistic","Note"])
put(ws,"A4","Benefit realisation factor (adoption, leakage)"); 
for c,v in zip("BCD",[0.5,0.7,0.85]): put(ws,f"{c}4",v,BLUE,"0%")
put(ws,"E4","Haircut applied to gross benefit: not every saving shows up in the P&L")
put(ws,"A5","Total programme budget (₹ lakh)"); put(ws,"C5",50,BLUE); put(ws,"E5","Cap from CEO brief; includes run costs through month 18")
put(ws,"A6","Planning horizon (months)"); put(ws,"C6",18,BLUE)
put(ws,"A8","Context: revenue ₹90 cr; food cost 42%; ~18,000 subscribers; ~9,000 tickets/month; ~900 kitchen hires/yr; delivery cost ~₹14 cr (all assumed)",A(italic=True))
ws.column_dimensions["A"].width=48; ws.column_dimensions["E"].width=70
for c in "BCD": ws.column_dimensions[c].width=14

# ---------- UseCases ----------
u=wb.create_sheet("UseCases")
put(u,"A1","Use-case ROI: annual gross benefit = volume × unit value × rate(scenario). 18-month benefit = annual × live months/12 × realisation factor.",BOLD)
put(u,"A2","Legend: blue cells = assumed inputs (edit these). Example row = row 6 (support agent).",A(italic=True))
cols=["ID","Use case","Driver volume / yr","Unit value (₹)","Rate: Pess","Rate: Base","Rate: Opt","Go-live month","One-time cost (₹L)","Run cost (₹L/yr)",
      "18-mo cost (₹L)","Live months","Annual gross Pess (₹L)","Annual gross Base (₹L)","Annual gross Opt (₹L)",
      "18-mo benefit Pess (₹L)","18-mo benefit Base (₹L)","18-mo benefit Opt (₹L)","Net Pess (₹L)","Net Base (₹L)","Net Opt (₹L)",
      "Break-even rate (base factor)","Key driver (what the rate means)"]
hdr(u,5,cols); u.row_dimensions[5].height=45
UC=[("UC3","Support agent (WhatsApp)",108000,38,.25,.45,.60,4,3.0,1.8,"Ticket deflection rate; ₹38 = cost per human-handled ticket"),
    ("UC4","Segmentation & personalised campaigns",18000,4200,.01,.025,.04,5,2.5,2.2,"Churn reduction (pts); ₹4,200 = annual contribution per subscriber"),
    ("UC1","Demand forecast + menu planning",378000000,1,.005,.012,.02,9,9.0,3.0,"Food-waste reduction as % of food cost (₹37.8 cr)"),
    ("UC6","Route & dispatch optimisation",140000000,1,.01,.025,.04,12,6.0,2.4,"Delivery-cost saving % (₹14 cr base)"),
    ("UC8","HR screening + onboarding",900,6500,.10,.20,.30,6,1.5,0.6,"Cost-per-hire saving; 900 hires/yr"),
    ("UC11","B2B proposal generator",240,300000,.02,.04,.07,7,1.5,0.8,"Win-rate uplift (pts); ₹3L contribution per won contract"),
    ("UC14","Finance reporting automation",3000,650,.15,.30,.45,3,1.0,0.5,"Analyst hours saved; ₹650/hr"),
    ("UC12","FSSAI doc checker",1200,800,.20,.35,.50,10,1.2,0.5,"Audit-prep hours saved; ₹800/hr")]
for i,(id_,n,vol,uv,rp,rb,ro,gl,ot,rc,note) in enumerate(UC):
    r=6+i
    put(u,f"A{r}",id_); put(u,f"B{r}",n)
    put(u,f"C{r}",vol,BLUE,"#,##0"); put(u,f"D{r}",uv,BLUE,"#,##0")
    for c,v in zip("EFG",[rp,rb,ro]): put(u,f"{c}{r}",v,BLUE,"0.0%")
    put(u,f"H{r}",gl,BLUE); put(u,f"I{r}",ot,BLUE,"0.0"); put(u,f"J{r}",rc,BLUE,"0.0")
    put(u,f"L{r}",f"=MAX(0,Assumptions!$C$6-H{r})")
    put(u,f"K{r}",f"=I{r}+J{r}*L{r}/12",fmt="0.0")
    for c,rc_ in zip("MNO","EFG"): put(u,f"{c}{r}",f"=$C{r}*$D{r}*{rc_}{r}/100000",fmt="0.0")
    for c,src,f in zip("PQR","MNO","BCD"): put(u,f"{c}{r}",f"={src}{r}*$L{r}/12*Assumptions!${f}$4",fmt="0.0")
    for c,src in zip("STU","PQR"): put(u,f"{c}{r}",f"={src}{r}-$K{r}",fmt="0.0")
    put(u,f"V{r}",f"=IF($L{r}=0,\"n/a\",$K{r}/($C{r}*$D{r}/100000*$L{r}/12*Assumptions!$C$4))",fmt="0.00%")
    put(u,f"W{r}",note)
r=14; put(u,f"A{r}","TOTAL",BOLD)
for c in "IJKMNOPQRSTU": put(u,f"{c}{r}",f"=SUM({c}6:{c}13)",BOLD,"0.0")
for c,w in zip("ABCDEFGHIJKLMNOPQRSTUVW",[6,36,14,12,9,9,9,9,11,11,11,8,12,12,12,12,12,12,11,11,11,12,60]): u.column_dimensions[c].width=w
u["V5"].comment=Comment("Minimum value of the key-driver rate at which this use case pays back its own 18-month cost, at the base realisation factor.","Team")

# ---------- Budget ----------
b=wb.create_sheet("Budget")
put(b,"A1","3-scenario budget (₹ lakh). Base = ₹50L brief cap. Lean = board trims to ₹35L. Stretch = needs board approval for extra funds.",BOLD)
hdr(b,3,["Line","Lean","Base","Stretch","Hidden cost?","Base H1 (M1-6)","Base H2 (M7-12)","Base H3 (M13-18)"])
L=[("AI platform licences / API / agent platform",6,8,10,"",3.0,3.0,2.0),
   ("Data clean-up & integration (POS/ERP)",5,7.5,9,"",4.0,2.5,1.0),
   ("Pilot build & vendor support",4,6,8,"",2.5,2.5,1.0),
   ("Security & privacy tooling (enterprise AI tenancy, DLP)",4,5.5,6.5,"Yes",3.0,1.5,1.0),
   ("Training & upskilling (1,500 staff + managers)",3,4.5,6,"Yes",1.5,1.5,1.5),
   ("Governance & oversight (DPO time, audits, red-teaming)",3,4.5,5,"Yes",1.5,1.5,1.5),
   ("Change management & communications",2,3,3.5,"Yes",1.0,1.0,1.0),
   ("Measurement & evaluation",1.5,2,2.5,"Yes",0.5,0.5,1.0),
   ("Campaign creatives & content",2,4,4.5,"",1.5,1.5,1.0),
   ("Contingency",4.5,5,3.0,"Yes",0.0,0.0,5.0)]
for i,row in enumerate(L):
    r=4+i; put(b,f"A{r}",row[0])
    for c,v in zip("BCD",row[1:4]): put(b,f"{c}{r}",v,BLUE,"0.0")
    put(b,f"E{r}",row[4])
    for c,v in zip("FGH",row[5:8]): put(b,f"{c}{r}",v,BLUE,"0.0")
put(b,"A14","TOTAL",BOLD)
for c in "BCDFGH": put(b,f"{c}14",f"=SUM({c}4:{c}13)",BOLD,"0.0")
put(b,"A15","Check: Base total equals Assumptions cap (should read OK)"); put(b,"C15",'=IF(ROUND(C14,1)=Assumptions!C5,"OK","MISMATCH")')
put(b,"A16","Check: horizons sum to Base total"); put(b,"C16",'=IF(ROUND(F14+G14+H14,1)=ROUND(C14,1),"OK","MISMATCH")')
put(b,"A17","Hidden costs (training, oversight, security, change, measurement, contingency) as % of total"); 
for c in "BCD": put(b,f"{c}17",f'=SUMIF($E$4:$E$13,"Yes",{c}4:{c}13)/{c}14',fmt="0%")
put(b,"A18","Contingency as % of total")
for c in "BCD": put(b,f"{c}18",f"={c}13/{c}14",fmt="0%")
b.column_dimensions["A"].width=62
for c in "BCDEFGH": b.column_dimensions[c].width=14

# ---------- Portfolio ----------
p=wb.create_sheet("Portfolio")
put(p,"A1","Portfolio ROI over 18 months (benefits from UseCases; cost = full programme budget incl. hidden costs, a deliberately conservative denominator)",BOLD)
hdr(p,3,["Metric","Pessimistic","Base","Optimistic"])
put(p,"A4","18-mo realised benefit (₹L)")
for c,s in zip("BCD","PQR"): put(p,f"{c}4",f"=UseCases!{s}14",fmt="0.0")
put(p,"A5","Programme cost (₹L)")
for c in "BCD": put(p,f"{c}5","=Assumptions!$C$5",fmt="0.0")
put(p,"A6","Net benefit (₹L)")
for c in "BCD": put(p,f"{c}6",f"={c}4-{c}5",fmt="0.0")
put(p,"A7","ROI (net / cost)")
for c in "BCD": put(p,f"{c}7",f"={c}6/{c}5",BOLD,"0%")
put(p,"A8","Break-even realisation factor (benefit = cost, all else base)"); put(p,"C8","=Assumptions!C5/(UseCases!Q14/Assumptions!C4)",BOLD,"0%")
put(p,"A9","Headroom: base factor ÷ break-even factor"); put(p,"C9","=Assumptions!C4/C8",fmt="0.00x")
# Monthly cumulative
put(p,"A11","Monthly cumulative net (cost spread straight-line over 18 months; benefits start after each go-live)",BOLD)
hdr(p,12,["Month"]+[m for m in range(1,19)],1)
for j in range(18):
    col=chr(ord("B")+j) if j<25 else None
    m=j+1
    for rr,(lab,fc) in zip([13,14,15],[("Cum net Pess (₹L)","B"),("Cum net Base (₹L)","C"),("Cum net Opt (₹L)","D")]):
        put(p,f"A{rr}",lab)
        f_ann={"B":"M","C":"N","D":"O"}[fc]
        fac=f"Assumptions!${fc}$4"
        prev="0" if j==0 else f"{chr(ord('B')+j-1)}{rr}"
        put(p,f"{col}{rr}",f"={prev}+SUMPRODUCT((UseCases!$H$6:$H$13<{col}$12)*UseCases!${f_ann}$6:${f_ann}$13)/12*{fac}-Assumptions!$C$5/Assumptions!$C$6",fmt="0.0")
put(p,"A17","Payback month (first month cum net ≥ 0)")
for c,rr in zip("BCD",[13,14,15]):
    put(p,f"{c}17",f'=IFERROR(INDEX($B$12:$S$12,MATCH(TRUE,INDEX($B{rr}:$S{rr}>=0,0),0)),"beyond M18")',BOLD)
p.column_dimensions["A"].width=58
for j in range(2,20): p.column_dimensions[chr(64+j)].width=10

# ---------- Sensitivity ----------
s=wb.create_sheet("Sensitivity")
put(s,"A1","Sensitivity: portfolio ROI (18 mo) — rows = benefit realisation factor, columns = food-waste reduction rate (UC1, the biggest driver)",BOLD)
put(s,"A3","Base benefit excl. UC1 at 100% realisation (₹L)"); put(s,"B3","=SUMPRODUCT(UseCases!N6:N13*UseCases!L6:L13)/12-UseCases!N8*UseCases!L8/12",fmt="0.0")
put(s,"A4","UC1 volume × unit value (₹L)"); put(s,"B4","=UseCases!C8*UseCases!D8/100000",fmt="#,##0.0")
put(s,"A5","UC1 live months"); put(s,"B5","=UseCases!L8")
put(s,"A7","Realisation ↓ / Waste cut →",BOLD)
rates=[0.0,0.004,0.008,0.012,0.016,0.02]; facs=[0.4,0.5,0.6,0.7,0.8,0.9,1.0]
for j,rt in enumerate(rates): put(s,f"{chr(66+j)}7",rt,BLUE,"0.0%")
for i,fc in enumerate(facs):
    r=8+i; put(s,f"A{r}",fc,BLUE,"0%")
    for j in range(len(rates)):
        c=chr(66+j)
        put(s,f"{c}{r}",f"=(($B$3+$B$4*{c}$7*$B$5/12)*$A{r}-Assumptions!$C$5)/Assumptions!$C$5",fmt="0%")
put(s,"A16","Reading: cells below 0% lose money. Compare with the pessimistic scenario (50% realisation, 0.5% waste cut).",A(italic=True))
put(s,"A18","One-way: ROI if each use case's benefit is zero (base) — which single failure hurts most?",BOLD)
hdr(s,19,["Use case removed","Portfolio ROI (base)","Change vs base (pts)"])
for i,(id_,n,*_) in enumerate(UC):
    r=20+i; put(s,f"A{r}",f"{id_} {n}")
    put(s,f"B{r}",f"=(Portfolio!$C$4-UseCases!Q{6+i})/Assumptions!$C$5-1",fmt="0%")
    put(s,f"C{r}",f"=(B{r}-Portfolio!$C$7)*100",fmt="0")
s.column_dimensions["A"].width=52
for c in "BCDEFG": s.column_dimensions[c].width=14

# ---------- Shock B ----------
k=wb.create_sheet("Shock_B_DataLeak")
put(k,"A1","Shock card B — data leak: cost & funding response (₹ lakh unless stated; ALL ASSUMED)",BOLD)
hdr(k,3,["Item","Input","₹ lakh","Note"])
put(k,"A4","Affected customers (records pasted into free AI tool)"); put(k,"B4",1800,BLUE,"#,##0"); put(k,"D4","Names, phones, addresses, plan type; no payment data")
put(k,"A5","Goodwill credit per claiming customer (₹)"); put(k,"B5",400,BLUE,"#,##0"); put(k,"D5","One meal credit; CFO approved")
put(k,"A6","Share of customers who claim the credit"); put(k,"B6",0.3,BLUE,"0%"); put(k,"C6","=B4*B6*B5/100000",fmt="0.0"); put(k,"D6","Credit paid on request, not automatically")
for r,(n,v,note) in zip(range(7,12),[("Forensics + legal counsel",6.0,"External retainer"),("Notification, call-centre surge, mailers",3.0,"Data principals notified 'without delay'"),
    ("Crisis comms / PR",2.0,""),("Security fixes: enterprise AI tenancy + DLP pulled forward",2.5,"Already in base budget (Security line); pulled forward, so nets out below"),("Staff retraining, all kitchens",1.5,"")]):
    put(k,f"A{r}",n); put(k,f"C{r}",v,BLUE,"0.0"); put(k,f"D{r}",note)
put(k,"A12","Total incident cost (₹L)",BOLD); put(k,"C12","=SUM(C6:C11)",BOLD,"0.0")
put(k,"A13","Less: contingency (Budget sheet, Base)"); put(k,"C13","=Budget!C13",fmt="0.0")
put(k,"A14","Less: security fixes already budgeted"); put(k,"C14","=C10",fmt="0.0")
put(k,"A15","Funding gap to close by re-prioritising (₹L)",BOLD); put(k,"C15","=MAX(0,C12-C13-C14)",BOLD,"0.0")
put(k,"A17","Funding sources (re-prioritisation, total budget stays ₹50L)",BOLD)
put(k,"A18","Defer UC6 routing pilot one-time spend beyond M18"); put(k,"C18","=UseCases!I9",fmt="0.0")
put(k,"A19","Defer UC12 FSSAI checker one-time spend"); put(k,"C19","=UseCases!I13",fmt="0.0")
put(k,"A20","Cut Horizon-3 campaign creatives"); put(k,"C20","=Budget!H12",fmt="0.0")
put(k,"A21","Trim measurement & evaluation line"); put(k,"C21",1.5,BLUE,"0.0")
put(k,"A22","Total re-prioritised (₹L)",BOLD); put(k,"C22","=SUM(C18:C21)",BOLD,"0.0")
put(k,"A23","Remaining gap (≤0 means covered)"); put(k,"C23","=C15-C22",BOLD,"0.0")
put(k,"A25","Portfolio ROI (base) before shock"); put(k,"C25","=Portfolio!C7",fmt="0%")
put(k,"A26","Portfolio ROI (base) after deferring UC6 + UC12 benefits"); put(k,"C26","=(Portfolio!C4-UseCases!Q9-UseCases!Q13)/Assumptions!C5-1",BOLD,"0%")
put(k,"A28","Statutory exposure (NOT budgeted; shown for the board)",BOLD)
put(k,"A29","DPDP Act max penalty: failure to take reasonable security safeguards (₹ crore)"); put(k,"B29",250,BLUE); put(k,"D29","Verify current Schedule text with counsel. Maximums, not predictions.")
put(k,"A30","DPDP Act max penalty: failure to notify a breach (₹ crore)"); put(k,"B30",200,BLUE); put(k,"D30","Rules notified 13 Nov 2025; breach-reporting rule applies from ~13 May 2027 per law-firm commentary")
k.column_dimensions["A"].width=66; k.column_dimensions["D"].width=70
wb.save("04_decide/NourishNest_ROI_Model.xlsx"); print("saved")
