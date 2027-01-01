# The data files

The dashboard reads `nigeria_election_data.py`. The CSV files hold the same
figures for anyone who wants to use them elsewhere. The comments in
`nigeria_election_data.py` give the sources.

**Corrected on 1 January 2027.** Most numbers in the earlier CSV files were wrong.
If you downloaded them before this date, please replace them.

| File | What it holds |
| --- | --- |
| `presidential_results.csv` | Votes by state and party in 2015, 2019 and 2023. "Others" is every other party. |
| `gubernatorial_results.csv` | The winner and winning votes in each state for the 2023 cycle. `election_year` runs from 2021 to 2024, because some states vote in other years. |
| `national_assembly.csv` | Senate and House seats by party, 2011 to 2023, as first declared or sworn in, before later court rulings. |
| `voter_turnout.csv` | National turnout from 2011 to 2023 (area "Nigeria"), then registered voters and valid votes by state in 2023. |

Things to know:

- In 2023 the published APC votes by state add up to 10,929 more than the national
  total INEC declared (0.12%), and "Others" to 4,858 more. For national figures,
  use the "Nigeria" rows and INEC's totals, not the sum of the states.
- `turnout_pct` counts every vote cast. By state, only valid votes were available,
  so compare states with `valid_votes_pct_of_registered`.
- The earlier files also had runner-up votes, governorship results for 2015 and 2019,
  Assembly seats by zone, accredited voters by state, and urban, youth and women
  voters. They gave no source, and many were clearly wrong, so they have been
  left out until they can be checked.
