# Reviewed tag decisions

The lookup uses [prior decisions](precedents.json) from the reviews below as suggestions only. Recheck the current vocabulary and meaning before applying one. For example, `Development` meant coaching in the three reviewed entries. A software development resource needs different evidence.

| Situation | Decision |
| --- | --- |
| The note gives the reason to save a generic headline | [Palantir and shuffling](https://github.com/johnpfeiffer/favorites/commit/0a1de81850b475260cba99d4da0e8229c49f6978) gained `Forward Deployed Engineering` and `Probability`. The [FDE shorthand on Ode](https://github.com/johnpfeiffer/favorites/pull/107) connects that business discussion to the engineering retrospective. |
| Person or company is a reason to return | [Adrian Cockcroft](https://github.com/johnpfeiffer/favorites/commit/0a1de81850b475260cba99d4da0e8229c49f6978) connects his keynote and interview. [Chris Urmson](https://github.com/johnpfeiffer/favorites/pull/90) is the interview subject. Keep an interviewee discoverable even on a first appearance. |
| Several presenters explain one product | [OpenProse](https://github.com/johnpfeiffer/favorites/pull/90) earned a new product tag. The three presenters stayed in the title. The same review kept `Engineering Management` and `Feedback` without adding generic `Management`. |
| Spelling fragments a filter | Use [canonical names](https://github.com/johnpfeiffer/favorites/pull/89) such as `Fireworks AI`, `PayPal` and `Birgitta Böckeler`. Use `Startup` and `Team` per [review](https://github.com/johnpfeiffer/favorites/commit/bedb2175d7ea3bb2a6b24f6093f3912f820e0fbc). Preserve established plurals such as `Agents`. |
| Different words serve the same search | [PR 91](https://github.com/johnpfeiffer/favorites/pull/91) consolidated `Career Development` into `Career` and `KPIs` and `Measurement` into `Metrics` for the reviewed items. Match the intended meaning before reusing a mapping. |
| Related filters serve different searches | Keep `Recruiting` and `Hiring` distinct. `Interviewing` covers interview skills and process. A podcast interview alone does not qualify. Inspect both senses of `Networking` (computer networks and professional relationships) before proposing a split. |

A keyword does not prove a relationship. For example, Stripe is the documentation case in the Dave Nunez episode. His affiliation with Falconer belongs in the title. Never infer employment at Stripe from the tag.

## Shareable filters

Read the title and predict the content. Reveal the tags. What did you learn? Then follow one tag. Which results belong together?

| Example | What the filter should do |
| --- | --- |
| [Why We Need Software Specifications](https://www.wired.com/2013/01/code-bugs-programming-why-we-need-specs/) | The title gives the subject. `Leslie Lamport` tells us whose argument it is, and `Requirements` and `Quality` suggest why to read it. A title search for Lamport misses this essay. |
| [Peterman's interview](https://www.developing.dev/p/turing-award-winner-on-working-with) | Include `Leslie Lamport` even though the title names him. [His filter](https://feneky.com/links/tags/leslie-lamport) connects the History interview with Engineering papers. Add [Podcast](https://feneky.com/links/tags/leslie-lamport/podcast) to isolate the interview or [Paper](https://feneky.com/links/tags/leslie-lamport/paper) for papers. |
| [Butler Lampson's Paxos abstract](https://bwlampson.site/65-ABCDPaxos/Abstract.html) | Keep `Butler Lampson`. The paper celebrates Lamport’s birthday and explains his algorithm, but the subject is consensus. A reader following Paxos has a different question from a reader following Lamport. |

Ordinary lookup searches terms independently. “Title matches only” surfaces candidates even when other records already use a matching tag. Read the work before proposing a change. A missing tag can pass lint.

`--filter` previews one intersection over local keywords using the Links [key conversion](https://github.com/johnpfeiffer/links/blob/main/app/src/models/tag.ts), [URL builder](https://github.com/johnpfeiffer/links/blob/main/app/src/models/tags.ts) and [filter](https://github.com/johnpfeiffer/links/blob/main/app/src/models/links.ts). Published results depend on the [content the app loads](https://github.com/johnpfeiffer/links/blob/main/app/src/models/link.ts). Use full canonical labels. Lookup hints such as `FDE` do not redirect URLs.

- **Empty result.** Try each label alone. Check spelling and whether the same record actually has all the tags. Never add a keyword just to populate a URL.
- **Collision.** Links treats punctuation and non-ASCII letters as separators. For example, `C` and `C++` share a key. Keep exact graph spellings, flag ambiguous results and propose a distinct label only after checking meaning. Before a rename, compare the old and proposed URLs. Changing a key can strand shared links.

## Sources for the editorial choices

- [Nielsen Norman Group on information scent](https://www.nngroup.com/articles/information-scent/) explains how context around a link helps people decide whether to open it. Here, the tags supply part of that context.
- [Schema.org keywords](https://schema.org/keywords) describe a work. [About](https://schema.org/about), [mentions](https://schema.org/mentions) and [author](https://schema.org/author) express different claims. Favorites keeps discovery labels in the existing string array.
- [Golder and Huberman's study of social bookmarks](https://doi.org/10.1177/0165551506062337) distinguishes subject, kind of resource and creator ([open manuscript, §3.3](https://arxiv.org/pdf/cs/0508082#page=5)). These support different ways to find one work.
- [Wikipedia on tags](https://en.wikipedia.org/wiki/Tag_%28metadata%29) covers description and retrieval. Its [categorization guideline](https://en.wikipedia.org/wiki/Wikipedia:Categorization#Defining) offers a useful test for centrality. A passing reference rarely defines a work.
- [W3C SKOS Primer, §2.2](https://www.w3.org/TR/skos-primer/#seclabel) distinguishes preferred and alternative labels. Search variants freely and store one preferred spelling for each meaning.
