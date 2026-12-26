#!/usr/bin/env python3
"""Create an edit decision list from SRT/VTT or Whisper JSON. Does not edit media."""
import argparse,json,re,os
FILLER=re.compile(r"^[\s,.-]*(um+|uh+|er+|ah+|so|okay|ok|right|yeah|basically|actually|you know|i mean)[\s,.-]*$",re.I)
def ts(s):
 p=s.strip().replace(",",".").split(":")
 return int(p[0])*3600+int(p[1])*60+float(p[2]) if len(p)==3 else int(p[0])*60+float(p[1])
def load(path):
 raw=open(path,encoding="utf-8",errors="replace").read()
 if path.endswith(".json"):
  d=json.loads(raw); segs=d.get("segments",d if isinstance(d,list) else [])
  return [(float(x["start"]),float(x["end"]),(x.get("text") or "").strip()) for x in segs]
 cues=[];cur=None
 for line in raw.splitlines():
  m=re.match(r"\s*([\d:,.]+)\s*-->\s*([\d:,.]+)",line)
  if m: cur=[ts(m.group(1)),ts(m.group(2)),[]];cues.append(cur)
  elif cur is not None and line.strip() and not line.strip().isdigit():cur[2].append(line.strip())
 return [(a,b," ".join(t)) for a,b,t in cues if t]
def main():
 p=argparse.ArgumentParser();p.add_argument("transcript");p.add_argument("--floor",type=float,default=.45);p.add_argument("--json",action="store_true");a=p.parse_args()
 c=load(a.transcript);cuts=[]
 for i,(s,e,t) in enumerate(c):
  if FILLER.match(t):cuts.append({"kind":"FILLER","start":s,"end":e,"why":t})
  if i:
   gap=s-c[i-1][1]
   if gap>a.floor:cuts.append({"kind":"DEAD","start":round(c[i-1][1]+a.floor/2,3),"end":round(s-a.floor/2,3),"why":f"{gap:.2f}s pause"})
  if i and t.strip() and not FILLER.match(t):
   prev=next((c[j][2] for j in range(i-1,-1,-1) if c[j][2].strip() and not FILLER.match(c[j][2])),"")
   norm=lambda x:re.sub(r"[^a-z ]","",x.lower()).split()[:5]
   if len(norm(t))>=3 and norm(t)==norm(prev):cuts.append({"kind":"REPEAT","start":c[i-1][0],"end":c[i-1][1],"why":"Repeated opening phrase"})
 out={"cues":len(c),"cuts":cuts,"note":"Review against actual footage; no media is changed."}
 print(json.dumps(out,indent=2) if a.json else "\n".join(f'{x["kind"]} {x["start"]:.2f}-{x["end"]:.2f}: {x["why"]}' for x in cuts) or "No cuts flagged.")
if __name__=="__main__":main()
