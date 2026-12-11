# Pilot – kontrola odkazů na P1 webech

Celková doba běhu: 423 min; požadavků celkem 112707 na 3222 serverů; zásahů do společné cache externích URL 188.

| web | HTML stránek | limit | odkazů | critical | high | medium | unverified | crawl min | kontrola min |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| https://vlada.gov.cz/ | 1000 | ano | 7384 | 6 | 116 | 37 | 36 | 41.9 | 378.0 |
| https://mf.gov.cz/ | 1000 | ano | 8992 | 0 | 119 | 6 | 51 | 37.1 | 203.8 |
| https://mpsv.gov.cz/ | 1000 | ano | 7735 | 2 | 142 | 19 | 11 | 41.3 | 200.3 |
| https://mzp.gov.cz/ | 1000 | ano | 7466 | 1 | 88 | 16 | 131 | 42.1 | 181.8 |
| https://praha.eu/ | 1000 | ano | 20013 | 0 | 1011 | 90 | 183 | 43.3 | 272.5 |
| https://www.praha6.cz/ | 1 | ne | 0 | 0 | 0 | 0 | 0 | 0.1 | 0.0 |
| https://praha10.cz/ | 1000 | ano | 10354 | 2 | 100 | 13 | 1 | 46.0 | 301.9 |
| https://www.kraj-lbc.cz/ | 1000 | ano | 11996 | 3 | 137 | 122 | 7 | 57.0 | 309.2 |
| https://csu.gov.cz/ | 1000 | ano | 12550 | 0 | 34 | 4 | 30 | 33.7 | 238.5 |

## Blokování (429 / série 403 / Retry-After)

- mzp.gov.cz: jen pauza, událostí 1: 403
- employment-social-affairs.ec.europa.eu: jen pauza, událostí 4: 429, 429, 429, 429
- commission.europa.eu: **zablokováno**, událostí 13: 429, 429, 429, 429, 429, 429, blok, 429, blok, 429
- economy-finance.ec.europa.eu: jen pauza, událostí 7: 429, 429, 429, 429, 429, 429, 429
- unece.org: **zablokováno**, událostí 3: 403, 403, blok
- www.europarl.europa.eu: **zablokováno**, událostí 3: 403, 403, blok
- environment.ec.europa.eu: jen pauza, událostí 3: 429, 429, 429
- energy.ec.europa.eu: jen pauza, událostí 1: 429
- www.consilium.europa.eu: **zablokováno**, událostí 7: 403, 403, 403, 403, blok, blok, blok
- reforms-investments.ec.europa.eu: jen pauza, událostí 1: 429
- climate.ec.europa.eu: **zablokováno**, událostí 7: 429, 429, 429, 429, 429, 429, blok
- valtioneuvosto.fi: jen pauza, událostí 2: 429, 429
- www.oecd.org: **zablokováno**, událostí 4: 403, 403, 403, blok
- nen.nipez.cz: jen pauza, událostí 7: 503, 503, 503, 503, 503, 503, 503
- taxation-customs.ec.europa.eu: jen pauza, událostí 5: 429, 429, 429, 429, 429
- food.ec.europa.eu: jen pauza, událostí 1: 429
- pruvodce-porodnicemi.aperio.cz: **zablokováno**, událostí 4: 503, 503, 503, blok
- www.eesc.europa.eu: jen pauza, událostí 1: 429
- www.coe.int: jen pauza, událostí 1: 403
- www.irozhlas.cz: **zablokováno**, událostí 3: 403, 403, blok
- www.hrad.cz: jen pauza, událostí 2: 403, 403
- www.eurofound.europa.eu: jen pauza, událostí 1: 429
- selection.eu-careers.europa.eu: jen pauza, událostí 1: 429
- joint-research-centre.ec.europa.eu: jen pauza, událostí 1: 429
- knowledge-for-policy.ec.europa.eu: jen pauza, událostí 1: 429
- echa.europa.eu: jen pauza, událostí 1: 403
- finance.ec.europa.eu: jen pauza, událostí 3: 429, 429, 429
- www.esma.europa.eu: jen pauza, událostí 2: 429, 429
- academic.oup.com: jen pauza, událostí 1: 403
- onlinelibrary.wiley.com: **zablokováno**, událostí 3: 403, 403, blok
- besjournals.onlinelibrary.wiley.com: jen pauza, událostí 1: 403
- www.efsa.europa.eu: **zablokováno**, událostí 4: 429, 429, 429, blok
- www.eiopa.europa.eu: jen pauza, událostí 3: 429, 429, 429
- www.bloomberg.com: jen pauza, událostí 2: 403, 403
- transport.ec.europa.eu: jen pauza, událostí 1: 429
- my.matterport.com: **zablokováno**, událostí 3: 403, 403, blok
- www.science.org: **zablokováno**, událostí 3: 403, 403, blok
- www.sciencedirect.com: **zablokováno**, událostí 3: 403, 403, blok
- www.researchgate.net: jen pauza, událostí 1: 403
- www.pnas.org: jen pauza, událostí 1: 403
- www.iqair.com: **zablokováno**, událostí 4: 429, 429, 429, blok
- www.ciwf.cz: **zablokováno**, událostí 4: 429, 429, 429, blok
- www.eurac.edu: jen pauza, událostí 1: 429
- krajinanaruby.beleco.cz: jen pauza, událostí 1: 503

## Nejvíce požadavků na server

- praha10.cz: 10385
- www.kraj-lbc.cz: 10210
- praha.eu: 9368
- csu.gov.cz: 8166
- vlada.gov.cz: 7120
- mf.gov.cz: 7094
- mpsv.gov.cz: 6839
- www.facebook.com: 6789
- mzp.gov.cz: 6553
- ekolist.cz: 6426
- x.com: 5890
- twitter.com: 3801
- www.linkedin.com: 3225
- mapy.com: 1678
- uzr.praha.eu: 1536
- mapy.cz: 771
- e-sbirka.gov.cz: 607
- statistikaamy.csu.gov.cz: 583
- translate.google.com: 498
- data.csu.gov.cz: 385
- eur-lex.europa.eu: 385
- www.youtube.com: 297
- www.mfcr.cz: 262
- www.e-sbirka.cz: 260
- vimeo.com: 210
