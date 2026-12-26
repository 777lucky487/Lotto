import json, urllib.request, datetime, re
req = urllib.request.Request("https://www.lotterywest.wa.gov.au/results/saturday-lotto", headers={"User-Agent":"Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8","ignore")
out = {}
for word in ["Winning numbers", "4739", "4741", "19 December"]:
    i = html.find(word)
    out[word] = html[max(0,i-300):i+700] if i != -1 else "NOT FOUND"
results = {"updated": datetime.datetime.utcnow().isoformat(), "games": {}, "debug": out}
with open("results.json","w") as f:
    json.dump(results, f, indent=2)
print(results)
