"""
Q5 analysis: can the Airbnb story be reframed as one about social mobility or housing opportunity?

Sections (each answers one step of the Q5 argument):
  S1  Who benefits?            Shares of hosts / listings / revenue / nights by host type; Gini; OLS revenue premium.
  S2  How do ordinary hosts benefit?  Room lets vs whole-home lets; compliance with 90 nights; logit on distance;
                                 LSOA OLS: is home-sharing a larger share of activity in more deprived areas?  [needs IoD2025, TS054, LSOA]
  S3  How large is the benefit?     Ordinary hosts' annual income against London's average rent; OLS on distance (+ deprivation).
  S4  Housing opportunity?          Where would the potential homes (strict-group listings >90 nights) be, relative to need?
                                 [Spearman with temporary accommodation needs ta_by_borough.csv; LSOA private-rent OLS needs TS054]

Host types are defined by portfolio size and room type ONLY (not by occupancy), so that income and nights are
outcomes rather than part of the definition:
  Room sharer        all listings are rooms, and no more than 2 of them
  Single home        exactly one listing, an entire home
  Small portfolio    2-4 listings (not a room sharer)
  Large operator     5+ listings
"Ordinary hosts" = Room sharers + Single-home hosts.

Run in the course container (sds2026). Uses statsmodels / geopandas / libpysal / esda where available.
Outputs go to q5_outputs/ (CSV tables, PNG figures, results.json).
"""
import os, json, math
import numpy as np
import pandas as pd

# ---------------------------------------------------------------- configuration
CFG = {
    "listings": os.environ.get("Q5_LISTINGS", "20260917-London-listings.csv.gz"),
    "listings_url": "https://orca.casa.ucl.ac.uk/~jreades/data/20260917-London-listings.csv.gz",
    "dwellings": os.environ.get("Q5_DWELLINGS", "Q1_entire_home_per_1000_dwellings.csv"),   # Q1 output
    # Optional external data for the LSOA models (download links in the README section of the report notes)
    "iod": os.environ.get("Q5_IOD", "data/IoD2025_File7.csv"),                 # English Indices of Deprivation 2025, File 7 (LSOA 2021)
    "ts054": os.environ.get("Q5_TS054", "data/census2021-ts054-lsoa.csv"),     # Census 2021 TS054 Tenure, LSOA 2021 (Nomis bulk CSV)
    "lsoa": os.environ.get("Q5_LSOA", "data/LSOA_2021_London.gpkg"),           # LSOA 2021 boundaries (London subset is fine)
    "ta": os.environ.get("Q5_TA", "data/ta_by_borough.csv"),                   # columns: Authority, households_in_ta (MHCLG TA1 table)
    "rent_month": 2350,   # ONS PIPR: average monthly private rent in London, October 2026 (published Nov 2026)
    "centre": (51.5073, -0.12755),   # Charing Cross
    "out": "q5_outputs",
}
os.makedirs(CFG["out"], exist_ok=True)
RES = {}   # every number quoted in the text is stored here and written to results.json

# ---------------------------------------------------------------- regression helpers
try:
    import statsmodels.api as sm
    HAVE_SM = True
except ImportError:
    HAVE_SM = False


def ols(y, X):
    """OLS with HC3 robust standard errors. Returns a coefficient table and R-squared."""
    X = X.astype(float); y = y.astype(float)
    if HAVE_SM:
        f = sm.OLS(y, X).fit(cov_type="HC3")
        return pd.DataFrame({"coef": f.params, "se": f.bse, "p": f.pvalues}), f.rsquared, int(f.nobs)
    from scipy import stats
    Xv, yv = X.values, y.values
    XtX_inv = np.linalg.inv(Xv.T @ Xv)
    b = XtX_inv @ Xv.T @ yv
    e = yv - Xv @ b
    h = np.einsum("ij,jk,ik->i", Xv, XtX_inv, Xv)
    meat = (Xv * (e / (1 - h))[:, None] ** 2).T @ Xv
    se = np.sqrt(np.diag(XtX_inv @ meat @ XtX_inv))
    p = 2 * (1 - stats.norm.cdf(np.abs(b / se)))
    r2 = 1 - (e @ e) / ((yv - yv.mean()) @ (yv - yv.mean()))
    return pd.DataFrame({"coef": b, "se": se, "p": p}, index=X.columns), r2, len(yv)


def logit(y, X):
    """Logit with robust (HC0) standard errors."""
    X = X.astype(float); y = y.astype(float)
    if HAVE_SM:
        f = sm.Logit(y, X).fit(disp=0, cov_type="HC0")
        return pd.DataFrame({"coef": f.params, "se": f.bse, "p": f.pvalues}), int(f.nobs)
    from scipy import stats
    Xv, yv = X.values, y.values
    b = np.zeros(Xv.shape[1])
    for _ in range(50):                       # Newton-Raphson
        p_hat = 1 / (1 + np.exp(-Xv @ b))
        W = p_hat * (1 - p_hat)
        step = np.linalg.solve((Xv * W[:, None]).T @ Xv, Xv.T @ (yv - p_hat))
        b += step
        if np.max(np.abs(step)) < 1e-10:
            break
    p_hat = 1 / (1 + np.exp(-Xv @ b))
    bread = np.linalg.inv((Xv * (p_hat * (1 - p_hat))[:, None]).T @ Xv)
    meat = (Xv * ((yv - p_hat) ** 2)[:, None]).T @ Xv
    se = np.sqrt(np.diag(bread @ meat @ bread))
    p = 2 * (1 - stats.norm.cdf(np.abs(b / se)))
    return pd.DataFrame({"coef": b, "se": se, "p": p}, index=X.columns), len(yv)


def design(df, numeric=(), categorical=(), refs=None):
    """Build a design matrix with a constant, numeric columns and dummy-coded categoricals (named reference levels)."""
    refs = refs or {}
    parts = [pd.Series(1.0, index=df.index, name="const")]
    parts += [df[c].astype(float) for c in numeric]
    for c in categorical:
        d = pd.get_dummies(df[c], prefix=c, dtype=float)
        ref = f"{c}_{refs.get(c, sorted(df[c].unique())[0])}"
        parts.append(d.drop(columns=[ref]))
    return pd.concat(parts, axis=1)


def km_to_centre(lat, lon):
    lat0, lon0 = map(math.radians, CFG["centre"])
    la, lo = np.radians(lat), np.radians(lon)
    a = np.sin((la - lat0) / 2) ** 2 + np.cos(lat0) * np.cos(la) * np.sin((lo - lon0) / 2) ** 2
    return 6371 * 2 * np.arcsin(np.sqrt(a))


# ---------------------------------------------------------------- data
src = CFG["listings"] if os.path.exists(CFG["listings"]) else CFG["listings_url"]
cols = ["id", "host_id", "room_type", "neighbourhood_cleansed", "latitude", "longitude", "accommodates",
        "minimum_nights", "availability_365", "estimated_occupancy_l365d", "estimated_revenue_l365d"]
df = pd.read_csv(src, usecols=cols, low_memory=False)
df["entire"] = df["room_type"].eq("Entire home/apt")
df["dist_km"] = km_to_centre(df["latitude"], df["longitude"])
df["nights"] = df["estimated_occupancy_l365d"]
df["rev"] = df["estimated_revenue_l365d"]           # missing where Inside Airbnb has no price
RES["listings"] = len(df)
RES["revenue_coverage_pct"] = round(df["rev"].notna().mean() * 100, 1)

# host types (portfolio size and room type only)
hs = df.groupby("host_id").agg(n=("id", "size"), n_entire=("entire", "sum"))
hs["rooms_only"] = hs["n_entire"].eq(0)
hs["type"] = np.select(
    [hs.rooms_only & (hs.n <= 2), (hs.n == 1) & ~hs.rooms_only, hs.n.between(2, 4), hs.n >= 5],
    ["Room sharer", "Single home", "Small portfolio (2-4)", "Large operator (5+)"], default="Small portfolio (2-4)")
ORDER = ["Room sharer", "Single home", "Small portfolio (2-4)", "Large operator (5+)"]
df["type"] = df["host_id"].map(hs["type"])
df["ordinary"] = df["type"].isin(ORDER[:2])

# Q2 strict / broad groups (entire homes only), used for the policy link and S4
ent = df[df.entire].copy()
eh = ent.groupby("host_id").agg(n=("id", "size"), o90=("nights", lambda s: (s > 90).sum()))
strict_ids = set(eh.index[(eh.n >= 2) & (eh.o90 >= 1)])
broad_ids = set(eh.index[(eh.n >= 2) | (eh.o90 >= 1)])

# ================================================================ S1  WHO BENEFITS?
host = df.groupby("host_id").agg(type=("type", "first"), listings=("id", "size"), nights=("nights", "sum"),
                                 rev=("rev", lambda s: s.sum(min_count=1)))
t1 = host.groupby("type").agg(hosts=("type", "size"), listings=("listings", "sum"),
                              revenue=("rev", "sum"), nights=("nights", "sum")).reindex(ORDER)
for c in ["hosts", "listings", "revenue", "nights"]:
    t1[f"{c}_share_pct"] = (t1[c] / t1[c].sum() * 100).round(1)
t1.to_csv(f"{CFG['out']}/S1_shares_by_host_type.csv")
RES["S1_shares"] = t1[[c for c in t1.columns if c.endswith("_pct")]].to_dict(orient="index")
ordh = t1.loc[ORDER[:2]].sum()
RES["S1_ordinary_hosts_share_pct"] = round(ordh.hosts / t1.hosts.sum() * 100, 1)
RES["S1_ordinary_revenue_share_pct"] = round(ordh.revenue / t1.revenue.sum() * 100, 1)
RES["S1_ordinary_nights_share_pct"] = round(ordh.nights / t1.nights.sum() * 100, 1)

hr = host["rev"].dropna().sort_values().values
n = len(hr)
RES["S1_gini_host_revenue"] = round(float((2 * np.arange(1, n + 1) - n - 1) @ hr / (n * hr.sum())), 3)
RES["S1_top1_share_pct"] = round(hr[-max(1, n // 100):].sum() / hr.sum() * 100, 1)
RES["S1_top10_share_pct"] = round(hr[-max(1, n // 10):].sum() / hr.sum() * 100, 1)

# OLS 1: listing revenue premium by host type, holding room type, size and borough fixed
m = df[df.rev > 0].copy()
X = design(m, numeric=["accommodates"], categorical=["type", "room_type", "neighbourhood_cleansed"],
           refs={"type": "Single home", "room_type": "Entire home/apt"})
tab, r2, nobs = ols(np.log(m["rev"]), X)
keep = [c for c in tab.index if c.startswith("type_")]
tab.loc[keep].assign(premium_pct=lambda d: (np.exp(d.coef) - 1) * 100).to_csv(f"{CFG['out']}/S1_ols_revenue_premium.csv")
RES["S1_ols_revenue"] = {k.replace("type_", ""): {"premium_pct": round((math.exp(tab.loc[k, "coef"]) - 1) * 100, 1),
                                                   "p": float(tab.loc[k, "p"])} for k in keep}
RES["S1_ols_revenue_n_r2"] = [nobs, round(r2, 3)]

# OLS 2: nights let by host type (all listings; nights are never missing)
X = design(df, numeric=["accommodates"], categorical=["type", "room_type", "neighbourhood_cleansed"],
           refs={"type": "Single home", "room_type": "Entire home/apt"})
tab, r2, nobs = ols(df["nights"], X)
RES["S1_ols_nights"] = {k.replace("type_", ""): {"extra_nights": round(tab.loc[k, "coef"], 1), "p": float(tab.loc[k, "p"])}
                        for k in tab.index if k.startswith("type_")}
RES["S1_ols_nights_n_r2"] = [nobs, round(r2, 3)]

# Figure: share of hosts vs share of revenue, by host type
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
fig, ax = plt.subplots(figsize=(6.4, 3.0))
yy = np.arange(len(ORDER))[::-1]
hgt = 0.34
for off, col, lab, colour in [(hgt / 2 + 0.02, "hosts_share_pct", "Share of host accounts", "#257de0"),
                              (-hgt / 2 - 0.02, "revenue_share_pct", "Share of estimated revenue", "#f47230")]:
    vals = t1[col].values
    ax.barh(yy + off, vals, height=hgt, color=colour, label=lab)
    for yv, v in zip(yy + off, vals):
        ax.text(v + 0.8, yv, f"{v:.0f}%", va="center", fontsize=8, color="#191919")
ax.set_yticks(yy, ["Room sharer\n(1-2 rooms)", "Single home", "Small portfolio\n(2-4 listings)", "Large operator\n(5+ listings)"])
ax.set_xlim(0, max(t1.hosts_share_pct.max(), t1.revenue_share_pct.max()) + 12)
ax.set_xlabel("% of London total", color="#666666")
ax.grid(axis="x", color="#e6e6e6", linewidth=0.6); ax.set_axisbelow(True)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#999999"); ax.spines["bottom"].set_color("#999999")
ax.legend(frameon=False, loc="upper right", fontsize=8)
ax.tick_params(axis="y", length=0)
ax.set_title("Host accounts and estimated Airbnb revenue by host type, London, Sep 2026", fontsize=9.5, loc="left")
fig.text(0.01, 0.005, f"Revenue = Inside Airbnb estimate (price × estimated nights); missing for "
         f"{100 - RES['revenue_coverage_pct']:.0f}% of listings with no price.", fontsize=7, color="#666666")
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(f"{CFG['out']}/Fig_Q5_1_hosts_vs_revenue.png", dpi=300)
plt.close(fig)

# ================================================================ S2  HOW DO ORDINARY HOSTS BENEFIT?
o = df[df.ordinary]
RES["S2_ordinary_listings"] = int(len(o))
RES["S2_room_share_of_ordinary_revenue_pct"] = round(o.loc[o.type == "Room sharer", "rev"].sum() / o.rev.sum() * 100, 1)
RES["S2_median_nights_room_sharer"] = float(o.loc[o.type == "Room sharer", "nights"].median())
RES["S2_median_nights_single_home"] = float(o.loc[o.type == "Single home", "nights"].median())
sh = o[o.type == "Single home"]
RES["S2_single_home_over90_pct"] = round((sh.nights > 90).mean() * 100, 1)
lg = df[(df.type == "Large operator (5+)") & df.entire]
RES["S2_large_entire_over90_pct"] = round((lg.nights > 90).mean() * 100, 1)
# policy link: how many ordinary hosts fall inside each definition
RES["S2_single_home_hosts_in_strict"] = int(len(set(sh.host_id) & strict_ids))
RES["S2_single_home_hosts_in_broad"] = int(len(set(sh.host_id) & broad_ids))
RES["S2_room_sharers_in_broad"] = int(len(set(o.loc[o.type == "Room sharer", "host_id"]) & broad_ids))

# Logit: is a listing more likely to belong to an ordinary host further from the centre?
X = design(df, numeric=["dist_km"])
tab, nobs = logit(df["ordinary"].astype(int), X)
b0, b1 = tab.loc["const", "coef"], tab.loc["dist_km", "coef"]
pr = lambda d: 1 / (1 + math.exp(-(b0 + b1 * d)))
RES["S2_logit_odds_ratio_per_km"] = round(math.exp(b1), 3)
RES["S2_logit_p"] = float(tab.loc["dist_km", "p"])
RES["S2_logit_prob_at_2km_10km_pct"] = [round(pr(2) * 100, 1), round(pr(10) * 100, 1)]
bands = pd.cut(df.dist_km, [0, 3, 6, 10, 15, 60], labels=["0-3 km", "3-6", "6-10", "10-15", "15+"])
pd.crosstab(bands, df.type, normalize="index").mul(100).round(1)[ORDER].to_csv(f"{CFG['out']}/S2_type_mix_by_distance.csv")

# LSOA model: share of activity from ordinary hosts vs income deprivation   [needs IoD2025, TS054, LSOA boundaries]
HAVE_LSOA = all(os.path.exists(CFG[k]) for k in ["iod", "ts054", "lsoa"])
if HAVE_LSOA:
    import geopandas as gpd

    def pick(cols, *must, exclude=()):
        hits = [c for c in cols if all(m.lower() in c.lower() for m in must) and not any(x.lower() in c.lower() for x in exclude)]
        if not hits:
            raise KeyError(f"No column containing {must} in {list(cols)[:12]}...")
        return min(hits, key=len)

    iod = pd.read_csv(CFG["iod"])
    iod = iod.rename(columns={pick(iod.columns, "LSOA code"): "lsoa",
                              pick(iod.columns, "Income Score"): "income_score"})[["lsoa", "income_score"]]
    ts = pd.read_csv(CFG["ts054"])
    code, tot = pick(ts.columns, "geography code"), pick(ts.columns, "Total", "households")
    prv = pick(ts.columns, "Private rented", exclude=("landlord", "letting", "other", "relative", "employer"))
    ts = pd.DataFrame({"lsoa": ts[code], "households": ts[tot], "private_rent_pct": ts[prv] / ts[tot] * 100})
    lsoa = gpd.read_file(CFG["lsoa"]).to_crs(27700)
    lsoa = lsoa.rename(columns={pick(lsoa.columns, "LSOA21CD"): "lsoa"})[["lsoa", "geometry"]]
    lsoa = lsoa.merge(iod, on="lsoa").merge(ts, on="lsoa")             # keeps LSOAs present in all three
    pts = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.longitude, df.latitude), crs=4326).to_crs(27700)
    j = gpd.sjoin(pts, lsoa[["lsoa", "geometry"]], predicate="within", how="inner")
    agg = j.groupby("lsoa").agg(listings=("id", "size"), ordinary=("ordinary", "sum"),
                                large=("type", lambda s: (s == "Large operator (5+)").sum()))
    L = lsoa.set_index("lsoa").join(agg, how="left").fillna({"listings": 0, "ordinary": 0, "large": 0})
    cen = L.geometry.centroid.to_crs(4326)
    L["dist_km"] = km_to_centre(cen.y.values, cen.x.values)
    L["income_pct"] = L["income_score"] * 100                         # % of residents income-deprived
    L["ordinary_share"] = L["ordinary"] / L["listings"] * 100
    L["large_per_1000hh"] = L["large"] / L["households"] * 1000
    s = L[L.listings >= 5].copy()                                     # enough listings for a share to mean something
    X = design(s, numeric=["income_pct", "private_rent_pct", "dist_km"])
    tab, r2, nobs = ols(s["ordinary_share"], X)
    tab.to_csv(f"{CFG['out']}/S2_ols_lsoa_ordinary_share.csv")
    RES["S2_lsoa_ols"] = {"income_pct": tab.loc["income_pct"].round(4).to_dict(),
                          "private_rent_pct": tab.loc["private_rent_pct"].round(4).to_dict(),
                          "dist_km": tab.loc["dist_km"].round(4).to_dict(), "n": nobs, "r2": round(r2, 3)}
    try:   # residual spatial autocorrelation
        from libpysal.weights import Queen
        from esda.moran import Moran
        resid = s["ordinary_share"] - X.values @ tab["coef"].values
        w = Queen.from_dataframe(s.reset_index(), use_index=False); w.transform = "r"
        mi = Moran(resid.values, w)
        RES["S2_lsoa_moran_resid"] = {"I": round(mi.I, 3), "p_sim": float(mi.p_sim)}
    except Exception as e:
        RES["S2_lsoa_moran_resid"] = f"not run: {type(e).__name__}"
    # S4 companion: are large operators denser where more households rent privately?
    X = design(L, numeric=["private_rent_pct", "income_pct", "dist_km"])
    tab, r2, nobs = ols(np.log1p(L["large_per_1000hh"]), X)
    tab.to_csv(f"{CFG['out']}/S4_ols_lsoa_large_density.csv")
    RES["S4_lsoa_ols_large"] = {"private_rent_pct": tab.loc["private_rent_pct"].round(4).to_dict(),
                                "income_pct": tab.loc["income_pct"].round(4).to_dict(), "n": nobs, "r2": round(r2, 3)}
    # Figure: ordinary-host share by income-deprivation decile
    s["decile"] = pd.qcut(s["income_pct"], 10, labels=range(1, 11))
    dec = s.groupby("decile", observed=True)["ordinary_share"].median()
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    ax.plot(dec.index.astype(int), dec.values, color="#257de0", linewidth=2, marker="o", markersize=5)
    ax.set_xticks(range(1, 11)); ax.set_xlabel("Income deprivation decile of LSOA (1 = least, 10 = most deprived)", color="#666666")
    ax.set_ylabel("Median % of listings\nfrom ordinary hosts", color="#666666")
    ax.grid(axis="y", color="#e6e6e6", linewidth=0.6)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    ax.set_title("Share of Airbnb listings from ordinary hosts by neighbourhood income deprivation", fontsize=9.5, loc="left")
    fig.tight_layout(); fig.savefig(f"{CFG['out']}/Fig_Q5_2_ordinary_share_by_deprivation.png", dpi=300); plt.close(fig)
else:
    RES["S2_lsoa_ols"] = "PENDING: add IoD2025 File 7, Census TS054 (LSOA) and LSOA 2021 boundaries"

# ================================================================ S3  HOW LARGE IS THE BENEFIT?
oh = o.groupby("host_id").agg(type=("type", "first"), rev=("rev", lambda s: s.sum(min_count=1)),
                              lat=("latitude", "first"), lon=("longitude", "first"))
all_ord = o.groupby("host_id").agg(nights=("nights", "sum"))
RES["S3_ordinary_hosts"] = int(len(all_ord))
RES["S3_pct_ordinary_hosts_with_any_stays"] = round((all_ord.nights > 0).mean() * 100, 1)
oh = oh[oh.rev > 0].copy()
rent_year = CFG["rent_month"] * 12
RES["S3_hosts_with_income"] = int(len(oh))
RES["S3_median_income"] = round(float(oh.rev.median()))
RES["S3_iqr_income"] = [round(float(oh.rev.quantile(.25))), round(float(oh.rev.quantile(.75)))]
RES["S3_median_by_type"] = {k: round(float(v)) for k, v in oh.groupby("type").rev.median().items()}
RES["S3_median_as_pct_of_annual_rent"] = round(oh.rev.median() / rent_year * 100, 1)
RES["S3_pct_earning_6_months_rent"] = round((oh.rev >= 6 * CFG["rent_month"]).mean() * 100, 1)
RES["S3_pct_earning_12_months_rent"] = round((oh.rev >= rent_year).mean() * 100, 1)
oh["dist_km"] = km_to_centre(oh.lat.values, oh.lon.values)
X = design(oh, numeric=["dist_km"], categorical=["type"], refs={"type": "Single home"})
tab, r2, nobs = ols(np.log(oh["rev"]), X)
RES["S3_ols_income_per_km_pct"] = round((math.exp(tab.loc["dist_km", "coef"]) - 1) * 100, 2)
RES["S3_ols_income_p"] = float(tab.loc["dist_km", "p"])
RES["S3_ols_n_r2"] = [nobs, round(r2, 3)]

# ================================================================ S4  HOUSING OPPORTUNITY
pot = ent[ent.host_id.isin(strict_ids) & (ent.nights > 90)]           # potential homes from Q4
dw = pd.read_csv(CFG["dwellings"])[["NAME", "dwellings_2025"]]
b = pot.groupby("neighbourhood_cleansed").size().rename("potential_homes").reset_index()
b = dw.merge(b, left_on="NAME", right_on="neighbourhood_cleansed", how="left").fillna({"potential_homes": 0})
b["per_1000_dwellings"] = b.potential_homes / b.dwellings_2025 * 1000
RES["S4_potential_homes"] = int(len(pot))
RES["S4_share_within_5km_pct"] = round((pot.dist_km <= 5).mean() * 100, 1)
top5 = b.nlargest(5, "potential_homes")
RES["S4_top5_boroughs"] = top5.NAME.tolist()
RES["S4_top5_share_pct"] = round(top5.potential_homes.sum() / b.potential_homes.sum() * 100, 1)
if os.path.exists(CFG["ta"]):
    from scipy.stats import spearmanr
    ta = pd.read_csv(CFG["ta"])
    b = b.merge(ta, left_on="NAME", right_on="Authority", how="left")
    b["ta_per_1000_dwellings"] = b.households_in_ta / b.dwellings_2025 * 1000
    rho, p = spearmanr(b.per_1000_dwellings, b.ta_per_1000_dwellings, nan_policy="omit")
    RES["S4_spearman_potential_vs_ta"] = {"rho": round(float(rho), 2), "p": round(float(p), 4)}
else:
    RES["S4_spearman_potential_vs_ta"] = "PENDING: add ta_by_borough.csv (MHCLG statutory homelessness, table TA1)"
b.to_csv(f"{CFG['out']}/S4_potential_homes_by_borough.csv", index=False)

with open(f"{CFG['out']}/results.json", "w") as f:
    json.dump(RES, f, indent=2, default=float)
print(json.dumps(RES, indent=2, default=float))
