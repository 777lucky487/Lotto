import json, urllib.request, datetime
MAP = {"5127":("saturday","Saturday"),"5303":("medley","Medley"),"5130":("oz","Oz"),"5132":("powerball","Powerball"),"5237":("setforlife","Set for Life"),"2116":("cash3","Cash 3"),"2115":("super66","Super66")}
req = urllib.request.Request("https://www.lotterywest.wa.gov.au/api/games", headers={"User-Agent":"Mozilla/5.0","Accept":"application/json"})
data = json.loads(urllib.request.urlopen(req, timeout=20).read())
results = {"updated": datetime.datetime.utcnow().isoformat(), "games": {}}
for gid,(key,label) in MAP.items():
    try:
        r = data["data"][gid]["results"][0]
        nums = [int(x) for x in r["winning_numbers_display"].split(",") if x.strip()!=""]
        supp = [int(x) for x in r.get("supplementary_numbers_display","").split(",") if x.strip()!=""]
        win = ", ".join(str(x) for x in nums)
        if supp:
            win += " + " + ", ".join(str(x) for x in supp)
        results["games"][key] = {"win": win, "info": label+" "+r["draw_date"]+": "+win, "past": nums, "supp": supp}
    except Exception as e:
        results.setdefault("errors",{})[key] = str(e)
with open("results.json","w") as f:
    json.dump(results, f, indent=2)
print(results)
