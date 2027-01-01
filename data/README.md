# The data files

The dashboard reads `nigeria_election_data.py`. The CSV files hold the same
figures for anyone who wants to use them elsewhere, plus the 2015 and 2019
governorship results, which the dashboard does not show. The comments in
`nigeria_election_data.py` give the sources.

**Corrected on 1 January 2027.** Most numbers in the earlier CSV files were wrong.
If you downloaded them before this date, please replace them.

| File | What it holds |
| --- | --- |
| `presidential_results.csv` | Votes by state and party in 2015, 2019 and 2023. "Others" is every other party. |
| `gubernatorial_results.csv` | The winner and winning votes in each state for the 2015, 2019 and 2023 cycles. `election_year` can differ from `cycle`, because some states vote in other years. |
| `national_assembly.csv` | Senate and House seats by party, 2011 to 2023, as first declared or sworn in, before later court rulings. |
| `voter_turnout.csv` | National turnout from 2011 to 2023 (area "Nigeria"), then registered voters and valid votes by state in 2023. |

Things to know:

- In 2023 the published APC votes by state add up to 10,929 more than the national
  total INEC declared (0.12%), and "Others" to 4,858 more. For national figures,
  use the "Nigeria" rows and INEC's totals, not the sum of the states.
- `turnout_pct` counts every vote cast. By state, only valid votes were available,
  so compare states with `valid_votes_pct_of_registered`.
- The 2015 and 2019 governorship results were added on 1 January 2027. They come from
  Wikipedia's page for each state's election and from news reports of INEC's
  declarations, with each figure checked in two places. Where reports differed, the
  figure is the one given in reports of the final declaration.
- Governorship winners are the final ones. In the 2019 cycle the Supreme Court
  replaced the first winner in Bayelsa, Imo and Zamfara. The `note` column gives
  the first result.
- The earlier files also had runner-up votes, Assembly seats by zone,
  accredited voters by state, and urban, youth and women voters. They gave no
  source, and many were clearly wrong, so they have been left out until they can
  be checked.
