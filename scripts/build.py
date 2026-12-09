#!/usr/bin/env python3
"""Zostaví ovm_weby.csv, domeny.csv, typy_subjektu.csv, ovm_weby.xlsx a stats.json
z raw/seznamovm.xml (index SOVM) a raw/detail/*.xml (detaily subjektov)."""
import os, re, csv, json, zipfile, collections, datetime
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit
from xml.sax.saxutils import escape

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, 'raw'); DET = os.path.join(RAW, 'detail')
NS = '{http://www.czechpoint.cz/spravadat/p/ovm/datafile/seznamovm/v1}'
EXCLUDE_TYPES = {'101'}  # Soukromoprávní uživatel údajů – nejde o OVM, nemajú názov ani web
PERSON_TYPES = {'10', '13', '19', '25'}  # Notáři, Exekutoři, PFO, Insolvenční správci – fyzické osoby, do výstupov sa nedávajú
EXCLUDE_TYPES = EXCLUDE_TYPES | PERSON_TYPES

def t(el, path):
    v = el.findtext(path) if el is not None else None
    return v.strip() if v else ''

def safe(z): return re.sub(r'[^A-Za-z0-9_.-]', '_', z)

# ---------- priorita ----------
P1_NAMES = {
    'Úřad vlády České republiky', 'Kancelář prezidenta republiky',
    'Česká republika - Kancelář Poslanecké sněmovny', 'Česká republika - Kancelář Senátu',
    'Ústavní soud', 'Nejvyšší kontrolní úřad', 'ČESKÁ NÁRODNÍ BANKA',
    'Kancelář veřejného ochránce práv a ochránce práv dětí',
    # ostatné ústredné orgány štátnej správy (§ 2 kompetenčného zákona 2/1969 Sb.)
    'Český statistický úřad', 'Český úřad zeměměřický a katastrální', 'Český báňský úřad',
    'Úřad průmyslového vlastnictví', 'Úřad pro ochranu hospodářské soutěže',
    'Státní úřad pro jadernou bezpečnost', 'Národní bezpečnostní úřad', 'Energetický regulační úřad',
    'Správa státních hmotných rezerv', 'Český telekomunikační úřad', 'Úřad pro ochranu osobních údajů',
    'Rada pro rozhlasové a televizní vysílání',
    'Úřad pro dohled nad hospodařením politických stran a politických hnutí',
    'Národní úřad pro kybernetickou a informační bezpečnost', 'Digitální a informační agentura',
}
STATE_FORMS = {'325', '332', '301', '302', '381', '382', '391', '392', '361', '313', '353', '601', '661', '963'}

def priority(typ_id, typ_txt, forma_id, forma_txt, nazev):
    if nazev in P1_NAMES: return 'P1', 'ústredný/ústavný orgán (zoznam názvov)'
    if typ_id == '4': return 'P1', 'TypSubjektu 4 Ministerstvo'
    if typ_id == '3': return 'P1', 'TypSubjektu 3 Krajský úřad (kraj)'
    if typ_id == '8':
        if forma_id == '804': return 'P1', 'hl. m. Praha (TypSubjektu 8, forma Kraj)'
        if forma_id == '811': return 'P1', 'městská část / městský obvod statutárního města'
        return 'P1', 'statutární město'
    if typ_id in ('11', '23'): return 'P2', f'TypSubjektu {typ_id} {typ_txt}'
    if typ_id == '17': return 'P2', f'PO zřízená ze zákona ({forma_txt})'
    if typ_id == '7': return 'P2', 'obec s rozšířenou působností (Obec III. typu)'
    if typ_id == '22':
        if forma_id in STATE_FORMS: return 'P2', f'Orgán veřejné moci – {forma_txt}'
        return 'P3', f'Orgán veřejné moci – {forma_txt or "bez právní formy"}'
    if typ_id == '18' and forma_id in STATE_FORMS: return 'P2', f'PO – {forma_txt}'
    if typ_id == '6': return 'P3', 'obec s pověřeným obecním úřadem (Obec II. typu)'
    if typ_id == '5': return 'P3', 'obec (Obec I. typu)'
    if typ_id == '18': return 'P3', f'PO – {forma_txt or "bez právní formy"}'
    return 'P3', f'TypSubjektu {typ_id} {typ_txt}'

PRANK = {'P1': 1, 'P2': 2, 'P3': 3, 'bez webu': 9}

# ---------- URL / doména ----------
DOM_RE = re.compile(r'^(?=.{1,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$')
LOOSE_RE = re.compile(r'(?<![\w@.-])((?:[^\W_][\w-]*\.)+[a-z]{2,24})(?![\w@-])', re.I)
def _host(u):
    if not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*://', u): u = 'http://' + u.lstrip('/')
    try: host = (urlsplit(u).hostname or '').lower().rstrip('.')
    except ValueError: return ''
    try: host = host.encode('idna').decode('ascii')
    except UnicodeError: pass
    return host[4:] if host.startswith('www.') else host
def domain_of(url):
    """Vráti (doména, problém). Problém '' = OK, 'opravená URL' = doména vytiahnutá z chybného zápisu."""
    u = url.strip()
    if not u: return '', 'prázdna URL'
    host = _host(u)
    if DOM_RE.match(host): return host, ''
    fixed = re.sub(r'^(https?):/*\s*', r'\1://', u, flags=re.I)
    m = LOOSE_RE.search(re.sub(r'^https?://\s*(?=https?:)', '', fixed, flags=re.I))
    if m:
        host = _host(m.group(1))
        if DOM_RE.match(host): return host, 'opravená URL'
    return '', 'neplatná URL'

# ---------- načítanie ----------
root = ET.parse(os.path.join(RAW, 'seznamovm.xml')).getroot()
rows = []; type_counts = collections.Counter(); type_web = collections.Counter(); type_names = {}
issues = collections.Counter(); bad_urls = []; missing_detail = []
for s in root:
    ts = s.find(NS + 'TypSubjektu'); typ_id = ts.get('id'); typ_txt = (ts.text or '').strip()
    type_names[typ_id] = typ_txt; type_counts[typ_id] += 1
    if typ_id in EXCLUDE_TYPES: continue
    z = t(s, NS + 'Zkratka')
    pf = s.find(NS + 'PravniForma'); forma_id = pf.get('type') or '' if pf is not None else ''
    forma_txt = (pf.text or '').strip() if pf is not None else ''
    adr = s.find(NS + 'AdresaUradu')
    rec = dict(zkratka=z, nazev=t(s, NS + 'Nazev'), ico=t(s, NS + 'ICO'), identifikator_ovm=t(s, NS + 'IdentifikatorOvm'),
               typ_subjektu_id=typ_id, typ_subjektu=typ_txt, pravni_forma=forma_txt,
               obec=t(adr, NS + 'ObecNazev'), kraj=t(adr, NS + 'KrajNazev'), psc=t(adr, NS + 'PSC'),
               id_ds=t(s, NS + 'IdDS'), stav=t(s, NS + 'StavSubjektu'), detail_url=t(s, NS + 'DetailSubjektu'))
    emails = s.find(NS + 'Email'); www = []
    dpath = os.path.join(DET, safe(z) + '.xml')
    if os.path.exists(dpath):
        d = ET.parse(dpath).getroot()
        rec['nazev'] = rec['nazev'] or t(d, NS + 'Nazev')
        if not rec['obec']:
            da = d.find(NS + 'AdresaUradu'); rec['obec'] = t(da, NS + 'ObecNazev'); rec['psc'] = rec['psc'] or t(da, NS + 'PSC')
        if d.find(NS + 'Email') is not None: emails = d.find(NS + 'Email')
        for p in d.findall(NS + 'WWW/' + NS + 'Polozka'):
            www.append((t(p, NS + 'Typ'), t(p, NS + 'Url')))
    else:
        missing_detail.append(z)
    em = {'1': [], '2': []}
    if emails is not None:
        for p in emails.findall(NS + 'Polozka'):
            em.setdefault(t(p, NS + 'Typ'), []).append(t(p, NS + 'Email'))
    rec['email_oficialni'] = em['1'][0] if em['1'] else ''
    rec['email_podatelna'] = em['2'][0] if em['2'] else ''
    # oficiálna (Typ 1) URL prvá, potom ostatné v poradí, bez duplicít
    urls = [u for ty, u in www if ty == '1'] + [u for ty, u in www if ty != '1']
    seen = set(); urls = [u for u in urls if u and not (u in seen or seen.add(u))]
    rec['www'] = ' | '.join(urls)
    rec['www_oficialni'] = next((u for ty, u in www if ty == '1' and u), '')
    dom, prob = ('', '')
    for u in urls:
        dom, prob = domain_of(u)
        if prob: bad_urls.append((z, rec['nazev'], u, prob, dom)); issues[prob] += 1
        if dom: break
    rec['domena'] = dom
    pr, why = priority(typ_id, typ_txt, forma_id, forma_txt, rec['nazev'])
    if rec['stav'] != '1': why += '; StavSubjektu≠1 (neaktívny)'
    if dom: type_web[typ_id] += 1
    else:
        why = f'navrhovaná {pr}: {why}'; pr = 'bez webu'
        if urls: why += '; žiadna platná URL'
    rec['priorita'] = pr; rec['dovod_priority'] = why
    rows.append(rec)

rows.sort(key=lambda r: (PRANK[r['priorita']], r['typ_subjektu_id'], r['nazev'].lower()))

# ---------- domény ----------
doms = collections.OrderedDict()
for r in rows:
    if not r['domena']: continue
    d = doms.setdefault(r['domena'], dict(domena=r['domena'], pocet_subjektov=0, najvyssia_priorita='P3',
                                           prevadzkovatelia=[], kontakt='', typy=set()))
    d['pocet_subjektov'] += 1; d['typy'].add(r['typ_subjektu'])
    if PRANK[r['priorita']] < PRANK[d['najvyssia_priorita']]: d['najvyssia_priorita'] = r['priorita']
    if len(d['prevadzkovatelia']) < 5: d['prevadzkovatelia'].append(r['nazev'])
    if not d['kontakt'] and r['email_oficialni']: d['kontakt'] = r['email_oficialni']
dom_rows = sorted(doms.values(), key=lambda d: (PRANK[d['najvyssia_priorita']], -d['pocet_subjektov'], d['domena']))
for d in dom_rows:
    d['prevadzkovatelia'] = ' | '.join(d['prevadzkovatelia']); d['typy_subjektu'] = ' | '.join(sorted(d.pop('typy')))

# ---------- typy ----------
type_rows = [dict(typ_subjektu_id=k, typ_subjektu=type_names[k], pocet=v, pocet_s_webom=type_web.get(k, 0),
                  zahrnute=('nie (fyzické osoby)' if k in PERSON_TYPES else 'nie (vylúčené)' if k in EXCLUDE_TYPES else 'áno'))
             for k, v in sorted(type_counts.items(), key=lambda x: -x[1])]

# ---------- zápis CSV ----------
COLS = ['zkratka', 'nazev', 'ico', 'typ_subjektu_id', 'typ_subjektu', 'pravni_forma', 'obec', 'kraj', 'psc', 'id_ds',
        'www', 'domena', 'email_oficialni', 'email_podatelna', 'detail_url', 'priorita', 'dovod_priority',
        'www_oficialni', 'identifikator_ovm', 'stav']
DCOLS = ['domena', 'pocet_subjektov', 'najvyssia_priorita', 'prevadzkovatelia', 'kontakt', 'typy_subjektu']
TCOLS = ['typ_subjektu_id', 'typ_subjektu', 'pocet', 'pocet_s_webom', 'zahrnute']
def write_csv(name, cols, data):
    with open(os.path.join(BASE, name), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, cols, delimiter=';', extrasaction='ignore'); w.writeheader(); w.writerows(data)
write_csv('ovm_weby.csv', COLS, rows); write_csv('domeny.csv', DCOLS, dom_rows); write_csv('typy_subjektu.csv', TCOLS, type_rows)
with open(os.path.join(BASE, 'neplatne_url.csv'), 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['zkratka', 'nazev', 'url', 'problem', 'pouzita_domena']); w.writerows(bad_urls)

# ---------- minimálny XLSX (stdlib) ----------
def col(i):
    s = ''
    while True:
        i, r = divmod(i, 26); s = chr(65 + r) + s
        if i == 0: return s
        i -= 1
def sheet_xml(cols, data):
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
           '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><sheetData>']
    for ri, vals in enumerate([cols] + [[d.get(c, '') for c in cols] for d in data], 1):
        cells = []
        for ci, v in enumerate(vals):
            ref = f'{col(ci)}{ri}'
            if isinstance(v, int): cells.append(f'<c r="{ref}"><v>{v}</v></c>')
            else:
                v = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', str(v))
                cells.append(f'<c r="{ref}" t="inlineStr"{" s=\"1\"" if ri == 1 else ""}><is><t xml:space="preserve">{escape(v)}</t></is></c>')
        out.append(f'<row r="{ri}">{"".join(cells)}</row>')
    out.append(f'</sheetData><autoFilter ref="A1:{col(len(cols)-1)}{len(data)+1}"/></worksheet>')
    return ''.join(out)
sheets = [('Subjekty', COLS, rows), ('Domeny', DCOLS, dom_rows), ('Typy', TCOLS, type_rows)]
with zipfile.ZipFile(os.path.join(BASE, 'ovm_weby.xlsx'), 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.writestr('[Content_Types].xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
        + ''.join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1, 4)) + '</Types>')
    zf.writestr('_rels/.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    zf.writestr('xl/workbook.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
        + ''.join(f'<sheet name="{n}" sheetId="{i}" r:id="rId{i}"/>' for i, (n, _, _) in enumerate(sheets, 1)) + '</sheets></workbook>')
    zf.writestr('xl/_rels/workbook.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + ''.join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1, 4))
        + '<Relationship Id="rId9" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
    zf.writestr('xl/styles.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts>'
        '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>'
        '<borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs>'
        '<cellXfs count="2"><xf fontId="0"/><xf fontId="1" applyFont="1"/></cellXfs></styleSheet>')
    for i, (n, c, d) in enumerate(sheets, 1): zf.writestr(f'xl/worksheets/sheet{i}.xml', sheet_xml(c, d))

# ---------- štatistiky ----------
pc = collections.Counter(r['priorita'] for r in rows)
dom_by_p = collections.Counter(d['najvyssia_priorita'] for d in dom_rows)
shared = [d for d in dom_rows if d['pocet_subjektov'] > 1]
stats = dict(datum=datetime.date.today().isoformat(), subjekty_index=len(root), subjekty_zahrnute=len(rows),
             vylucene_101=type_counts['101'], vylucene_fyzicke_osoby=sum(type_counts[k] for k in PERSON_TYPES), s_webom=sum(1 for r in rows if r['domena']),
             s_url_ale_bez_platnej_domeny=sum(1 for r in rows if r['www'] and not r['domena']),
             unikatne_domeny=len(dom_rows), podla_priority=dict(pc), domeny_podla_priority=dict(dom_by_p),
             domeny_zdielane=len(shared), subjekty_na_zdielanych_domenach=sum(d['pocet_subjektov'] for d in shared),
             top_zdielane=[(d['domena'], d['pocet_subjektov']) for d in sorted(shared, key=lambda d: -d['pocet_subjektov'])[:20]],
             neplatne_url=dict(issues), chyba_detail=len(missing_detail), chyba_detail_zoznam=missing_detail[:50],
             s_email_oficialni=sum(1 for r in rows if r['email_oficialni']),
             p1_domeny=[(d['domena'], d['prevadzkovatelia']) for d in dom_rows if d['najvyssia_priorita'] == 'P1'],
             typy=type_rows,
             priorita_podla_typu={f"{k[0]} {k[1]}": v for k, v in collections.Counter((r['typ_subjektu_id'] + ' ' + r['typ_subjektu'], r['priorita']) for r in rows).items()})
with open(os.path.join(BASE, 'stats.json'), 'w', encoding='utf-8') as f: json.dump(stats, f, ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in stats.items() if k not in ('p1_domeny', 'typy', 'chyba_detail_zoznam', 'priorita_podla_typu')}, ensure_ascii=False, indent=1))
