---
name: maintain-favorites-graph
description: Extract, classify, deduplicate or validate Favorites graph entities and evidence-backed relationships from content/*.jsonld.
---

# Maintain the Favorites graph

**Only add durable entities worth traversing.** Read the selected records, linked sources and existing graph neighborhood. Reuse canonical names and UUIDs after checking case, punctuation, rebrands and spelling variants. Keep historical identities separate only when independently useful.

## Decide what belongs

Admit endpoints of supported relationships, clearly identified people or companies used as tags, and companies explicitly named as subjects in curated titles even without a relationship. Exclude incidental publishers, show prefixes, hosts, products and locations as company evidence. Use URLs only to disambiguate.

Keep bookmarks, generic topics, job titles, media tags and descriptive local titles out of the entity list. A tag alone cannot turn a concept into a graph node.

| Relationship from person | Required evidence |
| --- | --- |
| `Founder_of` → organization | Explicit founding credit |
| `Host_of` → show | Verified host credit. Guests do not qualify. |
| `Author_of` → named work | Canonical book, paper or standalone recorded lecture. Flag lecture speaker attribution for review. Exclude articles, blogs, essays, interviews and talk write-ups. |
| `Current_Employee_of` → organization | Current first-party confirmation. Episode-era titles, tags and mentions are insufficient. |
| `Previous_Employee_of` → organization | Evidence of former employment. Update stale current edges only with evidence. |

Use `tools/fav/fav graph bio <name>` for Wikidata leads. Identify the source supporting each relationship and omit uncertain claims. Never infer employment from a missing end date.

## Classify admitted entities

Write each applicable classification once, directed to the single matching class. Classes are never sources.

- `Is_a_Person` → `Person` for every confirmed named human. Ask about ambiguous identities before classifying.
- `Is_a_Company` → `Company` for businesses including operating subsidiaries, VC firms and defunct companies. Exclude universities, nonprofits, agencies, publications, shows and technologies. Never classify a person as a company. Leave uncertain organizations unclassified and report them. For a shared show/company name require a founding or employment edge in the company sense and report the ambiguity.
- `Is_a_Tag` → `Tag` **if and only if** the entity name exactly matches a `keywords` value, including case, spaces and accents. Check new tags against existing entities too. Correct verified tag variants to canonical names within scope and report renames.

## Write and verify

1. Inspect `graph/entities.json` (`entities` with `id` and `name`), `graph/edges.json` and `graph/is_a_{person,company,tag}-edges.json`. Edge files contain `edges` with `source` and `target` UUIDs and `type`. Keep classifications in their respective files and relationships in `edges.json`. See [graph examples](references/records.md) for exact shapes.
2. Run `tools/fav/fav graph add-edge --dry-run "Source" Type "Target"` with the intended triples, then rerun without `--dry-run`. See [CLI examples](../../../tools/fav/README.md#fav-graph-add-edge). Mint uppercase UUID4s only for new entities. For removals edit JSON narrowly, preserving unrelated data and IDs. Remove newly isolated nodes except admitted subject companies. Propose a migration before extending fields or edge types.
3. Run `python3 .agents/skills/maintain-favorites-graph/scripts/validate_graph.py .` from the repo root. Check the diff for intended changes only. About one batch in ten, verify append-only additions by eye and cross-check a bio candidate directly with Wikidata.
4. Report validation, entity and edge counts by type, canonicalizations, removals, uncertain or omitted candidates, tooling discrepancies and time-sensitive employment evidence.
