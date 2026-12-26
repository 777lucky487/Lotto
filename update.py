import json, urllib.request, datetime, re
req = urllib.request.Request("https://www.lotterywest.wa.gov.au/results/saturday-lotto", headers={"User-Agent":"Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8","ignore")
text = re.sub("<[^>]+>"," ",html)
text = re.sub(r"\s+"," ",text)
i = text.find("Winning")
results = {"updated": datetime.datetime.utcnow().isoformat(), "games": {}, "debug": text[max(0,i-500):i+1000], "len": len(html)}
with open("results.json","w") as f:
    json.dump(results, f, indent=2)
print(results)
