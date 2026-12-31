# Source register

All public URLs below were retrieved **2026-12-31**. No private logs, credentials, or personal identifiers are included.

## Primary Vendor & Third-Party Market Sources

1. [Anthropic Help Center — Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), sections on timing (Dec 15–27, 2026), plan scope (`<10%` of Free/Pro/Max/Ultra Desktop), data fields, local files, removal versions, and phones. [Archived copy](https://archiveofai.com/snapshots/2026-12-29-anthropic-claude-desktop-umber-finch-hidden-scanner-1/) is the same disclosure, not independent corroboration.
2. [First Page Sage — Claude Usage Statistics](https://firstpagesage.com/reports/claude-usage-statistics), November 2026 MAU/WAU table (`214.6M` web/desktop, `156.0M` mobile, `16.3M` Claude Code, `338.1M` deduplicated MAU, `186.2M` WAU). Third-party estimates in *people*, not Anthropic account enrollment data.
3. [Glistening Summit observation (Reddit)](https://www.reddit.com/r/ClaudeAI/comments/1ywd1n6/). Author reports configuration and possible submission paths; explicitly lacks live request capture.
4. [Sift observation (Reddit)](https://www.reddit.com/r/Anthropic/comments/1ywt0a6/). Author describes a login request on desktop `20.3155.2`. No independent replication here.
5. [Anthropic Trust Center — Subprocessors](https://trust.anthropic.com/subprocessors). Lists **Sift** (United States; fraud and abuse detection; all products except Claude for Government). Establishes vendor relationship, not per-client execution rates.
6. [Anthropic Privacy Center — What Cookies Does Anthropic Use?](https://privacy.claude.com/en/articles/10023541-what-cookies-does-anthropic-use). Lists `__ssid` as a first-party Necessary/Security cookie on `.anthropic.com` / `.claude.ai` with a published lifespan of **13 months**.

## Independent Technical & Package Analyses

7. [Objective-See (Patrick Wardle) — macOS Umber Finch analysis](https://objective-see.org/blog/blog_0x8B.html). Analysis of macOS ~`19.39161.1`: AES-256-GCM encrypted `umber-finch.bin`, ~37 defined fields, Secure Enclave key check, behavioral event counts, POST `/api/organizations/{org}/device_check_token`, no chat/document/typed-input access.
8. [LiteLoaderCC — Claude Risk Control Report](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md). Windows offline harness on `20.3155.1` (153 native queries / 136-field report JSON), one live `device_check_token` capture (Dec 25), removal verification in `20.3155.2`, and macOS `20.10192.1` Sift script analysis showing a **4-year** configured `__ssid` cookie expiry.
9. [Sysnote — Claude Desktop 20.10192.1 drops "Glistening Summit"](https://sysnote.net/news/claude-desktop-20-10192-1-drops-glistening-summit-a-browser-device-signal-check). Windows installer teardown showing Glistening Summit markers present in `20.3155.2` (Dec 28) and absent in `20.10192.1` (Dec 29), while Sift config (`siftCdnHost: "s-cdn.anthropic.com"`) remained unchanged.
10. [David Bellamy — Claude Sift Beacon Evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence). Single published September 2026 macOS Electron cache artifact showing a `1×1` GIF beacon with a plaintext `t=` conversation title parameter and ~75 fingerprint parameters (no message bodies). Not independently replicated on current builds.

## Supplied Preliminary Material (Reviewed 2026-12-31)

`Anthropic Fingerprinting Exposure Estimate.pdf` §§3–4 supplies the restrictive rows and combined claim. `claude-fingerprinting-exposure-estimate-2026-12-31.pdf` supplies the broad union table. Both are preliminary private modeling documents whose claims of confirmation exceed the evidence reviewed. All numerical operands needed for replication are public in [`assumptions.csv`](assumptions.csv).
