# First look at claim H8b: inequality and growth, on newer data

**Status.** Run once by an AI system on 26 December 2026. No person has checked the script, the data or this note. It is not a replication of the cited study. This note is provenance: the chapter and the ledger row `H8b` are unchanged by it.

## The claim

Ledger row `H8b` records what Barro (2000) reported from data that end in the mid-1990s: little overall relation between income inequality and growth; higher inequality went with slower growth in poor countries and faster growth in rich ones.

Source: Barro, "Inequality and Growth in a Panel of Countries", Journal of Economic Growth 5:5-32 (2000), doi:10.1023/A:1009850119329. Read as an abstract only when the chapter was drafted.

## What was run

The question was whether the same pattern shows up in three later decades. Four predictions and their pass marks were written into the script before any result was seen, together with the drafter's own bet that the sign change would not survive.

- **Inequality:** World Bank Gini index (github.com/datasets/gini-index, file dated December 2026), the reading nearest the start of each decade, at most three years away.
- **Income:** Maddison Project Database 2020, real GDP per person (github.com/owid/owid-datasets).
- **Units:** one row per country and decade: 1985-1995, 1995-2005, 2005-2015. 305 rows, 141 countries.
- **Method:** plain least squares of yearly growth on the Gini index, starting income and decade. Intervals are 95 percent, from 2,000 resamples of whole countries.
- **What it leaves out:** every control the original used apart from starting income (schooling, health, rule of law, openness, fertility, investment). It shows association only.

## Result

Slopes are points of yearly growth per Gini point (Gini on a 0 to 100 scale).

| Prediction (from the claim) | Estimate | 95 percent interval | Outcome |
|---|---|---|---|
| P1: no overall relation | -0.0245 | -0.0555 to +0.0051 | met |
| P2: the sign changes with income (interaction above zero) | +0.0597 | +0.0288 to +0.0884 | met |
| P3: negative in the poorest third of rows | -0.0729 | -0.1351 to -0.0095 | met |
| P4: positive in the richest third of rows | -0.0181 | -0.0749 to +0.0467 | not met |

The drafter's own bet (that P2 would fail) lost. In plain words: in the poorest third, ten more Gini points went with about 0.7 points less yearly growth. In the richest third no relation of either sign could be told from zero.

## What the same author found in 2008

Barro, "Inequality and Growth Revisited", ADB Working Paper Series on Regional Economic Integration No. 11 (January 2008). Read twice through an automated reader on 26 December 2026; no person opened it.

- Four periods from 1965 to 2003/04, 254 country-period observations, with the controls of the 2000 study.
- The overall effect of inequality on growth, statistically insignificant in 2000, is negative and significant: a Gini coefficient of -0.036 (standard error 0.014), which the paper puts at about 0.4 points of yearly growth for one standard deviation of the Gini.
- With the income interaction, the estimated effect changes sign at 11,900 dollars of GDP per person (2000 dollars); 185 observations lie below that level and 69 above.
- For rich countries the paper reports "little evidence for a range of positive effect": the negative effect does not apply to them. Its abstract says the effect "may be positive" for the richest countries.

So the part of the 2000 pattern that this first look did not find (a positive relation in rich countries) is also the part the author's own update no longer supports firmly.

## Since 2008

These were found in one evening's search. The list is not a literature review, and the studies disagree.

| Study | What it reports | How it was read |
|---|---|---|
| Ostry, Berg and Tsangarides, "Redistribution, Inequality, and Growth", IMF Staff Discussion Note 14/02 (2014), doi:10.5089/9781484352076.006 | Lower inequality after taxes and transfers goes with faster and more durable growth; redistribution shows little direct cost to growth except when extreme. | publisher's summary and search excerpts |
| Cingano, "Trends in Income Inequality and its Impact on Economic Growth", OECD Social, Employment and Migration Working Paper 163 (2014), doi:10.1787/5jxrjncwxv6j-en | In OECD countries over about 30 years, higher inequality is followed by lower growth. | abstract, as a search excerpt |
| Kraay, "Weak Instruments in Growth Regressions", World Bank Policy Research Working Paper 7494 (2015), hdl:10986/23456 | Four recent studies reporting strong negative effects rest on weak instruments; their data allow a wide range of positive and negative effects. | abstract |
| Brueckner and Lederman, "Inequality and economic growth: the role of initial income", Journal of Economic Growth 23:341-366 (2018), doi:10.1007/s10887-018-9156-4 | With instrumental variables, the reverse of the 2000 pattern: inequality raises growth in low-income countries and lowers it in high-income ones, changing sign near 3,000 dollars. | working-paper version (World Bank WPS 8467), by an automated reader |
| Scholl and Klasen, "Re-estimating the relationship between inequality and growth", Oxford Economic Papers 71:824-847 (2019), doi:10.1093/oep/gpy059 | A positive association in the full sample is driven by post-Soviet transition countries and is not causal; no robust relation otherwise. | abstract, as a search excerpt |
| Capretti and Tonni, "Income Inequality and Economic Growth: A Meta-Analytic Approach", arXiv:2602.15690 (2026) | Pooling 531 estimates from 33 articles: a small negative average effect, -0.016 points of yearly growth per Gini point after correcting for selective reporting (interval -0.023 to -0.010), weaker or reversed in high-income countries. Includes Barro (2000), not Barro (2008). | abstract and the first part of the body, by an automated reader |

The pooled average of the last study lies inside the interval for P1 above.

## A further check, 1 January 2027

Run once by an AI system on 1 January 2027, on the same 305 rows. Six predictions, the drafter's probability for each, the pass marks and the rule for what would sink the first look were written into `h8b_further_check.py` before any of its results were seen. It asks three ordinary questions: is the income pattern carried by the former Eastern-bloc countries, by one decade, or by differences between countries that vanish when each country is compared only with itself?

| Prediction (probability given beforehand) | Result | Outcome |
|---|---|---|
| F1 (0.65): without the 28 former Eastern-bloc countries (55 rows), the interaction stays above zero and its interval excludes zero | +0.0450 (+0.0119 to +0.0771) | met |
| F2 (0.55): leaving out each decade in turn, the same holds all three times | +0.0672, +0.0594, +0.0441; lower ends +0.0322, +0.0197, +0.0156 | met |
| F3 (0.45): decade by decade, the slope in that decade's poorest third is below zero | -0.0422, -0.0675, -0.0450 (no single decade's interval excludes zero) | met |
| F4 (0.35): within countries (an effect for each of the 110 countries with two or more rows), the slope in the poorer half is below zero | +0.0295 (-0.0451 to +0.1070) | not met |
| F5 (0.70): the income at which the fitted slope crosses zero lies between 3,000 and 30,000 dollars per person (2011 dollars) | 9,874 (6,121 to 17,480) | met |
| F6 (0.85): without the former Eastern bloc, the richest third still shows no positive slope that can be told from zero | -0.0362 (-0.0904 to +0.0702) | met |

Five of six met; 3.55 were expected from the probabilities. By the rule fixed beforehand (F1 and F2 both met) the first look stands on this check: the income pattern is not carried by the former Eastern bloc or by any one decade. The drafter's own bet, that F4 would fail, held.

What F4 shows is the limit of the finding. Across countries, the more unequal poor countries grew more slowly. Within a country, over at most three readings, a change in its own inequality went with no change in growth that could be told from zero, in the poorer half or the richer half (+0.0222, -0.0955 to +0.1345). So the pattern is one between countries. It is not evidence that a given poor country would be expected to grow faster if its inequality fell.

Three things read on the same day, each through an automated reader, bear on this:

- Barro (2008), read a third time: three-stage least squares across countries and periods, with no effect for each country; the crossing is put at 11,900 dollars of 2000. The crossing here, 9,874 dollars of 2011, is in a different year's dollars and from a different income series, so the two are near each other and not the same number.
- Brueckner and Lederman (2018), working-paper version: the model (their equation 3) has an effect for every country and every period, so it rests on changes within countries. Their least-squares estimates (their Table 5) carry the same sign pattern as their instrumented ones. We conjecture that part of the disagreement in sign between the 2000 pattern and the 2018 one is this difference between comparing countries and following each one; nothing here establishes it.
- Capretti and Tonni (2026), its meta-regression (their Table 3): estimates with country effects are more positive than others (+0.1265, standard error 0.0112), cross-section estimates more negative (-0.0674, standard error 0.0168), and estimates from high-income samples less negative (+0.0239, standard error 0.0089).

Kraay (2015) was also read past its abstract: it re-runs three of the four studies it names (the fourth could not be reproduced as published), and Barro's studies are not among them.

## What this does and does not show

- It does not test causation, and it cannot confirm or refute the 2000 study, whose method it does not reproduce.
- It is consistent with a relation that is negative in poor countries and absent in rich ones, which is also where the 2008 update and the 2026 pooled study point. Other methods (the 2018 study) give the opposite pattern.
- The further check narrows it: the relation is seen between countries and is not seen within them.
- A suggested change to the chapter, not made here: where the chapter says inequality went with faster growth in rich countries (Barro 2000), add that the author's 2008 update found little evidence for that half, and that later studies disagree on sign. That decision is the author's.

## Files

- `h8b_test.py`: the script as run, with the predictions and pass marks in its header. It reads its two data files from a local folder; download them from the two repositories named above.
- `h8b_test.out.txt`: its output, unedited.
- `h8b_further_check.py`: the further check as run on 1 January 2027, with its predictions, probabilities and pass marks in its header. Same two data files.
- `h8b_further_check.out.txt`: its output, unedited.
