#!/usr/bin/env python3
"""Extract per-route RTPI ghost/no-show + punctuality/EWT/lost-km from raw archive, FT charts+CSVs."""
import openpyxl, glob, os, re, subprocess, csv
from pathlib import Path
from collections import Counter, defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

_HERE = Path(__file__).resolve().parent
OUT = os.environ.get("GHOSTBUS_OUT_DIR", str(_HERE))
ARC = os.environ.get("GHOSTBUS_ARCHIVE_DIR", str(_HERE.parents[1]))
FMT = os.environ.get("GHOSTBUS_FORMAT", "svg").lstrip(".")
SALMON="#fff1e5"; INK="#33302e"; CLARET="#990f3d"; TEAL="#0d7680"; GREY="#807973"; GOLD="#b58900"
plt.rcParams.update({"figure.facecolor":SALMON,"axes.facecolor":SALMON,"savefig.facecolor":SALMON,
 "font.family":"serif","text.color":INK,"axes.edgecolor":GREY,"axes.labelcolor":INK,
 "xtick.color":INK,"ytick.color":INK})

def norm_route(v):
    r=str(v).strip().upper().replace(" ","")
    return r[:-2] if r.endswith(".0") else r

# ---------- RTPI ----------
files=sorted(glob.glob(f"{ARC}/03_NTA_Quarterly_RTPI_Audits_2023-2025/*.xlsx"))
qmap={}
for f in files:
    m=re.search(r"(Q[1-4])\s*(202[3-5])",os.path.basename(f)); qmap[f]=f"{m.group(2)} {m.group(1)}"
rows=[]; recon=[]
for f in files:
    q=qmap[f]; wb=openpyxl.load_workbook(f,read_only=True,data_only=True)
    ws=wb["Dublin Bus Stop Data"]; c=Counter()
    for row in ws.iter_rows(values_only=True):
        code=str(row[17]).strip() if row[17] is not None else ""
        if row[3] is not None and code in ("Correct","Incorrect","Ghost","No Show"):
            rows.append(dict(quarter=q,year=int(q[:4]),route=norm_route(row[3]),code=code,
                             stop=str(row[2]).strip() if row[2] is not None else "",
                             date=str(row[1])[:10] if row[1] else ""))
            c[code]+=1
    # workbook Overall Summary departure totals
    summ=None
    for row in wb["Overall Summary"].iter_rows(values_only=True):
        vals=[v for v in row if v not in (None,"")]
        if vals and vals[0]=="Total" and len(vals)>=7 and isinstance(vals[2],(int,float)):
            summ=dict(correct=vals[2],incorrect=vals[3],ghost=vals[4],no_show=vals[5],total=vals[6]); break
    recon.append(dict(quarter=q,file=os.path.basename(f),raw_n=sum(c.values()),raw_correct=c["Correct"],
        raw_incorrect=c["Incorrect"],raw_ghost=c["Ghost"],raw_no_show=c["No Show"],
        summary_n=summ["total"] if summ else None,summary_correct=summ["correct"] if summ else None,
        summary_incorrect=summ["incorrect"] if summ else None,summary_ghost=summ["ghost"] if summ else None,
        summary_no_show=summ["no_show"] if summ else None))
    wb.close()
df=pd.DataFrame(rows)
recon=pd.DataFrame(recon).sort_values("quarter")
recon.to_csv(f"{OUT}/rtpi_reconciliation_by_quarter.csv",index=False)
print(recon.to_string()); print("raw total",len(df),df.code.value_counts().to_dict(),"summary total",recon.summary_n.sum())

def agg(d,keys):
    g=d.groupby(keys+["code"]).size().unstack(fill_value=0)
    for col in ["Correct","Incorrect","Ghost","No Show"]:
        if col not in g: g[col]=0
    g=g.reset_index(); g["n"]=g[["Correct","Incorrect","Ghost","No Show"]].sum(axis=1)
    g["ghost_noshow"]=g["Ghost"]+g["No Show"]
    for col,src in [("ghost_pct","Ghost"),("no_show_pct","No Show"),("incorrect_pct","Incorrect"),
                    ("ghost_noshow_pct","ghost_noshow"),("correct_pct","Correct")]:
        g[col]=(100*g[src]/g["n"]).round(2)
    return g.rename(columns={"Correct":"correct","Incorrect":"incorrect","Ghost":"ghost","No Show":"no_show"})

pooled=agg(df,["route"]).sort_values("ghost_noshow_pct",ascending=False)
pooled["min_n_flag"]=pooled.n.apply(lambda n:"n>=100 rankable" if n>=100 else ("n 50-99 indicative" if n>=50 else "n<50 do not rank"))
pooled["rank_n100"]=None
mask=pooled.n>=100
pooled.loc[mask,"rank_n100"]=range(1,mask.sum()+1)
pooled.to_csv(f"{OUT}/rtpi_by_route_pooled_2023-2025.csv",index=False)
agg(df,["quarter","route"]).sort_values(["quarter","route"]).to_csv(f"{OUT}/rtpi_by_route_by_quarter.csv",index=False)
agg(df,["year","route"]).sort_values(["year","route"]).to_csv(f"{OUT}/rtpi_by_route_by_year.csv",index=False)
agg(df,["quarter"]).sort_values("quarter").to_csv(f"{OUT}/rtpi_network_by_quarter.csv",index=False)
df.to_csv(f"{OUT}/rtpi_observations_tidy.csv",index=False)

# ---------- PDF tables ----------
def pdf_text(path):
    return subprocess.run(["pdftotext","-layout",path,"-"],capture_output=True,text=True,check=True).stdout

ROUTE_RE=re.compile(r"^(?:[A-D]|Express)?\s*([A-Z]?\d+[A-Z]?)\s{2,}(.*)$")
def parse_pct_table(text,section_re):
    """Return list dicts route,year,period,value,status for % tables (punctuality low / lost km)."""
    out=[]; year=None; active=False
    for line in text.splitlines():
        if re.search(section_re,line): active=True; continue
        if active:
            m=re.match(r"^\s*(202[3-5])\s*$",line)
            if m: year=int(m.group(1)); continue
            if "Category" in line and "Route" in line: continue
            if year is None: continue
            # end of table: next major heading
            if re.search(r"(Punctuality Data|Reliability Data|High Frequency Routes$)",line) and "%" not in line:
                active=False; year=None
                if re.search(section_re,line): active=True
                continue
            m=ROUTE_RE.match(line.strip())
            if not m: continue
            route,rest=m.group(1),m.group(2)
            toks=re.findall(r"(\d+\.\d+)%|(No Data)|(New Route)|(\*Did [Nn]ot [Oo]perate)|(#N/A)",rest)
            vals=[t[0] if t[0] else next(x for x in t[1:] if x) for t in toks]
            if not vals: continue
            # periods: 2025 -> P6..P1 (6, rightmost); 2024 -> P13..P1 (13); 2023 -> P13..P7 (7)
            if year==2025: periods=list(range(6,0,-1))
            elif year==2024: periods=list(range(13,0,-1))
            else: periods=list(range(13,6,-1))
            if len(vals)!=len(periods):
                print("WARN pct",year,route,len(vals),vals); continue
            for p,v in zip(periods,vals):
                out.append(dict(route=route,year=year,period=p,
                    value=float(v) if re.fullmatch(r"\d+\.\d+",v) else None,status=v if not re.fullmatch(r"\d+\.\d+",v) else "reported"))
    return pd.DataFrame(out)

punct_text=pdf_text(f"{ARC}/02_NTA_Performance_and_Runtime_Data/Q3-2023-to-Q2-2025-Dublin-Bus-Punctuality-Report-Route-by-Route.pdf")
rel_text=pdf_text(f"{ARC}/02_NTA_Performance_and_Runtime_Data/Q3-2023-to-Q2-2025-Dublin-Bus-Performance-Report-Reliability.pdf")
punct=parse_pct_table(punct_text,r"Punctuality Data - Low Frequency Routes").drop_duplicates()
lost=parse_pct_table(rel_text,r"Reliability Data - Lost KM").drop_duplicates()
print("punct rows",len(punct),"routes",punct.route.nunique(),punct.groupby("year").route.nunique().to_dict())
print("lost rows",len(lost),"routes",lost.route.nunique(),lost.groupby("year").route.nunique().to_dict())

# MPS categories (from PDF p2): A=70 B=76 C/Express=80. Membership eras:
MPS_2023P7={"A":"15D 77A 7B 16D 7 83 33 7A 65 38B 39 49 65B 116 70 44 47 38 67 66 155 83A 11 38D 46E 38A 66E 41C 15B 16C",
 "B":"118 142 54A 151 69 32 25 66B 41B 42 15A 66A 43 27B 31 25A 25B 31A 31B 37 41 41D 56A 61 68 84 122 25D 7D 7E",
 "C":"42D 29A 40D 79 53 79A 120 27A 40E 53A 14C 26 31D 40B 44B 68A 84A 70D 150 H1 H2 H3 H9 6 C1 C2 C3 C4 C5 C6 L53 L54 L58 L59 P29 X25 X26 X27 X28 X30 X31 X32 52 G1 G2 60 44D 74 99 L25 S2",
 "E":"33E 51X 67X 77X 66X 25X 39X 69X 41X 32X 84X 27X 33X 51D 33D 68X"}
MPS_2023P10={"A":"15D 77A 7B 16D 7 83 33 7A 65 38B 39 49 65B 116 70 44 47 38 67 66 155 83A 11 38D 46E 38A 66E 41C 15B 16C 56A 151 122 37 68 69 84",
 "B":"118 142 54A 32 25 66B 41B 42 15A 66A 43 27B 31 25A 25B 31A 31B 41 41D 61 25D 7D 7E C1 C2 C3 C4 26 P29 G1 G2 X25 X26 X27 X28 X30 X31 X32 60",
 "C":"42D 29A 40D 79 53 79A 120 27A 40E 53A 14C 31D 40B 44B 68A 84A 70D 150 H1 H2 H3 H9 6 C5 C6 L53 L54 L58 L59 52 44D 74 99 L25 S2",
 "E":"33E 51X 67X 77X 66X 25X 39X 69X 41X 32X 84X 27X 33X 51D 33D 68X"}
MPS_2025={"A":"7 7A 7B 11 15B 15D 16D 33 37 38 38A 38B 38D 39 41C 44 46E 47 49 56A 65 65A 65B 68 69 70 77A 83 83A 84 116 122 151 155",
 "B":"7D 7E 15A 27B 41 41B 41D 42 43 54A 60 118 142 C1 C2 C3 C4 P29 X25 X26 X27 X28 X30 X31 X32 19",
 "C":"6 27A 40B 40D 40E 42D 44B 44D 52 53 68A 84A 70D 74 99 120 150 H1 H2 H3 C5 C6 L53 L54 L58 L59 33E 77X 39X 69X 41X 32X 84X 27X 33X 51D 33D X1 X2 L12 L14 L25",
 "E":"33E 51X 67X 77X 66X 25X 39X 69X 41X 32X 84X 27X 33X 51D 33D 68X"}
def mps(route,year,period):
    era=MPS_2025 if year>=2025 else (MPS_2023P10 if (year==2024 or period>=10) else MPS_2023P7)
    # Express list overlaps C in 2025; both 80 so order irrelevant
    for cat,val in [("A",70),("B",76),("C",80),("E",80)]:
        if route in era[cat].split(): return cat,val
    return None,None
punct[["mps_category","mps_pct"]]=punct.apply(lambda r:pd.Series(mps(r.route,r.year,r.period)),axis=1)
punct["failed"]=punct.apply(lambda r: (r.value<r.mps_pct) if pd.notna(r.value) and pd.notna(r.mps_pct) else None,axis=1)
punct=punct.rename(columns={"value":"punctuality_pct"}).sort_values(["route","year","period"])
punct.to_csv(f"{OUT}/punctuality_low_frequency_by_route_period.csv",index=False)
print("punct unknown MPS routes",sorted(punct[punct.mps_pct.isna()].route.unique()))

lost["standard_pct"]=2.0
lost["failed"]=lost.value.apply(lambda v: v>2.0 if pd.notna(v) else None)
lost=lost.rename(columns={"value":"lost_km_pct"}).sort_values(["route","year","period"])
lost.to_csv(f"{OUT}/lost_km_by_route_period.csv",index=False)

# High-frequency EWT tables
def parse_ewt(text):
    out=[]; year=None
    for line in text.splitlines():
        m=re.match(r"^\s*(202[3-5]) Punctuality Data - High Frequency",line)
        if m: year=int(m.group(1)); continue
        if year is None: continue
        if "High Frequency Punctuality routes are measured" in line: year=None; continue
        m=ROUTE_RE.match(line.strip())
        if not m: continue
        route,rest=m.group(1),m.group(2)
        toks=re.findall(r"(\d+\.\d+)|(No Data)|(New Route)|(LFR\*)",rest)
        vals=[t[0] if t[0] else next(x for x in t[1:] if x) for t in toks]
        if not vals: continue
        periods=list(range(6,0,-1)) if year==2025 else (list(range(13,0,-1)) if year==2024 else list(range(13,6,-1)))
        if len(vals)!=len(periods): print("WARN ewt",year,route,vals); continue
        for p,v in zip(periods,vals):
            out.append(dict(route=route,year=year,period=p,
                ewt_min=float(v) if re.fullmatch(r"\d+\.\d+",v) else None,status=v if not re.fullmatch(r"\d+\.\d+",v) else "reported"))
    return pd.DataFrame(out)
ewt=parse_ewt(punct_text)
# EWT MPS P4 2022 onwards (2023-24) and P1 2025 onwards, from PDF p1
EWT_MPS_OLD={"13":1.9,"16":1.9,"27":1.9,"39A":1.6,"40":1.6,"46A":1.6,"145":1.6,"14":1.4,"15":1.4,"123":1.4,"9":1.4,"S2":1.4,"1":1.1,"4":1.1,"130":1.1,"140":1.1,"N4":1.1,"G1":1.4,"G2":1.4,"26":1.4}
EWT_MPS_2025=dict(EWT_MPS_OLD); EWT_MPS_2025.update({"9":1.4,"E1":1.4,"E2":1.4})
ewt["mps_min"]=ewt.apply(lambda r:(EWT_MPS_2025 if r.year>=2025 else EWT_MPS_OLD).get(r.route),axis=1)
ewt["failed"]=ewt.apply(lambda r:(r.ewt_min>r.mps_min) if pd.notna(r.ewt_min) and pd.notna(r.mps_min) else None,axis=1)
ewt=ewt.sort_values(["route","year","period"]); ewt.to_csv(f"{OUT}/ewt_high_frequency_by_route_period.csv",index=False)
print("ewt rows",len(ewt),"routes",ewt.route.nunique())

def summarise(d,valcol):
    g=d[d[valcol].notna()].groupby("route").agg(periods=(valcol,"size"),mean=(valcol,"mean"),
        min=(valcol,"min"),max=(valcol,"max"),failures=("failed",lambda s:int((s==True).sum())),
        assessed=("failed",lambda s:int(s.notna().sum()))).reset_index()
    g["failure_pct"]=(100*g.failures/g.assessed.where(g.assessed>0)).round(1)
    return g
psum=summarise(punct,"punctuality_pct").sort_values(["failure_pct","mean"],ascending=[False,True])
psum.to_csv(f"{OUT}/punctuality_by_route_summary.csv",index=False)
lsum=summarise(lost,"lost_km_pct").sort_values(["failure_pct","mean"],ascending=False)
lsum.to_csv(f"{OUT}/lost_km_by_route_summary.csv",index=False)
esum=summarise(ewt,"ewt_min").sort_values(["failure_pct","mean"],ascending=False)
esum.to_csv(f"{OUT}/ewt_by_route_summary.csv",index=False)

# ---------- Charts ----------
def style(ax,title,sub,xlabel):
    ax.set_title(title,loc="left",fontsize=15,weight="bold",pad=30)
    ax.text(0,1.015,sub,transform=ax.transAxes,fontsize=9.5,color=GREY,va="bottom")
    ax.set_xlabel(xlabel,fontsize=10); ax.spines[["top","right"]].set_visible(False)
    ax.grid(axis="x",color="#d8cfc4",lw=.7); ax.set_axisbelow(True)
def footnote(fig,txt): fig.text(.01,.01,txt,fontsize=7.5,color=GREY,wrap=True)

rank=pooled[pooled.n>=100].copy()
net_gn=100*(df.code.isin(["Ghost","No Show"]).mean())
worst=rank.head(20).iloc[::-1]
fig,ax=plt.subplots(figsize=(11,7))
cols=[CLARET if r=="14" else TEAL for r in worst.route]
ax.barh(worst.route,worst.ghost_noshow_pct,color=cols)
for y,(_,r) in enumerate(worst.iterrows()):
    ax.text(r.ghost_noshow_pct+.08,y,f"{r.ghost_noshow_pct:.1f}%  ({int(r.ghost_noshow)}/{int(r.n)})",va="center",fontsize=9)
ax.axvline(net_gn,color=INK,ls="--",lw=1); ax.text(net_gn,len(worst)-.4,f" network {net_gn:.2f}%",fontsize=9)
ax.set_xlim(0,worst.ghost_noshow_pct.max()*1.35)
style(ax,"Ghost buses are not just a Route 14 problem","RTPI street audits Q1 2023–Q4 2025 (Q2 2024 missing) · worst 20 routes with n≥100 · Ghost + No Show %","% of audited departures coded Ghost or No Show")
footnote(fig,"Source: 11 NTA/Tracsis RTPI workbooks, departure coding, raw rows n=14,462 (workbook summaries total 14,459; see reconciliation CSV). Sampled stops only — not cancellations.")
fig.tight_layout(rect=[0,.04,1,1]); fig.savefig(f"{OUT}/09_rtpi_ghost_noshow_worst20_routes.{FMT}",dpi=200); plt.close(fig)

best=rank.tail(15).iloc[::-1]
fig,ax=plt.subplots(figsize=(11,6))
ax.barh(best.route,best.ghost_noshow_pct,color=[CLARET if r=="14" else TEAL for r in best.route])
for y,(_,r) in enumerate(best.iterrows()):
    ax.text(r.ghost_noshow_pct+.08,y,f"{r.ghost_noshow_pct:.1f}%  ({int(r.ghost_noshow)}/{int(r.n)})",va="center",fontsize=9)
ax.axvline(net_gn,color=INK,ls="--",lw=1); ax.set_xlim(0,max(best.ghost_noshow_pct.max()*1.4,net_gn*1.25))
style(ax,"The cleanest audited routes","RTPI audits Q1 2023–Q4 2025 · lowest Ghost + No Show %, routes with n≥100 only","% Ghost or No Show")
footnote(fig,"Small samples excluded. Zero events in ~100 audits does not prove a route never ghosts. Source: raw RTPI workbooks, departure coding.")
fig.tight_layout(rect=[0,.04,1,1]); fig.savefig(f"{OUT}/10_rtpi_ghost_noshow_best15_routes.{FMT}",dpi=200); plt.close(fig)

# scatter n vs rate all routes
fig,ax=plt.subplots(figsize=(11,6.5))
small=pooled[pooled.n<100]; big=pooled[pooled.n>=100]
ax.scatter(small.n,small.ghost_noshow_pct,s=28,color=GREY,alpha=.65,label="n<100 — do not rank")
ax.scatter(big.n,big.ghost_noshow_pct,s=42,color=TEAL,label="n≥100 — rankable")
r14=pooled[pooled.route=="14"].iloc[0]
ax.scatter([r14.n],[r14.ghost_noshow_pct],s=130,color=CLARET,zorder=5,label="Route 14")
for _,r in pd.concat([rank.head(6),pooled[pooled.route=="14"]]).iterrows():
    ax.annotate(r.route,(r.n,r.ghost_noshow_pct),textcoords="offset points",xytext=(6,6),fontsize=9)
ax.axhline(net_gn,color=INK,ls="--",lw=1); ax.set_xscale("log"); ax.legend(frameon=False,fontsize=9)
style(ax,"Every audited route, with its sample size","112 routes in RTPI audits 2023–2025 · log scale · grey routes have too few audits to rank","Audited departures (n, log scale)")
ax.set_ylabel("Ghost + No Show %"); ax.grid(axis="y",color="#d8cfc4",lw=.7)
footnote(fig,"Route 14: 10/646 = 1.55%, below network 2.45% — street audits flatter it vs lost-km/EWT contract data. Source: raw RTPI workbooks.")
fig.tight_layout(rect=[0,.04,1,1]); fig.savefig(f"{OUT}/11_rtpi_all_routes_n_vs_ghost_rate.{FMT}",dpi=200); plt.close(fig)

# punctuality failures worst
p=psum[psum.assessed>=13].head(20).iloc[::-1]
fig,ax=plt.subplots(figsize=(11,7))
ax.barh(p.route,p.failure_pct,color=CLARET)
for y,(_,r) in enumerate(p.iterrows()):
    ax.text(r.failure_pct+1,y,f"{int(r.failures)}/{int(r.assessed)} periods · mean {r['mean']:.1f}%",va="center",fontsize=9)
ax.set_xlim(0,128)
style(ax,"Low-frequency punctuality: routes that keep missing their standard","NTA route-by-route punctuality P7 2023–P6 2025 · % of periods below route MPS (A 70% / B 76% / C·Express 80%)","% of assessed periods failed")
footnote(fig,"Source: Q3 2023–Q2 2025 Punctuality Report Route-by-Route PDF, extracted table. Route 14 is high-frequency (EWT), not in this table.")
fig.tight_layout(rect=[0,.04,1,1]); fig.savefig(f"{OUT}/12_punctuality_failure_worst20_routes.{FMT}",dpi=200); plt.close(fig)

# lost km failures worst (all routes incl 14)
l=lsum[lsum.assessed>=13].head(20).iloc[::-1]
fig,ax=plt.subplots(figsize=(11,7))
ax.barh(l.route,l.failure_pct,color=[CLARET if r=="14" else TEAL for r in l.route])
for y,(_,r) in enumerate(l.iterrows()):
    ax.text(r.failure_pct+1,y,f"{int(r.failures)}/{int(r.assessed)} · mean {r['mean']:.1f}%",va="center",fontsize=9)
ax.set_xlim(0,128)
style(ax,"Lost kilometres: who breaches the 2% standard most often?","NTA reliability route-by-route P7 2023–P6 2025 · deductible lost km >2% = failed period","% of assessed periods failed")
footnote(fig,"Source: Reliability Report PDF extracted table. Deductible = after excused km removed; actual lost km is higher (Route 14 2025: 6.49% actual vs 4.32% deductible).")
fig.tight_layout(rect=[0,.04,1,1]); fig.savefig(f"{OUT}/13_lost_km_failure_worst20_routes.{FMT}",dpi=200); plt.close(fig)

# EWT failures all high-freq
e=esum.sort_values("failure_pct").copy()
fig,ax=plt.subplots(figsize=(11,6.5))
ax.barh(e.route,e.failure_pct,color=[CLARET if r=="14" else TEAL for r in e.route])
for y,(_,r) in enumerate(e.iterrows()):
    ax.text(r.failure_pct+1,y,f"{int(r.failures)}/{int(r.assessed)} · mean {r['mean']:.2f} min",va="center",fontsize=9)
ax.set_xlim(0,135)
style(ax,"Excess wait time: high-frequency routes vs their standard","NTA EWT P7 2023–P6 2025 · % periods above route MPS · Route 14 in claret","% of assessed periods failed")
footnote(fig,"Source: Punctuality Report Route-by-Route PDF, high-frequency EWT tables + MPS table p.1. E1/E2/G1/G2/S2/26 enter 2025 only.")
fig.tight_layout(rect=[0,.04,1,1]); fig.savefig(f"{OUT}/14_ewt_failure_high_frequency_routes.{FMT}",dpi=200); plt.close(fig)

# yearly ghost trend top routes? network + 14 by year
yr=agg(df,["year"]); yr14=agg(df[df.route=="14"],["year"])
fig,ax=plt.subplots(figsize=(11,5.5))
ax.plot(yr.year,yr.ghost_noshow_pct,marker="o",color=TEAL,lw=2.5,label="Network")
ax.plot(yr14.year,yr14.ghost_noshow_pct,marker="o",color=CLARET,lw=2.5,label="Route 14")
for _,r in yr.iterrows(): ax.annotate(f"{r.ghost_noshow_pct:.2f}% (n={int(r.n):,})",(r.year,r.ghost_noshow_pct),xytext=(0,10),textcoords="offset points",ha="center",fontsize=9)
for _,r in yr14.iterrows(): ax.annotate(f"{r.ghost_noshow_pct:.2f}% (n={int(r.n)})",(r.year,r.ghost_noshow_pct),xytext=(0,-18),textcoords="offset points",ha="center",fontsize=9,color=CLARET)
ax.set_xticks([2023,2024,2025]); ax.legend(frameon=False)
style(ax,"Ghost + No Show rate by year","RTPI audits · 2024 has only Q1/Q3/Q4 (Q2 missing) · sampled stops","Ghost + No Show %")
ax.set_xlabel(""); ax.grid(axis="y",color="#d8cfc4",lw=.7)
footnote(fig,"Source: raw RTPI workbooks, departure coding. Q4 2025 recorded zero Incorrect/No Show network-wide — treat late improvement cautiously.")
fig.tight_layout(rect=[0,.05,1,1]); fig.savefig(f"{OUT}/15_rtpi_ghost_rate_by_year_network_vs_14.{FMT}",dpi=200); plt.close(fig)

print("\nPOOLED n>=100 worst:\n",rank.head(12)[["route","n","ghost","no_show","incorrect","ghost_noshow_pct"]].to_string(index=False))
print("\nbest:\n",rank.tail(8)[["route","n","ghost_noshow","ghost_noshow_pct"]].to_string(index=False))
print("Route14 rank",int(rank[rank.route=='14'].rank_n100.iloc[0]),"of",len(rank),r14.to_dict())
print("\nPUNCT worst:\n",psum.head(10).to_string(index=False))
print("\nLOST worst:\n",lsum.head(12).to_string(index=False))
print("lost 14:\n",lsum[lsum.route=='14'].to_string(index=False))
print("\nEWT:\n",esum.to_string(index=False))
