---
name: favorites-tags
description: Choose or review Favorites JSON-LD keywords for new links, missing tags, person and company filters, shareable tag URLs and tag cleanup. Skip title-only edits and placement-only moves.
---

# Favorites Tags

Help readers **find related work across categories**, **see what's inside before opening it** and **share the same selection**. Judge candidates in this order.

1. **Would someone following this tag welcome the result?** Use the curator's reason for saving the work and verified content. Drop incidental mentions and unsupported guesses. When evidence is thin, keep confirmed tags and flag the gap.
2. **Which useful filter would miss it?** Include the specific problem, practice or insight, even when the headline omits it. Keep a broader topic too if readers would browse each independently.
3. **Improve [information scent](https://www.nngroup.com/articles/information-scent/).** Read the title, then reveal the tags. What can a reader now predict about the work before opening it? Repeating a title word earns its place when it connects a useful set. Drop redundant synonyms. No quota.

## Choose the labels

From the repo root run `python3 .agents/skills/favorites-tags/scripts/lookup.py "topic" "guest" "company"` with relevant terms. Compare neighboring records across categories. Try fragments and synonyms on a miss. Use `--all` alone for vocabulary, `--limit 0` for counts or raise the limit to inspect mixed meanings.

- **People.** Tag the principal interviewee, a person the work substantially explores, or an author or speaker whose work readers would seek out. A first appearance can qualify. A byline, panel seat, host credit or passing anecdote alone is insufficient. A person filter can collect work by, with and about someone. It proves no specific relationship.
- **Companies.** Skip the bio. **What would someone following this company learn about it?** Tag it when a reader could recommend the work for a concrete account of what the company built, decided, changed or learned. A substantial segment can qualify. If the name only explains the speaker’s credibility, incentives or background, leave it to the title. Judge each company separately, including former employers. When unsure, omit the proposed tag and flag the gap. See [company examples](references/decisions.md#company-or-credential).
- **Other organizations and products.** Tag central subjects. A product tag does not automatically qualify its maker.
- **Vocabulary.** Reuse exact spelling, case, punctuation, spaces and accents. Check canonical graph names for people and companies. Treat title hits, graph matches, normalized spellings and prior reviews as leads only. Explain a new tag by the distinct search it enables and the pattern it follows. See [reviewed decisions](references/decisions.md) for close calls.

Return unique `keywords` in order — file category, topics, relevant people and organizations, media last. HN discussions normally omit media. For additions let [add-favorite](../add-favorite/SKILL.md#entry-schema) derive `@type` and run checks.

## Preview or review

For a shared selection, new label or changed filter, preview the intended selection. For example, run `python3 .agents/skills/favorites-tags/scripts/lookup.py --filter "Leslie Lamport" Podcast`. Every label must match. Report the URL and local count for requested filters. Check [collisions or surprising results](references/decisions.md#shareable-filters) before recommending a link. Stop here for lookup alone.

Propose additions and flag possible merges separately. Keep reviews read-only. Edit only authorized records. Confirm ambiguous renames, removals or merges first. Check meaning per entry. For tag-only edits compare by URL and preserve all other fields. Flag media changes requiring a type change.

Follow [graph rules](../maintain-favorites-graph/SKILL.md) for affected entities, including final uses. Run the graph validator and [content checks](../add-favorite/SKILL.md#checks-and-pr). Report affected records, old and new tags, filter impact and unresolved cases.

## Editorial basis

See [how the sources inform these decisions](references/decisions.md#sources-for-the-editorial-choices). [Schema.org keywords](https://schema.org/keywords), [about](https://schema.org/about) and [mentions](https://schema.org/mentions) distinguish description, subject and reference. [Golder and Huberman](https://doi.org/10.1177/0165551506062337) and [Wikipedia on tags](https://en.wikipedia.org/wiki/Tag_%28metadata%29) cover discovery. [W3C SKOS](https://www.w3.org/TR/skos-primer/#seclabel) guides label choice.
