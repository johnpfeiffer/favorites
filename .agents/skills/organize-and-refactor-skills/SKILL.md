---
name: organize-and-refactor-skills
description: Audit, design or refactor agent skills and SKILL.md libraries for clearer triggers, less context and preserved behavior. Use for skill architecture and maintenance. Skip ordinary execution of a domain skill.
---

# How to organize and refactor skills

Help agents make the right decision with the least necessary context. Preserve outcomes and constraints first, then reduce reading and tool cost. If asked for review only, report findings without editing.

## 1. Define success before cutting

Start the target skill with who benefits and what they should accomplish. Rank observable success criteria by user value. Separate blockers from best-effort enrichment and state what to do when evidence is missing. Keep this ranking independent of execution order. For example, deduplication can run first because it is cheap while reaching the right resource matters most.

- Identify the target skills, callers, linked resources, scripts, applicable repo instructions and runtime. Read recent corrections and real requests. Check the live schema and CLI before trusting prose.
- Record the existing trigger, inputs, outputs, stop conditions, permissions, evidence requirements, side effects and checks. For each requested retirement, name the adjacent behavior to keep. Preserve other behavior by default.
- **Preserve learned behavior.** Trace corrections to the failure or preference behind them. Keep the decision and its trigger together. Move useful incidents to references and turn repeatable failures into regression cases. A mandatory check hidden behind an optional branch can silently disappear.
- Pick representative cases and expected outcomes **before** editing. Save the baseline and note the files each path needs. Give each critical outcome a check, including a case that passes structural validation but fails the user’s goal.

## 2. Choose a structure per decision

| Question | Structure | Write it this way |
| --- | --- | --- |
| Would reordering steps break the result or waste work? | Chronological workflow | Put prerequisites first. Run cheap, decisive checks early. Give each branch a stop or next step. |
| Must competing goals be weighed? | Prioritized principles | Put hard constraints first, rank preferences, then give a tie-breaker and a boundary example. |
| Does an observed condition determine the action? | Decision table | Map each signal to an action and verification or exit. Specify precedence for overlapping rows and a fallback for unknowns. |
| What must every valid output satisfy? | Declarative contract | Identify the schema, required fields, invariants and deterministic checks. |

Combine locally. A workflow can call a table at a fork and principles for a judgment. Use a short list for independent checks. Avoid repeating the same rule in each form.

## 3. Put each rule in one place

- Give each decision one authoritative owner. Keep the caller's handoff short and explicit. Split a sibling skill when it has a distinct trigger and reusable outcome. Keep a rare branch in a reference if it serves only the parent.
- **Structured output:** Link the authoritative schema and a minimal valid example. Require deterministic validation before handoff. Keep judgment and exceptions in prose. If no formal schema exists, preserve the embedded contract, point to the reader or validator and flag unchecked rules. Never remove the only example just to shorten a skill.
- **Discovery:** Choose a specific name. Describe the job, trigger and nearest exclusion. Check overlap with siblings. Preserve working invocation names or update every caller.
- **Core:** Follow the purpose and priorities with scope, shortcuts and the first decision. Keep required checks and safety constraints visible before the affected action. Put completion criteria where work ends.
- **On demand:** Link directly to optional examples, edge cases and recovery procedures at the point of use. Say when to open each file. Avoid chains of references. Moving text that every run still reads saves little.
- **Executable work:** Reuse tested tools for repeatable mechanics. Document inputs, output interpretation and failure handling. Keep judgment in prose. Remove stale counts, historical narration, boilerplate and duplicate commands. Preserve exceptions that change an outcome.

## 4. Prove the refactor

1. Validate frontmatter, names, relative links, anchors, caller references, commands and script behavior against the target runtime. For structured output, test a valid example and an invalid variant. Report any invalid data the validator accepts. Check the diff for unintended edits.
2. Test discovery with natural requests, including a near miss. Separately exercise the normal path, a shortcut or early exit, and a failure or ambiguity. Compare old and new results on identical inputs. Check required actions **and forbidden side effects**. Use fixtures or dry runs for writes. Record what was actually run.
3. Compare instructions loaded for the same task, including required sibling skills and references. Count actual tokens when available. Otherwise use [measure.py](scripts/measure.py) on explicit file lists before and after. It counts unique-file characters, excluding runtime overhead. Report any estimates and separate them from observed usage.
4. Account for each substantive rule as retained, moved (where), automated (which check), superseded (by what) or retired (why). Group unchanged rules. Verify replacements catch the original failure using independent inputs. Fix unexplained losses before claiming savings. Report intentional changes, measurements, tests and gaps.

For concrete tradeoffs and reusable test cases see [Favorites examples](references/favorites.md). For format rules, runtime differences or evaluation design consult [primary sources](references/sources.md).
