"""Figure 1: study design."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path
A=Path(__file__).resolve().parents[1]/"figures"
BLUE,ORG,INK,MUTE="#2a78d6","#eb6834","#0b0b0b","#52514e"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"text.color":INK,"savefig.dpi":400})
def boxes(path,w,h,items,arrows,size=7.0):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off")
    for x,y,bw,bh,t,c in items:
        ax.add_patch(FancyBboxPatch((x,y),bw,bh,boxstyle="round,pad=0,rounding_size=1.2",fc="white",ec=c,lw=1.3))
        ax.text(x+bw/2,y+bh/2,t,ha="center",va="center",fontsize=size,linespacing=1.35)
    for a,b in arrows: ax.annotate("",xy=b,xytext=a,arrowprops=dict(arrowstyle="-|>",color=MUTE,lw=1))
    fig.savefig(path,bbox_inches="tight",pad_inches=.04); plt.close(fig)
# ---- screener fig1: design and flow of records (counts read from results/values.json)
import json
S=json.loads((A.parent/"results/values.json").read_text(encoding="utf-8"))["screen"]
def flow(name, tp, fn, fp, tn):
    return f"{name}\n{tp+fn+fp+tn:,} records scored\n{tp+fp:,} kept, {fn+tn:,} excluded\n(included missed: {fn})"
def reg(r, neg, spec_key, total_neg):
    tn=round(r[spec_key]*total_neg); tp=r["includes"]-r["includes_missed"]
    return tp, r["includes_missed"], total_neg-tn, tn
a=reg(S["A_reg"],None,"pooled_specificity",S["A_corr"]["neg"])
b=reg(S["B_reg"],None,"spec_pooled",S["B_reg"]["negatives"])
c4=lambda x:(x["tp"],x["fn"],x["fp"],x["tn"])
n_reused=len(S["reuse"]["reused"]); n_unused=len(S["reuse"]["unused"])
boxes(A/"figure1_design.png",7.4,6.4,[
 (12,90,76,9,"Published meta-analyses with identifiable included trials\n(Cochrane and PubMed Central); split by hashed review ID",MUTE),
 (0,71,23,13,"Development\nreviews: prompt\nand cut-off\n(score < 25) chosen",MUTE),
 (25.5,71,23,13,"24 held-back\nreviews",BLUE),
 (51,71,23,13,"New reviews\n(not screened\nbefore)",BLUE),
 (76.5,71,23,13,f"Real searches:\n7 reviews\n{n_reused} screened before\n{n_unused} not",ORG),
 (25.5,34,23,33,flow("Run A: narrow pools",*a)+"\n\n"+flow("Run B: broad pools",*b),BLUE),
 (51,34,23,33,flow("Run C: 20 reviews",*c4(S["C"]))+"\n\n"+flow("Run D: 25 reviews",*c4(S["D"])),BLUE),
 (76.5,52,23,15,flow("Run E",*c4(S["E"])),ORG),
 (14,17,72,11,"Each record scored 0 to 100 from the review's title and abstract text;\nexcluded if score < 25; otherwise left for a person to read",MUTE),
 (14,0,72,13,"Recall, specificity and projected reading compared with the goal:\nrecall of at least 99% with at most 3% of records read by a person.\nNot met.",ORG)],
 [((20,90),(11.5,84.5)),((40,90),(37,84.5)),((60,90),(62.5,84.5)),((80,90),(88,84.5)),((37,71),(37,67.5)),((62.5,71),(62.5,67.5)),((88,71),(88,67.5)),
  ((37,34),(40,28.5)),((62.5,34),(60,28.5)),((88,52),(80,28.5)),((50,17),(50,13.5))], size=6.5)
