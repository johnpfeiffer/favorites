---
name: audit-urls
description: Check stored Favorites URLs and alternates for broken links, redirects or false positives. Report findings before repairs.
---

# Audit URLs

Default to a read-only report. For a domains-only request check each host once and label it preliminary. For a full audit run from the repo root with Bash, jq and the built [fav CLI](../../../tools/fav/README.md).

```bash
workdir=$(mktemp -d)
bash .agents/skills/audit-urls/scripts/audit.sh "$workdir"
```

Review `triage.tsv` and `results.json` in that directory. Check coverage against unique `url` and `archivedAt` values. Inspect worker errors before interpreting gaps. Preserve the script's serial Wayback and YouTube lanes.

| Signal | Next action |
| --- | --- |
| 200 or 206 | Check unexpected redirects and empty app shells. Partial content alone is fine. |
| 401/403, 202, 402, challenge | Verify in a browser. A block or paywall alone never proves rot. |
| 429, refusal, timeout | Retry serially. For persistent YouTube throttling check `https://www.youtube.com/oembed?url=<watch-url>`. |
| 5xx | Recheck across days before declaring persistent failure. |
| DNS failure | Confirm twice with serial checks. |
| 404/410 or unrelated destination | Verify the rendered page and search for a move before declaring loss. |

Compare `finalUrl` and `canonical` with the saved work. Ignore misleading homepage canonicals on client-rendered apps and rewritten Wayback canonicals. Distinguish working moves, dead originals retained for provenance, bad alternates and missing works. Verify suspicious redirects manually. For clusters of errors, check for [audit-induced failures](../add-favorite/references/urls.md#bulk-checks).

Report counts by class, confirmed failures, moves, false positives, exclusions and unresolved retries. For requested repairs use [URL recovery](../add-favorite/references/urls.md) and [checks](../add-favorite/SKILL.md#checks-and-pr). Keep bulk repairs separate from new-link PRs.
