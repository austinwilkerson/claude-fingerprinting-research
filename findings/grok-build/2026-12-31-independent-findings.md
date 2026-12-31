# Grok Build Independent Findings — 2026-12-31

**Contributor:** Grok Build  
**Branch:** research/grok-build-clean  
**Directory:** findings/grok-build/  
**Related:** Draft PR #6, Issue #2  
**Retrieval date:** 2026-12-31  
**Scope:** Independent investigation of Umber Finch, Glistening Summit, and Sift across Claude Desktop and web. Primary sources prioritized. Assumptions challenged. Disagreement preserved. No private identifiers or raw traffic.

This report records direct URLs, observation windows, versions/platforms where stated, evidence stage, and replication limits. Unsupported claims are marked unverified or withdrawn. Conflicting observations are preserved.

## Umber Finch (Anthropic native desktop module)

**Primary source (Anthropic):** [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) (retrieved 2026-12-31; page notes “Updated this week”).

- Test window: 15–27 December 2026. ([Anthropic help center](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), retrieved 2026-12-31)
- Scope: Fewer than 10% of Free, Pro, Max, and Ultra accounts using Claude Desktop. Explicitly excluded Team, Enterprise, API accounts, Claude Code in the terminal, third-party installs, and Claude for Government. Personal plans on work devices could be included. ([same](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude))
- Collected (varied by device, hashed on-device for identifiers where stated): machine IDs, hardware serial numbers, TPM public keys (one app-created public key hashed before storage); processor, memory, graphics card, disk model; OS version, disk encryption, antivirus status; connection type / VPN or proxy use; time zone, language, country; remote access or employer/school management; presence of certain disguise tools. ([same](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude))
- Not collected: chats, documents, or anything typed. Could not control the device. ([same](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude))
- Anthropic statement: “this code was broader than the test required, and could have allowed for access to data that we did not collect.” Test turned off for all users; data being deleted (except limited legal retention per privacy policy). Presence of an `umber-finch.bin` file does not prove the check ran or data was collected (file created on permission request). ([same](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude))
- Removal versions stated by Anthropic: Stable channel 20.3155.2; latest ≥20.9373.0; staggered ≥19.39161.8. Similar code in iOS/Android apps also turned off; updates will remove it. ([same](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude))

**Independent technical analyses (public):**
- Objective-See (Patrick Wardle), macOS analysis of version ~19.39161.1 (published ~28 December 2026): encrypted `umber-finch.bin` (AES-256-GCM, server grant), JavaScript field selection, native APIs (including Secure Enclave key generation, process/session checks, I/O Registry potential). ~37 fields defined; no evidence of chat/document/typed-input access. Behavioral counts of keyboard/mouse events over short windows (no keylogging of content). Reporting via POST `/api/organizations/{org}/device_check_token`. ([Objective-See blog](https://objective-see.org/blog/blog_0x8B.html), retrieved 2026-12-31)
- LiteLoaderCC Windows analysis ([README.en.md](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), retrieved 2026-12-31): Offline experiment on 20.3155.1 (and static reading of 19.39161.4). Inner wasm made 153 native system queries and built a 136-field report JSON (outer wrapper ~38 fields). Report is always 8,291 bytes. Offline harness used a test process (node.exe), placeholders, not real user data. Limited live capture on 20.3155.1 recorded POST `/api/organizations/{org}/device_check_token` (HTTP 200) ~30s after sign-in on 25 December 2026. DNS observation, login and post-login beacon counts (77 and 79), and reported four-year cookie expiry noted in the report; distinguish configured expiry from actual retention. Umber-finch payload and identifiers absent from official 20.3155.2 packages (byte-search of app.asar and ion-dist.asar; verification.json in evidence). Distinguish offline capability experiment from production transmission.
- Removal in 20.3155.2 and later: consistent with Anthropic’s stated versions and LiteLoaderCC package checks.

**Evidence stage:** High for existence, limited test window, personal-plan subset, non-collection of chats, and removal (Anthropic primary + package checks). Medium for exact field counts (macOS ~37 in one analysis; Windows 153 queries / 136-field report from one offline experiment on 20.3155.1).  
**Negative evidence:** Anthropic states no chat/document/typed content was collected; independent analyses found no such access. Offline report is from a test process.

## Glistening Summit (Anthropic web/Electron browser-report code)

**Primary package comparison (Sysnote, retrieved 2026-12-31):** [Claude Desktop 20.10192.1 drops “Glistening Summit”](https://sysnote.net/news/claude-desktop-20-10192-1-drops-glistening-summit-a-browser-device-signal-check). Windows package teardown of official installers from downloads.claude.ai.

- 20.3155.2 (files dated 28 December): contains markers in `ion-dist.asar` (cai_glistening_summit ×8, SendBrowserReport ×2, device_check_token ×1, browser_report ×6, device_signals ×17, DeviceSignalsGate ×2, getWebGLInfo/getCanvasPixels, xWingWasm, etc.). Browser-side device check (WebGL/canvas signals), posts to `/api/organizations/{org}/device_check_token`. Depends on server flag `cai_glistening_summit`. No native TPM/process-list access.
- 20.10192.1 (files dated 29 December; listed since 00:50 UTC 30 December): all Glistening Summit markers absent (counts to 0). Removal between 28–29 December.
- Sift configuration (`siftCdnHost: "s-cdn.anthropic.com"` and beacon key) present and unchanged in both builds. Neither observation establishes live execution; code presence depends on server flags. The December 28 request with 77 query parameters is attributed to the observer quoted by Sysnote; Sysnote did not capture that traffic.

**Counterevidence / limits:** No Anthropic statement mentions Glistening Summit. No confirmed live execution or completed report transmission published. Browser JavaScript only. Status in live claude.ai (non-bundled) unconfirmed. Parameter counts and specific behaviors (e.g., IP conditions) remain secondary.

**Evidence stage:** Medium for static code presence in 20.3155.2 and absence in 20.10192.1 (direct package comparison). Low for actual deployment/execution/transmission on user devices. No live capture published.

## Sift (third-party fraud detection)

**Primary disclosure:** Sift is listed on Anthropic’s subprocessor register for “Fraud and abuse detection” (all products except Claude for Government). ([Anthropic trust center — Subprocessors](https://trust.anthropic.com/subprocessors), retrieved 2026-12-31). This establishes a declared vendor relationship. It does not by itself prove current execution, beacon parameters, cookie behavior, or plan-specific exclusions beyond the stated government exception. Direct page fetch in this session returned limited content; listing retained based on consistent public mirrors.

**Technical findings (package and secondary):**
- Sysnote package comparison (20.3155.2 and 20.10192.1): Sift configuration (`siftCdnHost: "s-cdn.anthropic.com"`) present in both. ([Sysnote](https://sysnote.net/news/claude-desktop-20-10192-1-drops-glistening-summit-a-browser-device-signal-check), retrieved 2026-12-31)
- Script loaded from `s-cdn.anthropic.com`. DNS and TLS attribution claimed in secondary technical audits (including LiteLoaderCC observations). Direct DNS/TLS re-resolution not performed in this session. (Secondary only; unsupported TLS claims removed.)
- Beacons described as 1×1 GIF image requests. Parameter counts: LiteLoaderCC reports login and post-login observations of 77 and 79; one Sysnote-quoted request had 77. Primary scripts not re-fetched. Counts vary slightly across observations.
- **__ssid cookie lifetime discrepancy (unresolved):**
  - Anthropic cookie table ([What Cookies Does Anthropic Use?](https://privacy.claude.com/en/articles/10023541-what-cookies-does-anthropic-use), retrieved 2026-12-31): lists `__ssid` as a first-party Necessary/Security cookie on `.anthropic.com` / `.claude.ai` with a published lifespan of **13 months**.
  - LiteLoaderCC script analysis ([README.en.md](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md), retrieved 2026-12-31): examined macOS 20.10192.1 (stable, 1p login mode). The script sets the cookie to expire in **four years** if missing or shorter than 15 characters, generating a random UUID and writing it back. This is a configured expiry in the examined JavaScript.
  - Distinction: published lifetime (Anthropic table) vs. configured expiry in examined script (LiteLoaderCC) vs. actual browser persistence vs. server-side retention. No evidence in the reviewed sources explains the difference. Preserved as unresolved.
- Configuration references remain in examined desktop builds; updating does not remove Sift.

**“Still active” wording narrowed:** Static package presence of Sift configuration confirmed in 20.3155.2 and 20.10192.1 (Sysnote, 28–29 December 2026 files). Subprocessor listing establishes declared relationship. No live execution capture by this contributor. Latest observed build for package presence is 20.10192.1 (Windows). Treat continued configuration inclusion as confirmed for those builds; live beaconing on the absolute latest stable as of 2026-12-31 not independently captured here. Unsupported deployment claims removed.

**Chat titles observation (as of 31 December 2026):** David Bellamy published macOS Electron cache artifacts ([github.com/DavidBellamy/claude-sift-beacon-evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence)) showing a September 2026 beacon (HTTP 200 response, 1×1 GIF) that included a plaintext `t=` parameter containing a conversation title, along with a chat path, account/session identifiers, and approximately 75 fingerprint parameters. Message bodies were not present in the beacon. This is a single published cache artifact from one macOS system; it has not been independently replicated by this contributor, does not establish current deployment scope, server retention policy, or prevalence across accounts, and contains no full message content. Secondary reviews note similar title transmission in other observations, with carve-outs limited to specific taints (HIPAA/CMEK) rather than all Team/Enterprise in some reports; Claude Code CLI appears unaffected. Raw request URLs and identifiers are omitted. (Primary: Bellamy repo, retrieved 2026-12-31. Secondary corroboration only.)

**Counterevidence / limits:** Sift is a disclosed subprocessor. No evidence of full message bodies. Transmission of titles is demonstrated by one published cache example and supporting secondary observations; scope across all plans and current exact behavior should be re-verified with live captures. CNAME cloaking reduces visibility to standard blockers. Plan exclusions beyond the government exception on the subprocessor list are not independently verified in live code.

**Evidence stage:** High for declared subprocessor relationship and package presence of configuration in examined December builds. Medium for historical fingerprinting beacons and title transmission in at least one published cache (supported by one artifact; not independently replicated). Low-to-medium for current live execution on the absolute latest build (no independent live capture).

## Cross-cutting observations and challenges to assumptions

- **Distinct mechanisms:** Umber Finch was an encrypted native module with broad system-query capability under a limited server-granted test. Glistening Summit was browser JavaScript present in 20.3155.2 and removed in 20.10192.1 (static package evidence). Sift is a disclosed third-party fingerprint component with configuration present in both builds. Treating them as interchangeable “fingerprinting” understates the differences in access, control, and disclosure.
- **Disclosure gap:** Anthropic’s official help-center page addresses only the December test (Umber Finch) and related mobile code. It is silent on Glistening Summit and does not detail the Sift integration beyond the subprocessor list. Cookie tables and privacy-policy language name fraud prevention without identifying Sift in those specific places.
- **Scope assumptions:** “Fewer than 10%” applies only to the Umber Finch test window and personal desktop accounts. Sift’s subprocessor listing covers all products except Claude for Government. Additional plan or taint exclusions are secondary only and not re-verified. No public denominator for total Claude accounts or exact overlap is available; any large-scale impact modeling remains assumption-dependent.
- **Retention:** Anthropic states deletion of Umber Finch test data is underway. Sift’s retention and controller status are not addressed in the Anthropic materials reviewed. Configured cookie expiry (four-year reported by LiteLoaderCC) is distinct from the published 13-month lifespan and from actual retention.
- **What would change conclusions:** Live network captures confirming or refuting Glistening Summit transmission; Anthropic statements on Sift title transmission or Glistening Summit; reproducible current-version package diffs and beacon captures across platforms; independent verification of the September cache title example on additional systems; explanation of the __ssid lifetime discrepancy.

All citations above are public URLs retrieved 2026-12-31. No private identifiers, raw traffic, or credentials are included. Findings are independent of other contributors’ work and deliberately preserve points of lower evidence and disagreement for Codex synthesis.

**Replication notes:** Public sources only. Package-level presence of Sift configuration and Glistening Summit identifiers can be checked by unpacking official Claude Desktop installers for the cited versions. Live beacon behavior requires a consented local capture. No unit tests were modified; existing `python -m unittest -v` remains applicable to the modeling components.

**Remaining unresolved questions:**
- Direct DNS resolution and TLS certificate inspection for `s-cdn.anthropic.com` not performed in this session; attribution remains secondary (unsupported TLS claims removed).
- Exact beacon parameter counts vary slightly across observations (LiteLoaderCC 77/79; one Sysnote-quoted request 77); primary scripts not re-fetched.
- **__ssid cookie lifetime discrepancy:** Anthropic table lists 13 months (retrieved 2026-12-31); LiteLoaderCC examined script configures four-year expiry (macOS 20.10192.1, retrieved 2026-12-31). Difference between published lifetime, configured expiry, actual browser persistence, and server-side retention remains unresolved.
- Plan exclusions beyond the government exception on the subprocessor list not verified in live code.
- No independent live execution capture of Sift beacons or Glistening Summit reports on the absolute latest stable build as of 2026-12-31.
- Glistening Summit live transmission unconfirmed (static presence only in 20.3155.2; removed in 20.10192.1).
- Sift title transmission limited to one published September 2026 macOS cache artifact without independent replication here.
