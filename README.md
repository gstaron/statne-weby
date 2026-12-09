# Zoznam českých štátnych a verejných webov (SOVM)

Inventár webov orgánov verejnej moci ČR ako podklad na postupnú kontrolu (podobne ako mlp.cz a Praha 7).
Samotné weby sa zatiaľ **nekontrolovali** – ide len o zoznam z registra.

Zoznam bol pripravený s pomocou AI asistenta Claude (Anthropic). Priečinok `raw/` nie je v repozitári (veľkosť, osobné údaje v detailoch) – vytvorí ho `scripts/fetch_details.py`.

## Zdroj

- **Seznam orgánů veřejné moci (SOVM)**, otvorené dáta CzechPOINT, služba `seznamovm`:
  - index: `https://www.czechpoint.gov.cz/spravadat/ovm/datafile.do?format=xml&service=seznamovm` → `raw/seznamovm.xml` (server ho posiela gzipovaný, originál v `raw/seznamovm.xml.gz`)
  - schéma: `...format=xsd&service=seznamovm` → `raw/seznamovm.xsd`
  - detail subjektu: `https://www.czechpoint.cz/spravadat/p/ovm/datafile?format=xml&service=seznamovm&id=<Zkratka>` → `raw/detail/<zkratka>.xml`
- Dátum stiahnutia: **2026-12-09**
- Index obsahuje e‑maily, ale **nie WWW** – weby sú len v detailoch, preto sa stiahol detail každého zahrnutého subjektu
  (6 paralelných požiadaviek, timeout 30 s, 3 pokusy s backoffom, cache v `raw/detail/`). Výsledok sťahovania: `HOTOVO {'ok': 18177}`.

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
| subjekty v indexe SOVM | 33693 |
| z toho vylúčené „Soukromoprávní uživatel údajů“ (typ 101) | 15516 |
| z toho vylúčené fyzické osoby (notári, exekútori, PFO, insolvenční správcovia) | 1160 |
| **zahrnuté subjekty** | **17017** |
| s webom (platná doména) | 6825 |
| s nejakou URL, ale bez platnej domény | 80 |
| s oficiálnym e‑mailom | 6176 |
| **unikátne domény** | **6279** |
| domény zdieľané viacerými subjektmi | 65 (spolu 611 subjektov) |

Podľa priority:

| priorita | subjekty | domény (podľa najvyššej priority) |
|---|---|---|
| P1 | 215 | 208 |
| P2 | 612 | 347 |
| P3 | 5998 | 5724 |
| bez webu | 10192 | – |

Podľa TypSubjektu:

| id | TypSubjektu | subjekty | s webom | zahrnuté |
|---|---|---|---|---|
| 101 | Soukromoprávní uživatel údajů | 15516 | 0 | nie (vylúčené) |
| 18 | PO | 10102 | 1 | áno |
| 5 | Obec I. Typu | 5869 | 5793 | áno |
| 19 | PFO | 583 | 0 | nie (fyzické osoby) |
| 10 | Notáři | 436 | 0 | nie (fyzické osoby) |
| 11 | Orgán státní správy | 397 | 394 | áno |
| 6 | Obec II. Typu | 183 | 183 | áno |
| 7 | Obec III. Typu | 181 | 181 | áno |
| 8 | Statutární města (Magistráty) a jejich obvody | 165 | 165 | áno |
| 13 | Exekutoři | 140 | 0 | nie (fyzické osoby) |
| 22 | Orgán veřejné moci | 49 | 42 | áno |
| 17 | PO zřízená ze zákona | 38 | 37 | áno |
| 4 | Ministerstvo | 14 | 14 | áno |
| 3 | Krajský úřad | 13 | 13 | áno |
| 23 | Organizační složka státu | 5 | 1 | áno |
| 2 | Hospodářská komora | 1 | 1 | áno |
| 25 | Insolvenční správci | 1 | 0 | nie (fyzické osoby) |

Priorita × TypSubjektu (zahrnuté subjekty):

| TypSubjektu | P1 | P2 | P3 | bez webu |
|---|---|---|---|---|
| 18 PO | 0 | 1 | 0 | 10101 |
| 5 Obec I. Typu | 0 | 0 | 5793 | 76 |
| 11 Orgán státní správy | 22 | 372 | 0 | 3 |
| 6 Obec II. Typu | 0 | 0 | 183 | 0 |
| 7 Obec III. Typu | 0 | 181 | 0 | 0 |
| 8 Statutární města (Magistráty) a jejich obvody | 165 | 0 | 0 | 0 |
| 22 Orgán veřejné moci | 1 | 20 | 21 | 7 |
| 17 PO zřízená ze zákona | 0 | 37 | 0 | 1 |
| 4 Ministerstvo | 14 | 0 | 0 | 0 |
| 3 Krajský úřad | 13 | 0 | 0 | 0 |
| 23 Organizační složka státu | 0 | 1 | 0 | 4 |
| 2 Hospodářská komora | 0 | 0 | 1 | 0 |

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

1. **Chýbajúce weby.** Len 6825 z 17017 zahrnutých subjektov má v SOVM vyplnený použiteľný web. Pole WWW je
   v SOVM nepovinné, väčšina škôl a obecných PO ho nevypĺňa, rovnako ani časť obcí. Zoznam preto **nie je úplný zoznam štátnych webov** –
   najvýraznejšie typ 18 „PO“ (10 102 subjektov, hlavne školy a PO obcí a krajov): **web nemá vyplnený takmer nikto**. Chýbajúce weby treba doplniť z iných zdrojov (napr. RÚIAN/ARES, zoznam obcí, CZ.NIC, ručne pre P1/P2).
2. **Neplatné URL.** 116 hodnôt nie je URL (napr. „Obec“, „není“, „---“, popis útvaru, chýbajúca TLD).
   42 URL bolo chybne zapísaných (`http:/`, `http:///`, `http.//`, dve URL v jednom poli, text pred URL) –
   doména sa z nich vytiahla automaticky. Všetko je v `neplatne_url.csv` na ručnú kontrolu.
3. **Duplicitné / zdieľané domény.** 65 domén uvádza viac subjektov. Ide hlavne o spoločné portály
   (napr. portal.justice.cz (118), mesta.obce.cz (56), justice.cz (49), obecni-urad.net (47), volny.cz (26), cuzk.cz (23), infodeska.justice.cz (16), financnisprava.cz (15)). Časť sú aj freehostingy alebo
   spoločné obecné portály (napr. volny.cz, mesta.obce.cz), kde doména nepatrí subjektu – pri kontrole treba kontrolovať konkrétnu URL zo stĺpca `www`, nie len doménu.
4. **Podstránky namiesto webu.** Niektoré subjekty (súdy, katastrálne a finančné úrady, polícia) majú ako web podstránku spoločného portálu,
   takže doména je rovnaká a samostatný web nemajú.
5. **Subdomény sa nezlučujú** (napr. `portal.justice.cz` vs. `justice.cz`, `umo10.plzen.eu` vs. `plzen.eu`) – doména = celý hostname bez `www.`.
6. **Neaktívne subjekty.** Subjekty so StavSubjektu ≠ 1 sú ponechané, v `dovod_priority` majú poznámku; zdravotné poisťovne „v likvidaci“ sú tiež ponechané.
7. Detail sa nepodarilo stiahnuť pre 0 subjektov (viď `raw/detail_errors.txt`).
8. **Zastarané domény.** SOVM často uvádza staršie domény (napr. mfcr.cz, mkcr.cz, mvcr.cz), ktoré dnes presmerúvajú na `*.gov.cz`.
   Pri kontrole treba sledovať presmerovania a výslednú doménu.
9. Niektoré obce uvádzajú ako web stránku na portáli kraja alebo mikroregiónu (napr. kr-karlovarsky.cz, mesta.obce.cz, obecni-urad.net) –
   takáto doména potom zdedí najvyššiu prioritu (P1 kraja), hoci väčšina subjektov na nej je P3.
10. Detaily v `raw/detail/` obsahujú aj mená štatutárov a bankové spojenie – výstupné CSV ich zámerne neobsahujú.
