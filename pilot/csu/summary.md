# Kontrola odkazů – https://csu.gov.cz/

Adresa v SOVM: https://www.czso.cz/; procházen web **https://csu.gov.cz/** (přesměrování z www.czso.cz).

- HTML stránek prohledáno: **1000** (staženo 1005), limit 1000 – **limit dosažen**, část webu zůstala neprohledána
- Unikátních odkazů ověřeno: **12550** (interní 8015, externí 4535)
- Doba: procházení 33.7 min, ověření odkazů 238.5 min
- Šetrnost: max. 1 požadavek za 2 s na server (společně pro všechny kontrolované weby), robots.txt, User-Agent `statne-weby-linkcheck/1.0 (+https://github.com/gstaron/statne-weby)`

| Kategorie | Závažnost | Interní | Externí |
|---|---|---:|---:|
| 4xx | high | 28 | 6 |
| timeout | medium | 0 | 1 |
| soft404_redirect_to_homepage | medium | 1 | 2 |
| unverified_blocked | unverified | 0 | 29 |
| blocked | unverified | 0 | 1 |
| redirect_other_domain | info | 0 | 67 |
| redirect_same_domain | info | 53 | 3002 |
| redirect_legacy_domain | info | 13 | 0 |
| redirect_http_to_https | info | 2 | 13 |

## Nejdůležitější nálezy

- **4xx** (internal, 404) https://csu.gov.cz/resources/statistika/images/favicon/safari-pinned-tab.svg?v=1686820406702 — na 999 str., např. https://csu.gov.cz/produkty/cesko-od-roku-1989-v-cislech-aktualizace-27-8-2026
- **4xx** (internal, 404) https://csu.gov.cz/matomo.php?idsite=1&rec=1 — na 482 str., např. https://csu.gov.cz/
- **4xx** (internal, 404) https://csu.gov.cz/rychle-informace/matomo.php?idsite=1&rec=1 — na 434 str., např. https://csu.gov.cz/rychle-informace/maloobchod-rijen-2026
- **4xx** (internal, 404) https://csu.gov.cz/produkty/matomo.php?idsite=1&rec=1 — na 44 str., např. https://csu.gov.cz/produkty/cesko-od-roku-1989-v-cislech-aktualizace-27-8-2026
- **4xx** (internal, 404) https://csu.gov.cz/vykazy/matomo.php?idsite=1&rec=1 — na 13 str., např. https://csu.gov.cz/vykazy/jednotne-mesicni-hlaseni-jmhz
- **4xx** (internal, 404) https://csu.gov.cz/zo_se_zbozim_podle_pohybu_zbozi_preshranicni_statistika — na 10 str., např. https://csu.gov.cz/rychle-informace/zahranicni-obchod-leden-2014-4ljfrjgqhv
- **4xx** (internal, 404) https://csu.gov.cz/zo_se_zbozim_podle_zmeny_vlastnictvi_narodni_pojeti — na 10 str., např. https://csu.gov.cz/rychle-informace/zahranicni-obchod-leden-2014-4ljfrjgqhv
- **4xx** (internal, 404) https://csu.gov.cz/rso/matomo.php?idsite=1&rec=1 — na 7 str., např. https://csu.gov.cz/rso/registr_scitacich_obvodu
- **4xx** (internal, 404) https://csu.gov.cz/docs/107516/dfe252fe-90c1-66d7-f796-a3d81e58ab01/redesign.jpg — na 5 str., např. https://csu.gov.cz/redesign
- **4xx** (internal, 404) https://csu.gov.cz/edustat/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/edustat/domov
- **4xx** (internal, 404) https://csu.gov.cz/hkk/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/hkk/domov
- **4xx** (internal, 404) https://csu.gov.cz/jhc/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/jhc/domov
- **4xx** (internal, 404) https://csu.gov.cz/jhm/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/jhm/domov
- **4xx** (internal, 404) https://csu.gov.cz/kvk/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/kvk/domov
- **4xx** (internal, 404) https://csu.gov.cz/lbk/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/lbk/domov
- **4xx** (internal, 404) https://csu.gov.cz/msk/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/msk/domov
- **4xx** (internal, 404) https://csu.gov.cz/olk/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/olk/domov
- **4xx** (internal, 404) https://csu.gov.cz/pak/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/pak/domov
- **4xx** (internal, 404) https://csu.gov.cz/pha/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/pha/domov
- **4xx** (internal, 404) https://csu.gov.cz/plk/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/plk/domov
- **4xx** (internal, 404) https://csu.gov.cz/seniori-v-datech/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/seniori-v-datech/domov
- **4xx** (internal, 404) https://csu.gov.cz/statisticky-plakat/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/statisticky-plakat/domov
- **4xx** (internal, 404) https://csu.gov.cz/statistika/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/statistika/detska-skupina
- **4xx** (internal, 404) https://csu.gov.cz/stc/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/stc/domov
- **4xx** (internal, 404) https://csu.gov.cz/ulk/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/ulk/domov
- **4xx** (internal, 404) https://csu.gov.cz/vykazy/vykazy-sber-dat/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/vykazy/vykazy-sber-dat/
- **4xx** (internal, 404) https://csu.gov.cz/vys/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/vys/domov
- **4xx** (internal, 404) https://csu.gov.cz/zlk/matomo.php?idsite=1&rec=1 — na 1 str., např. https://csu.gov.cz/zlk/domov
- **4xx** (external, 404) http://ec.europa.eu/eurostat/web/short-term-business-statistics/publications/news-releases — na 42 str., např. https://csu.gov.cz/rychle-informace/maloobchod-cerven-2019
- **4xx** (external, 404) http://epp.eurostat.ec.europa.eu/portal/page/portal/eurostat/home — na 32 str., např. https://csu.gov.cz/rychle-informace/maloobchod-cerven-2013-hsj7ixm9sh

Úplný seznam: `problems.csv`.
