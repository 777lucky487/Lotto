import json, urllib.request, datetime, re
PAGES = {"saturday":("Saturday","saturday-lotto"),"medley":("Medley","millionaire-medley"),"oz":("Oz","oz-lotto"),"powerball":("Powerball","powerball"),"setforlife":("Set for Life","set-for-life"),"cash3":("Cash 3","cash-3"),"super66":("Super66","super66")}
results = {"updated": datetime.datetime.utcnow().isoformat(), "games": {}, "errors": {}}
for key,(label,slug) in PAGES.items():
    try:
        req = urllib.request.Request("https://www.lotterywest.wa.gov.au/results/"+slug, headers={"User-Agent":"Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8","ignore")
        text = re.sub("<[^>]+>"," ",html)
        text = re.sub(r"\s+"," ",text)
        m = re.search(r"Draw (\d+) \w+ (\d+ \w+ \d+) Winning numbers: ([0-9, ]+)", text)
        if not m:
            results["errors"][key] = "not found"
            continue
        nums = [int(x) for x in m.group(3).split(",") if x.strip()!=""]
        results["games"][key] = {"win": ", ".join(str(x) for x in nums), "info": label+" "+m.group(2)+": "+",".join(str(x) for x in nums), "past": nums}
    except Exception as e:
        results["errors"][key] = str(e)
with open("results.json","w") as f:
    json.dump(results, f, indent=2)
print(results)
