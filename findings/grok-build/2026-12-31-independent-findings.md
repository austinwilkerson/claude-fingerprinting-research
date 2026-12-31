# Grok Build Independent Findings — 2026-12-31

**Contributor:** Grok Build  
**Branch:** research/grok-build  
**Directory:** findings/grok-build/  
**Related:** Draft PR #4, Issue #2  
**Retrieval date:** 2026-12-31  
**Scope:** Independent investigation of Umber Finch, Glistening Summit, and Sift across Claude Desktop and web. Primary sources prioritized. Assumptions challenged. Disagreement preserved. No private identifiers or raw traffic.

This report records direct URLs, observation windows, versions/platforms where stated, evidence stage, and replication limits. Unsupported claims are marked unverified or withdrawn. Conflicting observations are preserved. Where a source could not be directly re-fetched in this session, the claim is labeled as secondary or unresolved.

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
- Windows field counts (~153 system queries / ~136-field report in tested builds): secondary summaries of LiteLoaderCC and related offline analyses, late December 2026. Primary write-up not re-fetched in this session. Field counts are platform- and server-selection dependent and treated as secondary pending direct verification. (Unresolved primary link.)
- Removal in 20.3155.2 and later: consistent with Anthropic’s stated versions. Multiple public package teardowns claimed confirmation; primary comparison artifacts not re-fetched here. Treated as secondary corroboration of Anthropic’s removal timeline.

**Evidence stage:** High for existence, limited test window, personal-plan subset, non-collection of chats, and removal (Anthropic primary). Medium for exact field counts (macOS ~37 in one published analysis; Windows higher counts secondary only).  
**Negative evidence:** Anthropic states no chat/document/typed content was collected; independent analyses found no such access.

## Glistening Summit (Anthropic web/Electron browser-report code)

**Evidence base is weaker and largely secondary.** Public secondary reports (Reddit u/Present_Hawk5463 and Master_Step_7066, relayed by PANews and others, ~30 December 2026) describe code in `ion-dist.asar` of Claude Desktop 20.3155.2 under flag `cai_glistening_summit` / component `SendBrowserReport`. Primary Reddit threads and package diffs not re-fetched in this session. Treat as unresolved secondary hypothesis pending direct confirmation.

- Described as “Anti-fraud control for claude.ai sign-in.” (Secondary reports only; unverified here.)
- Readable portion collects ~23 browser/device attributes plus WebGL/Canvas fingerprints. Additional logic in protected WebAssembly. (Secondary; exact attribute list unverified.)
- Wired to the same `/api/organizations/{org}/device_check_token` endpoint used by Umber Finch, with a challenge/response flow and periodic reporting option (`every_h`). (Secondary reports only.)
- In examined bundled copies, the enabling function returned false / feature settings empty; no published live network capture of a completed report has been identified in public sources as of 2026-12-31. (Secondary package checks.)
- Later builds (20.10192.0 / .1, 20.10767.0 and Windows equivalents) show zero occurrences of the identifiers according to multiple public package teardowns. Local storage timestamps suggesting earlier check-ins appear in some user reports (including web browsers), but these do not prove transmission. (Secondary teardowns; timestamps do not confirm server receipt. Primary diffs not re-fetched.)

**Counterevidence / limits:** No Anthropic statement mentions Glistening Summit. No confirmed live execution or data transmission has been independently reproduced in public sources. It is browser JavaScript (not native system access like Umber Finch). Status in live claude.ai (non-bundled) is unconfirmed. Parameter counts and specific behaviors remain unverified or conflicting across secondary reports.

**Evidence stage:** Low-to-medium for code presence in 20.3155.2 bundled assets (secondary package analysis only); low for actual deployment/execution/transmission on user devices. No live capture published. Claims about flag behavior and reporting paths remain secondary until primary package or capture evidence is re-verified.

## Sift (third-party fraud detection)

**Primary disclosure:** Sift is listed on Anthropic’s subprocessor register for “Fraud and abuse detection” (all products except Claude for Government). ([Anthropic trust center — Subprocessors](https://trust.anthropic.com/subprocessors), retrieved 2026-12-31). This establishes a declared vendor relationship. It does not by itself prove current execution, beacon parameters, cookie behavior, or plan-specific exclusions beyond the stated government exception.

**Technical findings (public secondary sources; not independently re-resolved in this session):**
- Script loaded from `s-cdn.anthropic.com` (CNAME to Sift-related infrastructure; TLS certificate issued to Sift Science, Inc.). First-party cloaking claimed in secondary technical audits, December 2026. Direct DNS/TLS re-resolution not performed here. (Secondary only.)
- Script bundles FingerprintJS-style fingerprinting. Beacons described as 1×1 GIF image requests carrying ~77–79 query parameters. (Kaamel October 2026 audit; multiple December 2026 secondary reports on builds including 20.3155.2 and 20.10192.1. Parameter counts vary slightly across observations. Primary scripts not re-fetched.)
- Observations of loads at launch / login / page transitions, including before full sign-in in some cases. Persistent `__ssid` cookie noted in secondary reports and in Anthropic cookie tables as a security-related cookie without naming Sift. (Secondary; cookie table not re-fetched here.)
- Configuration references remain in recent desktop builds according to package teardowns; updating does not remove Sift. (Secondary package analysis.)

**“Still active” wording narrowed:** Static package presence and subprocessor listing confirm continued inclusion of Sift-related configuration in builds examined through late December 2026 (including reports on 20.10192.1). No live execution capture by this contributor is included. Latest observed build and platform for live beaconing are not independently verified here. Treat continued execution as high-confidence for historical observations and secondary package presence, but not as a confirmed live capture on the absolute latest stable build as of 2026-12-31.

**Chat titles observation (as of 31 December 2026):** David Bellamy published macOS Electron cache artifacts ([github.com/DavidBellamy/claude-sift-beacon-evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence)) showing a September 2026 beacon (HTTP 200 response, 1×1 GIF) that included a plaintext `t=` parameter containing a conversation title, along with a chat path, account/session identifiers, and approximately 75 fingerprint parameters. Message bodies were not present in the beacon. This is a single published cache artifact from one macOS system; it has not been independently replicated by this contributor, does not establish current deployment scope, server retention policy, or prevalence across accounts, and contains no full message content. Secondary reviews note similar title transmission in other observations, with carve-outs limited to specific taints (HIPAA/CMEK) rather than all Team/Enterprise in some reports; Claude Code CLI appears unaffected. Raw request URLs and identifiers are omitted. (Primary: Bellamy repo, retrieved 2026-12-31. Secondary corroboration only.)

**Counterevidence / limits:** Sift is a disclosed subprocessor. No evidence of full message bodies. Transmission of titles is demonstrated by one published cache example and supporting secondary observations; scope across all plans and current exact behavior should be re-verified with live captures. CNAME cloaking reduces visibility to standard blockers. Plan exclusions beyond the government exception on the subprocessor list are not independently verified in live code.

**Evidence stage:** High for declared subprocessor relationship (direct Anthropic register). Medium for historical fingerprinting beacons and title transmission in at least one published cache (supported by one artifact; not independently replicated). Low-to-medium for current live execution on the absolute latest build (package presence secondary; no live capture by this contributor).

## Cross-cutting observations and challenges to assumptions

- **Distinct mechanisms:** Umber Finch was an encrypted native module with broad system-query capability under a limited server-granted test. Glistening Summit was (at least in the examined build) dormant or switched-off web code sharing an endpoint (secondary evidence only). Sift is a disclosed third-party fingerprint component that predates and survives the Umber Finch removal. Treating them as interchangeable “fingerprinting” understates the differences in access, control, and disclosure.
- **Disclosure gap:** Anthropic’s official help-center page addresses only the December test (Umber Finch) and related mobile code. It is silent on Glistening Summit and does not detail the Sift integration beyond the subprocessor list. Cookie tables and privacy-policy language name fraud prevention without identifying Sift in those specific places.
- **Scope assumptions:** “Fewer than 10%” applies only to the Umber Finch test window and personal desktop accounts. Sift’s subprocessor listing covers all products except Claude for Government. Additional plan or taint exclusions are secondary only and not re-verified. No public denominator for total Claude accounts or exact overlap is available; any large-scale impact modeling remains assumption-dependent.
- **Retention:** Anthropic states deletion of Umber Finch test data is underway. Sift’s retention and controller status are not addressed in the Anthropic materials reviewed.
- **What would change conclusions:** Live network captures confirming or refuting Glistening Summit transmission; Anthropic statements on Sift title transmission or Glistening Summit; reproducible current-version package diffs and beacon captures across platforms; independent verification of the September cache title example on additional systems; direct re-fetch of Windows LiteLoaderCC analysis and Glistening Summit package diffs.

All citations above are public URLs retrieved 2026-12-31. No private identifiers, raw traffic, or credentials are included. Findings are independent of other contributors’ work and deliberately preserve points of lower evidence and disagreement for Codex synthesis.

**Replication notes:** Public sources only. Package-level presence of Sift configuration and Glistening Summit identifiers can be checked by unpacking official Claude Desktop installers for the cited versions. Live beacon behavior requires a consented local capture. No unit tests were modified; existing `python -m unittest -v` remains applicable to the modeling components.

**Remaining unresolved gaps (explicit):**
- Primary link to original Windows LiteLoaderCC (or equivalent) analysis for ~153-query / ~136-field counts not re-fetched; claim remains secondary.
- Primary package comparison diffs for Glistening Summit flag, reporting path, and version-specific absence in later builds not re-fetched; claims remain secondary/unverified pending direct confirmation.
- Direct DNS resolution and TLS certificate inspection for `s-cdn.anthropic.com` not performed in this session; attribution remains secondary.
- Beacon parameter counts, cookie behavior, and login-timing observations remain secondary (Kaamel and December reports); not independently re-captured.
- Latest absolute stable build for confirmed live Sift execution not independently verified; “still active” narrowed to package presence + historical observations.
- Glistening Summit live transmission unconfirmed.
- Sift title transmission limited to one published September 2026 macOS cache artifact without independent replication here.
- Exact current plan exclusions for Sift beyond the public subprocessor list not verified in live code.
