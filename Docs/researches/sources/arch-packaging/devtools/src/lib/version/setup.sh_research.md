# Research: sources/arch-packaging/devtools/src/lib/version/setup.sh

## Purpose
Implements `pkgctl version setup`: auto-generates `.nvchecker.toml` from `PKGBUILD` source metadata (or explicit URL), with heuristics for common upstream ecosystems, then optionally runs version checks.

## Important symbols and config
- `pkgctl_version_setup_usage()`: CLI usage and options.
- `pkgctl_version_setup()`: orchestrator.
  - Flags: `--force`, `--prefer-platform-api`, `--url`, `--no-check`, `--no-upstream`.
  - Defaults target to `.` when `PKGBUILD` exists.
  - Runs `nvchecker_setup` per directory and queues successful targets for post-setup check.
- `nvchecker_setup(path, force, prefer_platform_api, override_url, no_upstream)`:
  - Validates/sources `PKGBUILD`, computes `pkgbase`.
  - Collects candidate URLs from `source[]` and optional `url` variable.
  - Blocks overwrite unless `--force`.
  - Filters out local files, signatures, patches, query/fragment suffixes.
  - Dispatches URL parsing to source-specific setup helpers.
  - Writes generated TOML section to `.nvchecker.toml`.
  - `--no-upstream` writes `source = "manual"`.
- URL/parser helpers:
  - `get_git_url_from_parts()`: normalizes git repo URL, strips archive path patterns.
  - `nvchecker_setup_git()`, `_github()`, `_gitlab()`, `_pypi()`, `_hackage()`, `_npm()`, `_rubygems()`, `_cpan()`, `_crates_io()`.
  - `git_tags_have_version_prefix()`: probes remote tags via `git ls-remote` and adds `prefix = "v"` when detected.
- Section escaping: wraps `pkgbase` in quotes if containing `.` or `+` to remain TOML-compatible.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/version/check.sh`.
- makepkg util: `/usr/share/makepkg/util/message.sh`, `/usr/share/makepkg/util/source.sh` (`get_url`).
- External commands: `git`, `grep`, `mapfile`, and shell builtins.
- Runtime files: `PKGBUILD`, target `.nvchecker.toml`.

## Integration role
- Bootstraps version-tracking config for packages so `version check` and `version upgrade` can run reliably.
- Reuses `pkgctl_version_check` immediately (unless `--no-check`) to validate generated config and report status.
- Acts as policy/heuristic boundary between heterogeneous source URLs and normalized nvchecker schema.

## Risks and edge cases
- URL heuristics are best-effort and may fail for uncommon source layouts, mirrors, or wrapped download endpoints.
- Parser intentionally skips `.patch`, `.asc`, `.sig`, and local files; packages with only those sources require manual setup or `--no-upstream`.
- `git ls-remote` prefix detection can fail silently when network/auth unavailable, leading to missing `prefix = "v"` hints.
- Existing `.nvchecker.toml` is treated as configured and skipped unless forced; no merge behavior.
- Sourcing `PKGBUILD` can execute complex shell logic and may fail in constrained environments.

## Study notes
- This file captures most domain knowledge of archive/release URL patterns across ecosystems.
- `--prefer-platform-api` is a strategic choice: generic git source vs platform-native source (`github`/`gitlab`) with `use_max_tag`.
- Good extension points: new `nvchecker_setup_<ecosystem>()` helpers or better URL disambiguation logic.
