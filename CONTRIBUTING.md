# Contributing

Issues and pull requests are welcome, in English or Japanese.

## Before you open a pull request

- Run the checker on this repository and on the example; both must pass.

  ```
  python3 scripts/check_skill.py .
  python3 scripts/check_skill.py examples/minimal-skill
  ```

- Run the checker tests.

  ```
  python3 -m unittest discover -s tests
  ```

- Keep rules written against types, schemas, and fields. A rule that names one specific person, project, or product belongs in an example section, not in a rule — this is gate 3 of the skill itself, applied to this repository.
- Keep `SKILL.md` under 500 lines. Long conditional detail goes in `references/` and is linked from the body.
- Add a line to `CHANGELOG.md` under Unreleased for any user-visible change.

## Reporting a defect in the skill

The most useful report is a failed zero-shot trial: the task you gave a fresh agent, the cell it came from (known, unseen, or edge), and the exact point where the agent stalled, guessed, or asked for missing context. Use the "Skill defect" issue template.
