import json, urllib.request, datetime
url = "https://data.api.thelott.com/sales/vmax/web/data/lotto/latestresults"
data = json.dumps({"CompanyId":"GoldenCasket","MaxDrawCountPerProduct":1,"OptionalProductFilter":["TattsLotto","WeekdayWindfall","OzLotto","Powerball","SetForLife","Super66"]}).encode()
MAP = {"TattsLotto":("saturday","Saturday"),"WeekdayWindfall":("medley","Medley"),"OzLotto":("oz","Oz"),"Powerball":("powerball","Powerball"),"SetForLife":("setforlife","Set for Life"),"Super66":("super66","Super66")}
results = {"updated": datetime.datetime.utcnow().isoformat(), "games": {}}
try:
    req = urllib.request.Request(url, data=data, headers={"Content-Type":"application/json","User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = json.loads(r.read())
    for d in raw.get("DrawResults", []):
        pid = d.get("ProductId")
        if pid not in MAP:
            continue
        key, label = MAP[pid]
        nums = d.get("PrimaryNumbers") or []
        date = str(d.get("DrawDate",""))[:10]
        results["games"][key] = {"win": ", ".join(str(x) for x in nums), "info": label + " " + date + ": " + ",".join(str(x) for x in nums), "past": nums}
except Exception as e:
    results["error"] = str(e)
with open("results.json","w") as f:
    json.dump(results, f, indent=2)
print(results)
