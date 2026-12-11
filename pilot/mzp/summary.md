# Kontrola odkazů – https://mzp.gov.cz/

Adresa v SOVM: http://www.mzp.cz/; procházen web **https://mzp.gov.cz/** (přesměrování z www.mzp.cz).

- HTML stránek prohledáno: **1000** (staženo 1028), limit 1000 – **limit dosažen**, část webu zůstala neprohledána
- Unikátních odkazů ověřeno: **7466** (interní 6362, externí 1104)
- Doba: procházení 42.1 min, ověření odkazů 181.8 min
- Šetrnost: max. 1 požadavek za 2 s na server (společně pro všechny kontrolované weby), robots.txt, User-Agent `statne-weby-linkcheck/1.0 (+https://github.com/gstaron/statne-weby)`

| Kategorie | Závažnost | Interní | Externí |
|---|---|---:|---:|
| dead_domain_unregistered | critical | 0 | 1 |
| 5xx | high | 0 | 9 |
| 4xx | high | 20 | 30 |
| dns_failure | high | 0 | 22 |
| connection_refused | high | 0 | 1 |
| redirect_loop | high | 0 | 6 |
| timeout | medium | 0 | 3 |
| connection_error | medium | 0 | 1 |
| soft404_redirect_to_homepage | medium | 1 | 11 |
| tls_incomplete_chain | low | 0 | 2 |
| unverified_blocked | unverified | 28 | 57 |
| blocked | unverified | 0 | 46 |
| redirect_other_domain | info | 0 | 184 |
| redirect_same_domain | info | 89 | 77 |
| redirect_legacy_domain | info | 11 | 0 |
| redirect_http_to_https | info | 0 | 34 |

## Nejdůležitější nálezy

- **dead_domain_unregistered** (external, ConnectionError: HTTPConnectionPool(host='konferencejes.cz',) http://konferencejes.cz/ — na 1 str., např. https://mzp.gov.cz/cz/agenda/jednotne-environmentalni-stanovisko/konference-o-jes
- **4xx** (internal, 404) https://www.mzp.cz/C1257458002F0DC7/cz/uzavrene_nakladani_gmo/$FILE/oeres-havarijni_plan_uzavrene_nakladani-20170101.doc — na 6 str., např. https://mzp.gov.cz/cz/pro-media-a-verejnost/katalog-sluzeb/pravidelna-aktualizace-havarijniho-planu-pro-klinicke-hodnoceni-na-ministerstvo-zivotniho-prostredi-s7653
- **4xx** (internal, 404) https://www.mzp.cz/cz/uzavrene_nakladani_gmo — na 4 str., např. https://mzp.gov.cz/cz/pro-media-a-verejnost/katalog-sluzeb/pravidelna-aktualizace-havarijniho-planu-pro-klinicke-hodnoceni-na-hasicsky-zachranny-sbor-s7749
- **4xx** (internal, 404) https://www.mzp.cz/C1257458002F0DC7/cz/uvadeni_gmo_do_zivotniho_prostredi/$FILE/oeres-havarijni_plan_ZP-20170101.doc — na 3 str., např. https://mzp.gov.cz/cz/pro-media-a-verejnost/katalog-sluzeb/zmeny-v-havarijnim-planu-pri-klinickem-hodnoceni-na-hasicsky-zachranny-sbor-s7777
- **4xx** (internal, 404) https://mzp.gov.cz/cz/zahranicni-vztahy/mezinarodni-smlouvy-v-oblasti-zivotniho-prostredi/(pavel.zamyslicky@mzp.gov.cz — na 2 str., např. https://mzp.gov.cz/cz/zahranicni-vztahy/mezinarodni-smlouvy-v-oblasti-zivotniho-prostredi/ramcova-umluva-osn-o-zmene
- **4xx** (internal, 404) https://mzp.gov.cz/node/13142 — na 2 str., např. https://mzp.gov.cz/cz/zahranicni-vztahy
- **4xx** (internal, 404) https://mzp.gov.cz/node/13143 — na 2 str., např. https://mzp.gov.cz/cz/agenda/ochrana-ovzdusi/f-plyny-latky-poskozujici-ozonovou-vrstvu/narodni-a-mezinarodni-legislativa
- **4xx** (internal, 404) http://www.mzp.cz/Biosafety/index.htm — na 1 str., např. https://mzp.gov.cz/cz/agenda/rizika-pro-zivotni-prostredi/geneticky-modifikovane-organismy-gmo/legislativa/mezinarodni-smlouvy
- **4xx** (internal, 404) http://www.mzp.cz/web/edice.nsf/e75c7074f3a42826c1256b0100778c9a/dba88a1853084c8fc1257fd200613a3c?OpenDocument — na 1 str., např. https://mzp.gov.cz/cz/agenda/rizika-pro-zivotni-prostredi/chemicke-latky/metodika-pro-zajisteni-efektivni-kontroly-povinnosti-vyplyvajicich-z-narizeni-reach-a-clp
- **4xx** (internal, 404) https://mzp.gov.cz/cz/zahranicni-vztahy/mezinarodni-smlouvy-v-oblasti-zivotniho-prostredi/(julia.tobikova@mzp.gov.cz — na 1 str., např. https://mzp.gov.cz/cz/zahranicni-vztahy/mezinarodni-smlouvy-v-oblasti-zivotniho-prostredi/umluva-rady-evropy-o-krajine
- **4xx** (internal, 404) https://mzp.gov.cz/cz/zahranicni-vztahy/mezinarodni-smlouvy-v-oblasti-zivotniho-prostredi/(libuse.vlasakova@mzp.gov.cz — na 1 str., např. https://mzp.gov.cz/cz/zahranicni-vztahy/mezinarodni-smlouvy-v-oblasti-zivotniho-prostredi/ramsarska-umluva-o-mokradech
- **4xx** (internal, 404) https://mzp.gov.cz/cz/zahranicni-vztahy/mezinarodni-smlouvy-v-oblasti-zivotniho-prostredi/(premysl.stepanek@mzp.gov.cz — na 1 str., např. https://mzp.gov.cz/cz/zahranicni-vztahy/mezinarodni-smlouvy-v-oblasti-zivotniho-prostredi/umluva-osn-o-boji-proti
- **4xx** (internal, 404) https://mzp.gov.cz/media/12307 — na 1 str., např. https://mzp.gov.cz/cz/agenda/priroda-a-krajina/svetelne-znecisteni/dotace
- **4xx** (internal, 404) https://mzp.gov.cz/media/12309 — na 1 str., např. https://mzp.gov.cz/cz/agenda/priroda-a-krajina/svetelne-znecisteni/dotace
- **4xx** (internal, 404) https://mzp.gov.cz/node/12974 — na 1 str., např. https://mzp.gov.cz/cz/agenda/voda/ochrana-pred-povodnemi/systematicka-prevence
- **4xx** (internal, 404) https://mzp.gov.cz/node/13315 — na 1 str., např. https://mzp.gov.cz/cz/agenda/rizika-pro-zivotni-prostredi
- **4xx** (internal, 404) https://www.mzp.cz/cz/turow — na 1 str., např. https://mzp.gov.cz/cz/pro-media-a-verejnost/aktuality/archiv-tiskovych-zprav/podzemni-bariera-v-dole-turow-funguje
- **4xx** (internal, 404) https://www.mzp.cz/cz/uvadeni_gmo_do_zivotniho_prostredi — na 1 str., např. https://mzp.gov.cz/cz/pro-media-a-verejnost/katalog-sluzeb/zmeny-v-havarijnim-planu-pri-uvadeni-do-zivotniho-prostredi-na-hasicsky-zachranny-sbor-s7882
- **4xx** (internal, 404) https://www.mzp.cz/www/eok.nsf — na 1 str., např. https://mzp.gov.cz/cz/pro-media-a-verejnost/poskytovani-informaci/kontaktni-centrum-proti-korupci
- **4xx** (internal, 404) https://www.mzp.cz/www/platnalegislativa.nsf/$$OpenDominoDocument.xsp?documentId=A3D14211EBFE21E4C1257ED500448E7C&action=openDocument — na 1 str., např. https://mzp.gov.cz/cz/agenda/rizika-pro-zivotni-prostredi/prevence-zavaznych-havarii/hlaseni-a-konecna-zprava-o-vzniku-a-dopadech-zavazne-havarie
- **4xx** (internal, 404) https://www.mzp.cz/www/platnalegislativa.nsf/$$OpenDominoDocument.xsp?documentId=FCC0F3EDC2C4CB73C1257ED5004541BA&action=openDocument — na 1 str., např. https://mzp.gov.cz/cz/agenda/rizika-pro-zivotni-prostredi/prevence-zavaznych-havarii/hlaseni-a-konecna-zprava-o-vzniku-a-dopadech-zavazne-havarie
- **4xx** (external, 404) https://apps.mzp.cz/www/platnalegislativa.nsf/ — na 11 str., např. https://mzp.gov.cz/cz/agenda/ochrana-ovzdusi/zdroje-znecistovani-ovzdusi/prumysl-a-energetika
- **dns_failure** (external, ConnectionError: HTTPConnectionPool(host='zzjbr3p', port=80)) http://zzjbr3p/ — na 2 str., např. https://mzp.gov.cz/cz/pro-media-a-verejnost/katalog-sluzeb/pravidelna-aktualizace-havarijniho-planu-pro-klinicke-hodnoceni-na-krajsky-urad-s7768
- **5xx** (external, 502) https://rens.geology.cz/ — na 2 str., např. https://mzp.gov.cz/cz/agenda/priroda-a-krajina/geologie/sesuvy-a-riceni-skal
- **4xx** (external, 404) https://vlada.gov.cz/cz/urad-vlady/uredni_deska/verejna-vyhlaska-oznameni-o-vydani-zmeny-c--2-uzemniho-rozvojoveho-planu-a-souvisejicich-uzemnich-opatreni-228292/ — na 2 str., např. https://mzp.gov.cz/cz/agenda/akceleracni-oblasti
- **4xx** (external, 404) https://www.kr-stredocesky.cz/web/14432/85 — na 2 str., např. https://mzp.gov.cz/cz/pro-media-a-verejnost/katalog-sluzeb/pravidelna-aktualizace-havarijniho-planu-pro-klinicke-hodnoceni-na-krajsky-urad-s7768
- **connection_refused** (external, ConnectionError: HTTPSConnectionPool(host='www.uhul.cz', por) https://www.uhul.cz/portfolio/karpatska-umluva/ — na 2 str., např. https://mzp.gov.cz/cz/agenda/priroda-a-krajina/mezinarodni-umluvy-v-ochrane-prirody/karpatska-umluva
- **4xx** (external, 404) http://ec.europa.eu/environment/index_en.htm — na 1 str., např. https://mzp.gov.cz/cz/zahranicni-vztahy/evropska-unie/evropska-komise
- **4xx** (external, 404) http://ec.europa.eu/environment/waste/shipments/links.htm — na 1 str., např. https://mzp.gov.cz/cz/agenda/odpadove-hospodarstvi-a-cirkularni-ekonomika/odpady/preshranicni-preprava-odpadu
- **4xx** (external, 404) http://szu.cz/tema/zivotni-prostredi/ovzdusi-a-zdravi — na 1 str., např. https://mzp.gov.cz/cz/agenda/ochrana-ovzdusi/kvalita-ovzdusi

Úplný seznam: `problems.csv`.
