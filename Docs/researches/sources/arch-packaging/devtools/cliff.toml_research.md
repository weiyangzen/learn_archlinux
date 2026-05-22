# Research: sources/arch-packaging/devtools/cliff.toml

## Purpose
Configuration for `git-cliff` changelog generation based on conventional commits and custom grouping/formatting rules.

## Important Symbols / Config
- `[changelog]`
  - `header = "# Changelog\n\n"`
  - templated `body` renders version/date and grouped commit entries.
  - Includes support for `Component` trailer override and inline `Fixes #...` extraction.
  - `trim = true` removes template boundary whitespace.
- `[git]`
  - `conventional_commits = true`
  - `commit_parsers` groups by prefixes (`feat`, `fix`, `doc`, `perf`, `test`, `chore`) and adds `Security` group when body matches `security`.
  - skips `chore(release): version` commits.
  - `filter_commits = false` keeps unmatched commits rather than dropping them.
  - `tag_pattern = "^v[0-9]+\.[0-9]+\.[0-9]+.*"`

## Dependencies
- Requires `git-cliff` in release flow.
- Depends on commit message discipline (conventional commits + optional trailers).

## Integration Role
Feeds `Makefile` `tag`/`release` targets to generate release notes and changelog sections in stable format. It bridges commit practices documented in README to publishable release metadata.

## Risks
- If contributors violate conventional-commit format, grouping quality degrades.
- `filter_commits = false` can allow noisy/unclassified commits into changelog output.
- `tag_pattern` assumes semantic `vX.Y.Z` tagging convention.

## Study Notes
- Template is customized for Arch workflow via `Component` footer handling.
- Commit sorting by message inside each group improves deterministic presentation.
