#!/usr/bin/env python3
"""Lint title/thumbnail pairs. Heuristic only; human review is required."""
import argparse,re,json
STOP={"the","a","an","of","for","to","in","on","and","or","is","are","with","your","you","my","this","that","it","how","what","why"}
VAGUE={"amazing","incredible","insane","crazy","huge","massive","ultimate","best","powerful","secret","epic"}
def words(s): return re.findall(r"[a-z0-9']+",s.lower())
def check(title,thumb=""):
 issues=[]; good=[]; n=len(title.strip())
 if n>100: issues.append("Over 100 characters.")
 elif n>60: issues.append("May truncate in desktop search.")
 else: good.append("Within 60 characters.")
 if n>40: issues.append("Mobile feed may truncate the title.")
 if sum(1 for x in title.split() if len(x)>2 and x.isupper())>2: issues.append("Too many all-caps words.")
 if any(w in VAGUE for w in words(title)): issues.append("Replace vague adjectives with specific evidence.")
 if not re.search(r"\d|\b[A-Z][a-z]+\b",title): issues.append("Consider a specific name, date or number if relevant.")
 if thumb:
  overlap=(set(words(title))-STOP)&(set(words(thumb))-STOP)
  if overlap: issues.append("Thumbnail repeats title words: "+", ".join(sorted(overlap)))
  if len(words(thumb))>3: issues.append("Thumbnail text exceeds three words.")
 score=max(0,100-14*len(issues)+4*len(good))
 return {"title":title,"thumbnail":thumb,"score":score,"issues":issues,"good":good}
def main():
 p=argparse.ArgumentParser();p.add_argument("--title",required=True);p.add_argument("--thumb",default="");p.add_argument("--json",action="store_true");a=p.parse_args()
 r=check(a.title,a.thumb);print(json.dumps(r,indent=2) if a.json else f'{r["score"]}/100\nIssues: {r["issues"]}\nGood: {r["good"]}')
if __name__=="__main__":main()
