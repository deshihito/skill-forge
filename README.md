<p align="center">
  <img src="assets/logo.svg" alt="skill-forge logo" width="160">
</p>

# skill-forge

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-ff8a1e?style=flat-square"></a>
  <a href="https://github.com/deshihito/skill-forge/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/deshihito/skill-forge?style=flat-square&color=ff8a1e"></a>
  <img alt="Last commit" src="https://img.shields.io/github/last-commit/deshihito/skill-forge?style=flat-square&color=2c323e">
  <img alt="4 gates" src="https://img.shields.io/badge/gates-4-2c323e?style=flat-square">
  <a href="CONTRIBUTING.md"><img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-ff8a1e?style=flat-square"></a>
</p>

An agent skill for designing, writing, and verifying reusable skills, so that a fresh agent with no other context can reproduce the work zero-shot.

[日本語](README.ja.md)

## Why

A skill written from one worked example tends to break on the next case: a population member nobody listed, a rule tied to one named instance, a meaning buried in procedure prose. skill-forge treats those as defects to catch before the skill ships, not surprises to find in use.

## The four gates

1. **Population and coverage** — enumerate every target, input kind, operation, and exception first; mark each coverage-table cell as covered, or out of scope with a reason.
2. **Four-layer structure** — separate definition, procedure, tool, and verification, so no meaning hides inside procedure prose and every mechanical step becomes a deterministic script.
3. **Generalization** — write rules against types, schemas, and fields, never against a single named instance; decide in advance what happens when a new population member appears.
4. **Zero-shot trial** — hand only the finished skill to a fresh agent, run known, unseen, and edge cases, and count every stall or guess as a defect in the skill.

## Layout

- `SKILL.md` — the skill itself; start here
- `skill.yaml` — name, title, description, and category metadata
- `references/` — coverage, structure, generalization, zero-shot, and templates
- `scripts/check_skill.py` — deterministic checker: file layout, `skill.yaml` consistency, description and body length, reference links, secret-shaped values, and banned instance names
- `examples/minimal-skill/` — the smallest skill that passes the checker
- `tests/` — tests for the checker

## Usage

Load the skill into your agent environment and follow it when creating a new skill or revising an existing one. The checker also works on its own, with no dependencies beyond Python 3:

```
python3 scripts/check_skill.py <skill-folder>
python3 scripts/check_skill.py examples/minimal-skill
```

To scan for instance names that leaked into rules, put one name per line in `banned-names.txt` inside the target skill folder, or pass `--banned-names <file>`. Names inside an example section are allowed.

## Development

```
python3 -m unittest discover -s tests
python3 scripts/check_skill.py .
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for how changes are reviewed, and [CHANGELOG.md](CHANGELOG.md) for release notes.

## License

[MIT](LICENSE)
