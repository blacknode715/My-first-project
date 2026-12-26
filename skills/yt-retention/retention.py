#!/usr/bin/env python3
"""Summarise a YouTube Studio audience-retention CSV. Diagnostic, not causal proof."""
import argparse,csv,json
def main():
 p=argparse.ArgumentParser();p.add_argument("csv_file");p.add_argument("--duration",type=float);p.add_argument("--json",action="store_true");a=p.parse_args()
 rows=[]
 with open(a.csv_file,encoding="utf-8-sig",newline="") as f:
  for r in csv.reader(f):
   nums=[]
   for v in r:
    try:nums.append(float(v.strip().replace("%","").replace(",","")))
    except:pass
   if len(nums)>=2:rows.append((nums[0],nums[1]))
 if len(rows)<8:raise SystemExit("Could not read at least eight data points.")
 xs=[x for x,y in rows];ys=[y for x,y in rows];pct=max(xs)<=100.5
 cutoff=(30/a.duration*100 if pct and a.duration else 10) if pct else 30
 start=ys[0] or 100;hook_end=min((y for x,y in rows if x<=cutoff),default=start)
 drops=sorted(((ys[i-1]-ys[i],xs[i-1],xs[i]) for i in range(1,len(rows))),reverse=True)
 out={"points":len(rows),"start_percent":start,"end_percent":ys[-1],"opening_loss_points":round(start-hook_end,2),"largest_drops":[{"loss_points":round(d,2),"from":x,"to":z} for d,x,z in drops[:5] if d>.8],"note":"A retention curve shows where viewers leave, not by itself why they leave."}
 print(json.dumps(out,indent=2) if a.json else f'Opening loss: {out["opening_loss_points"]} percentage points\nLargest drops: {out["largest_drops"]}\n{out["note"]}')
if __name__=="__main__":main()
