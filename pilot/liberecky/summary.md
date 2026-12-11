# Kontrola odkazů – https://www.kraj-lbc.cz/

Adresa v SOVM: http://www.kraj-lbc.cz; procházen web **https://www.kraj-lbc.cz/**.

- HTML stránek prohledáno: **1000** (staženo 1614), limit 1000 – **limit dosažen**, část webu zůstala neprohledána
- Unikátních odkazů ověřeno: **11996** (interní 9818, externí 2178)
- Doba: procházení 57.0 min, ověření odkazů 309.2 min
- Šetrnost: max. 1 požadavek za 2 s na server (společně pro všechny kontrolované weby), robots.txt, User-Agent `statne-weby-linkcheck/1.0 (+https://github.com/gstaron/statne-weby)`

| Kategorie | Závažnost | Interní | Externí |
|---|---|---:|---:|
| dead_domain_unregistered | critical | 0 | 3 |
| 5xx | high | 37 | 2 |
| 4xx | high | 7 | 80 |
| dns_failure | high | 2 | 4 |
| connection_refused | high | 0 | 5 |
| timeout | medium | 6 | 52 |
| connection_error | medium | 11 | 6 |
| tls_error | medium | 3 | 15 |
| soft404_redirect_to_homepage | medium | 15 | 14 |
| tls_incomplete_chain | low | 0 | 5 |
| unverified_blocked | unverified | 0 | 7 |
| redirect_other_domain | info | 20 | 588 |
| redirect_same_domain | info | 49 | 375 |
| redirect_http_to_https | info | 3 | 97 |

## Nejdůležitější nálezy

- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='seznam.kr-libereck) http://seznam.kr-liberecky.int/ — na 1 str., např. https://www.kraj-lbc.cz/urad/informace-zverejnovane-podle-zakona-c-106-1999-sb/4-kontaktni-spojeni
- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='www.testy-harcov.c) http://www.testy-harcov.cz/ — na 1 str., např. https://www.kraj-lbc.cz/aktuality/v-harcove-oteviraji-nove-odberove-misto-n548423.htm
- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='www.vyrobek-roku-l) http://www.vyrobek-roku-lk.cz/ — na 1 str., např. https://www.kraj-lbc.cz/urad/odbory/odbor-zivotniho-prostredi-a-zemedelstvi
- **4xx** (internal, 404) http://www.kraj-lbc.cz/account/code-resend — na 1 str., např. https://www.kraj-lbc.cz/login/
- **4xx** (internal, 404) http://www.kraj-lbc.cz/account/password-reset — na 1 str., např. https://www.kraj-lbc.cz/login/
- **4xx** (internal, 404) http://www.kraj-lbc.cz/account/registration — na 1 str., např. https://www.kraj-lbc.cz/login/
- **4xx** (internal, 404) http://www.kraj-lbc.cz/public/orlk/510545_05_547b7e5842.jpg — na 1 str., např. https://www.kraj-lbc.cz/urad/odbory/odbor-regionalniho-rozvoje-a-evropskych-projektu/oddeleni/oddeleni-projektu-financovanych-z-esi-fondu/brownfields-a-greenfields
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:474210/2024-03-18%2008:03:11.000000 — na 1 str., např. https://www.kraj-lbc.cz/urad/odbory/odbor-socialnich-veci/oddeleni/oddeleni-rozvoje-a-financovani-socialnich-sluzeb/planovani-socialnich-sluzeb/strednedoby-plan-rozvoje-socialnich-sluzeb-libereckeho-kraje-sprss-lk
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:474211/2024-03-18%2008:04:43.000000 — na 1 str., např. https://www.kraj-lbc.cz/urad/odbory/odbor-socialnich-veci/oddeleni/oddeleni-rozvoje-a-financovani-socialnich-sluzeb/planovani-socialnich-sluzeb/strednedoby-plan-rozvoje-socialnich-sluzeb-libereckeho-kraje-sprss-lk
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:575377/2024-11-13%2010:42:45.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:575781/2024-11-27%2008:49:18.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:575782/2024-11-27%2008:51:06.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:575965/2024-12-03%2014:33:16.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:577356/2025-01-14%2015:04:08.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:577558/2025-01-27%2015:50:24.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:577560/2025-01-27%2015:51:55.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:578429/2025-02-11%2015:21:52.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:578567/2025-02-19%2012:27:20.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:578568/2025-02-19%2012:34:13.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:578718/2025-02-25%2016:08:29.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:578719/2025-02-25%2016:09:43.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:579132/2025-03-17%2014:02:31.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:579329/2025-03-25%2015:36:00.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:579330/2025-03-25%2015:37:07.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:579331/2025-03-25%2015:38:32.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:579669/2025-04-08%2008:57:59.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:579670/2025-04-08%2009:00:43.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:579671/2025-04-08%2009:02:10.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:580115/2025-04-29%2009:18:13.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti
- **5xx** (internal, 500) https://www.kraj-lbc.cz/getFile/case:show/id:580116/2025-04-29%2009:21:49.000000 — na 1 str., např. https://www.kraj-lbc.cz/samosprava/zastupitelstvo/vybory-zastupitelstva/vybor-vychovy-vzdelavani-a-zamestnanosti

Úplný seznam: `problems.csv`.
