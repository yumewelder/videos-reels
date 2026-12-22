import json,math
TL={x["id"]:x for x in json.load(open("/home/claude/video/b3d/tl.json"))}; t0=lambda k:TL[k]["t0"]
CUT=[math.ceil(x*30-1e-2) for x in(0,t0("a45"),t0("a45")+5.30,t0("c120"),t0("c120")+4.30,t0("b80"),t0("b80")+2.35,t0("b80")+3.90,t0("ficha"))]; END=CUT[-1]
FULL=[(t0("a45")+3.5,t0("a45")+6.05),(t0("c120")+4.3,t0("c120")+5.05),(t0("b80")+3.9,t0("b80")+5.7),(t0("a45")+2.85,t0("a45")+3.15)]
def seg(f): return sum(f>=q for q in CUT)-1
need=[]
for f in range(END):
    s=seg(f); r=f-CUT[s]
    if r%2==0 or f==CUT[s+1]-1 or any(a<=f/30<=b for a,b in FULL): need.append(f)
if __name__=="__main__": print(len(need),CUT,END); json.dump(need,open("/home/claude/video/b3d/need.json","w"))
