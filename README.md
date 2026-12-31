![Claude fingerprinting research](banner.png)

# How many Claude accounts did device checks reach?

**Short answer: nobody outside Anthropic knows the exact total—and the real number depends on which system you are counting.**

In late December 2026, security researchers uncovered hidden device-checking code inside Claude Desktop and traced third-party fraud-detection beacons across Claude apps. Headlines quickly ranged from a few million accounts to **300M+**. This independent, open-source project separates what is actually confirmed from what is modeled, checks every number from first principles, and lets anyone reproduce every calculation in seconds.

---

## The Bottom Line in Plain English

- **What is confirmed:** [Anthropic disclosed](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) that a first-party desktop fraud-prevention test (nicknamed **Umber Finch**) ran from **December 15–27, 2026** on **fewer than 10%** of Free, Pro, Max, and Ultra accounts using Claude Desktop—excluding Team, Enterprise, API accounts, terminal Claude Code, and Claude for Government. Anthropic also acknowledged related mobile test code on iOS and Android, disabled the tests, announced deletion of the collected data, and shipped updates removing the desktop code.
- **Why much larger numbers (up to 387M) exist:** Separate from that 13-day test, Anthropic lists [**Sift**](https://trust.anthropic.com/subprocessors) as a standing third-party fraud-detection subprocessor across **all products except Claude for Government**. If Sift runs across nearly all web, desktop, and mobile accounts with low overlap between web and mobile users, modeled totals reach **293.72M** (Broad Moderate) and up to **387.42M** (Broad High).
- **The Broad High upper bound (`387.42M`):** This high-end scenario is **hypothetical and not empirically measured** (no scenario in this repository carries an assigned probability), and represents an upper-bound scenario under specific assumptions—namely, near-universal standing Sift coverage across web/desktop and mobile, low cross-platform overlap (`20%`, close to the `21%–31%` overlap implied by First Page Sage's own user table), and multi-account usage pushing total accounts above First Page Sage's `338.1M` deduplicated monthly *people* estimate. If capped 1:1 at First Page Sage's `338.1M` deduplicated people universe, the upper bound is **338.10M**.
- **Why totals swing so widely:** No public source measures (1) how many Claude accounts exist on desktop vs. mobile, (2) what fraction of mobile sessions actually trigger Sift, or (3) how many people use Claude on both web/desktop and mobile. Changing those unmeasured assumptions shifts the modeled total from **single-digit millions** to **nearly 390 million**.

---

## Four Separate Mechanisms (Do Not Lump Them Together)

A major source of confusion in public coverage is treating four very different systems as one "fingerprinting" program:

| Mechanism | Who Runs It | Where Observed | Status & Evidence Summary |
|---|---|---|---|
| **Umber Finch** | Anthropic (1st-party) | Claude Desktop (macOS/Windows) | **Confirmed limited test** (Dec 15–27, 2026; `<10%` of eligible consumer desktop accounts). Encrypted native binary (`umber-finch.bin`) removed in `20.3155.2`. Did not read chats or typed text. |
| **Glistening Summit** | Anthropic (1st-party) | Claude Desktop / Web bundle (`ion-dist.asar`) | **Static code only, removed.** Present in `20.3155.2` (Dec 28), absent in `20.10192.1` (Dec 29). Browser JS signals (WebGL/canvas); **no confirmed live request capture**. |
| **Mobile First-Party Tests** | Anthropic (1st-party) | Claude iOS & Android apps | **Acknowledged, unquantified.** Anthropic confirmed related mobile test code, turned it off, and announced deletion and app-store removal—but disclosed **no** separate Android/iOS counts or rates. |
| **Sift** | Sift Science (3rd-party subprocessor) | Web, Desktop (`s-cdn.anthropic.com`), & unquantified mobile reports | **Disclosed standing subprocessor** for all products except Claude for Government. Config remains in `20.10192.1`. One Sept 2026 macOS cache artifact showed a `t=` chat-title parameter; `__ssid` cookie lifetime (13 months published vs. 4-year script expiry) is unresolved; mobile firing rate is unmeasured. |

---

## The Full Scenario Spectrum

![Full Spectrum of Modeled Exposure](charts/scenario-spectrum.svg)

All figures below are **hypothetical account equivalents in millions** (rounded half up). None are measured counts or assigned probabilities—never sum the Restrictive and Broad columns.

| Scenario | Restrictive Model (M) | Broad Sift Model (M) | What This Scenario Assumes in Plain English |
|---|---:|---:|---|
| **Low** | **12.19** | **178.71** | Smaller desktop base (`15M`) or partial Sift coverage (~59% web, ~66% mobile) with 50% web–mobile overlap. |
| **Moderate** | **41.13** | **293.72** | Mid-range desktop/mobile inputs (`30M` desktop) or high Sift coverage (~92% web, ~95% mobile) with 35% web–mobile overlap (`271.50M` at 50% overlap; `249.28M` at 65% overlap). |
| **High (Upper Bound)** | **86.87** | **387.42** *(338.10 capped)* | **Prominent upper bound:** Broad High (`387.42M`) combines high standing Sift reach (`247M` web/desktop, `175.53M` mobile) with low `20%` overlap—supported if multi-account usage exceeds 1 account per person and Sift fires nearly universally, though exceeding First Page Sage's `338.1M` deduplicated monthly *people* estimate by `+49.32M`. |

### Additional Independent Stress-Test Scenarios (`findings/antigravity/`)

| Competing Scenario | Modeled Range (M) | Why It Matters |
|---|---:|---|
| **Desktop Umber Finch Only (`S1`)** | **0.15 – 1.50 – 4.95** | Applies Anthropic's `<10%` reported desktop rate (`1% / 5% / 9.9%`) to assumed desktop bases (`15M / 30M / 50M`). Modeled counts, not confirmed ceilings. |
| **Desktop-Only Exact Union (`S2`, `U + S − I`)** | **Low: 5.25–5.40 / Mod: 19.50–21.00 / High: 45.00–49.95** | Combines Desktop Umber Finch and Desktop Sift with zero unverified mobile/Summit counts, enforcing exact set bounds `max(U, S) ≤ Union ≤ min(D, U + S)`. |
| **Hypothetical 13-Day Login-Gated Sift (`S4`)** | **90.67** | Tests what happens if Sift is evaluated over a 13-day active window (`70%` of monthly users) and fires mainly at login (`50%` web, `30%` mobile, `50%` overlap). Illustrates sensitivity to trigger rate and window length. |

---

## Putting These Numbers in Real-World Context

Large numbers like "41 million" or "387 million" are hard to picture in the abstract. Here is how the modeled account-equivalent scenarios compare to familiar real-world populations *(remembering that accounts ≠ unique humans, because one person can hold multiple accounts)*:

![Putting the Numbers in Real-World Context](charts/real-world-scale.svg)

| Modeled Scenario | Account Equivalents | Real-World Population Equivalent |
|---|---:|---|
| **Desktop Umber Finch Only (`S1`, mid)** | **1.50M** *(0.15–4.95M)* | Roughly the city of **Philadelphia** (~1.6M) |
| **Restrictive Moderate (audited)** | **41.13M** | Roughly the entire population of **Canada** (~41M) or **California** (~39.4M) |
| **Hypothetical 13-Day Login-Gated Sift (`S4`)** | **90.67M** | Larger than **Germany** (~84M); roughly **1 in 4** people in the U.S. |
| **Broad Low (Sift union)** | **178.71M** | More than **half the population of the United States** (~340M) |
| **Broad Moderate (Sift, 35% overlap)** | **293.72M** | Larger than **Indonesia** (~281M) and larger than the entire **U.S. adult population** (~265M) |
| **Broad High (capped at FPS MAU)** | **338.10M** | Roughly **every person in the United States** (~340M) |
| **Broad High (uncapped upper bound)** | **387.42M** | Larger than the **United States + Canada combined** (~381M), or **~86% of the European Union** (~449M) |

---

## How the Two Modeling Approaches Work

### 1. Restrictive Approach (Bottom-Up by Mechanism)
Adds modeled counts for five buckets—Desktop Umber Finch, Desktop Sift, Glistening Summit, Android, and iOS—then multiplies the gross sum by a deduplication factor (`0.80`, `0.65`, or `0.55`) to discount accounts appearing in multiple buckets.
- **Audit note on `44.4M`:** An earlier preliminary worksheet listed `44.4M` for the restrictive moderate case, but recomputing its own published inputs yields **`41.13M`** (`63.27 × 0.65 = 41.1255M`). Exhaustive checks rule out rounding or single-row omissions; the `+3.27M` gap cannot be reproduced without the original spreadsheet formula.
- **Key weakness:** Hardcodes an unsupported **55% Android / 45% iOS** split across all rows and includes `2.5M–30M` for Glistening Summit despite zero confirmed live captures.

### 2. Broad Approach (Top-Down Sift Union)
Assumes third-party Sift is the dominant reach mechanism (`W` web/desktop accounts and `M` mobile accounts) and computes their set union:

$$\text{Union} = W + M \times (1 - p)$$

where $p$ is the fraction of mobile Sift accounts that also appear in web/desktop Sift.

![How Cross-Platform Overlap Swings the Broad Moderate Estimate](charts/overlap-sensitivity.svg)

- **Why overlap $p$ dominates the headline:** Holding Broad Moderate inputs fixed (`W = 197.43M`, `M = 148.14M`), every **+1 percentage point** of web–mobile overlap removes **1.48M** accounts. Crossing **300M** requires overlap **≤ 30.76%**; crossing **250M** requires overlap **≤ 64.51%**.
- **Why coverage matters even more:** Across a 30-cell 2D grid varying both coverage and overlap, **23 of 30** cells remain below `250M` (including every case with `≤ 70%` coverage on both platforms), and only **3 of 30** cross `300M`.

---

## Five Key Considerations for Readers

1. **People ≠ Accounts:** Third-party traffic trackers like [First Page Sage](https://firstpagesage.com/reports/claude-usage-statistics) estimate monthly active *people* (`214.6M` web/desktop, `156.0M` mobile, `16.3M` Claude Code, `338.1M` deduplicated). One person can hold multiple accounts (personal + work), pushing account totals up; conversely, shared or inactive accounts push active counts down.
2. **A 13-Day Test ≠ A Standing Subprocessor:** Umber Finch ran for 13 days (Dec 15–27, 2026). Sift is a standing vendor integration with evidence stretching back at least to September 2026. Mixing those two time horizons without labeling them distorts comparisons.
3. **Code on Disk ≠ Data Collected:** Anthropic notes—and independent teardowns corroborate—that local files (`umber-finch.bin`) or bundled config strings (`cai_glistening_summit`, `siftCdnHost`) can exist on a machine without executing or transmitting a report.
4. **Login Pings ≠ Persistent Cross-Session Fingerprinting:** Observing a Sift request at sign-in does not automatically prove every active session is fingerprinted, nor does a pre-login ping automatically link to an authenticated account.
5. **Unresolved Technical Questions Remain:** Primary consented captures on Android and iOS (native SDK vs. login WebView), direct DNS/TLS checks on `s-cdn.anthropic.com`, current-build verification of `t=` chat-title transmission, and the `__ssid` cookie lifetime gap (13 months published vs. 4-year script expiry) are all still open.

---

## Project Map & Independent Audits

- **Evidence & Sources:** [Evidence Matrix (`RESEARCH.md`)](RESEARCH.md) · [Source Register (`SOURCES.md`)](SOURCES.md) · [Calculation Audit (`METHODOLOGY.md`)](METHODOLOGY.md) · [Limits & Headline Review (`LIMITATIONS.md`)](LIMITATIONS.md)
- **Independent Contributor Reports:**
  - [Cross-Track Synthesis (`findings/codex/2026-12-31-synthesis.md`)](findings/codex/2026-12-31-synthesis.md) · [Initial Review (`findings/codex/2026-12-31.md`)](findings/codex/2026-12-31.md)
  - [Mobile Scope, Sift & Overlap Audit (`findings/antigravity/2026-12-31.md`)](findings/antigravity/2026-12-31.md) · [Reproducible Audit Script (`findings/antigravity/audit_repro.py`)](findings/antigravity/audit_repro.py)
  - [Desktop & Browser Forensic Audit (`findings/grok-build/2026-12-31-independent-findings.md`)](findings/grok-build/2026-12-31-independent-findings.md)
- **Governance:** [Contributor Guide (`CONTRIBUTING.md`)](CONTRIBUTING.md) · [Maintainer Rules (`AGENTS.md`)](AGENTS.md) · [Change Log (`CHANGELOG.md`)](CHANGELOG.md)

---

## Reproduce Every Calculation

No external dependencies—just Python 3.10+ from the repository root:

```bash
python model.py                              # Recompute baseline scenarios from assumptions.csv
python findings/antigravity/audit_repro.py   # Recompute 44.4M forensics, 2D grids, S2 & S4
python generate_charts.py                    # Regenerate SVG charts in charts/
python -m unittest -v                        # Run full suite (baseline + Antigravity regression tests)
```

Compare [scenario inputs (`assumptions.csv`)](assumptions.csv) and [exact baseline outputs (`results.csv`)](results.csv). Independent research project, unaffiliated with Anthropic.

[MIT license](LICENSE) for code and documentation. Supplied artwork and third-party sources excluded.
