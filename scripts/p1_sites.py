#!/usr/bin/env python3
"""Zo zoznamu ovm_weby.csv vytvorí check/p1.txt: jeden riadok na doménu, „slug URL [ďalšie URL subjektov]“.
Hlavná URL je oficiálny web subjektu s najkratšou cestou; URL ostatných subjektov na tej istej doméne
sa pridajú, aby sa skontrolovala konkrétna adresa, nie len doména. Slugy pilotných webov ostávajú."""
import csv, os, re, sys
from collections import defaultdict
from urllib.parse import urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PILOT = {"vlada.cz": "vlada", "mfcr.cz": "mf", "mpsv.cz": "mpsv", "mzp.cz": "mzp", "praha.eu": "praha",
         "praha6.cz": "praha6", "praha10.cz": "praha10", "kr-jihomoravsky.cz": "jmk", "kraj-lbc.cz": "liberecky",
         "czso.cz": "csu"}
prio = sys.argv[1] if len(sys.argv) > 1 else "P1"
groups = defaultdict(list)
for r in csv.DictReader(open(os.path.join(ROOT, "ovm_weby.csv"), encoding="utf-8-sig"), delimiter=";"):
    if r["priorita"] != prio or not r["domena"]:
        continue
    u = (r["www_oficialni"] or r["www"].split(" | ")[0]).strip()
    if not re.match(r"^https?://", u):
        u = "http://" + u
    groups[r["domena"]].append((r["zkratka"], u))
used, lines = set(), [f"# {prio} weby zo SOVM ({len(groups)} domén), vytvorené scripts/p1_sites.py"]
for dom, subs in sorted(groups.items()):
    subs.sort(key=lambda x: (len(urlsplit(x[1]).path.strip("/")), x[0]))
    slug = PILOT.get(dom) or re.sub(r"[^a-z0-9]+", "", subs[0][0].lower()) or re.sub(r"\W+", "", dom)
    while slug in used:
        slug += "_"
    used.add(slug)
    urls = list(dict.fromkeys(u for _, u in subs))
    lines.append(f"{slug} {' '.join(urls)}   # {dom}: {', '.join(z for z, _ in subs)}")
open(os.path.join(ROOT, "check", f"{prio.lower()}.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(len(lines) - 1, "webov")
