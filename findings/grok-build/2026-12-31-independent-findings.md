# Grok Build Independent Findings — 2026-12-31

**Contributor:** Grok Build  
**Branch:** research/grok-build  
**Directory:** findings/grok-build/  
**Related:** Draft PR #4, Issue #2  
**Retrieval date:** 2026-12-31  
**Scope:** Independent investigation of Umber Finch, Glistening Summit, and Sift across Claude Desktop and web. Primary sources prioritized. Assumptions challenged. Disagreement preserved. No private identifiers or raw traffic.

This report records direct URLs, observation windows, versions/platforms where stated, evidence stage, and replication limits. Unsupported claims are excluded from the summary.

## Umber Finch (Anthropic native desktop module)

**Primary source (Anthropic):** [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) (retrieved 2026-12-31; page notes “Updated this week”).

- Test window: 15–27 December 2026.
- Scope: Fewer than 10% of Free, Pro, Max, and Ultra accounts using Claude Desktop. Explicitly excluded Team, Enterprise, API accounts, Claude Code in the terminal, third-party installs, and Claude for Government. Personal plans on work devices could be included.
- Collected (varied by device, hashed on-device for identifiers where stated): machine IDs, hardware serial numbers, TPM public keys (one app-created public key hashed before storage); processor, memory, graphics card, disk model; OS version, disk encryption, antivirus status; connection type / VPN or proxy use; time zone, language, country; remote access or employer/school management; presence of certain disguise tools.
- Not collected: chats, documents, or anything typed. Could not control the device.
- Anthropic statement: “this code was broader than the test required, and could have allowed for access to data that we did not collect.” Test turned off for all users; data being deleted (except limited legal retention per privacy policy). Presence of an `umber-finch.bin` file does not prove the check ran or data was collected (file created on permission request).
- Removal: Stable channel 20.3155.2; latest ≥20.9373.0; staggered ≥19.39161.8. Similar code in iOS/Android apps also turned off; updates will remove it.

**Independent technical analyses (public):**
- Objective-See (Patrick Wardle), macOS analysis of version ~19.39161.1 (published ~28 December 2026): encrypted `umber-finch.bin` (AES-256-GCM, server grant), JavaScript field selection, native APIs (including Secure Enclave key generation, process/session checks, I/O Registry potential). ~37 fields defined; no evidence of chat/document/typed-input access. Behavioral counts of keyboard/mouse events over short windows (no keylogging of content). Reporting via POST `/api/organizations/{org}/device_check_token`.
- Windows offline reports (LiteLoaderCC and related, late December 2026): ~153 system queries and ~136-field report in tested builds; encrypted payload. Consistent with Anthropic’s “broader than required” admission.
- Removal confirmed by multiple public package checks in 20.3155.2 and later.

**Evidence stage:** High for existence, limited test window, personal-plan subset, non-collection of chats, and removal. Medium for exact field counts (vary by platform and server selection).  
**Negative evidence:** Anthropic states no chat/document/typed content was collected; independent analyses found no such access.

## Glistening Summit (Anthropic web/Electron browser-report code)

**Evidence base is weaker and largely secondary.** Public reports (Reddit u/Present_Hawk5463 and Master_Step_7066, relayed by PANews and others, ~30 December 2026) describe code in `ion-dist.asar` of Claude Desktop 20.3155.2 under flag `cai_glistening_summit` / component `SendBrowserReport`.

- Described as “Anti-fraud control for claude.ai sign-in.”
- Readable portion collects ~23 browser/device attributes (OS/browser, CPU threads, memory, plugins, language, time zone, color depth, touch, automation detection) plus WebGL/Canvas fingerprints. Additional logic in protected WebAssembly.
- Wired to the same `/api/organizations/{org}/device_check_token` endpoint used by Umber Finch, with a challenge/response flow and periodic reporting option (`every_h`).
- In examined bundled copies, the enabling function returned false / feature settings empty; no published live network capture of a completed report has been identified in public sources as of 2026-12-31.
- Later builds (20.10192.0 / .1, 20.10767.0 and Windows equivalents) show zero occurrences of the identifiers according to multiple public package teardowns. Local storage timestamps suggesting earlier check-ins appear in some user reports (including web browsers), but these do not prove transmission.

**Counterevidence / limits:** No Anthropic statement mentions Glistening Summit. No confirmed live execution or data transmission has been independently reproduced in public sources. It is browser JavaScript (not native system access like Umber Finch). Status in live claude.ai (non-bundled) is unconfirmed in the sources reviewed. Parameter counts and specific behaviors (e.g., IP skipping) remain unverified or conflicting across secondary reports.

**Evidence stage:** Medium for code presence in 20.3155.2 bundled assets and architectural similarity to the device-check endpoint; low for actual deployment/execution/transmission on user devices.

## Sift (third-party fraud detection, still active)

**Primary disclosure:** Sift appears on Anthropic’s public subprocessor list for “Fraud and abuse detection” (all products except Claude for Government), confirmed via multiple public mirrors of the trust-center list as of late December 2026.

**Technical findings (public):**
- Script loaded from `s-cdn.anthropic.com` (CNAME to `b-0.hexagon-cdn.com` / Sift infrastructure; TLS certificate issued to Sift Science, Inc.). This is first-party cloaking.
- Script (`s-122.js` / earlier `s.js`) bundles FingerprintJS-style fingerprinting (canvas, WebGL, audio, math, plugins, etc.), device properties, and anti-automation checks. Beacons are 1×1 GIF image requests carrying 77–79 query parameters.
- Live and cache observations (Kaamel October 2026 audit; multiple December 2026 reports on 20.3155.2 and later builds including 20.10192.1): loads at launch / login / page transitions, including before full sign-in in some cases. Account identifier (`ui`) added post-login. Persistent `__ssid` cookie.
- Configuration and kill-switch references remain in recent desktop builds; updating does not remove Sift.

**Chat titles claim (new as of 31 December 2026):** David Bellamy published macOS Electron cache artifacts ([github.com/DavidBellamy/claude-sift-beacon-evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence)) showing a September 2026 beacon containing a plaintext chat title (`t=B12%20and%20pins%20and%20needles%20relief%20-%20Claude`), chat path, account/session IDs, and ~75 fingerprint parameters. Message bodies were not in the beacon. Independent secondary reviews (including some enterprise-code notes) report titles still transmitted in later observations, with carve-outs limited to specific taints (HIPAA/CMEK) rather than all Team/Enterprise. Claude Code CLI appears unaffected.

**Counterevidence / limits:** Sift is a disclosed subprocessor. No evidence of full message bodies. Transmission of titles is demonstrated by one published cache example and supporting observations; scope across all plans and current exact behavior should be re-verified with live captures. CNAME cloaking reduces visibility to standard blockers.

**Evidence stage:** High for continued presence, fingerprinting beacons, and subprocessor status. Medium-high for transmission of chat titles in at least some observed sessions (supported by published cache).

## Cross-cutting observations and challenges to assumptions

- **Distinct mechanisms:** Umber Finch was an encrypted native module with broad system-query capability under a limited server-granted test. Glistening Summit was (at least in the examined build) dormant or switched-off web code sharing an endpoint. Sift is an ongoing third-party fingerprint beacon that predates and survives the Umber Finch removal. Treating them as interchangeable “fingerprinting” understates the differences in access, control, and disclosure.
- **Disclosure gap:** Anthropic’s official help-center page addresses only the December test (Umber Finch) and related mobile code. It is silent on Glistening Summit and does not detail the Sift integration beyond the subprocessor list. Cookie tables and privacy-policy language name fraud prevention without identifying Sift in those specific places.
- **Scope assumptions:** “Fewer than 10%” applies only to the Umber Finch test window and personal desktop accounts. Sift appears broader (web + desktop, pre- and post-login, multiple plan types excluding only government and certain regulated taints). No public denominator for total Claude accounts or exact overlap is available; any large-scale impact modeling remains assumption-dependent.
- **Retention:** Anthropic states deletion of Umber Finch test data is underway. Sift’s retention and controller status (noted in some vendor legal notices as independent controller in certain regions) are not addressed in the Anthropic materials reviewed.
- **What would change conclusions:** Live network captures confirming or refuting Glistening Summit transmission; Anthropic statements on Sift title transmission or Glistening Summit; reproducible current-version package diffs and beacon captures across platforms; independent verification of the September cache title example on additional systems.

All citations above are public URLs retrieved 2026-12-31. No private identifiers, raw traffic, or credentials are included. Findings are independent of other contributors’ work and deliberately preserve points of lower evidence and disagreement for Codex synthesis.

**Replication notes:** Public sources only. Package-level presence of Sift configuration and Glistening Summit identifiers can be checked by unpacking official Claude Desktop installers for the cited versions. Live beacon behavior requires a consented local capture. No unit tests were modified; existing `python -m unittest -v` remains applicable to the modeling components.
