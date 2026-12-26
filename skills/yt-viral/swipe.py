#!/usr/bin/env python3
"""Rank collected public videos against their own channel median. Requires >=4 videos/channel."""
import argparse,json,statistics
def main():
 p=argparse.ArgumentParser();p.add_argument("input_json");p.add_argument("--min",type=float,default=1.5);p.add_argument("--json",action="store_true");a=p.parse_args()
 data=json.load(open(a.input_json,encoding="utf-8"));data=data.get("videos",[]) if isinstance(data,dict) else data
 groups={}
 for v in data:groups.setdefault(v.get("channel","?"),[]).append(v)
 out=[];skipped=[]
 for ch,vs in groups.items():
  if len(vs)<4:skipped.append({"channel":ch,"count":len(vs)});continue
  med=statistics.median(float(v.get("views",0) or 0) for v in vs)
  for v in vs:
   multiple=(float(v.get("views",0) or 0)/med) if med else 0
   if multiple>=a.min:out.append({"channel":ch,"title":v.get("title",""),"views":v.get("views",0),"channel_median":med,"multiple":round(multiple,2),"url":v.get("url","")})
 out.sort(key=lambda x:-x["multiple"]);result={"outliers":out,"skipped_channels_under_four_videos":skipped,"caveat":"Outlier status is not proof of why a video performed well."}
 print(json.dumps(result,indent=2) if a.json else "\n".join(f'{x["multiple"]}x | {x["channel"]} | {x["title"]}' for x in out) or "No outliers above threshold.")
if __name__=="__main__":main()
