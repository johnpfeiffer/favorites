---
name: favorites-title
description: Write, review, or improve the display title (JSON-LD name) for a johnpfeiffer/favorites link. Use during add-favorite, imports, or title audits of articles, books, papers, talks, videos, and podcast episodes. Turn a source headline, AI draft, or curator note into a specific, attributed title readers can recognize and find again.
---

# Favorites Title

For the curated `name`, treat a publisher's headline as a starting point, even if a general import workflow says to preserve its wording. Help a reader decide whether to spend time on this resource and find it again months later. Imagine the title among ten results with the same tag. **What will I learn here, and whose perspective am I getting?**

## Establish the promise

1. Identify the exact work. Check the canonical page, byline, program or episode ID, and enough description, chapters, transcript, or text to establish the subject. Different mirrors can carry different headlines. Distinguish a talk from a recap, a transcript from audio, and a discussion from the thing discussed.
2. Use the curator's reason for saving it to choose the angle. Translate shorthand into the concrete decision, mechanism, result, or question a reader would search for. Verify it against the work. A memorable aside can earn a phrase, but don't present a passing mention as the whole piece.
3. Separate evidence from interpretation. Attribute contested claims and predictions to the speaker. Keep the scope of a number or case study. A team’s experience need not apply to its whole company. If the source leaves the question open, name that question. Don't turn a guest's pitch, a curator's criticism, or a URL slug into a finding. Preserve an explicit personal observation as a clearly marked curator note when requested.
4. If evidence is thin, keep the verified wording and flag the specific gap outside the title. Never invent names, jobs, companies, outcomes, or access advice. Resolve a material identity conflict before writing. If the curator explicitly requires an exact title, honor it and flag any factual conflict. A pasted headline alone is a draft.

## Make the smallest useful edit

- **Keep** an accurate, distinctive title. Preserve recognizable names of books, papers, talks, series, versions, and parts. A clear title needs no extra summary.
- **Enrich** a useful but opaque title. Give a product its function (`Pi (agent harness)`), a joke its real question, a retrospective its transferable lesson, or a named framework its actual advice. Prefer a few concrete words to a sentence describing the format.
- **Rewrite** when a teaser conceals the point or promises the wrong thing. Put the distinguishing subject early, just after a short source credit if used. Remove unsupported status claims, superlatives, and generic AI-era language. Keep a surprising claim, specific scale, or vivid phrase when it is central, supported, and properly attributed.

## Credit the right people

- For interviews, normally include the **show or interviewer**, **guest's full name**, and **relevant role and organization at the time** when verified. These let a reader judge expertise, incentives, and editorial perspective. Use the established show name. Credit an interviewer by name if it adds signal. Skip distribution platforms and redundant credits.
- Keep the guest's employer separate from the company being discussed. Preserve qualifiers like former, co-founder, and co-head. Use a landmark contribution, named work, or relevant credential when it explains the speaker's authority better than a job title. For panels, use the defining group or shared work if a roster would obscure the point.
- For writing, credit the relevant author, publication, or team. For talks, credit the speaker and meaningful venue. For books and papers, keep the canonical work identifiable and add a short takeaway only if it earns its place. Use `HN Discussion: <headline>` for a Hacker News thread.

Use natural wording. Both `Show: Guest (role, company) on the decision` and `Show: What changed and why (Guest, company)` work. Choose whichever reveals the distinguishing fact sooner. See [examples from Favorites](references/edits.md) for tradeoffs and exceptions.

## Check the result

- Hide the tags. Can the reader predict the content, distinguish the source, and tell why this particular item was saved? If the same title fits another episode, replace generic words with the distinguishing detail. Read just the first few words after the source. Move the useful part forward if it's buried.
- Restore the tags. Keep the central concept in the title even if tagged. Leave secondary topics, extra names, synonyms, and broad categories to keywords. Remove repetitive parentheticals.
- Follow nearby conventions for show names and verified episode numbers. Remove double quotes, use `and` for `&`, and omit publication-year suffixes because the UI supplies the year. Keep dates intrinsic to an event, edition, or subject.
- Return one recommended title per link. For reviews, show the original, the proposed title or **keep**, and one short reason for any change. Report uncertainties separately. If writing to Favorites, change only the requested `itemListElement[].name` fields in `content/*.jsonld` for a title-only task. Preserve the raw feed indexes. Let `add-favorite` handle other metadata and repo checks for additions. For a title-only edit, compare records by URL to verify that only intended names changed and run the existing content checks where available. Skip title edits for placement-only work.
