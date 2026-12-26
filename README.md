Nearly a third of university and college students in Australia came from abroad in 2024: 580,000 of 1.8 million. Worldwide, 8 million people were studying outside their home country that year, four times as many as in 1998. These are UNESCO's figures, by host country and by country of origin.

## What stands out

- **Australia's share doubled in nine years**, from 15% in 2015 to 32% in 2024. The number of students from abroad doubled, while the number of home students fell by about a fifth.
- **Canada went from 2% in 1998 to 25% in 2024.** India sent 190,000 of its 480,000 international students, three times as many as China.
- **The United Kingdom slipped from its 2023 peak**, from 750,000 to 720,000 students. India passed China as its largest source in 2023.
- **India had 950,000 students abroad in 2024, nearly five times as many as in 2013.** China had 1.1 million, about the same as in 2020.
- **The United States hosts the most, 960,000 in 2023, but they are only 5% of its students.**

## Data

- `international-students-by-country.csv`: international students, all students and the share, by host country and year.
- `students-abroad-by-country.csv`: students studying abroad, by home country and year.
- `students-by-host-and-origin.csv`: how many students each host has from each country of origin, by year. Pairs with none, or not reported, are left out.
- `world-and-regions.csv`: UNESCO's totals for the world and UN regions.
- `left-out.csv`: 15 figures we removed from the first file, with the reason.

"Students" means everyone in tertiary education: universities, colleges and higher vocational courses.

## Caveats

- **Countries don't all count the same way.** UNESCO asks where students went to school before, but accepts residence or, as a last resort, citizenship. Where citizenship is used, people who grew up in the country can count as international. UNESCO doesn't say which countries do this, so treat very high shares, such as the United Arab Emirates' 70%, with care.
- **For Hong Kong and Macao, "abroad" mostly means mainland China**: more than nine in ten of their international students.
- **Sudden jumps can be a change in counting.** Canada's number rises by a third in 2007 alone.
- **There are many gaps.** About 100 countries report a share in a typical recent year. Australia has no share before 2015, and the United States has no number for 2019, 2022 or 2024. Taiwan is not covered.
- **Students abroad are counted from what host countries report**, and most of those totals, India's included, are UNESCO estimates. Figures for 2025 are incomplete.
- **Some figures were plainly wrong.** The Maldives lists nearly all its own students as international. We left out its shares since 2019 and eight similar cases.
- Origins don't always add up to a country's total. A few countries report fractions of students, which we rounded.

## Source and licence

[UNESCO Institute for Statistics data API](https://api.uis.unesco.org/api/public/documentation/), licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) ([terms](https://databrowser.uis.unesco.org/terms-and-conditions)). This dataset carries the same licence, so share adaptations under it too. We shortened some country names, rounded, and removed the figures in `left-out.csv`.

Credit: Adapted from UNESCO Institute for Statistics (UIS), https://databrowser.uis.unesco.org, extracted 26 December 2026.

## Upkeep

Updated monthly: a job checks the UNESCO API, which gets new education figures a few times a year. Figures quoted here are from UNESCO's November 2026 release.
