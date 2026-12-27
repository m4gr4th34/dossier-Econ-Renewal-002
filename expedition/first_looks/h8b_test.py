"""
First look at claim H8b of dossier Econ-Renewal-002, on newer public data. Written 2026-12-26 BEFORE any result was seen.

THE CLAIM (Barro 2000, Journal of Economic Growth 5:5-32, doi:10.1023/A:1009850119329, data to the mid-1990s):
little overall relation between income inequality and growth; higher inequality goes with slower growth in poor
countries and faster growth in rich ones.

WHAT THIS SCRIPT DOES. It is not a replication: no controls beyond starting income and decade, plain least squares,
a different inequality source. It asks whether the PATTERN shows up in three later decades.
  Inequality: World Bank Gini index (github.com/datasets/gini-index, file dated December 2026), the reading nearest to
              the start year, at most 3 years away.
  Income:     Maddison Project Database 2020, real GDP per person (github.com/owid/owid-datasets).
  Units:      one row per country and decade: 1985-1995, 1995-2005, 2005-2015.
  Growth:     yearly log growth of real GDP per person over the decade, in percent.
  Intervals:  95 percent, from 2,000 resamples of whole countries (seed 826).

PREDICTIONS AND PASS MARKS (each is the claim's, stated so it can fail):
  P1  No overall relation: in  growth ~ gini + log(income) + decade,  the interval for gini includes zero.
  P2  The sign changes with income: in the same model plus  gini x (log income - its mean),  the interaction is
      positive and its interval excludes zero.
  P3  Poor countries: in the poorest third of rows by starting income, the gini slope is below zero.
  P4  Rich countries: in the richest third, the gini slope is above zero.
  The run counts only if at least 150 rows can be built.

THE DRAFTER'S OWN BET, for the record: P1 will be met and P2 will not. A sign flip found in 1960s-1990s data with a
full set of controls is not expected to survive a bare-bones look at later decades.
"""
import csv, math, random, sys
import numpy as np

D = '/tmp/h8b/data/'
MAP = {'Cabo Verde': 'Cape Verde', 'Congo, Dem. Rep.': 'Democratic Republic of Congo', 'Congo, Rep.': 'Congo',
       'Egypt, Arab Rep.': 'Egypt', 'Gambia, The': 'Gambia', 'Iran, Islamic Rep.': 'Iran', 'Korea, Rep.': 'South Korea',
       'Kyrgyz Republic': 'Kyrgyzstan', 'Lao PDR': 'Laos', 'Russian Federation': 'Russia', 'Slovak Republic': 'Slovakia',
       'St. Lucia': 'Saint Lucia', 'Syrian Arab Republic': 'Syria', 'Turkiye': 'Turkey', 'Venezuela, RB': 'Venezuela',
       'Viet Nam': 'Vietnam', 'West Bank and Gaza': 'Palestine', 'Yemen, Rep.': 'Yemen'}
gdp = {}
for r in csv.DictReader(open(D + 'maddison2020.csv', encoding='utf-8')):
    if r['GDP per capita']:
        gdp[(r['Entity'], int(r['Year']))] = float(r['GDP per capita'])
ents = set(k[0] for k in gdp)
gini = {}
for r in csv.DictReader(open(D + 'gini/data/gini-index.csv', encoding='utf-8')):
    n = MAP.get(r['Country Name'], r['Country Name'])
    if n in ents:
        gini.setdefault(n, {})[int(r['Year'])] = float(r['Value'])

rows = []
for c in sorted(gini):
    for t0 in (1985, 1995, 2005):
        near = sorted((abs(y - t0), y) for y in gini[c] if abs(y - t0) <= 3)
        if not near or (c, t0) not in gdp or (c, t0 + 10) not in gdp:
            continue
        g = 100.0 * math.log(gdp[(c, t0 + 10)] / gdp[(c, t0)]) / 10.0
        rows.append((c, t0, gini[c][near[0][1]], math.log(gdp[(c, t0)]), g))
print('rows: %d   countries: %d   by decade: %s' % (len(rows), len(set(r[0] for r in rows)),
      {t: sum(1 for r in rows if r[1] == t) for t in (1985, 1995, 2005)}))
if len(rows) < 150:
    print('Fewer than 150 rows: the run does not count.'); sys.exit()

def design(rs, inter, mean_ly):
    X = [[1.0, r[2], r[3], 1.0 * (r[1] == 1995), 1.0 * (r[1] == 2005)] + ([r[2] * (r[3] - mean_ly)] if inter else []) for r in rs]
    return np.array(X), np.array([r[4] for r in rs])

def fit(rs, inter=False, mean_ly=None):
    X, y = design(rs, inter, mean_ly)
    return np.linalg.lstsq(X, y, rcond=None)[0]

mean_ly = float(np.mean([r[3] for r in rows]))
ly_sorted = sorted(r[3] for r in rows); lo_cut, hi_cut = ly_sorted[len(rows) // 3], ly_sorted[2 * len(rows) // 3]
poor = lambda rs: [r for r in rs if r[3] <= lo_cut]
rich = lambda rs: [r for r in rs if r[3] >= hi_cut]

def stats(rs):
    b1 = fit(rs)[1]; b2 = fit(rs, True, mean_ly)[5]
    p, q = poor(rs), rich(rs)
    b3 = fit(p)[1] if len(p) > 12 else float('nan'); b4 = fit(q)[1] if len(q) > 12 else float('nan')
    return b1, b2, b3, b4

est = stats(rows)
random.seed(826); by = {}
for r in rows: by.setdefault(r[0], []).append(r)
names = sorted(by); boots = []
for _ in range(2000):
    rs = [r for n in (random.choice(names) for _ in names) for r in by[n]]
    boots.append(stats(rs))
B = np.array(boots); lo = np.nanpercentile(B, 2.5, axis=0); hi = np.nanpercentile(B, 97.5, axis=0)
print('income cut-offs (2011 dollars per person): poorest third below %.0f, richest third above %.0f' % (math.exp(lo_cut), math.exp(hi_cut)))
print('rows in poorest third: %d   richest third: %d' % (len(poor(rows)), len(rich(rows))))
lab = ['P1 gini slope, all rows (points of yearly growth per Gini point)', 'P2 interaction gini x log income',
       'P3 gini slope, poorest third', 'P4 gini slope, richest third']
for k in range(4):
    print('%-68s %+.4f  (%+.4f to %+.4f)' % (lab[k], est[k], lo[k], hi[k]))
print()
print('P1 %s: the interval for the overall slope %s zero.' % ('MET' if lo[0] <= 0 <= hi[0] else 'NOT MET', 'includes' if lo[0] <= 0 <= hi[0] else 'excludes'))
print('P2 %s: interaction %+.4f, interval %s zero.' % ('MET' if est[1] > 0 and lo[1] > 0 else 'NOT MET', est[1], 'excludes' if (lo[1] > 0 or hi[1] < 0) else 'includes'))
print('P3 %s: slope in the poorest third is %+.4f.' % ('MET' if est[2] < 0 else 'NOT MET', est[2]))
print('P4 %s: slope in the richest third is %+.4f.' % ('MET' if est[3] > 0 else 'NOT MET', est[3]))
