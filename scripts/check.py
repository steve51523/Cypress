"""Validate a fetched data.json before it replaces the live one: right shape, no personal details."""
import json, re, sys
raw = open(sys.argv[1], encoding="utf-8").read()
d = json.loads(raw)
assert isinstance(d, dict) and isinstance(d.get("cases"), list) and isinstance(d.get("meetings"), list), "unexpected shape"
assert set(d) <= {"updated", "bookingUrl", "meetings", "rescheduled", "cases"}, "unexpected top-level fields"
allowed = {"debt","rate","forgiven","taxOnF","end","plan","curPlan","pv","stdPv","cur","first","married","filing","curFiling",
           "agi","sagi","months","privDebt","privSave","privRate","privPay","privRefi","privNewPay","privVar","pslf","program"}
for c in d["cases"]:
    extra = set(c) - allowed
    assert not extra, f"unexpected case fields: {extra}"
for m in d["meetings"]:
    assert set(m) <= {"start", "status"}, "unexpected meeting fields"
assert not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", raw.replace("calendly.com/studentloansteve", "")), "looks like an email address"
print(f"ok: {len(d['cases'])} cases, {len(d['meetings'])} meetings, updated {d.get('updated')}")
