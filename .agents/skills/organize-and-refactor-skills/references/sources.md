# Primary sources for skill authors

Reviewed 2026-12-19. Open only the source that answers the current question. Recheck changing runtime behavior before relying on it.

| Question | Source and application |
| --- | --- |
| Which files and fields are portable? | [Agent Skills specification](https://agentskills.io/specification) — check frontmatter, names, relative paths and progressive disclosure. Treat length guidance as a ceiling to stay below, never a target. |
| How will ChatGPT or Codex find the skill? | [OpenAI · Build skills](https://learn.chatgpt.com/docs/build-skills) — verify discovery, invocation and platform differences. Make the name understandable even in a picker that omits descriptions. |
| How much freedom should an agent have? | [Anthropic · Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) — match specificity to risk, minimize context, and use executable checks where mistakes are costly. |
| Which material belongs in a list or table? | [Google · Lists and tables](https://developers.google.com/tech-writing/one/lists-and-tables) — test whether order matters and ensure meaningful parallel rows. |
| Does the right skill activate? | [Agent Skills · Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) — test realistic positive requests and plausible exclusions separately from output quality. |
| Did behavior improve? | [Agent Skills · Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills) — compare against the old skill with identical inputs, assertions, cost and human review. |
| How can execution be checked? | [OpenAI · Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills/) — inspect invocation, traces, tool calls and resulting artifacts. |

The three structures and the ownership test in this skill synthesize practical lessons. They are editorial choices, not required fields of the standard. Use the specification for portability, vendor documentation for runtime details and the user's current requirements for domain behavior.
