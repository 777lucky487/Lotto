import json, urllib.request, datetime
req = urllib.request.Request("https://www.lotterywest.wa.gov.au/api/games", headers={"User-Agent":"Mozilla/5.0","Accept":"application/json"})
body = urllib.request.urlopen(req, timeout=20).read().decode("utf-8","ignore")
results = {"updated": datetime.datetime.utcnow().isoformat(), "games": {}, "debug": body[:3000]}
with open("results.json","w") as f:
    json.dump(results, f, indent=2)
print(results)
