#!/usr/bin/env python3
"""Vygeneruje README.md zo stats.json."""
import os, json, collections
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = json.load(open(os.path.join(BASE, 'stats.json'), encoding='utf-8'))
fl = open(os.path.join(BASE, 'raw', 'fetch.log'), encoding='utf-8').read().strip().splitlines()[-1]

def tbl(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
    out += ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows]
    return '\n'.join(out)

pp = s['podla_priority']; dp = s['domeny_podla_priority']
ppt = collections.defaultdict(dict)
for k, v in s['priorita_podla_typu'].items():
    typ, pr = k.rsplit(' ', 1) if not k.endswith('bez webu') else (k[:-9], 'bez webu')
    ppt[typ][pr] = v
typ_rows = [(t['typ_subjektu_id'], t['typ_subjektu'], t['pocet'], t['pocet_s_webom'], t['zahrnute']) for t in s['typy']]
ppt_rows = [(k, v.get('P1', 0), v.get('P2', 0), v.get('P3', 0), v.get('bez webu', 0)) for k, v in sorted(ppt.items(), key=lambda x: -sum(x[1].values()))]

md = f"""# Zoznam českých štátnych a verejných webov (SOVM)

Inventár webov orgánov verejnej moci ČR ako podklad na postupnú kontrolu (podobne ako mlp.cz a Praha 7).
Samotné weby sa zatiaľ **nekontrolovali** – ide len o zoznam z registra.

Zoznam bol pripravený s pomocou AI asistenta Claude (Anthropic). Priečinok `raw/` nie je v repozitári (veľkosť, osobné údaje v detailoch) – vytvorí ho `scripts/fetch_details.py`.

## Zdroj

- **Seznam orgánů veřejné moci (SOVM)**, otvorené dáta CzechPOINT, služba `seznamovm`:
  - index: `https://www.czechpoint.gov.cz/spravadat/ovm/datafile.do?format=xml&service=seznamovm` → `raw/seznamovm.xml` (server ho posiela gzipovaný, originál v `raw/seznamovm.xml.gz`)
  - schéma: `...format=xsd&service=seznamovm` → `raw/seznamovm.xsd`
  - detail subjektu: `https://www.czechpoint.cz/spravadat/p/ovm/datafile?format=xml&service=seznamovm&id=<Zkratka>` → `raw/detail/<zkratka>.xml`
- Dátum stiahnutia: **{s['datum']}**
- Index obsahuje e‑maily, ale **nie WWW** – weby sú len v detailoch, preto sa stiahol detail každého zahrnutého subjektu
  (6 paralelných požiadaviek, timeout 30 s, 3 pokusy s backoffom, cache v `raw/detail/`). Výsledok sťahovania: `{fl}`.

## Výstupy

| súbor | obsah |
|---|---|
| `ovm_weby.csv` | 1 riadok = 1 subjekt (UTF‑8 s BOM, oddeľovač `;`), zoradené podľa priority |
| `domeny.csv` | unikátne domény: počet subjektov, najvyššia priorita, prvých 5 prevádzkovateľov, kontakt |
| `typy_subjektu.csv` | počty podľa TypSubjektu |
| `ovm_weby.xlsx` | to isté v hárkoch Subjekty, Domeny, Typy (openpyxl nie je nainštalovaný, XLSX zapisuje vlastný kód zo štandardnej knižnice) |
| `neplatne_url.csv` | URL, ktoré sa nedali priamo použiť (opravené aj neplatné) |
| `stats.json` | všetky čísla z tohto README |
| `raw/` (mimo repa) | index, XSD a detaily zo SOVM |
| `scripts/` | `fetch_details.py` (sťahovanie, dá sa spustiť znova – pokračuje z cache), `build.py` (výstupy), `readme.py` (tento súbor) |

Stĺpce `ovm_weby.csv`: zkratka; nazev; ico; typ_subjektu_id; typ_subjektu; pravni_forma; obec; kraj; psc; id_ds; www; domena;
email_oficialni; email_podatelna; detail_url; priorita; dovod_priority; a navyše www_oficialni; identifikator_ovm; stav.

- `www` = všetky URL z detailu oddelené ` | `, **oficiálna (WWW Typ 1) ako prvá**, potom ostatné (organizačná štruktúra, podateľňa, výročná správa…).
- `domena` = hostname prvej použiteľnej URL v tomto poradí, lowercase, bez `www.`, IDN v punycode. Prednosť má teda oficiálny web pred prvou URL v poradí registra.
- `email_oficialni` / `email_podatelna` = prvý e‑mail typu 1 / 2.

Obnovenie: `python3 -I scripts/fetch_details.py && python3 -I scripts/build.py && python3 -I scripts/readme.py`
(na úplne nové dáta najprv zmazať alebo presunúť `raw/`).

## Počty

| | počet |
|---|---|
| subjekty v indexe SOVM | {s['subjekty_index']} |
| z toho vylúčené „Soukromoprávní uživatel údajů“ (typ 101) | {s['vylucene_101']} |
| z toho vylúčené fyzické osoby (notári, exekútori, PFO, insolvenční správcovia) | {s['vylucene_fyzicke_osoby']} |
| **zahrnuté subjekty** | **{s['subjekty_zahrnute']}** |
| s webom (platná doména) | {s['s_webom']} |
| s nejakou URL, ale bez platnej domény | {s['s_url_ale_bez_platnej_domeny']} |
| s oficiálnym e‑mailom | {s['s_email_oficialni']} |
| **unikátne domény** | **{s['unikatne_domeny']}** |
| domény zdieľané viacerými subjektmi | {s['domeny_zdielane']} (spolu {s['subjekty_na_zdielanych_domenach']} subjektov) |

Podľa priority:

{tbl(['priorita', 'subjekty', 'domény (podľa najvyššej priority)'], [(p, pp.get(p, 0), dp.get(p, '–')) for p in ['P1', 'P2', 'P3', 'bez webu']])}

Podľa TypSubjektu:

{tbl(['id', 'TypSubjektu', 'subjekty', 's webom', 'zahrnuté'], typ_rows)}

Priorita × TypSubjektu (zahrnuté subjekty):

{tbl(['TypSubjektu', 'P1', 'P2', 'P3', 'bez webu'], ppt_rows)}

## Mapovanie TypSubjektu → priorita

Skutočné texty TypSubjektu v SOVM sú hrubšie, než predpokladal návrh (napr. všetky súdy, polícia, hasiči aj ÚOHS sú spolu
v type 11 „Orgán státní správy“, štátne aj obecné príspevkové organizácie v type 18 „PO“). Preto sa kombinuje typ, právna
forma a pri ústredných orgánoch aj presný názov. Pravidlá sa vyhodnocujú zhora:

| podmienka | priorita |
|---|---|
| názov je v zozname ústredných a ústavných orgánov: Úřad vlády, Kancelář prezidenta, Kancelář PS, Kancelář Senátu, Ústavní soud, NKÚ, ČNB, Kancelář VOP; ústredné orgány podľa § 2 kompetenčného zákona: ČSÚ, ČÚZK, ČBÚ, ÚPV, ÚOHS, SÚJB, NBÚ, ERÚ, SSHR, ČTÚ, ÚOOÚ, RRTV, ÚDHPSH, NÚKIB, DIA | P1 |
| 4 Ministerstvo | P1 |
| 3 Krajský úřad (13 krajov) | P1 |
| 8 Statutární města (Magistráty) a jejich obvody – štatutárne mestá, hl. m. Praha (forma Kraj), mestské časti Prahy a obvody Brna, Ostravy, Plzne… (forma 811) | P1 |
| 11 Orgán státní správy (ostatné: finančné, katastrálne, colné úrady, inšpekcie, hygienické stanice, polícia, HZS, súdy, štátne zastupiteľstvá, archívy, ÚP, ČSSZ, VZP…) | P2 |
| 23 Organizační složka státu | P2 |
| 17 PO zřízená ze zákona (verejné vysoké školy, štátne PO ako CzechInvest, správy NP) | P2 |
| 7 Obec III. typu (ORP) | P2 |
| 22 Orgán veřejné moci so štátnou formou (OSS, štátne fondy, zdravotné poisťovne, ČT, ČRo, RVDA) | P2 |
| 18 PO so štátnou právnou formou (325 OSS, 332 státní PO, 301/302 státní/národní podnik, 381/382 státní fond, 391/392 ZP, 361, 601 VŠ, 661 v.v.i.) | P2 |
| 22 Orgán veřejné moci – ostatné (profesné komory, Hospodářská/Agrární komora…) | P3 |
| 6 Obec II. typu, 5 Obec I. typu | P3 |
| 18 PO – ostatné (školy a PO obcí a krajov, s.r.o., o.p.s., spolky…) | P3 |
| 2 Hospodářská komora | P3 |
| 10 Notáři, 13 Exekutoři, 19 PFO, 25 Insolvenční správci | vylúčené – fyzické osoby (meno, e‑mail); v `typy_subjektu.csv` sú len ich počty |
| 101 Soukromoprávní uživatel údajů | vylúčené (nejde o OVM, nemajú v indexe názov ani adresu webu) |
| akýkoľvek subjekt bez platnej domény | `bez webu` (v `dovod_priority` je „navrhovaná Px“) |

V `domeny.csv` má doména najvyššiu prioritu spomedzi subjektov, ktoré ju uvádzajú.

## Známe problémy

1. **Chýbajúce weby.** Len {s['s_webom']} z {s['subjekty_zahrnute']} zahrnutých subjektov má v SOVM vyplnený použiteľný web. Pole WWW je
   v SOVM nepovinné, väčšina škôl a obecných PO ho nevypĺňa, rovnako ani časť obcí. Zoznam preto **nie je úplný zoznam štátnych webov** –
   najvýraznejšie typ 18 „PO“ (10 102 subjektov, hlavne školy a PO obcí a krajov): **web nemá vyplnený takmer nikto**. Chýbajúce weby treba doplniť z iných zdrojov (napr. RÚIAN/ARES, zoznam obcí, CZ.NIC, ručne pre P1/P2).
2. **Neplatné URL.** {s['neplatne_url'].get('neplatná URL', 0)} hodnôt nie je URL (napr. „Obec“, „není“, „---“, popis útvaru, chýbajúca TLD).
   {s['neplatne_url'].get('opravená URL', 0)} URL bolo chybne zapísaných (`http:/`, `http:///`, `http.//`, dve URL v jednom poli, text pred URL) –
   doména sa z nich vytiahla automaticky. Všetko je v `neplatne_url.csv` na ručnú kontrolu.
3. **Duplicitné / zdieľané domény.** {s['domeny_zdielane']} domén uvádza viac subjektov. Ide hlavne o spoločné portály
   (napr. {', '.join(f"{d} ({n})" for d, n in s['top_zdielane'][:8])}). Časť sú aj freehostingy alebo
   spoločné obecné portály (napr. volny.cz, mesta.obce.cz), kde doména nepatrí subjektu – pri kontrole treba kontrolovať konkrétnu URL zo stĺpca `www`, nie len doménu.
4. **Podstránky namiesto webu.** Niektoré subjekty (súdy, katastrálne a finančné úrady, polícia) majú ako web podstránku spoločného portálu,
   takže doména je rovnaká a samostatný web nemajú.
5. **Subdomény sa nezlučujú** (napr. `portal.justice.cz` vs. `justice.cz`, `umo10.plzen.eu` vs. `plzen.eu`) – doména = celý hostname bez `www.`.
6. **Neaktívne subjekty.** Subjekty so StavSubjektu ≠ 1 sú ponechané, v `dovod_priority` majú poznámku; zdravotné poisťovne „v likvidaci“ sú tiež ponechané.
7. Detail sa nepodarilo stiahnuť pre {s['chyba_detail']} subjektov (viď `raw/detail_errors.txt`).
8. **Zastarané domény.** SOVM často uvádza staršie domény (napr. mfcr.cz, mkcr.cz, mvcr.cz), ktoré dnes presmerúvajú na `*.gov.cz`.
   Pri kontrole treba sledovať presmerovania a výslednú doménu.
9. Niektoré obce uvádzajú ako web stránku na portáli kraja alebo mikroregiónu (napr. kr-karlovarsky.cz, mesta.obce.cz, obecni-urad.net) –
   takáto doména potom zdedí najvyššiu prioritu (P1 kraja), hoci väčšina subjektov na nej je P3.
10. Detaily v `raw/detail/` obsahujú aj mená štatutárov a bankové spojenie – výstupné CSV ich zámerne neobsahujú.
"""
open(os.path.join(BASE, 'README.md'), 'w', encoding='utf-8').write(md)
print('README.md OK')
