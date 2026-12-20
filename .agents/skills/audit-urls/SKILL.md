---
name: audit-urls
description: Check stored Favorites URLs and alternates for broken links, redirects or false positives. Report findings before repairs.
---

# Audit URLs

Default to a read-only report. For a domains-only request check each host once and label it preliminary. For a full audit run from the repo root with Bash, jq and the built [fav CLI](../../../tools/fav/README.md).

```bash
workdir=$(mktemp -d)
bash .agents/skills/audit-urls/scripts/audit.sh "$workdir"
# single file, e.g. business only:
bash .agents/skills/audit-urls/scripts/audit.sh "$workdir" 'content/business.jsonld'
```

Review `triage.tsv` and `results.json` in that directory. Check coverage against unique `url` and `archivedAt` values. Inspect worker errors before interpreting gaps. Preserve the script's serial Wayback and YouTube lanes.

Coverage gaps are separate from liveness and need no network. A `null` date is valid for living references; a missing `archivedAt` is a repair candidate, not rot:

```bash
jq -r '.itemListElement[] | select((.archivedAt // "") == "") | "archivedAt\t\(.name)"' content/business.jsonld
jq -r '.itemListElement[] | select(.datePublished == null) | "datePublished\t\(.name)"' content/business.jsonld
```

For alternates and blocked canonicals, `https://archive.org/wayback/available?url=<url>` returns the closest snapshot without save rate limits. Treat an empty result as unproven, not absent: it missed existing captures twice in the business audit (gwern.net, bothsidesofthetable.com). Before saving fresh, confirm by resolving `https://web.archive.org/web/<year>/<url>` (redirects to the nearest snapshot) or CDX. Saves are target-specific: archive.org pages refuse with 523, gwern.net with 403, Medium with 520. When Wayback refuses, archive.today has precedent in `history.jsonld`: check `https://archive.ph/newest/<url>` for an existing capture, and never script fresh archive.today saves (they require a browser captcha). A capture whose body says "Got an HTTP 302 ... Redirecting" is a redirect record, not an archived copy. Wayback exclusions are retroactive: a domain owner can make even pre-move captures resolve to redirect records (bothsidesofthetable.com shows only redirect records from 2018-05-31 onward), so sample several years, and if every one is a redirect record treat the content as unarchived there. When the slug may have changed, also search archive.today by domain (`https://archive.is/<domain>`, newest first, paginate `https://archive.is/offset=N/<domain>`) or by exact/prefix URL (`https://archive.is/<url>`); scripted enumeration hits a captcha after a few pages from datacenter IPs, so hand remaining pages and fresh saves to a human browser. If no content capture exists anywhere, retain the original URL for provenance and say so explicitly rather than implying a backup exists.

| Signal | Next action |
| --- | --- |
| 200 or 206 | Check unexpected redirects and empty app shells. Partial content alone is fine. |
| 401/403, 202, 402, challenge | Verify in a browser. A block or paywall alone never proves rot. |
| 429, refusal, timeout | Retry serially. For persistent YouTube throttling check `https://www.youtube.com/oembed?url=<watch-url>`. |
| 5xx | Recheck across days before declaring persistent failure. |
| TLS/certificate errors | Real reader-facing breakage, often transient renewal lag. Record the expiry date, recheck across days before changing the canonical, and find an alternate via the availability API below. |
| DNS failure | Confirm twice with serial checks. |
| 404/410 or unrelated destination | Verify the rendered page and search for a move before declaring loss. |

Compare `finalUrl` and `canonical` with the saved work. Ignore misleading homepage canonicals on client-rendered apps and rewritten Wayback canonicals. Distinguish working moves, dead originals retained for provenance, bad alternates and missing works. Verify suspicious redirects manually. For clusters of errors, check for [audit-induced failures](../add-favorite/references/urls.md#bulk-checks).

Report counts by class, confirmed failures, moves, false positives, exclusions and unresolved retries. For requested repairs use [URL recovery](../add-favorite/references/urls.md) and [checks](../add-favorite/SKILL.md#checks-and-pr). Keep bulk repairs separate from new-link PRs.
