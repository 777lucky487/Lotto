import json, urllib.request, datetime

url = "https://data.api.thelott.com/sales/vmax/web/data/lotto/latestresults"
data = json.dumps({
  "CompanyId": "GoldenCasket",
  "MaxDrawCountPerProduct": 1,
  "OptionalProductFilter": ["TattsLotto","OzLotto","Powerball","SetForLife","Super66"]
}).encode()

results = {"updated": datetime.datetime.utcnow().isoformat(), "draws": []}
try:
    req = urllib.request.Request(url, data=data, headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = json.loads(r.read())
    for d in raw.get("DrawResults", []):
        results["draws"].append({
            "game": d.get("ProductId"),
            "draw": d.get("DrawNumber"),
            "date": d.get("DrawDate"),
            "numbers": d.get("PrimaryNumbers"),
            "supplementary": d.get("SecondaryNumbers")
        })
except Exception as e:
    results["error"] = str(e)

with open("results.json","w") as f:
    json.dump(results, f, indent=2)
print(results)
