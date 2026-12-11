# Kontrola odkazů – https://mpsv.gov.cz/

Adresa v SOVM: http://www.mpsv.cz; procházen web **https://mpsv.gov.cz/** (přesměrování z www.mpsv.cz).

- HTML stránek prohledáno: **1000** (staženo 1063), limit 1000 – **limit dosažen**, část webu zůstala neprohledána
- Unikátních odkazů ověřeno: **7735** (interní 6567, externí 1168)
- Doba: procházení 41.3 min, ověření odkazů 200.3 min
- Šetrnost: max. 1 požadavek za 2 s na server (společně pro všechny kontrolované weby), robots.txt, User-Agent `statne-weby-linkcheck/1.0 (+https://github.com/gstaron/statne-weby)`

| Kategorie | Závažnost | Interní | Externí |
|---|---|---:|---:|
| dead_domain_unregistered | critical | 0 | 2 |
| 5xx | high | 0 | 3 |
| 4xx | high | 73 | 52 |
| dns_failure | high | 0 | 13 |
| malformed | high | 0 | 1 |
| timeout | medium | 0 | 5 |
| connection_error | medium | 0 | 2 |
| tls_error | medium | 0 | 4 |
| soft404_redirect_to_homepage | medium | 0 | 8 |
| tls_incomplete_chain | low | 0 | 2 |
| unverified_blocked | unverified | 0 | 9 |
| blocked | unverified | 0 | 2 |
| redirect_other_domain | info | 18 | 211 |
| redirect_same_domain | info | 168 | 111 |
| redirect_http_to_https | info | 0 | 35 |

## Nejdůležitější nálezy

- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='3.1-sluzby-v-oblas) http://3.1-sluzby-v-oblasti-socialni-integrace/ — na 1 str., např. https://mpsv.gov.cz/1.-vyzva-oblast-intervence-3.1-aktivita-c-investicni-podpora-socialni-ekonomiky-s-platnosti-revize-ze-dne-11.-4.-2014-
- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='www.dustojnepracov) http://www.dustojnepracoviste.cz/ — na 1 str., např. https://mpsv.gov.cz/ukoncene-projekty-eu
- **4xx** (internal, 404) https://mpsv.gov.cz/superdavka — na 7 str., např. https://mpsv.gov.cz/zadost-dssp
- **4xx** (internal, 404) https://mpsv.gov.cz/potvrzeni-o-vedeni-v-evidenci-uradu-prace-pro-uchazece-o-zamestnani-po-skonceni-povinne-skolni-dochazky-do-18-roku-veku — na 4 str., např. https://mpsv.gov.cz/zadost-o-porodne
- **4xx** (internal, 404) https://mpsv.gov.cz/pred-narozenim — na 3 str., např. https://mpsv.gov.cz/pecujici-rodice
- **4xx** (internal, 404) https://mpsv.gov.cz/2016-2024-program-013-310-rozvoj-a-obnova-materialne-technicke-zakladny-socialnich-sluzeb — na 2 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/akreditacni-komise — na 2 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/casto-kladene-dotazy-udrzitelnost — na 2 str., např. https://mpsv.gov.cz/aktuality3
- **4xx** (internal, 404) https://mpsv.gov.cz/logo-mpsv — na 2 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/rodicovstvi — na 2 str., např. https://mpsv.gov.cz/pecujici-rodice
- **4xx** (internal, 404) https://mpsv.gov.cz/api/rest/documents/by-uuid/13d61877-a203-cee6-7f11-1f503ef5d7c5/content/Prezentace_novela_Nahradni+rodinna+pece.pdf — na 1 str., např. https://mpsv.gov.cz/nahradni-rodinna-pece
- **4xx** (internal, 404) https://mpsv.gov.cz/api/rest/documents/by-uuid/2c47104d-dbc4-b2ec-aca8-f371b4d4ab1a/content/TJNT_news.pdf — na 1 str., např. https://mpsv.gov.cz/operacni-program-lidske-zdroje-a-zamestnanost-2007-2013
- **4xx** (internal, 404) https://mpsv.gov.cz/api/rest/documents/by-uuid/6d45828a-49f0-2c73-5ef3-e50ca523602a/content/zadost_d.rtf — na 1 str., např. https://mpsv.gov.cz/financni-prostredky-pro-rok-2004
- **4xx** (internal, 404) https://mpsv.gov.cz/api/rest/documents/by-uuid/7428db8c-7a94-9352-5826-9be17e36f087/content/uvod.pdf — na 1 str., např. https://mpsv.gov.cz/koordinacni-narizeni-c.-1408-1971-a-574-1972
- **4xx** (internal, 404) https://mpsv.gov.cz/api/rest/documents/by-uuid/bce0009f-ed66-cea2-39bc-6da72502281c/content/logo2.jpg — na 1 str., např. https://mpsv.gov.cz/vyberova-rizeni-zadatelu-a-prijemcu-iop-oblasti-intervence-3.1-a-3.3
- **4xx** (internal, 404) https://mpsv.gov.cz/api/rest/documents/by-uuid/ddd0c968-ddd0-436a-a696-93948f8a43ce/content/prilohy_8_250315.zip — na 1 str., např. https://mpsv.gov.cz/prilohy-prirucky-2
- **4xx** (internal, 404) https://mpsv.gov.cz/archiv-14 — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/archiv-prikladu-dobre-praxe — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/centralni-databaze-volnych-mist-urcenych-pro-cizince — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/cizinci-a-jmhz — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/databaze-rekvalifikaci-a-kurzu-dalsiho-vzdelavani — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/databaze-volnych-mist — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/datova-schranka-mpsv — na 1 str., např. https://mpsv.gov.cz/media-a-verejnost
- **4xx** (internal, 404) https://mpsv.gov.cz/detske-skupiny-a-sousedske-detske-skupiny — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/dobrovolnictvi-a-mezigeneracni-spoluprace — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/dotacni-program-podpora-verejne-ucelnych-aktivit-seniorskych-a-proseniorskych-organizaci-s-celostatni-pusobnosti — na 1 str., např. https://mpsv.gov.cz/informace-o-dotacich-grantech-projektech-eu-a-ucelove-podpore
- **4xx** (internal, 404) https://mpsv.gov.cz/esf-projekt-politika-starnuti-na-krajich — na 1 str., např. https://mpsv.gov.cz/mapa-stranek
- **4xx** (internal, 404) https://mpsv.gov.cz/informace-ke-spravnimu-rizeni-o-povoleni-ke-zprostredkovani-zamestnani — na 1 str., např. https://mpsv.gov.cz/nejcastejsi-otazky-a-odpovedi-k-novele
- **4xx** (internal, 404) https://mpsv.gov.cz/informace-pro-zamestnavatele-zpusob-hlaseni-nastupu-cizincu-se-k-1-1-2026-nemeni — na 1 str., např. https://mpsv.gov.cz/nemocenske-pojisteni
- **4xx** (internal, 404) https://mpsv.gov.cz/interaktivni-pruvodce — na 1 str., např. https://mpsv.gov.cz/mapa-stranek

Úplný seznam: `problems.csv`.
