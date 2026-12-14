# Methodology — pilot v0.1

Status: preliminary, AI-assisted analysis; not peer reviewed. Independent source re-verification and researcher review remain outstanding.

## Sampling
Convenience sample of 27 preliminary rounds, 1,397 debates, and 5,588 team-round observations. Four positions per complete debate, with 3, 2, 1 and 0 points awarded by rank. The neutral arithmetic benchmark is 1.5 points per position.

Sources used in the existing dataset:
- [Panama WUDC 2025](https://wudc2025.calicotab.com/open/motions/statistics/) — 9 rounds, 474 debates.
- [Sofia WUDC 2026](https://wudc2026.calicotab.com/open/motions/statistics/) — 9 rounds, 727 debates.
- [LSE Schools 2026](https://lseschools2026.calicotab.com/lseschools2026/motions/statistics/) — 4 rounds, 126 debates.
- [SDO 2025](https://sdo2025.calicotab.com/_/motions/statistics/) — 5 rounds, 70 debates.

## Analysis
Sum points by position across complete debates; divide by the number of debates. Bench means average the two constituent positions. The separate Panama ballot dataset is not counted a second time.

The local analysis script checks six points per debate and cross-checks Panama round totals against its room-level dataset, if supplied. It also supports exploratory OLS with team and debate fixed effects and two-way clustered standard errors. Adjusted estimates are not yet published on the dashboard.

## Limitations
Two WUDCs account for about 86% of debates. Position assignment, motion variation, time-varying team strength and tournament selection can confound the estimates. The sample does not represent the entire global circuit; no causal claim is justified. Swing teams are retained. No speaker-score or adjudicator adjustment is available. Underlying datasets are withheld pending permission review; reproducing the complete analysis requires obtaining the inputs independently. Links identify the recorded sources, not independently verified live pages.

## Next steps
Verify sources, define the sampling frame, expand tournament coverage, run robustness checks and obtain review before depositing a working paper or claiming a formal publication.

## Expansion v0.2 — December 14, 2026

The expanded descriptive sample covers 8 tournaments, 47 preliminary rounds, 1,631 debates and 6,524 team-round observations. The original pilot above is retained for provenance. Four new tournament sources are recorded in [aggregate_expansion_v02.csv](aggregate_expansion_v02.csv). Integer totals are uniquely reconstructed from published two-decimal means and debate counts and checked against six points per debate. Independent ballot-level cross-checks remain pending. Pooled means (OG, OO, CG, CO): 1.562, 1.687, 1.334, 1.416. The original adjusted model is unchanged.
