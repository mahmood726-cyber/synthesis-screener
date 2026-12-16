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
# ---- screener fig1
boxes(A/"figure1_design.png",7.4,5.6,[
 (18,89,64,10,"Published meta-analyses with identifiable included trials\n(Cochrane and PubMed Central); split by hashed review ID",MUTE),
 (0,70,30,11,"Development reviews\nprompt and cut-off (score < 25)\nchosen here",MUTE),
 (35,70,30,11,"24 held-back reviews",BLUE),
 (70,70,30,11,"Reviews never screened\nin an earlier run",BLUE),
 (35,48,30,15,"Run A: narrow topic pools\n1,034 records\nRun B: broad search-like pools\n2,682 records (same reviews)",BLUE),
 (70,48,30,15,"Run C: 20 reviews, two prompts\nRun D: 25 reviews\nRun E: authors' own PubMed\nsearches, 7 reviews",BLUE),
 (35,27,65,12,"Each record scored 0 to 100 from the review's title and methods text;\nexcluded if score < 25; otherwise left for a person to read",MUTE),
 (35,6,65,13,"Recall, specificity and projected reading compared with the goal:\nrecall of at least 99% with at most 3% of records read by a person.\nNot met.",ORG)],
 [((35,89),(15,81.5)),((50,89),(50,81.5)),((65,89),(85,81.5)),((50,70),(50,63.5)),((85,70),(85,63.5)),((50,48),(55,39.5)),((85,48),(80,39.5)),((67.5,27),(67.5,19.5))])
