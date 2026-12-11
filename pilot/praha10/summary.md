# Kontrola odkazů – https://praha10.cz/

Adresa v SOVM: https://praha10.cz/; procházen web **https://praha10.cz/**.

- HTML stránek prohledáno: **1000** (staženo 1010), limit 1000 – **limit dosažen**, část webu zůstala neprohledána
- Unikátních odkazů ověřeno: **10354** (interní 9366, externí 988)
- Doba: procházení 46.0 min, ověření odkazů 301.9 min
- Šetrnost: max. 1 požadavek za 2 s na server (společně pro všechny kontrolované weby), robots.txt, User-Agent `statne-weby-linkcheck/1.0 (+https://github.com/gstaron/statne-weby)`

| Kategorie | Závažnost | Interní | Externí |
|---|---|---:|---:|
| dead_domain_unregistered | critical | 0 | 2 |
| 4xx | high | 23 | 67 |
| dns_failure | high | 0 | 9 |
| malformed | high | 0 | 1 |
| connection_error | medium | 0 | 1 |
| tls_error | medium | 0 | 2 |
| soft404_redirect_to_homepage | medium | 0 | 10 |
| tls_incomplete_chain | low | 0 | 2 |
| unverified_blocked | unverified | 0 | 1 |
| redirect_other_domain | info | 0 | 426 |
| redirect_same_domain | info | 906 | 218 |
| redirect_http_to_https | info | 0 | 58 |

## Nejdůležitější nálezy

- **dead_domain_unregistered** (external, ConnectionError: HTTPSConnectionPool(host='www.artdepo.cz', ) http://www.artdepo.cz/ — na 1 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/archiv/sejdeme-se-na-desitce/
- **dead_domain_unregistered** (external, ConnectionError: HTTPSConnectionPool(host='www.artdepo.cz', ) https://www.artdepo.cz/novinky — na 1 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/archiv/vanoce-na-desitce-2023/
- **4xx** (internal, 404) https://praha10.cz/?page_id=1112 — na 8 str., např. https://praha10.cz/zivot-v-praze-10/kultura-a-sport/rozvoj-a-projekty/zasobnik-projektu-partnerstvi-pro-prahu-10/zasobnik-projektu-partnerstvi-pro-prahu-10-2021/
- **4xx** (internal, 404) https://praha10.cz/wp-content/uploads/2025/12/zivot-v-praze-10/o-praze-10/nove-logo-praha-x-1.png — na 4 str., např. https://praha10.cz/zivot-v-praze-10/skolstvi/koncepce-rozvoj-projekty/mistni-akcni-plan-vzdelavani/map-i/dokumenty-vystupy/
- **4xx** (internal, 404) https://praha10.cz/zivot-v-praze-10/kultura-a-sport/sousede — na 4 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/archiv/tematicky-rok-josefa-capka-2023/
- **4xx** (internal, 404) https://praha10.cz/sejdeme-se-na-desitce-2 — na 2 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/archiv/sejdeme-se-na-desitce/
- **4xx** (internal, 404) https://praha10.cz/zivot-v-praze-10/kultura-a-sport/rozvoj-a-projekty/ — na 2 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/tradicni-akce/
- **4xx** (internal, 404) https://praha10.cz/?page_id=1123 — na 1 str., např. https://praha10.cz/zivot-v-praze-10/kultura-a-sport/sousede/akce-a-projekty/
- **4xx** (internal, 404) https://praha10.cz/?page_id=1410 — na 1 str., např. https://praha10.cz/urad-mc/odbory/odbor-hospodarske-spravy/
- **4xx** (internal, 404) https://praha10.cz/?page_id=1811 — na 1 str., např. https://praha10.cz/vedeni-a-sprava-mc/rozvoj-prahy-10/mistni-agenda-21/evropsky-tyden-udrzitelneho-rozvoje/
- **4xx** (internal, 404) https://praha10.cz/?page_id=1812 — na 1 str., např. https://praha10.cz/vedeni-a-sprava-mc/rozvoj-prahy-10/projekty/
- **4xx** (internal, 404) https://praha10.cz/kalendar-udalosti/sejdeme-se-na-desitce-2 — na 1 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/archiv/sejdeme-se-na-desitce/
- **4xx** (internal, 404) https://praha10.cz/o-pejskovi-a-kocicce-a-podzimni-mostovani — na 1 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/archiv/tematicky-rok-josefa-capka-2023/
- **4xx** (internal, 404) https://praha10.cz/projekty-mc — na 1 str., např. https://praha10.cz/stranky-sp/socialni-oblast-a-zdravotni-sluzby/socialni-a-zdravotnicka-zarizeni/
- **4xx** (internal, 404) https://praha10.cz/stranka-1/ — na 1 str., např. https://praha10.cz/stranka-2/
- **4xx** (internal, 404) https://praha10.cz/vedeni-a-sprava-mc/finance/granty-a-dotace/humanitarni-pomoc-a-podpora-integrace-uprchliku-z-ukrajiny — na 1 str., např. https://praha10.cz/vedeni-a-sprava-mc/finance/granty-a-dotace/
- **4xx** (internal, 404) https://praha10.cz/vedeni-a-sprava-mc/finance/rozpocet-mc/zaverecne-ucty/zaverecny-ucet-mc-praha-10-za-rok-2019 — na 1 str., např. https://praha10.cz/vedeni-a-sprava-mc/finance/rozpocet-mc/rozpocet-2019/
- **4xx** (internal, 404) https://praha10.cz/vedeni-a-sprava-mc/finance/rozpocet-mc/zaverecne-ucty/zaverecny-ucet-mc-praha-10-za-rok-2020 — na 1 str., např. https://praha10.cz/vedeni-a-sprava-mc/finance/rozpocet-mc/rozpocet-2020/
- **4xx** (internal, 404) https://praha10.cz/vystava-karel-capek — na 1 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/archiv/karel-capek-130/
- **4xx** (internal, 404) https://praha10.cz/wp-content/uploads/2025/12/zivot-v-praze-10/o-praze-10/nove-logo-praha-x.png — na 1 str., např. https://praha10.cz/zivot-v-praze-10/skolstvi/koncepce-rozvoj-projekty/mistni-akcni-plan-vzdelavani/map-ii/ridici-vybor-map-ii/
- **4xx** (internal, 404) https://praha10.cz/wp-content/uploads/2025/12/zivot-v-praze-10/o-praze-10/nove-logo-praha-x_capek.jpg — na 1 str., např. https://praha10.cz/zivot-v-praze-10/aktualne/kalendar-akci/archiv/
- **4xx** (internal, 404) https://praha10.cz/wp-content/uploads/2026/03/zivot-v-praze-10/zivotni-prostredi/akce-a-projekty/bez-odpadu.jpg — na 1 str., např. https://praha10.cz/zivot-v-praze-10/zivotni-prostredi/akce-a-projekty/bez-odpadu/
- **4xx** (internal, 404) https://praha10.cz/zivot-v-praze-10/kultura-a-sport/rozvoj-a-projekty/koncepce-rozvoje-kultury — na 1 str., např. https://praha10.cz/zivot-v-praze-10/kultura-a-sport/kulturni-instituce/kdeden/
- **4xx** (internal, 404) https://praha10.cz/zivot-v-praze-10/kultura-a-sport/rozvoj-a-projekty/koncepce-rozvoje-kultury/evaluace-koncepce-rozvoje-kultury — na 1 str., např. https://praha10.cz/zivot-v-praze-10/kultura-a-sport/sousede/akce-a-projekty/
- **4xx** (internal, 404) https://praha10.cz/zivot-v-praze-10/o-praze-10/foto-a-video/mista/virtualni-prohlidka-radnice-prahy-10 — na 1 str., např. https://praha10.cz/urad-mc/kontakty-a-uredni-hodiny/kontaktni-udaje/
- **dns_failure** (external, ConnectionError: HTTPConnectionPool(host='www.praha-mesto.cz) http://www.praha-mesto.cz/ — na 6 str., např. https://praha10.cz/vedeni-a-sprava-mc/finance/granty-a-dotace/archiv-dotaci/dotace-2016/
- **4xx** (external, 404) http://www.mvcr.cz/clanek/osobni-doklady-642319?q=Y2hudW09NQ%3d%3d — na 2 str., např. https://praha10.cz/zivotni-situace/vydani-pasu/
- **4xx** (external, 404) https://portalzp.praha.eu/jnp/cz/odpady/pro_obcany/novinky_a_pilotni_projekty/objednavkovy_odvoz_odpadu_do_sberneho_1.html — na 2 str., např. https://praha10.cz/zivot-v-praze-10/zivotni-prostredi/odpady-a-sber/velkoobjemove-kontejnery/
- **4xx** (external, 404) https://www.ptas.cz/aktuality/prazska-teplarenska-dokoncuje-nezbytnou-opravu-potrubi-v-pocernicke-ulici/ — na 2 str., např. https://praha10.cz/praha-10-svolala-koordinacni-schuzku-pred-odstavkou-tepla/
- **dns_failure** (external, ConnectionError: HTTPConnectionPool(host='(www.praha10.cz).') http://(www.praha10.cz)./ — na 1 str., např. https://praha10.cz/vedeni-a-sprava-mc/finance/granty-a-dotace/archiv-dotaci/granty-2010/vyhlaseni-grantu-hmp-socialni-sluzby/

Úplný seznam: `problems.csv`.
