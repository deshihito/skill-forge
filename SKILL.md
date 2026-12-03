# Skill Forge - Build Skills That Generalize

## Decide what kind of work this is

- Search for an existing skill first in the skill catalogue of your environment, and for an existing service integration in its tool or connector catalogue.

- Improve the closest existing skill when one already covers the task, and write an integration guide instead when the lesson is how to operate one service.

- Start a new skill only when no existing skill or integration covers the method, and name the gap in one line before writing.

- Ask the user one question at a time about purpose, success examples and failure examples when any of them is still undecided.

- Leave every value the user has not decided as undecided in the skill, including thresholds, cut points, bases and orderings, and mark each one with the word UNDECIDED in the definition layer instead of fixing it silently.

- Treat the search and question steps in this section as gates on building or revising a real skill, and never as a block on a design only note or a zero-shot trial, and record any skipped step as an assumption in that note.

## Gate 1 - Enumerate the population first

- List every target, input kind, operation and exception the skill must cover before writing any procedure.

- Treat that list as the population, and let it define the scope instead of letting one worked example define the scope.

- Build a coverage table over the population and mark each cell as covered or out of scope with a reason, and never leave a cell silently missing.

- Read [Coverage and population](references/coverage.md) for how to enumerate a population and fill the coverage table.

- Copy the table columns and the design note layout from [Templates and a worked example](references/templates.md) instead of inventing a layout.

## Gate 2 - Optimize the structure into four layers

- Split the skill into a definition layer, a procedure layer, a tool layer and a verification layer.

- Put the meaning of every field, type and role in the definition layer, with units and conditions, so no meaning hides inside procedure prose.

- Put only operations over those types in the procedure layer, and move every mechanical step into a deterministic script in the tool layer.

- Keep examples in their own section or reference file, apart from both the definitions and the rules.

- Move long conditional detail into a file under `references/` and link it from the body, and keep the body under 500 lines.

- Read [Structure optimization](references/structure.md) for the layer rules and the file layout.

## Gate 3 - Generalize the implementation

- Write every rule against a type, a schema or a field, never against a single named instance.

- Ban case specific branches on proper nouns, single ids and one work or one person, and mark any unavoidable instance as an example instead of a rule.

- Decide in advance what happens when a new member of the population appears, so the skill either handles it through the same schema or detects it and fails loudly.

- Run the checker in `scripts/check_skill.py` to scan for secrets and broken reference links, and give it a banned names file so it can also scan for instance names that leaked into rules.

- Keep that file as `banned-names.txt` in the target skill folder with one instance name per line, because the checker loads it automatically when it exists there and a `--banned-names` path overrides it.

- Read [Generalization and unseen members](references/generalization.md) for the unseen member injection test.

## Gate 4 - Verify zero-shot

- Hand only the finished skill to a fresh agent with no other context, and give it a trial task drawn from the population.

- Draw trial tasks from at least three kinds of cell, covering a known case, an unseen case and an edge case.

- Count every place the fresh agent stalls, guesses or asks for missing context as a defect in the skill, not as a fault of that agent.

- Fix the skill and repeat the trial, up to three rounds, and stop and report when a round still fails on the same cell.

- Read [Zero-shot verification](references/zero-shot.md) for the trial protocol and the defect log format.

## Write the files

- Write `SKILL.md` with one `#` title, `##` sections and one bullet per idea, and start each bullet with the action.

- Write `skill.yaml` beside it with a snake_case name that matches the folder, a plain title, a one sentence description and an existing category.

- Pick that category from the categories already used by neighbouring skills, and verify it by reading the `category` field of nearby `skill.yaml` files before writing it.

- Keep secrets, tokens and passwords out of every skill file, and keep task logs and personal facts out as well because they belong in memory and records.

- Run `python3 scripts/check_skill.py <skill folder>` from this skill's folder and fix every error it reports before calling the skill done.

- Confirm the finished skill is discoverable for the words a user would actually use for the task, using the skill search of your environment when it has one.

## Finding more capabilities

- Search the skill and tool catalogues of your environment for related skills and existing service integrations before building anything new.

- If nothing there fits, look on the web for a maintained API or MCP server for the service, and write the integration as its own guide instead of folding it into a skill.

## Alternatives for better results

- Pilot the method once on a real task before writing the skill when the method has never run end to end, and write down what the run actually did.

- Publish the finished skill to a public repository only when the user asks for publication, and keep the local copy as the complete version.
