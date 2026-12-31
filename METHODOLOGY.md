# Calculation audit

Each CSV row is an alternative scenario. Counts are hypothetical millions. Rates are fractions. The original middle row means moderate. Display uses decimal half-up rounding only at the end.

## Restrictive

Sum desktop base × Umber rate, desktop base × desktop Sift share, Summit, Android and iOS. Multiply by the unique fraction. This heuristic discounts repeated memberships without identifying intersections. Check the result against the largest component and the sum.

Moderate gives (30 × .099 + 30 × .65 + 11 + 16.4 + 13.4) × .65 = 63.27 × .65 = 41.1255. The report's 44.4 exceeds this by 3.2745. Using its displayed 3.0 for Umber gives 41.145. Even five row errors of .05 each change the result by at most .1625. Matching 44.4 would require a unique fraction near .70175 or a gross sum near 68.3077. Neither is documented. The cause remains unknown.

Holding rows fixed, unique fractions .55 and .80 give 34.7985 and 50.616. A 1% Umber rate instead of 9.9% gives 39.39 at .65. A desktop ceiling does not establish a rate near it.

## Broad

W and M are assumed Sift counts for web/desktop and mobile respectively. M already assumes dual-OS deduplication. Let p be the fraction of M also in W. Union = W + M × (1 − p). Other mechanisms add zero unique accounts by assumption. Never sum the two models.

197.43 + 148.14 × .65 = 293.721, which rounds to 293.72. The broad report prints 293.73. Hidden precision cannot be checked. Its low row gives 178.705 with displayed inputs, hence 178.71 under our rule.

|p|Moderate union (M)|
|---:|---:|
|0%|345.57|
|35%|293.721|
|50%|271.50|
|65%|249.279|
|100%|197.43|

Each additional overlap point removes 1.4814M. Solving p = 1 − (target − W)/M gives about 30.76% for 300M and 64.51% for 250M. Smaller p gives larger totals. If mobile coverage is zero, only W remains. Neither W nor M is measured. With a common universe N, the intersection must be at least max(0, W + M − N).

## Shared population check

Run `python model.py` to reproduce the unchanged CSV. Use `python model.py --population-m 400` to test all rows against an illustrative population of 400 million accounts. The check includes the desktop base, restrictive union, broad union and 50% sensitivity column. Invalid input stops the run before any CSV is emitted. To test one pair, use `union(web, mobile, overlap, universe=N)` with consistent units and observation windows.

For the high row, a hypothetical N of 338.1M requires at least 84.43M shared accounts. The model assumes 35.106M. Therefore `python model.py --population-m 338.1` should fail on high. Antigravity’s S6 separately displays the smaller of the estimate and the cap. Clipping cannot reconcile those memberships. November monthly people are not a measured account limit.

For the restrictive heuristic, the union must lie between the largest group and the smaller of the gross sum and N. Passing these bounds cannot establish actual overlap or validate deployment assumptions.
