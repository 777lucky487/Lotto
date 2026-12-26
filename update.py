import json, urllib.request, datetime, re
req = urllib.request.Request("https://www.lotterywest.wa.gov.au/results/saturday-lotto", headers={"User-Agent":"Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8","ignore")
urls = re.findall(r"https?://[^\s\"'<>]+", html)
keep = [u for u in urls if any(k in u.lower() for k in ["api","result","draw","lotto","game"])]
paths = re.findall(r"[\"'](/[a-zA-Z0-9/_.\-]{3,80})[\"']", html)
keep2 = [p for p in paths if any(k in p.lower() for k in ["api","result","draw"])]
results = {"updated": datetime.datetime.utcnow().isoformat(), "games": {}, "urls": sorted(set(keep))[:50], "paths": sorted(set(keep2))[:50]}
with open("results.json","w") as f:
    json.dump(results, f, indent=2)
print(results)
