#!/usr/bin/env python3
"""Draft YouTube chapters from a timestamped SRT/VTT/Whisper JSON transcript."""
import argparse,json,re,os,sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","yt-edit"))
from deadair import load
STOP=set("the a an of for to in on and or is are was were be been with this that it as at by from you your i my we our they them but so if then what which who how when where why".split())
def main():
 p=argparse.ArgumentParser();p.add_argument("transcript");p.add_argument("--target",type=int,default=7);p.add_argument("--json",action="store_true");a=p.parse_args()
 cues=load(a.transcript)
 if len(cues)<6:raise SystemExit("Need at least six transcript cues.")
 duration=cues[-1][1];candidates=[]
 for i in range(1,len(cues)):
  gap=cues[i][0]-cues[i-1][1]
  before=" ".join(x[2] for x in cues[max(0,i-10):i]);after=" ".join(x[2] for x in cues[i:i+10])
  kw=lambda s:{w for w in re.findall(r"[a-z']{4,}",s.lower()) if w not in STOP}
  x,y=kw(before),kw(after);shift=1-len(x&y)/len(x|y) if x|y else 0
  candidates.append((gap*1.5+shift*3,cues[i][0]))
 picked=[0.0]
 for _,t in sorted(candidates,reverse=True):
  if len(picked)>=a.target:break
  if all(abs(t-v)>=10 for v in picked) and duration-t>=10:picked.append(t)
 picked.sort();chapters=[]
 for i,t in enumerate(picked):
  end=picked[i+1] if i+1<len(picked) else duration
  body=" ".join(c[2] for c in cues if c[0]>=t and c[1]<=end)
  kws=kw(body);label=" ".join(sorted(kws,key=lambda w:-body.lower().count(w))[:3]) or "Section"
  chapters.append({"seconds":round(t,1),"timestamp":f"{int(t//60):02d}:{int(t%60):02d}","draft_title":label.title(),"duration":round(end-t,1)})
 valid=len(chapters)>=3 and chapters[0]["seconds"]==0 and all(x["duration"]>=10 for x in chapters)
 out={"valid":valid,"chapters":chapters}
 print(json.dumps(out,indent=2) if a.json else "\n".join(f'{x["timestamp"]} {x["draft_title"]}' for x in chapters)+f'\nValid: {valid}')
if __name__=="__main__":main()
