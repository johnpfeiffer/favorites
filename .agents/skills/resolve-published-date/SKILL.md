---
name: resolve-published-date
description: Find or verify datePublished for a link, episode, talk, book or paper. Resolve conflicting evidence and uncertain dates.
---

# Resolve a published date

Use **initial distribution**. Prefer the original event, airing or edition over an upload, re-release or migration. Return the date and evidence. Store a verified day as `YYYY-MM-DD`, a known month as `YYYY-MM-01`, and a year alone or unverifiable date as `null`. State month precision and proxies explicitly.

| Resource | Date to use |
| --- | --- |
| Living homepage, index, README, wiki, evolving docs or textbook | `null`. Stop here. |
| Live talk, panel, lecture or its transcript | Event date from program or recording. If unavailable, identify upload date as a fallback. |
| Interview on audio and video, transcript or rerun | Original podcast release. For Apple canonicals use wide release over paid early access. For feed or mirror resolution use [episode lookup](references/episodes.md). |
| Book or paper | Original publication, journal issue or conference. Check the artifact, publisher or library record. |
| Article or post | Original byline or first publication line. Check chronology. A migration can restamp a decade-old essay. A postmortem cannot predate its outage. |

## Gather evidence only as needed

1. Run `tools/fav/fav date --offline <url>...` for URL/filename dates and indexed episodes. For unresolved links run `tools/fav/fav date <url>...`. Use `--force` to investigate suspect day matches. Reuse candidates already gathered.
2. Prefer a date printed on the work over metadata. Check JSON-LD `datePublished`, `dateCreated`, `article:published_time` and relevant `time` elements against the byline. Exclude sidebars, update stamps, file creation times and archive banners. On Medium, distrust conflicting epoch and Open Graph values. For YouTube, search the video ID if blocked. oEmbed identifies the video but gives no date.
3. For blocked pages follow [URL recovery](../add-favorite/references/urls.md) and inspect the saved HTML. For academic work match Crossref title and DOI, then read `issued.date-parts`. For ACM Queue the DOI suffix must match the article ID. Check publisher, MARC or issue records for missing months. A bestseller debut may support a release month.
4. For versioned work inspect the source file's first commit. For an undated blog use the first matching HN submission month only as a disclosed estimate. An earliest Wayback capture establishes existence by that date, never publication.
5. Report conflicts, reissues, upload lag and missing evidence in the PR. When filling missing dates, require an explicit JSON `"datePublished": null` at write time. Preserve living nulls and known dates unless correcting them by request. For date-only work compare by URL and verify only requested `datePublished` fields changed. Run the [content checks](../add-favorite/SKILL.md#checks-and-pr).
