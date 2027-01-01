"""
A further check on the first look at claim H8b (h8b_test.py, 26 December 2026). Written 2027-01-01 BEFORE any of
its results were seen. The header below was fixed first; the script was then run once.

WHAT THE FIRST LOOK FOUND (305 rows, 141 countries, decades 1985-1995, 1995-2005, 2005-2015, plain least squares):
higher inequality went with slower growth in the poorest third of rows; in the richest third no relation could be
told from zero; the slope rose with starting income (interaction +0.0597, interval +0.0288 to +0.0884).

WHY IT COULD BE AN ACCIDENT OF THE SAMPLE. Three ordinary explanations, each from the literature:
  (a) Former Eastern-bloc countries. Scholl and Klasen (Oxford Economic Papers 71:824-847, 2019) report that an
      association in their full sample was driven by post-Soviet transition countries. These countries began the
      1990s with low measured inequality and collapsing output, then rebounded.
  (b) One decade. 1985 has 56 rows, 2005 has 136. A pattern carried by one decade is not a pattern.
  (c) Differences between countries, not changes within them. Capretti and Tonni (arXiv:2602.15690, 2026) report that
      fixed-effects estimates in this literature are more positive than cross-country ones.

Same data, same rows, same growth and inequality measures as h8b_test.py. Intervals: 95 percent, 2,000 resamples of
whole countries (seed 827). Slopes are points of yearly growth per Gini point (Gini on a 0 to 100 scale).

PREDICTIONS, THE DRAFTER'S PROBABILITY FOR EACH, AND PASS MARKS:
  F1 (0.65)  Without the 28 former Eastern-bloc countries, the interaction gini x log income stays above zero and
             its interval excludes zero.
  F2 (0.55)  Leaving out each decade in turn, the interaction stays above zero with an interval that excludes zero,
             all three times.
  F3 (0.45)  Decade by decade, the Gini slope in the poorest third of that decade's rows is below zero in all three
             decades (point estimates; starting income is the only control).
  F4 (0.35)  Within countries: with an effect for every country (countries with two or more rows), the Gini slope
             among the poorer half of those countries is below zero (point estimate).
  F5 (0.70)  The starting income at which the fitted slope crosses zero lies between 3,000 and 30,000 dollars per
             person (2011 dollars). For reference only: Barro (2008) puts his own crossing at 11,900 dollars of 2000;
             Brueckner and Lederman (2018) put theirs, with the opposite sign pattern, near 3,000.
  F6 (0.85)  Without the former Eastern-bloc countries, the richest third still shows no positive slope that can be
             told from zero (the lower end of the interval is at or below zero).
  Expected number met, from the probabilities: 3.55 of 6.

WHAT WOULD SINK THE FIRST LOOK: F1 or F2 not met. Then the income pattern leans on one group of countries or on one
decade and should not be stated as a pattern of these three decades.

THE DRAFTER'S OWN BET, for the record: F4 will not be met. Within countries, over at most three readings each, the
harm seen across poor countries is not expected to show.

It remains association only: no controls beyond starting income and decade, no instruments.
"""
import csv, math, random, sys
import numpy as np

D = '/tmp/h8b/data/'
MAP = {'Cabo Verde': 'Cape Verde', 'Congo, Dem. Rep.': 'Democratic Republic of Congo', 'Congo, Rep.': 'Congo',
       'Egypt, Arab Rep.': 'Egypt', 'Gambia, The': 'Gambia', 'Iran, Islamic Rep.': 'Iran', 'Korea, Rep.': 'South Korea',
       'Kyrgyz Republic': 'Kyrgyzstan', 'Lao PDR': 'Laos', 'Russian Federation': 'Russia', 'Slovak Republic': 'Slovakia',
       'St. Lucia': 'Saint Lucia', 'Syrian Arab Republic': 'Syria', 'Turkiye': 'Turkey', 'Venezuela, RB': 'Venezuela',
       'Viet Nam': 'Vietnam', 'West Bank and Gaza': 'Palestine', 'Yemen, Rep.': 'Yemen'}
BLOC = ['Albania', 'Armenia', 'Azerbaijan', 'Belarus', 'Bosnia and Herzegovina', 'Bulgaria', 'Croatia', 'Czechia',
        'Estonia', 'Georgia', 'Hungary', 'Kazakhstan', 'Kyrgyzstan', 'Latvia', 'Lithuania', 'Moldova', 'Montenegro',
        'North Macedonia', 'Poland', 'Romania', 'Russia', 'Serbia', 'Slovakia', 'Slovenia', 'Tajikistan',
        'Turkmenistan', 'Ukraine', 'Uzbekistan']
DEC = (1985, 1995, 2005)

# ---- the rows, built exactly as in h8b_test.py ----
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
    for t0 in DEC:
        near = sorted((abs(y - t0), y) for y in gini[c] if abs(y - t0) <= 3)
        if not near or (c, t0) not in gdp or (c, t0 + 10) not in gdp:
            continue
        g = 100.0 * math.log(gdp[(c, t0 + 10)] / gdp[(c, t0)]) / 10.0
        rows.append((c, t0, gini[c][near[0][1]], math.log(gdp[(c, t0)]), g))
print('rows: %d   countries: %d   by decade: %s' % (len(rows), len(set(r[0] for r in rows)),
      {t: sum(1 for r in rows if r[1] == t) for t in DEC}))
if len(rows) != 305:
    print('The rows differ from the first look (305): the run does not count.'); sys.exit()
mean_ly = float(np.mean([r[3] for r in rows]))

def fit(rs, inter=False):
    X = np.array([[1.0, r[2], r[3], 1.0 * (r[1] == 1995), 1.0 * (r[1] == 2005)] + ([r[2] * (r[3] - mean_ly)] if inter else []) for r in rs])
    return np.linalg.lstsq(X, np.array([r[4] for r in rs]), rcond=None)[0]

def third(rs, top):
    s = sorted(r[3] for r in rs)
    cut = s[2 * len(rs) // 3] if top else s[len(rs) // 3]
    return [r for r in rs if (r[3] >= cut if top else r[3] <= cut)]

def slope(rs):
    return fit(rs)[1] if len(rs) > 12 else float('nan')

def nobloc(rs): return [r for r in rs if r[0] not in BLOC]
def without(rs, t): return [r for r in rs if r[1] != t]

# ---- within countries: every country's rows taken as differences from that country's own averages ----
by = {}
for r in rows: by.setdefault(r[0], []).append(r)
multi = sorted(c for c in by if len(by[c]) >= 2)
first_ly = {c: min(by[c], key=lambda r: r[1])[3] for c in multi}
med = float(np.median([first_ly[c] for c in multi]))
def block(c):
    A = np.array([[r[2], r[3], 1.0 * (r[1] == 1995), 1.0 * (r[1] == 2005), r[4]] for r in by[c]])
    return A - A.mean(axis=0)
BL = {c: block(c) for c in multi}
def within(cs):
    if len(cs) < 8: return float('nan')
    A = np.vstack([BL[c] for c in cs])
    return np.linalg.lstsq(A[:, :4], A[:, 4], rcond=None)[0][0]

def crossing(b):
    return math.exp(mean_ly - b[1] / b[5]) if b[5] > 0 and abs(mean_ly - b[1] / b[5]) < 40 else float('nan')

def stats(rs, cs):
    full = fit(rs, True); nb = nobloc(rs)
    out = [fit(nb, True)[5] if len(nb) > 20 else float('nan')]                       # F1
    out += [fit(without(rs, t), True)[5] for t in DEC]                                 # F2 (three)
    out += [slope(third([r for r in rs if r[1] == t], False)) for t in DEC]           # F3 (three)
    out += [within([c for c in cs if first_ly[c] <= med]), within([c for c in cs if first_ly[c] > med])]   # F4, and the richer half for reference
    out += [crossing(full)]                                                            # F5
    out += [slope(third(nb, True)) if len(nb) > 40 else float('nan')]                 # F6
    return out

est = stats(rows, multi)
random.seed(827); names = sorted(by); boots = []
for _ in range(2000):
    draw = [random.choice(names) for _ in names]
    boots.append(stats([r for n in draw for r in by[n]], [n for n in draw if n in BL]))
B = np.array(boots, dtype=float); lo = np.nanpercentile(B, 2.5, axis=0); hi = np.nanpercentile(B, 97.5, axis=0)

nb = nobloc(rows)
print('former Eastern-bloc countries in the rows: %d countries, %d rows; rows without them: %d' % (len(set(r[0] for r in rows if r[0] in BLOC)), len(rows) - len(nb), len(nb)))
print('countries with two or more rows: %d (poorer half %d, richer half %d; dividing line %.0f dollars)' % (len(multi), sum(1 for c in multi if first_ly[c] <= med), sum(1 for c in multi if first_ly[c] > med), math.exp(med)))
lab = ['F1 interaction, without the former Eastern bloc', 'F2 interaction, 1985-1995 left out', 'F2 interaction, 1995-2005 left out',
       'F2 interaction, 2005-2015 left out', 'F3 poorest third, 1985-1995', 'F3 poorest third, 1995-2005', 'F3 poorest third, 2005-2015',
       'F4 within countries, poorer half', '   within countries, richer half (reference)', 'F5 income where the slope crosses zero (dollars)',
       'F6 richest third, without the former Eastern bloc']
for k in range(len(lab)):
    fm = '%-52s %10.0f  (%.0f to %.0f)' if k == 9 else '%-52s %+10.4f  (%+.4f to %+.4f)'
    print(fm % (lab[k], est[k], lo[k], hi[k]))
print('share of resamples with a crossing: %.3f' % float(np.mean(~np.isnan(B[:, 9]))))
print()
m = [est[0] > 0 and lo[0] > 0,
     all(est[k] > 0 and lo[k] > 0 for k in (1, 2, 3)),
     all(est[k] < 0 for k in (4, 5, 6)),
     est[7] < 0,
     (not math.isnan(est[9])) and 3000 <= est[9] <= 30000,
     lo[10] <= 0]
why = ['interaction %+.4f, lower end %+.4f' % (est[0], lo[0]),
       'lower ends %+.4f, %+.4f, %+.4f' % (lo[1], lo[2], lo[3]),
       'slopes %+.4f, %+.4f, %+.4f' % (est[4], est[5], est[6]),
       'slope %+.4f' % est[7],
       'crossing at %.0f dollars' % est[9],
       'lower end %+.4f' % lo[10]]
for k in range(6):
    print('F%d %s: %s.' % (k + 1, 'MET' if m[k] else 'NOT MET', why[k]))
print('met: %d of 6 (expected 3.55)' % sum(m))
print('THE FIRST LOOK %s.' % ('STANDS on this check: F1 and F2 are both met' if m[0] and m[1] else 'IS SUNK as a pattern of these decades: F1 or F2 is not met'))
