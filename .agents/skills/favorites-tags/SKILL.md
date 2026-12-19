---
name: favorites-tags
description: Choose or review JSON-LD keywords for Favorites. Use for new links, missing tags and tag cleanup. Skip placement-only moves and title-only edits.
---

# Choose tags for discovery

Help a reader find this resource alongside others worth exploring. **Would someone filtering by this tag welcome this result?** Cover distinct reasons to find the work, then remove redundant suggestions. No tag quota.

1. **Start from intent.** Use the curator's shorthand and verified content. Identify the specific practice, problem or insight someone would filter for, even if absent from the headline. Include useful cross-category topics. Skip incidental mentions and unsupported guesses.
2. **Look up vocabulary before inventing it.** From the repo root run `python3 .agents/skills/favorites-tags/scripts/lookup.py "topic" "guest" "company"` with relevant terms. Inspect exact spellings and neighboring entries across all categories. Try shorter terms and synonyms on a miss. A title or graph hit alone does not establish a tag. Use `--limit 0` for counts only, raise the limit for ambiguous senses, or use `--all` alone for the vocabulary.
3. **Choose filters.** Reuse exact case, punctuation, spaces and accents. Include named interview subjects, speakers whose work is a draw and central organizations or products. Keep incidental speaker and affiliation credits in the title when useful. Avoid tagging every panelist, host or employer. Check canonical graph names for people and companies. Treat prior reviews and normalized matches as suggestions only.
4. **Test both directions.** Which expected filter would miss this link? Which proposed filter would return it misleadingly? Keep broad and specific tags together only if each serves a distinct search. A new tag needs a useful distinction missing from the vocabulary and an established pattern. Explain the choice briefly. A single occurrence can qualify. For collisions or close calls consult [reviewed decisions](references/decisions.md).
5. **Return ordered `keywords`.** File category first, then topics, relevant people and organizations, media last. Include each once. HN discussions normally omit media. Let [add-favorite](../add-favorite/SKILL.md#entry-schema) derive `@type` and run checks for additions.

## Existing records

For reviews, propose additions and flag possible merges separately. Edit only authorized records. Confirm ambiguous renames, removals or merges before applying them. Check meaning entry by entry. For tag-only edits compare by URL and preserve every other field. Flag media changes that would require a type change.

Follow [graph rules](../maintain-favorites-graph/SKILL.md) for affected entities, including when a spelling loses its final use. Run the graph validator and [content checks](../add-favorite/SKILL.md#checks-and-pr). Report affected records, old and new tags, filter impact and unresolved cases.
