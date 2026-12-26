"""Recount redacted coverage data. Only Python's standard library is required."""
from pathlib import Path
from collections import Counter
import gzip, hashlib, json, math, statistics

HERE = Path(__file__).resolve().parent
ARMS = ("before","entropy","selected","exact","reset","random")
OTHERS = [k for k in ARMS if k!="selected"]

def check(flag):
    if not flag: raise ValueError("invalid counts or inconsistent summary")

def summarize(rows):
    totals = Counter()
    gains = Counter()
    differences = {k:[] for k in OTHERS}
    for n,split,i,*entry in rows:
        check(len(entry)==11 and all(type(c)==int and 0<=c<=24 for c in entry))
        counts = dict(zip(ARMS,entry[:6]))
        new = dict(zip(OTHERS,entry[6:]))
        check(min(counts.values())==counts["before"])
        check(new["before"]==counts["selected"]-counts["before"])
        totals.update(counts)
        gains.update(new)
        for k in OTHERS:
            overlap = counts["selected"]-new[k]
            check(counts["before"]<=overlap<=min(counts["selected"],counts[k]) and new[k]+counts[k]<=24)
            differences[k].append(counts["selected"]-counts[k])
    results = {}
    for k,d in differences.items():
        avg = statistics.mean(d)
        margin = 1.96*statistics.stdev(d)/math.sqrt(len(d))
        results[k] = {"gained":gains[k],"lost":gains[k]-sum(d),"net":sum(d),
                      "mean_per_task":round(avg,5),"approx_95pct_per_task":[round(avg-margin,5),round(avg+margin,5)]}
    return {"tasks":len(rows),"decisions":len(rows)*24,"certified":dict(totals),"selected_vs":results}

def aggregate():
    with gzip.open(HERE/"counts.jsonl.gz") as f:
        data=f.read(1_000_000)
    records = [json.loads(line) for line in data.splitlines()]
    check([r[:3] for r in records]==[[n,s,j] for n in (1,2,3) for s in ("fresh","transfer") for j in range(1024)])
    return {"study":"Vouch Genesis | One-question pilot","uncompressed_sha256":hashlib.sha256(data).hexdigest(),
        "overall":summarize(records),**{s:summarize([r for r in records if r[1]==s]) for s in ("fresh","transfer")}}

if __name__=="__main__":
    result=aggregate()
    check(result==json.loads((HERE/"summary.json").read_text()))
    print("Aggregate counts and paired changes match the redacted task records.")
    print(json.dumps(result["overall"],indent=2))
