"""Run with python analyse.py /path/to/local/data.
Inputs: round_totals.csv and optionally ballots_private.csv.
Dependencies: pandas, numpy; statsmodels for optional adjusted analysis.
Raw inputs are not redistributed with this repository.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
r = pd.read_csv(p / "round_totals.csv")
pos = ["OG", "OO", "CG", "CO"]
cols = [x.lower() + "_points" for x in pos]
assert not r.duplicated(["tournament", "preliminary_round"]).any()
assert (r.debates > 0).all()
assert (r[cols].sum(axis=1) == 6 * r.debates).all()
s = r.groupby("tournament")[["debates"] + cols].sum()
print(s)
print(s[cols].div(s.debates, axis=0))
print("Pooled means:", r[cols].sum() / r.debates.sum())

if (p / "ballots_private.csv").exists():
    b = pd.read_csv(p / "ballots_private.csv")
    for _, g in b.groupby(["round", "debate_id"]):
        assert len(g) == 4 and set(g.position) == set(pos)
        assert set(g.place) == {1, 2, 3, 4}
        assert (g.bp_points == 4 - g.place).all()
        assert g.team_id.nunique() == 4
    w = b.pivot(index=["round", "debate_id"], columns="position", values="bp_points")
    expected = r[r.tournament == "Panama_WUDC_2025"].sort_values("preliminary_round")[cols]
    assert np.array_equal(w.groupby(level=0).sum()[pos].to_numpy(), expected.to_numpy())
    print(pd.crosstab(b.position, b.place))
    import statsmodels.formula.api as smf
    from statsmodels.stats.sandwich_covariance import cov_cluster_2groups
    b["room_key"] = b["round"].astype(str) + "-" + b.debate_id.astype(str)
    model = smf.ols('bp_points ~ C(position, Treatment(reference="CG")) + C(team_id) + C(room_key)', data=b).fit()
    cov = cov_cluster_2groups(model, pd.factorize(b.team_id)[0], pd.factorize(b.room_key)[0])[0]
    for i, name in enumerate(model.params.index):
        if name.startswith("C(position"):
            print(name, model.params.iloc[i], np.sqrt(cov[i, i]))
