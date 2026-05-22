# Research: sources/arch-packaging/aurweb/cliff.toml

## Purpose
Configures `git-cliff` changelog generation using conventional commit parsing and grouped output formatting.

## Important symbols/config
- Custom body template groups commits by parser-defined categories.
- `conventional_commits = true` with parsers for `feat`, `fix`, `doc`, `perf`, `refactor`, `test`, etc.
- Release-tag handling: `tag_pattern = "v[0-9]."`, `skip_tags = "v0.1.0-beta.1"`.
- `chore(release)` preparation commits are skipped.

## Dependencies
- Depends on commit message discipline and tag naming conventions.
- Used by release tooling/process invoking `git-cliff`.

## Integration role
Automates release note consistency and keeps changelog generation deterministic.

## Risks
- Non-conventional commit messages reduce grouping quality.
- `filter_commits = false` allows unmatched commits, potentially noisy output.

## Study notes
This file operationalizes CONTRIBUTING’s conventional-commit rule into release artifacts.
