import json, urllib.request, datetime, os
MAP = {"5127":("saturday","Saturday"),"5303":("medley","Medley"),"5130":("oz","Oz"),"5132":("powerball","Powerball"),"5237":("setforlife","Set for Life"),"2116":("cash3","Cash 3"),"2115":("super66","Super66")}
def pdate(s):
    s=str(s).strip()[:10]
    for f in ("%Y-%m-%d","%d/%m/%Y","%d-%m-%Y","%Y/%m/%d"):
        try: return datetime.datetime.strptime(s,f).date()
        except: pass
    return None
def nums(s): return [int(x) for x in str(s or "").split(",") if x.strip()!=""]
old={}
if os.path.exists("results.json"):
    try: old=json.load(open("results.json")).get("games",{})
    except: old={}
req=urllib.request.Request("https://www.lotterywest.wa.gov.au/api/games",headers={"User-Agent":"Mozilla/5.0","Accept":"application/json"})
data=json.loads(urllib.request.urlopen(req,timeout=20).read())
results={"updated":datetime.datetime.utcnow().isoformat(),"games":{}}
for gid,(key,label) in MAP.items():
    try:
        hist=list(old.get(key,{}).get("history",[]))
        seen={(h["date"],tuple(h["nums"])) for h in hist}
        for r in data["data"][gid]["results"]:
            h={"date":str(r["draw_date"]),"nums":nums(r["winning_numbers_display"]),"supp":nums(r.get("supplementary_numbers_display",""))}
            if (h["date"],tuple(h["nums"])) not in seen:
                hist.append(h); seen.add((h["date"],tuple(h["nums"])))
        hist.sort(key=lambda h:pdate(h["date"]) or datetime.date.min,reverse=True)
        latest=pdate(hist[0]["date"]) if hist else None
        if latest: hist=[h for h in hist if pdate(h["date"]) and (latest-pdate(h["date"])).days<14]
        hist=hist[:20]
        def flat(ds,k):
            out=[]
            for h in ds: out+=h[k]
            return out
        r=hist[0]; win=", ".join(map(str,r["nums"]))
        if r["supp"]: win+=" + "+", ".join(map(str,r["supp"]))
        results["games"][key]={"win":win,"info":label+" "+r["date"]+": "+win,"past":r["nums"],"supp":r["supp"],
            "past2":flat(hist[:2],"nums"),"supp2":flat(hist[:2],"supp"),
            "past14":flat(hist,"nums"),"supp14":flat(hist,"supp"),
            "draws2":min(2,len(hist)),"draws14":len(hist),"history":hist}
    except Exception as e:
        results.setdefault("errors",{})[key]=str(e)
json.dump(results,open("results.json","w"),indent=2)
print(results)
