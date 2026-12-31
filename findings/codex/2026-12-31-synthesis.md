# Cross-Track Synthesis — 2026-12-31

**Scope:** Integrates the initial repository audit ([`findings/codex/2026-12-31.md`](2026-12-31.md)), the mobile/population/overlap audit ([`findings/antigravity/2026-12-31.md`](../antigravity/2026-12-31.md), PR #5), and the desktop/browser forensic audit ([`findings/grok-build/2026-12-31-independent-findings.md`](../grok-build/2026-12-31-independent-findings.md), PR #6). All prior contributor files are preserved unchanged; unresolved disagreements and evidence gaps remain explicitly documented.

---

## 1. Cross-Track Convergence Matrix

| Claim / Area | Status | Cross-Track Evidence |
|---|---|---|
| **Umber Finch limited desktop test** | **Confirmed (High)** | Anthropic Help Center (`19289096`) confirms Dec 15–27, 2026 test on `<10%` of Free/Pro/Max/Ultra Claude Desktop accounts (excluding Team, Enterprise, API, terminal Claude Code, Claude for Government), no chat/document collection, and removal in `20.3155.2`. Corroborated by Objective-See (macOS) and LiteLoaderCC (Windows package checks). |
| **Glistening Summit removal without live proof** | **Confirmed Static / Unverified Live** | Sysnote package comparison (Grok Build track) shows markers in `20.3155.2` (Dec 28) dropped to zero in `20.10192.1` (Dec 29). Neither track found a confirmed live request capture. Directly supports Antigravity's finding that restrictive-model Glistening Summit counts (`2.5M–30M`) have no transmission proof. |
| **Sift standing subprocessor status** | **Confirmed (High)** | Independently verified by both tracks on `https://trust.anthropic.com/subprocessors` (fraud and abuse detection; all products except Claude for Government). Desktop config (`s-cdn.anthropic.com`) remains in `20.10192.1`. |
| **Sift historical desktop beacon & `t=` title** | **Observed Once (Moderate)** | Grok Build track cites David Bellamy's published Sept 2026 macOS Electron cache artifact showing a `1×1` GIF beacon with plaintext `t=` conversation title and ~75 fingerprint parameters (no message bodies). Single artifact; not independently replicated on current builds. |
| **Mobile first-party tests vs. Mobile Sift** | **Separated / Unquantified** | Anthropic confirms related iOS/Android test code (now disabled, deletion/removal announced) with zero separate OS counts or rates. Neither track has a consented live mobile capture distinguishing native Sift SDK firing on routine sessions from login/WebView triggers. |
| **Broad High scenario (`387.42M`)** | **Highest modeled row (unverified)** | Represents a high-end scenario (with no assigned probability) if standing Sift runs near-universally across web/desktop and mobile, web–mobile overlap is low (`20%`, near First Page Sage's implied `21%–31%`), and multi-account ratios exceed `1.0` accounts/person. Not empirically measured; exceeds First Page Sage's `338.1M` deduplicated monthly *people* estimate by `+49.32M` under a 1:1 cap. |
| **Restrictive moderate `44.4M` figure** | **Arithmetically Invalid for Published Inputs** | Both Codex and Antigravity independently verify exact `assumptions.csv` inputs yield `41.1255M` (`41.13M`). Exhaustive checks rule out display rounding (`≤ ±0.1625M`) and subset omissions. |
| **Thresholds (`250M` / `300M`)** | **Assumption-Dependent** | Holding Broad Moderate inputs fixed (`W=197.43M`, `M=148.14M`), crossing `300M` requires `p ≤ 30.76%` and `250M` requires `p ≤ 64.51%`. Across Antigravity's 30-cell 2D grid, 23/30 cells stay below `250M` and only 3/30 cross `300M`. |

---

## 2. Reconciled Scenario Reference

| Model / Scenario | Output (M) | Source |
|---|---:|---|
| `S1` — Modeled Desktop Umber Finch Only (`1%–9.9%` on assumed `15M–50M` base) | 0.15 – 1.50 – 4.95 | `findings/antigravity/audit_repro.py` |
| `S2` — Corrected Desktop-Only Exact Union (`U + S − I`, feasible `[containment, disjoint]`) | Low 5.25–5.40 / Mod 19.50–21.00 / High 45.00–49.95 | `findings/antigravity/audit_repro.py` |
| Baseline Restrictive (`assumptions.csv`, audited exact) | 12.19 / 41.13 / 86.87 | `model.py`, `results.csv` |
| `S4` — Hypothetical 13-Day Login-Gated Sift (distinct from Sift's standing window) | 90.67 | `findings/antigravity/audit_repro.py` |
| Baseline Broad (`assumptions.csv`, exact; `p = 50% / 35% / 20%`) | 178.71 / 293.72 / **387.42** | `model.py`, `results.csv` |
| S6 illustrative clipping at the November people estimate | 338.10 | [Antigravity script](../antigravity/audit_repro.py) applies a minimum. The [baseline validator](../../model.py) instead rejects the incompatible inputs. |

---

## 3. Preserved Unresolved Disagreements & Evidence Gaps

1. **`__ssid` cookie lifetime discrepancy:** Anthropic's cookie table (`privacy.claude.com/.../10023541`) lists **13 months**; LiteLoaderCC's inspection of macOS `20.10192.1` JavaScript reports a **4-year** configured expiry. Published lifetime, configured expiry, browser persistence, and server retention remain distinct and unexplained.
2. **Mobile Sift execution & account linkage:** No primary consented Android or iOS packet capture has yet verified whether `api3.siftscience.com` fires natively on routine authenticated sessions or only during login/WebView flows.
3. **Current-build desktop Sift verification:** Direct DNS/TLS attribution of `s-cdn.anthropic.com`, independent replication of `t=` chat-title transmission on current builds, and plan exclusions beyond Claude for Government remain unverified.
4. **Population denominators & overlap:** Anthropic publishes no desktop/mobile account denominators, no Android/iOS split, no dual-OS same-app usage rate, and no web–mobile overlap rate.
5. **Origin of `44.4M`:** Remains unknown without inspecting the original preliminary worksheet formula.
