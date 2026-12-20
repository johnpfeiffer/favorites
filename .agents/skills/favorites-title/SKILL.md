---
name: favorites-title
description: Choose or review the curated JSON-LD name for a Favorites link during additions or title audits.
---

# Favorites Title

**With tags hidden, can a reader tell what they'll learn, whose perspective they're getting and why this link stands out?** Could another episode use this title unchanged? If so, name what sets this one apart. Read just the opening after the source. Move the distinguishing detail forward if buried.

1. **Verify the work.** Match the canonical page, byline or episode ID and read enough text, chapters or transcript to confirm the subject. Distinguish originals, recaps, transcripts and discussions. Mirrors can have different headlines. Resolve identity conflicts first. When evidence is thin keep verified wording and flag gaps separately.
2. **Lead with the reason to click.** Translate curator shorthand into the decision, mechanism, result or open question. Name the insight when supported. A memorable aside can earn a phrase without becoming the whole promise. Keep scope and numbers accurate. Attribute predictions and contested claims. Preserve explicitly requested personal observations as curator notes. Never invent opinions or access advice.
3. **Show who is speaking.** For interviews normally include show or interviewer, guest's full name and relevant role and company at recording. This conveys expertise, incentives and editorial perspective. Verify qualifiers such as former and co-head. Separate employer from case-study subject. Skip player branding and redundant credits. Omit prefixes for generic shows or outlets such as Tech Brew Ride Home, AI Engineer, The Decoder, HumanLayer or Agentic Conversations: the Sources view already covers finding exactly which source a link comes from, so a generic show or outlet name adds words without aiding recognition. The same test applies to parenthetical affiliations: Thomas Ptacek needs no (Fly). For generic venue or channel brands the concept is usually already conveyed by the title and tags. The first words of a title are critical attention real estate, so before adding any prefix test what it buys: keep it when it names the subject or first-party owner of the work, an interviewer or show whose perspective shapes the content, a meaningful venue, or an episode identifier; strip it when it is only the distribution channel and the subject already stands alone. Keep show prefixes that help recognition. For panels prefer a shared work or group if a roster overwhelms the point.
4. **Make the smallest useful edit.** Honor an explicitly required title and flag factual conflicts. Treat a pasted headline as a draft. Check every qualifier for semantic similarity and redundancy: when two phrases convey nearly the same meaning (`Intro` already covers `high-level explainer`), keep the canonical or more informative one and drop the rest. Add words only when they carry information the title and tags do not already convey.

| Decision | Test |
| --- | --- |
| Keep | Accurate and distinctive. Preserve recognizable work titles, versions and parts. |
| Enrich | Useful but opaque. Explain a name (`Pi (agent harness)`), joke or framework in a few words. |
| Rewrite | Teaser, hype or wrong promise. Replace generic claims with the specific subject early. Keep a striking fact when central and verified. |

Use `Show: Guest (role, company) on the decision` or `Show: What changed and why (Guest, company)`, whichever reveals the point first. Credit authors, publications or teams for writing and speakers and meaningful venues for talks. Keep books and papers identifiable. Use `HN Discussion: <headline>` for threads.

Keep the central concept even when tagged. Leave secondary topics and synonyms to keywords. Match show naming and verified episode numbers. Drop double quotes, replace `&` with `and`, and omit publication-year suffixes the UI supplies. Drop time-commitment hooks such as `1-hour`, `1hr Talk` or `in 20 minutes`, even when the source headline uses them: promising condensed learning in a time period is clickbait, not subject information. Preserve dates intrinsic to an event, edition or subject. For close calls see [reviewed edits](references/edits.md).

Return one name per link. For reviews show original, recommendation or **keep**, and a short reason for changes. For title-only edits compare by URL and verify only requested `itemListElement[].name` values changed. Run [content checks](../add-favorite/SKILL.md#checks-and-pr). Leave feed indexes and placement-only moves untouched.
