#!/usr/bin/env python3
"""Stiahne detail každého subjektu SOVM do raw/detail/<zkratka>.xml (cache, dá sa obnoviť).
Preskakuje TypSubjektu 101 (Soukromoprávní uživatel údajů) – nejde o OVM s webom."""
import os, sys, time, re, concurrent.futures as cf
import xml.etree.ElementTree as ET
import requests

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, 'raw'); DET = os.path.join(RAW, 'detail')
NS = '{http://www.czechpoint.cz/spravadat/p/ovm/datafile/seznamovm/v1}'
SKIP_TYPES = {'101'}
os.makedirs(DET, exist_ok=True)
if not os.path.exists(os.path.join(RAW, "seznamovm.xml")):
    import gzip
    r = requests.get("https://www.czechpoint.gov.cz/spravadat/ovm/datafile.do?format=xml&service=seznamovm", timeout=300)
    data = r.content
    if data[:2] == b"\x1f\x8b": data = gzip.decompress(data)
    open(os.path.join(RAW, "seznamovm.xml"), "wb").write(data)
sess = requests.Session(); sess.headers['User-Agent'] = 'ovm-weby-inventory/1.0 (python-requests)'
adapter = requests.adapters.HTTPAdapter(pool_connections=6, pool_maxsize=6)
sess.mount('https://', adapter)

def safe(z): return re.sub(r'[^A-Za-z0-9_.-]', '_', z)

def fetch(z, url):
    path = os.path.join(DET, safe(z) + '.xml')
    if os.path.exists(path) and os.path.getsize(path) > 0: return 'cached'
    for attempt in range(3):
        try:
            r = sess.get(url, timeout=30)
            if r.status_code == 200 and b'<DetailSubjektu' in r.content[:500]:
                with open(path + '.tmp', 'wb') as f: f.write(r.content)
                os.replace(path + '.tmp', path); return 'ok'
            if r.status_code in (400, 404): return f'http{r.status_code}'
        except requests.RequestException as e:
            err = e
        time.sleep(2 * (attempt + 1) ** 2)
    return 'fail'

root = ET.parse(os.path.join(RAW, 'seznamovm.xml')).getroot()
jobs = [(s.findtext(NS+'Zkratka'), s.findtext(NS+'DetailSubjektu')) for s in root
        if s.find(NS+'TypSubjektu').get('id') not in SKIP_TYPES]
print(len(jobs), 'subjektov na stiahnutie', flush=True)
stats = {}; errs = []
with cf.ThreadPoolExecutor(6) as ex:
    futs = {ex.submit(fetch, z, u): z for z, u in jobs}
    for i, f in enumerate(cf.as_completed(futs), 1):
        st = f.result(); stats[st] = stats.get(st, 0) + 1
        if st not in ('ok', 'cached'): errs.append((futs[f], st))
        if i % 1000 == 0: print(i, stats, flush=True)
print('HOTOVO', stats, flush=True)
with open(os.path.join(RAW, 'detail_errors.txt'), 'w') as f:
    for z, st in errs: f.write(f'{z}\t{st}\n')
