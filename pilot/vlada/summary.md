# Kontrola odkazů – https://vlada.gov.cz/

Adresa v SOVM: http://www.vlada.cz; procházen web **https://vlada.gov.cz/** (přesměrování z www.vlada.cz).

- HTML stránek prohledáno: **1000** (staženo 1053), limit 1000 – **limit dosažen**, část webu zůstala neprohledána
- Unikátních odkazů ověřeno: **7384** (interní 6620, externí 764)
- Doba: procházení 41.9 min, ověření odkazů 378.0 min
- Šetrnost: max. 1 požadavek za 2 s na server (společně pro všechny kontrolované weby), robots.txt, User-Agent `statne-weby-linkcheck/1.0 (+https://github.com/gstaron/statne-weby)`

| Kategorie | Závažnost | Interní | Externí |
|---|---|---:|---:|
| dead_domain_unregistered | critical | 0 | 6 |
| 5xx | high | 0 | 2 |
| 4xx | high | 57 | 39 |
| dns_failure | high | 1 | 15 |
| malformed | high | 0 | 2 |
| timeout | medium | 0 | 3 |
| connection_error | medium | 6 | 1 |
| tls_error | medium | 0 | 5 |
| soft404_redirect_to_homepage | medium | 2 | 20 |
| tls_incomplete_chain | low | 0 | 9 |
| unverified_blocked | unverified | 0 | 35 |
| blocked | unverified | 0 | 1 |
| redirect_other_domain | info | 1608 | 143 |
| redirect_same_domain | info | 53 | 88 |
| redirect_legacy_domain | info | 64 | 0 |
| redirect_http_to_https | info | 266 | 62 |

## Nejdůležitější nálezy

- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='marksova-tominova.) http://marksova-tominova.cz/ — na 1 str., např. https://vlada.gov.cz/cz/clenove-vlady/michaela-marksova-tominova-115395/
- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='www.jukon.net', po) http://www.jukon.net/ — na 1 str., např. https://vlada.gov.cz/cz/ppov/rnm/odkazy/odkazy-na-nektere-narodnostne-mensinove-organizace-16169/
- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='www.leosheger.cz',) http://www.leosheger.cz/ — na 1 str., např. https://vlada.gov.cz/cz/clenove-vlady/historie-minulych-vlad/prehled-vlad-cr/1993-2013-cr/petr-necas/doc--mudr--leos-heger--csc--74210/
- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='www.petrmlsna.cz',) http://www.petrmlsna.cz/ — na 1 str., např. https://vlada.gov.cz/cz/ppov/lrv/clenove/mistopredsedove/judr--phdr--petr-mlsna--ph-d---108818/
- **dead_domain_unregistered** (external, ConnectionError: HTTPSConnectionPool(host='spolecnestoleti.c) https://spolecnestoleti.cz/cs — na 1 str., např. https://vlada.gov.cz/cz/media-centrum/predstavujeme/spolecne-stoleti-165641/
- **dead_domain_unregistered** (external, ConnectionError: HTTPSConnectionPool(host='www.destnikprotid) https://www.destnikprotidrahote.cz/ — na 1 str., např. https://vlada.gov.cz/scripts/modules/recommend/send.php?sa=yes&locale=CZ
- **4xx** (internal, 404) https://vlada.gov.cz/cz/clenove-vlady/ministerstva/default.htm — na 104 str., např. https://vlada.gov.cz/en/
- **4xx** (internal, 404) https://vlada.gov.cz/scripts/detail.php?pgid=1021 — na 104 str., např. https://vlada.gov.cz/en/
- **4xx** (internal, 404) https://vlada.gov.cz/scripts/detail.php?pgid=489 — na 104 str., např. https://vlada.gov.cz/en/
- **4xx** (internal, 404) https://vlada.gov.cz/en/pracovni-a-poradni-organy-vlady/veu/committee-for-the-eu-28879/ — na 30 str., např. https://vlada.gov.cz/en/ppov/lrv/uvod-en-24877/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/urad-vlady-cr-od-cervence-zpristupni-pro-verejnost-veskere-sve-historicke-objekty-183803/ — na 19 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/kramarova-vila-3692/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/dny-otevrenych-dveri/prilezitosti-prohlednout-si-palace-uradu-vlady-cr-vyuzilo-pres-1700-navstevniku-173550/ — na 16 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/lichtenstejnsky-palac-3690/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/urad-vlady-cr-v-roce-2019-zpristupni-verejnosti-historicke-palace-a-vily-173537/ — na 7 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/kramarova-vila-3692/
- **dns_failure** (internal, ConnectionError: HTTPConnectionPool(host='www.vlada.gov.cz',) http://www.vlada.gov.cz/ — na 6 str., např. https://vlada.gov.cz/cz/media-centrum/ocekavane-udalosti/23--brezna-2026-schuze-vlady-cr-225949/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/hrzansky-palac-navstivilo-640-navstevniku-165488/ — na 5 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/hrzansky-palac-3689/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/jednani-vlady/default.htm — na 4 str., např. https://vlada.gov.cz/scripts/modules/recommend/send.php?sa=yes&locale=CZ
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/na-statni-svatek-8--kvetna-si-verejnost-prohledne-hrzansky-palac--reprezentacni-prostory-uradu-vlady-cr-165271/ — na 4 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/hrzansky-palac-3689/
- **4xx** (internal, 404) http://www.vlada.cz/touch-icon-ipad-retina.png — na 3 str., např. https://vlada.gov.cz/cz/urad-vlady/o-serveru/o-pristupnosti-16035/dominika.pospisilova@vlada.gov.cz
- **4xx** (internal, 404) http://www.vlada.cz/touch-icon-ipad.png — na 3 str., např. https://vlada.gov.cz/cz/urad-vlady/o-serveru/o-pristupnosti-16035/dominika.pospisilova@vlada.gov.cz
- **4xx** (internal, 404) http://www.vlada.cz/touch-icon-iphone-retina.png — na 3 str., např. https://vlada.gov.cz/cz/urad-vlady/o-serveru/o-pristupnosti-16035/dominika.pospisilova@vlada.gov.cz
- **4xx** (internal, 404) http://www.vlada.cz/touch-icon-iphone.png — na 3 str., např. https://vlada.gov.cz/cz/urad-vlady/o-serveru/o-pristupnosti-16035/dominika.pospisilova@vlada.gov.cz
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/dny-otevrenych-dveri/hrzansky-palac-si-prohledlo-rekordnich-1450-navstevniku-143772/ — na 2 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/hrzansky-palac-3689/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/dny-otevrenych-dveri/kopie-1-hrzansky-palac-navstivilo-1183-navstevniku-150927/ — na 2 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/hrzansky-palac-3689/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/dny-otevrenych-dveri/kopie-1-kramarovu-vilu-si-13--kvetna-prohledlo-1-895-navstevniku-156267/ — na 2 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/kramarova-vila-3692/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/dny-otevrenych-dveri/urad-vlady-zpristupni-verejnosti-sve-bezne-nepristupne-palace-204712/ — na 2 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/kramarova-vila-3692/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/kramarovu-vilu-navstivilo-v-ramci-festivalu-open-house-pres-dva-tisice-navstevniku-165901/ — na 2 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/kramarova-vila-3692/
- **4xx** (internal, 404) https://vlada.gov.cz/cz/udalosti/vystavy/symboly-republiky-pilire-ceske-statnosti-114884/ — na 2 str., např. https://vlada.gov.cz/cz/urad-vlady/dalsi-objekty/hrzansky-palac-3689/
- **4xx** (internal, 404) https://vlada.gov.cz/scripts/modules/recommend/images/favicon/favicon-16x16.png — na 2 str., např. https://vlada.gov.cz/scripts/modules/recommend/send.php?sa=yes&locale=CZ
- **4xx** (internal, 404) https://vlada.gov.cz/scripts/modules/recommend/images/favicon/favicon-32x32.png — na 2 str., např. https://vlada.gov.cz/scripts/modules/recommend/send.php?sa=yes&locale=CZ
- **4xx** (internal, 404) http://vlada.gov.cz/cz/ppov/zmocnenci_vlady/narodni-koordinatorka-pro-adaptaci-a-integraci-uprchliku-z-ukrajiny-203465/ — na 1 str., např. https://vlada.gov.cz/en/ppov/government_commissioners/national-coordinator-for-adaptation-and-integration-of-refugees-from-ukraine-209641/

Úplný seznam: `problems.csv`.
