# Provenance

UNESCO Institute for Statistics (UIS) data API responses, retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. Data version 20261207-ffe9f8e4, "November 2026 Data Release". api.uis.unesco.org and databrowser.uis.unesco.org have no robots.txt (404). Files are gzipped; the hash is of the file as stored. `python3 scripts/build.py --archive` rebuilds `data/` from them.

## Licence

- API documentation, https://api.uis.unesco.org/api/public/documentation/ (text in https://api.uis.unesco.org/api/public/openapi/schema.json): "The data is licensed under the Creative Commons Attribution-ShareAlike 4.0 International license." `scripts/build.py` stops if this wording changes.
- UIS Data Browser terms, https://databrowser.uis.unesco.org/terms-and-conditions: "The work of the UIS is licensed under the Creative Commons Attribution-ShareAlike 4.0 International license." and "In using UIS data you must give appropriate credit to the UIS using the following format: Source: (If appropriate "Adapted from") UNESCO Institute for Statistics (UIS), complete URL, date of extraction."
- UNESCO's general terms, https://www.unesco.org/en/terms-use, restrict bulk extraction and commercial use, but say that "Nothing in these Terms restricts rights expressly granted by a Creative Commons license", and that an applicable licence prevails. The UIS licence above covers this data.

## Flags and changes

- UIS sends "NA" (not applicable) as 0; those are left out. "NIL" means zero and is kept as 0 in the country file. In the origin file zeros are dropped.
- 15 country-years are left out because they can't be right: home students counted as international, or a share of 100% or more; UIS's figures are in `data/left-out.csv`. The rule: people from the host country are a quarter or more of its listed origins, or the share is 100% or more.
- For about 30 country-years (mostly Aruba and Brunei) the share UIS publishes differs from its number divided by its enrolment. Both are kept as published.
- Which calendar year UIS gives a school year that spans two is not stated in the API; the later one is our reading. It fits the United Kingdom, whose fall in 2023/24 appears as 2024.

| File | URL (after https://api.uis.unesco.org/api/public/) | sha256 |
|---|---|---|
| api-documentation.json.gz | openapi/schema.json | f70bf77ad6733be1ee73a30872252ed61f4349a0728d9d8b38dab336caa8dccd |
| indicators.json.gz | definitions/indicators | 1a3edaeb75ec38a981947706526853e01fd2ca49837f779306911720c691f279 |
| geounits.json.gz | definitions/geounits | e3e2bc181444185f9692ff4408af66ab8e33f7653152b39cf9916d89dbcd3a3b |
| inbound-share.json.gz | data/indicators?indicator=MSEP.5T8&start=1998 | 954eee2f228ac40c9c2074770f8d1ab44c280be5f106ee3b04222a0646d0ffe4 |
| inbound-students.json.gz | data/indicators?indicator=26637&start=1998 | 2be86076fb79bf014cc7b821b0b17229c9a7809f15aa6cd141c67c79cd8fa7f7 |
| tertiary-enrolment.json.gz | data/indicators?indicator=25053&start=1998 | 8a644f3bcb12156b4290175da4a7e6b9c421759e1abd06b7c0d0d6d648bea719 |
| outbound-students.json.gz | data/indicators?indicator=OE.5T8.40510&start=1998 | 5772c3ceb549157ebfd93870547fbbb85e1fd933d7e1a95397f01b44d65c51d6 |
| students-by-origin-1.json.gz | data/indicators, batch 1 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | 08d32aa01fb359f7b87a9bd8b53b6e04e04ca228688d7d2882a30f780659553e |
| students-by-origin-2.json.gz | data/indicators, batch 2 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | a6b5aba0e4a476487722c965204e2161d347d9ab075f7760a7290cf90dc609c9 |
| students-by-origin-3.json.gz | data/indicators, batch 3 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | 0b22f159d4199325a76a423640120e92251b35a4d5851d66844eef2f0344de22 |
| students-by-origin-4.json.gz | data/indicators, batch 4 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | dcdb806d1a56d65db4fa58e6d479940112dd7f57953c9a3382d66c389591d4fa |
| students-by-origin-5.json.gz | data/indicators, batch 5 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | b4e9a1715e2b45d02b44007cbc27387d87d9fd08cba248fdf92b4e6b13b63c6d |
| students-by-origin-6.json.gz | data/indicators, batch 6 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | 073d4bbb06f2f7855e29cb977516fc2f596d977d397d9a37dc4eab30f9ac2cdb |
| students-by-origin-7.json.gz | data/indicators, batch 7 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | 3a4b9a8f5d67fd3a2791cd911d35cc1fab173e873ad4d70298f21e57010a4bdf |
| students-by-origin-8.json.gz | data/indicators, batch 8 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | f1c4c39907b138114e1782865b7e2172f65b3ac04c73680c6b2fb933aedc734b |
| students-by-origin-9.json.gz | data/indicators, batch 9 of 25 "Students from ..., both sexes" codes, &geoUnitType=NATIONAL&start=1998 (codes listed in the file) | 65957e65d4ddaebd1281ee9cbb91ac649b4b3eb52a002b91b74067a864b96566 |
