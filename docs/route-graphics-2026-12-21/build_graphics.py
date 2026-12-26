#!/usr/bin/env python3
"""Dublin Bus route comparison graphics from verified text tables in Brian's FOI archive.
Sources: dossier §4.1-4.4, RTPI 11-quarter summary, wiki Key-Findings.
Raw XLSX/PDF parsing NOT done: archive triggered execution-risk check (see README)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

OUT = os.environ.get("GHOSTBUS_OUT_DIR", os.path.dirname(os.path.abspath(__file__)))
FMT = os.environ.get("GHOSTBUS_FORMAT", "svg").lstrip(".")
SALMON, INK, CLARET, TEAL, GREY = "#fff1e5", "#33302e", "#990f3d", "#0d7680", "#8a8580"
plt.rcParams.update({"font.family":"serif","font.serif":["DejaVu Serif","Noto Serif"],
 "text.color":INK,"axes.edgecolor":GREY,"axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,
 "figure.facecolor":SALMON,"axes.facecolor":SALMON,"savefig.facecolor":SALMON})

def save(fig,name):
    stem, _ = os.path.splitext(name)
    out_name = f"{stem}.{FMT}"
    fig.tight_layout(); fig.savefig(os.path.join(OUT,out_name),dpi=200); plt.close(fig); print(out_name)
def style(ax,title,sub=None):
    ax.set_title(title,loc="left",fontsize=15,fontweight="bold",pad=30)
    if sub: ax.text(0,1.02,sub,transform=ax.transAxes,fontsize=9.5,color=GREY)
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)
    ax.grid(axis="x",color="#e6d9c8",lw=.7); ax.set_axisbelow(True); ax.tick_params(length=0)
def footnote(fig,text): fig.text(.01,.005,text,fontsize=7.5,color=GREY,wrap=True)

# ---- data (dossier 4.3) ----
run=[ # route, planned23, planned25, creep_min, creep_pct, actual23, actual25, slowdown
 ("14 Dundrum→Kilmore",80.09,87.67,7.58,9.5,82.26,91.64,9.38),
 ("14 Kilmore→Dundrum",81.33,87.30,5.97,7.3,85.14,91.83,6.69),
 ("15",78.08,90.91,12.83,16.4,86.07,94.37,8.30),
 ("39A",85.44,97.74,12.30,14.4,92.04,100.30,8.26),
 ("27",102.28,114.44,12.16,11.9,107.99,118.02,10.03),
 ("16",89.20,98.57,9.37,10.5,92.65,101.43,8.78),
 ("140",60.19,68.94,8.75,14.5,62.70,69.62,6.92),
 ("9",83.19,91.30,8.11,9.7,86.84,94.68,7.84),
 ("N4",68.39,75.91,7.52,11.0,72.70,78.36,5.66),
 ("123",63.00,69.36,6.36,10.1,64.63,71.91,7.28),
 ("1",33.28,37.87,4.59,13.8,35.79,38.60,2.81),
 ("130",32.66,35.02,2.36,7.2,33.61,35.83,2.22),
 ("40",54.75,56.00,1.25,2.3,56.14,57.57,1.43)]
with open(f"{OUT}/running_times_high_frequency.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["route","planned_feb2023_min","planned_feb2025_min","timetable_creep_min","timetable_creep_pct","actual_feb2023_min","actual_feb2025_min","actual_slowdown_min","source"])
    for r in run: w.writerow([*r,"FOI 2026-0060 via dossier 4.3"])
    w.writerow(["E1 (new 2025)","","102.02","","","","112.91","10.89 over timetable","FOI 2026-0060 via dossier 4.3"])

d=sorted(run,key=lambda r:r[4])
fig,ax=plt.subplots(figsize=(10,6.2))
cols=[CLARET if r[0].startswith("14 ") else TEAL for r in d]
ax.barh([r[0] for r in d],[r[4] for r in d],color=cols,height=.62)
for i,r in enumerate(d): ax.text(r[4]+.25,i,f"+{r[4]:.1f}%  (+{r[3]:.2f} min)",va="center",fontsize=9)
ax.set_xlim(0,20); ax.set_xlabel("Increase in planned AM-peak running time, Feb 2023 → Feb 2025 (%)")
style(ax,"Every high-frequency timetable got longer","Route 15 padded most (+16.4%); Route 14 in claret. New E1 excluded (no 2023 baseline).")
footnote(fig,"Source: FOI 2026-0060 running-times export, dossier §4.3. AM peak 07:00–09:30, February averages.")
save(fig,"01_timetable_creep_by_route.png")

d=sorted(run,key=lambda r:r[7])
fig,ax=plt.subplots(figsize=(10,6.2))
ax.barh([r[0] for r in d],[r[7] for r in d],color=[CLARET if r[0].startswith("14 ") else TEAL for r in d],height=.62)
for i,r in enumerate(d): ax.text(r[7]+.2,i,f"+{r[7]:.2f} min",va="center",fontsize=9)
ax.set_xlim(0,12.5); ax.set_xlabel("Increase in actual AM-peak journey time, Feb 2023 → Feb 2025 (minutes)")
style(ax,"Actual journeys slowed even more than timetables","Route 27 worst (+10.0 min); Route 14 Dundrum→Kilmore second (+9.4 min, peak 99.81).")
footnote(fig,"Source: FOI 2026-0060, dossier §4.3. E1 (new): 112.91 min actual vs 102.02 planned in Feb 2025.")
save(fig,"02_actual_slowdown_by_route.png")

# gap actual-planned 2025
gap=sorted([(r[0],round(r[6]-r[2],2)) for r in run]+[("E1 (new)",10.89)],key=lambda x:x[1])
fig,ax=plt.subplots(figsize=(10,6.4))
ax.barh([g[0] for g in gap],[g[1] for g in gap],color=[CLARET if g[0].startswith("14 ") else (GREY if g[1]<0 else TEAL) for g in gap],height=.62)
ax.axvline(0,color=INK,lw=1)
for i,g in enumerate(gap): ax.text(g[1]+(.25 if g[1]>=0 else -.25),i,f"{g[1]:+.2f}",va="center",ha="left" if g[1]>=0 else "right",fontsize=9)
ax.set_xlabel("Actual minus planned AM-peak running time, Feb 2025 (minutes)")
style(ax,"Who still misses the padded timetable?","New E1 runs 10.9 min behind its brand-new timetable; Route 14 +4.0/+4.5 min.")
footnote(fig,"Derived: actual − planned, Feb 2025, dossier §4.3. Negative = faster than timetable on average.")
save(fig,"03_actual_vs_planned_2025.png")

# ---- RTPI quarterly: raw coded rows (rtpi_network_by_quarter.csv / rtpi_reconciliation_by_quarter.csv);
# Route 14 raw = summary. Tuple: quarter, network n, correct, incorrect, ghost, no_show,
# route14 n, r14 correct, r14 incorrect, r14 ghost, r14 no_show.
rtpi=[("Q1 2023",1320,1253,25,33,9,73,70,3,0,0),("Q2 2023",1175,1141,9,18,7,39,39,0,0,0),
("Q3 2023",1335,1311,7,15,2,76,74,1,1,0),("Q4 2023",1344,1281,9,42,12,74,71,1,2,0),
("Q1 2024",1342,1271,10,51,10,76,75,1,0,0),("Q3 2024",1376,1343,5,24,4,58,57,0,1,0),
("Q4 2024",1077,1059,0,17,1,40,40,0,0,0),("Q1 2025",1111,1084,4,22,1,20,18,0,1,1),
("Q2 2025",1039,1015,3,19,2,20,20,0,0,0),("Q3 2025",1585,1544,11,29,1,97,93,0,4,0),
("Q4 2025",1758,1723,0,35,0,73,73,0,0,0)]
with open(f"{OUT}/rtpi_quarterly_network_vs_route14.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["quarter","network_obs","correct","incorrect","ghost","no_show","ghost_noshow_pct","route14_obs","r14_correct","r14_incorrect","r14_ghost","r14_no_show","r14_ghost_noshow_pct"])
    for q,n,c,i,g,ns,rn,rc,ri,rg,rns in rtpi:
        w.writerow([q,n,c,i,g,ns,round(100*(g+ns)/n,2),rn,rc,ri,rg,rns,round(100*(rg+rns)/rn,2)])
fig,ax=plt.subplots(figsize=(10.5,5.6))
x=range(len(rtpi)); net=[100*(r[4]+r[5])/r[1] for r in rtpi]; r14=[100*(r[9]+r[10])/r[6] for r in rtpi]
ax.plot(x,net,marker="o",color=TEAL,lw=2.4,label="All routes at audited stops")
ax.plot(x,r14,marker="s",color=CLARET,lw=2.4,label="Route 14 only")
for i,(a,b) in enumerate(zip(net,r14)):
    ax.annotate(f"{a:.1f}",(i,a),textcoords="offset points",xytext=(0,8),ha="center",fontsize=8,color=TEAL)
    off,ha=((12,-4),"left") if b>=10 else ((0,-14),"center")
    ax.annotate(f"{b:.1f}",(i,b),textcoords="offset points",xytext=off,ha=ha,fontsize=8,color=CLARET)
ax.set_xticks(list(x)); ax.set_xticklabels([r[0] for r in rtpi],rotation=35,ha="right")
ax.set_ylabel("Ghost + No Show (% of observations)"); ax.grid(axis="y",color="#e6d9c8",lw=.7); ax.grid(axis="x",visible=False)
style(ax,"Ghost buses in the street audits: network vs Route 14","Q2 2024 audit omitted from FOI release. Route 14 samples small (20–97/quarter) — treat spikes cautiously.")
ax.legend(frameon=False,loc="upper right")
footnote(fig,"Source: Tracsis RTPI audits FOI 2026-0060, raw coded rows. 14,462 obs; Route 14 n=646. Ghost=bus arrived never on RTPI; No Show=on RTPI, vanished.")
save(fig,"04_rtpi_ghost_rate_network_vs_route14.png")

# RTPI composition totals (raw coded rows, matching charts 09-15)
fig,ax=plt.subplots(figsize=(10,4.8))
cats=["Correct","Incorrect","Ghost","No Show"]; net=[14025,83,305,49]; r14=[630,6,9,1]
ax.barh(["All routes (n=14,462)","Route 14 (n=646)"],[100*net[0]/sum(net),100*r14[0]/sum(r14)],color=TEAL,height=.5,label="Correct")
left=[100*net[0]/sum(net),100*r14[0]/sum(r14)]
for j,col in [(1,GREY),(2,CLARET),(3,INK)]:
    vals=[100*net[j]/sum(net),100*r14[j]/sum(r14)]
    ax.barh(["All routes (n=14,462)","Route 14 (n=646)"],vals,left=left,color=col,height=.5,label=cats[j])
    left=[l+v for l,v in zip(left,vals)]
ax.set_xlim(94,100.4); ax.set_xlabel("% of observations (axis truncated at 94%)")
style(ax,"RTPI audit outcomes, 11 quarters pooled","Network 305 Ghost + 49 No Show (2.45%); Route 14 9+1 (1.55%) — audits flatter Route 14.")
ax.legend(frameon=False,ncol=4,loc="lower center",bbox_to_anchor=(.5,-.32))
footnote(fig,"Source: raw coded RTPI rows (see rtpi_reconciliation_by_quarter.csv). Stop 2848 dropped in 2025; Q4 2025 recorded 0 Incorrect/No Show.")
save(fig,"05_rtpi_outcomes_pooled.png")

# ---- Route 14 lost km 2025 (dossier 4.1) ----
lost=[("P1",2.71,1.53,43.3),("P2",4.54,2.45,45.9),("P3",6.34,4.09,35.6),("P4",5.01,2.75,45.2),
("P5",5.30,3.71,30.0),("P6",5.81,4.34,25.3),("P7",8.51,7.53,11.6),("P8",6.86,6.24,9.1),
("P9",6.26,4.97,20.7),("P10",9.32,6.40,31.3),("P11",8.23,5.32,35.4),("P12",7.05,3.34,52.6),("P13",7.76,3.08,60.3)]
with open(f"{OUT}/route14_lost_km_2025.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["period_2025","actual_lost_pct","deductible_lost_pct","pct_of_lost_excused","standard_pct"])
    for r in lost: w.writerow([*r,2.0])
fig,ax=plt.subplots(figsize=(10.5,5.6)); x=range(len(lost))
ax.bar([i-.2 for i in x],[r[1] for r in lost],width=.4,color=CLARET,label="Actual lost km %")
ax.bar([i+.2 for i in x],[r[2] for r in lost],width=.4,color=TEAL,label="Deductible (published) %")
ax.axhline(2.0,color=INK,lw=1.4,ls="--"); ax.text(12.4,2.15,"2.0% standard",fontsize=9,ha="right")
ax.set_xticks(list(x)); ax.set_xticklabels([r[0] for r in lost]); ax.set_ylabel("% of planned km lost")
ax.grid(axis="y",color="#e6d9c8",lw=.7); ax.grid(axis="x",visible=False)
style(ax,"Route 14, 2025: what was cancelled vs what was published","6.49% actual vs 4.32% deductible for the year; excused share hit 60.3% in P13.")
ax.legend(frameon=False)
footnote(fig,"Source: FOI 2026-0030 Record 1, dossier §4.1. 75,985 actual lost km of 1,170,298 planned.")
save(fig,"06_route14_actual_vs_deductible_2025.png")

# ---- longitudinal deductible + EWT (dossier 4.2) ----
periods=[f"P{i} 2023" for i in range(7,14)]+[f"P{i} 2024" for i in range(1,14)]+[f"P{i} 2025" for i in range(1,14)]
ded=[6.3,10.8,7.8,8.0,3.6,4.1,5.5, 3.8,3.6,4.4,3.3,5.7,2.8,5.4,3.5,2.0,3.1,1.8,2.2,2.2, 1.53,2.45,4.09,2.75,3.71,4.34,7.53,6.24,4.97,6.40,5.32,3.34,3.08]
ewt=[1.97,2.62,2.58,2.47,1.85,2.27,2.41, 1.69,1.51,1.75,1.36,2.03,1.46,2.07,1.47,1.55,1.90,1.53,2.34,2.29, 1.05,1.55,2.04,1.69,1.63,1.81,2.42,1.86,1.86]+[None]*4
with open(f"{OUT}/route14_longitudinal_2023_2025.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["period","deductible_lost_km_pct","ewt_min","lost_km_standard_pct","ewt_standard_min"])
    for p,a,b in zip(periods,ded,ewt): w.writerow([p,a,b if b is not None else "withheld s.30(1)(a)",2.0,1.40])
fig,axes=plt.subplots(2,1,figsize=(11,7),sharex=True)
axes[0].bar(range(len(ded)),ded,color=[TEAL if v<=2.0 else CLARET for v in ded])
axes[0].axhline(2.0,color=INK,ls="--",lw=1.2); axes[0].set_ylabel("Deductible lost km %")
style(axes[0],"Route 14 breached both standards for three years","Lost km failed 30/33 periods; EWT failed 27/29. EWT P10–P13 2025 withheld.")
ev=[v if v is not None else 0 for v in ewt]
axes[1].bar(range(len(ewt)),ev,color=[TEAL if (v is not None and v<=1.40) else (GREY if v is None else CLARET) for v in ewt])
axes[1].axhline(1.40,color=INK,ls="--",lw=1.2); axes[1].set_ylabel("Excess Wait Time (min)")
axes[1].set_xticks(range(len(periods))); axes[1].set_xticklabels(periods,rotation=45,ha="right",fontsize=8)
for ax in axes: ax.grid(axis="y",color="#e6d9c8",lw=.7); ax.grid(axis="x",visible=False)
footnote(fig,"Source: dossier §4.2 (NTA reports + FOI 2026-0030). Standards: lost km ≤2.0%, EWT ≤1.40 min.")
save(fig,"07_route14_longitudinal_breaches.png")

# ---- 74 / 116 punctuality summary ----
with open(f"{OUT}/punctuality_routes_74_116_summary.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["route","standard_pct","periods_failed","periods_reported","range_or_low","source"])
    w.writerow([74,80,19,19,"49.5-72.4% (2024-P6 2025)","NTA punctuality reports via dossier 4.2"])
    w.writerow([116,70,18,26,"low 26.7% P11 2023","NTA punctuality reports via dossier 4.2"])
fig,ax=plt.subplots(figsize=(10,4.6))
ax.barh(["Route 116 (70% standard)","Route 74 (80% standard)"],[18/26*100,100],color=CLARET,height=.5)
for i,(a,b) in enumerate([(18,26),(19,19)]): ax.text(a/b*100+1,i,f"failed {a}/{b} periods",va="center",fontsize=10)
ax.set_xlim(0,122); ax.set_xlabel("% of reported periods failing punctuality standard")
style(ax,"Neighbouring low-frequency routes fail too","Route 74 never passed in 19 periods (49.5–72.4% vs 80%); Route 116 low of 26.7%.")
footnote(fig,"Source: NTA punctuality reports Q3 2023–Q2 2025 via dossier §4.2. Full route-by-route PDF not yet extracted — see README.")
save(fig,"08_punctuality_74_116.png")
print("done")
