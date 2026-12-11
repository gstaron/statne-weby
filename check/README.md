# Kontrola nefunkčných odkazov na viacerých weboch

`linkaudit.py` je viacwebová verzia kontroly z `mvcr-check/audit.py` (mv.gov.cz), ktorá nadväzuje na kontroly mlp.cz a praha7.cz.

```
python3 -I check/linkaudit.py run check/pilot.txt pilot      # crawl → kontrola odkazov → opakovanie → DNS/TLS → report
python3 -I check/linkaudit.py report check/pilot.txt pilot   # len prepočítať reporty
```

Beh sa dá prerušiť a spustiť znova, pokračuje z `pilot/data/`. Výstupy: `pilot/<web>/problems.csv`, `pilot/<web>/summary.md`, `pilot/PILOT.md`.

## Šetrnosť

- **Globálny limiter na server:** najviac 1 požiadavka za `GAP` s (predvolene 2 s) na jeden server. Platí spolu pre crawl, interné aj externé odkazy a pre všetky weby v behu.
- **Spoločná cache externých URL:** každá cudzia URL sa overí raz, aj keď na ňu odkazuje viac kontrolovaných webov.
- **Backoff:**
  - 429 alebo 503 s `Retry-After` → pauza 60 / 300 / 900 s, pri treťom opakovaní je server označený ako zablokovaný.
  - Séria 5 a 10 odpovedí 403 za sebou → pauza 300 s, pri 15 je server zablokovaný.
  - Na zablokovaný server už nejdú žiadne ďalšie požiadavky. V reporte má kategóriu `blocked`, nie je to chyba odkazu.
- **robots.txt** (vrátane `Crawl-delay`) sa rešpektuje pri prechádzaní webu. Ak robots.txt zakazuje náš User-Agent, web sa neprechádza.
- Prechádza sa najviac `MAX_PAGES` HTML stránok na web (predvolene 1000). Kalendáre, filtre, vyhľadávanie a súbory sa neprechádzajú, len overia.
- Posielajú sa len požiadavky GET a HEAD, s User-Agentom `statne-weby-linkcheck/1.1 (+<kontakt>)`; kontakt sa zadáva v `LINKCHECK_CONTACT` a bez neho sa beh nespustí (pilot 9. 12. ešte odkazoval na repozitár, ktorý je teraz súkromný). Bez VPN a bez striedania IP.
- Odkazy „zdieľať na Facebook/X/LinkedIn…“ sa neoverujú (v pilote tvorili tisíce zbytočných požiadaviek na sociálne siete).
- Web s neúplným reťazcom certifikátov (napr. kr-jihomoravsky.cz v pilote) sa prechádza bez overenia certifikátu a chyba sa uvedie v jeho reporte.

## Celé P1

```
python3 -I scripts/p1_sites.py                      # check/p1.txt: 208 domén z ovm_weby.csv
LINKCHECK_CONTACT=... nohup python3 -I check/linkaudit.py run check/p1.txt p1 > p1/run.log 2>&1 &
```

- Najprv sa pre každý subjekt zistí cieľový web (staré domény → *.gov.cz); subjekty na tom istom webe sa prechádzajú raz.
- Konkrétne URL zo SOVM (napr. `brno.cz/mc/jehnice`) sa overia a prechádzajú prednostne; ich stav je v `summary.json` (`subject_urls`) a v `p1/SUMMARY.md`.
- Naraz sa prechádza `SITE_PARALLEL` webov (predvolene 40). Dáta 9 webov z pilotu sú skopírované do `p1/data/`, takže sa neprechádzajú znova.
