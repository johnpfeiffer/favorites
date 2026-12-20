---
name: add-favorite
description: Add new links to Favorites, review placement, or move selected JSON-LD entries between categories.
---

# Add or reclassify a favorite

Help readers find, choose and revisit a worthwhile resource. Judge new entries in this order.

1. **Destination.** The link must open the intended work. If identity or access remains unresolved after recovery, hold that entry and report why. A successful HTTP response alone is insufficient.
2. **Title.** Readers can tell what they will learn and whose perspective they will get.
3. **Tags.** Readers can find this item beside relevant resources, even across categories.
4. **Backup.** Seek a verified second route to the same work. Report missing coverage without blocking a valid original.
5. **Context.** Verify the original date, key people and organizations where possible. Leave uncertainty explicit. Never guess to fill a field.

For **category reviews**, jump to [Placement](#placement). Run [checks and PR](#checks-and-pr) only for edits. For **additions**, follow the steps below. Run commands from the repo root. `fav` means `tools/fav/fav`. Build if missing with `(cd tools/fav && go build -o fav .)`.

Start edits on a fresh branch from latest `main`. For long work or when requested, open a draft early with submitted links, notes and planned checks. Replace it with findings before marking ready.

## Add links

1. **Dedupe locally first.** Send one line per link to `fav dedupe` on stdin. Include distinctive name words after podcast/video URLs to catch other mirrors. Inspect matches against both `url` and `archivedAt` and within the submission. Skip confirmed duplicates and report them. Stop if none remain.
2. **Identify the work and date it.** Use [resolve-published-date](../resolve-published-date/SKILL.md). For episodes, prefer the show's own episode page and keep the submitted Apple link as the alternate.
3. **Verify the destination.** Repeat dedupe for resolved canonicals and skip confirmed matches. Run `fav check` and confirm the actual work. For JavaScript podcast pages, match the rendered episode heading and notes even on HTTP 200. For moves, blocks, missing pages or broken alternates use [URL recovery](references/urls.md). Deduplicate any changed destination again.
4. **Find a working alternate** if the slot is free. Batch surviving URLs through `fav wayback --mode latest` after destination checks. Open each mirror or capture and verify the same work. Reject archived errors. Report a verified reference page as reference only, with backup still missing.
5. **Curate each name** with [favorites-title](../favorites-title/SKILL.md) using the same source evidence and requester notes. Choose [placement](#placement), use [favorites-tags](../favorites-tags/SKILL.md) for discoverable keywords, then [write the entry](#entry-schema).
6. **Verify and connect.** Re-run `fav dedupe` on every submitted URL for each addition, its canonical and saved alternate. Inspect all matches. Stored URLs must return `url-match` or `archivedAt-match` for the intended record. Investigate other hits and explain any intentionally unmatched input. Run content checks, then apply [maintain-favorites-graph](../maintain-favorites-graph/SKILL.md) to new entries in a separate commit on the same branch.

## Placement

Follow the requester's reason for saving the link. Read the overview, chapters or transcript to distinguish the primary use. Keep one record and use tags for overlap. Speaker, show, age and time spent on a topic alone cannot settle placement.

| Main use | Category |
| --- | --- |
| Origins, breakthroughs, oral histories | History |
| Leadership, management, hiring, career decisions | People |
| Algorithms, implementation, systems design, practical engineering | Engineering |
| AI research, models, applications, tooling or active field developments | AI |
| Commercial strategy, operations, markets or finance | Business |

For close calls see [reviewed examples](references/placement.md). Ask about genuinely ambiguous new entries. Separate clear moves from mixed cases and leave unapproved moves untouched.

**Moves only:** Move the whole object once. Put the destination keyword first, once. Keep the old category and all other tags, media last. Compare by URL before and after. The URL set, count, unrelated records and all fields except approved placement and keyword changes must match. Skip metadata refresh, index updates and relationship extraction.

## Entry schema

Append to `itemListElement` in the schema.org `ItemList` at `content/<lowercase-category>.jsonld`. See the [JSON-LD example](references/entry.md) for the exact shape. Include `name`, `url`, `datePublished` (ISO day or explicit `null`), `keywords` and `@type`. Include `archivedAt` only for a verified alternate or a verified reference page explicitly requested in its place.

- Map media to `@type`. `Podcast → PodcastEpisode`, `Blog → BlogPosting`, `Video → VideoObject`, `Paper → ScholarlyArticle`. Keep `Book` and `Article` as spelled. Existing `TechArticle` maps to itself, though lint recognizes only the six standard media tags. Default to `Article`. Resolve competing types by `Book > BlogPosting > Article`. Combine independent types in keyword order as an array.
- When saving a book via its companion article, use the book's name, tags and release date. Explain the choice in the PR.

## Checks and PR

Run `tools/fav/fav lint`, `./validate-json.sh` and `./count-urls.sh`. Fix new errors and investigate new warnings. For moves also run `python3 .agents/skills/maintain-favorites-graph/scripts/validate_graph.py .`

Randomly select about one result per ten links. Reproduce it independently, e.g. search raw records for a URL marked new. Resolve disagreements or flag affected results as uncertain before trusting the batch. Report anomalies in the PR and reply. Isolate verified corrections in their own commit. Ask before ambiguous, destructive or unverifiable changes such as deletion or tag merges.

For completed edits use short lowercase commits. Push and open or update the PR against `main`. Include final name, URL, backup status, date and evidence, file, tags, reasons for new tags and placement rationale per addition, plus skips, unresolved issues and check results. For moves list old and new categories and reasons. If the previous branch was merged, carry follow-ups onto fresh `main` in a new PR.
