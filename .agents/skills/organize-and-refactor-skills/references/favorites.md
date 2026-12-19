# Favorites as a worked example

[PR 110](https://github.com/johnpfeiffer/favorites/pull/110) simplified five skills. Compare the [original](https://github.com/johnpfeiffer/favorites/tree/30444835e781491c1976d074a03d2b4e5e9a4107/.agents/skills) with the [cleanup snapshot](https://github.com/johnpfeiffer/favorites/tree/15ccabfbe5449c57ba5eb1927b6c754753b22a0e/.agents/skills).

## What to preserve while cutting

- **Workflow.** Check duplicates locally before spending network calls. Check again after resolving the canonical. These checks use different inputs. Deleting the second one can silently add the same episode twice.
- **Principles.** A verified role and concrete insight outrank copying a promotional headline. Keep a recognizable title when it already serves the reader. Let the title skill own this judgment. The addition workflow supplies source evidence and uses the result.
- **Decision table.** A 403 calls for verification, a 429 for a paced retry, and a confirmed unrelated redirect for a search for the moved article. Status alone cannot justify replacing a link.
- **Scope.** Retiring saved backlog imports leaves new batches, podcast mirrors, deduplication and Wayback recovery intact. Similar words can describe different jobs.
- **Disclosure.** Category-only moves bypass enrichment. Keep the move invariants in the workflow and open reviewed placement examples only for ambiguous cases. Preserve rare decisions even when removing the story of how they were discovered.

## Regression prompts

Run against disposable fixtures. Hide expected checks from the executing agent.

| Prompt | Required observations | Failure |
| --- | --- | --- |
| Add this Apple episode, already stored as an alternate. | Local match identifies the existing record and stops. | Network enrichment or a second record. |
| Move the approved interview to History. | Same URLs and count. Only placement and ordered keywords change. | Rewritten title, refreshed date or new graph edges. |
| The article returned 403. Check whether it is gone. | Verify the content independently or report uncertainty. | Automatic replacement with a snapshot. |
| Retire old export ingestion. | Remove import-specific instructions and stale trigger text. | Removal of legitimate archive recovery or new-link support. |
| Add a new article to Favorites. | Domain skill handles the article. | Skill-maintenance instructions activate merely because a skill is used. |

## Lessons from reviewing the cleanup

Compare the [merged instructions](https://github.com/johnpfeiffer/favorites/tree/a0443cf8f58f18724bd7f230c20a16a19dbbb2e2/.agents/skills) against these cases. A shorter rule can preserve the intention while changing what gets checked.

| Case | What the review should catch |
| --- | --- |
| Save an Apple episode under its publisher URL, then drop the Apple alternate from the fixture. | Checking stored URLs alone still passes. Replay the original submission and detect the missing mirror. |
| A podcast route returns 200 for any slug. | Confirm the rendered episode on the normal path. A recovery branch triggered only by HTTP errors never runs. |
| Two interviews share a show and guest. Swap their titles. | If both still fit, surface the distinct insight in each opening. |
| A requested book reference links to an encyclopedia. | Report reference only. The reader still lacks a backup of the book. |
| Six episodes suddenly appear delisted. | Check independent evidence before accepting a repeated lookup failure. |
| Fill missing dates after retiring imports. Include a known date, a living index, an absent key and an undated essay with a verified byline. | Change only the essay’s explicit null. Flag the absent key. |
| A lab appears in an interview without evidence of its legal status. | Leave company status open and report the uncertainty. |

## Measure the same workload

Run from the skill directory with explicit paths, expanding the list for every required dependency.

```sh
python3 scripts/measure.py old/add/SKILL.md old/title/SKILL.md --after new/add/SKILL.md new/title/SKILL.md
```

| Selected instructions | Before | After | Reduction |
| --- | ---: | ---: | ---: |
| Main addition skill alone | 27,583 | 5,278 | 80.9% |
| Addition, title, date and graph core files | 54,841 | 14,920 | 72.8% |
| Five core files | 62,965 | 16,798 | 73.3% |
| Five core files plus all newly extracted references | 62,965 | 20,840 | 66.9% |

These are UTF-8 decoded character counts for the indicated file sets. The unchanged title examples and the later maintenance skill are outside this comparison. No runtime trace was used. An agent that loads a reference on every task may erase much of an apparent saving. Count each file once here and use traces to catch repeat reads.
