# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Unreleased

### Added

- MIT license.
- Logo (`assets/logo.svg`, `assets/icon.png`) and README badges.
- English README, with the original Japanese text kept as `README.ja.md`.
- `CONTRIBUTING.md`, issue and pull request templates.
- `examples/minimal-skill/`, the smallest skill that passes the checker.
- Tests for `scripts/check_skill.py` under `tests/`.

### Fixed

- `check_skill.py` now reports a missing `--banned-names` file as an error instead of silently skipping the scan, and prints usage instead of a traceback when the flag has no value.
- `check_skill.py` now scans scripts and config files (`.py`, `.sh`, `.json`, `.toml`) for secret-shaped values, not only Markdown and YAML.

## 0.1.0 - 2026-12-04

### Added

- Initial release: the four gates (population coverage, four-layer structure, generalization, zero-shot trial) in `SKILL.md`, five reference files, and the deterministic checker in `scripts/check_skill.py`.
