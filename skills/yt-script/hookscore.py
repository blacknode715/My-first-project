#!/usr/bin/env python3
"""Heuristic hook diagnostic. Not a predictor of views or retention."""
import re, sys, json
FILLER={"basically","actually","literally","just","really","very","guys","hey","welcome","today","subscribe","channel"}
VAGUE={"amazing","incredible","insane","crazy","huge","massive","secret","ultimate","unbelievable"}
def words(s): return re.findall(r"[a-z0-9'%$.]+",s.lower())
def score(s):
 w=words(s); n=len(w)
 specific=max(0,min(100,40+20*len(re.findall(r"\b\d+[\d,.]*%?\b",s))-15*sum(x in VAGUE for x in w)-5*sum(x in FILLER for x in w)))
 address=min(100,25+22*sum(x in {"you","your","you're"} for x in w)+(25 if any(x in {"you","your"} for x in w[:6]) else 0))
 stakes=min(100,20+25*sum(x in {"lose","lost","risk","cost","fail","death","dead","before","stop","never","wrong","danger"} for x in w))
 curiosity=min(100,20+18*sum(x in {"why","how","what","which","until","before","but","except","reason","actually"} for x in w)+(15 if "?" in s else 0))
 brevity=100 if 8<=n<=24 else max(10,100-8*abs(n-16))
 parts={"specificity":specific,"audience_address":address,"stakes":stakes,"curiosity":curiosity,"brevity":brevity}
 vals=list(parts.values()); total=round(.6*sum(vals)/len(vals)+.4*min(vals))
 return {"hook":s,"scores":parts,"total":total,"weakest":min(parts,key=parts.get)}
def main():
 a=sys.argv[1:]
 if "--hook" in a: lines=[a[a.index("--hook")+1]]
 elif a and a[0] not in ("-h","--help"): lines=[x.strip() for x in open(a[0],encoding="utf-8") if x.strip()]
 else: print('Usage: python hookscore.py --hook "..." | hooks.txt'); return
 rows=sorted((score(x) for x in lines),key=lambda x:-x["total"])
 print(json.dumps(rows,indent=2,ensure_ascii=False))
if __name__=="__main__": main()
