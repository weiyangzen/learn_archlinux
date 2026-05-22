# Research: sources/arch-packaging/devtools/src/lib/version/check.sh

## Purpose
Implements `pkgctl version check` behavior: compares local `PKGBUILD` `pkgver` values against upstream versions resolved via `nvchecker`, then reports up-to-date / out-of-date / failure groups in either pretty text or JSON.

## Important symbols and config
- `PKGCTL_VERSION_CHECK_EXIT_UP_TO_DATE=0`, `..._OUT_OF_DATE=2`, `..._FAILURE=3`: explicit exit contract for callers and CI.
- `pkgctl_version_check_usage()`: CLI help text and flag documentation.
- `pkgctl_version_check()`: top-level workflow.
  - Parses `--json`, `--format`, `--verbose`, and target paths.
  - Auto-targets `.` when run in a directory with `PKGBUILD`.
  - Uses spinner (`term_spinner_start/stop`) for pretty output mode.
  - Sources `./PKGBUILD`, derives `pkgbase`, calls `get_upstream_version`, compares with `vercmp`.
  - Aggregates `up_to_date[]`, `out_of_date[]`, `failure[]`, and `json_data[]`.
- `build_json_package_version_entry()`: emits one structured JSON object per package using `jq`.
- `get_upstream_version()`: validates `.nvchecker.toml`, executes `nvchecker --logger json`, filters/parses output via `jq`, extracts version for current `pkgbase`.
  - Honors per-user keyfile at `${XDG_CONFIG_HOME:-$HOME/.config}/nvchecker/keyfile.toml`.
  - Disables Git config/prompt env (`GIT_TERMINAL_PROMPT=0`, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_SYSTEM=/dev/null`).
  - Special-cases `source = "manual"` + `version=None` to treat package as up-to-date.
- `nvchecker_check_config()`: security/policy guardrails.
  - Requires config file.
  - Forbids top-level `keyfile`, `httptoken`, `token`.
  - Requires section for `pkgbase`; forbids non-`pkgbase` sections.
  - Forbids `source = "cmd"`.
- `nvchecker_check_error()`: converts JSON error events to newline-delimited failure messages.
- `pkgctl_version_check_summary()` / `pkgctl_version_check_spinner()`: progress + summary rendering.

## Dependencies
- Internal libs: `lib/common.sh`, `lib/util/term.sh`, `lib/valid-version.sh`.
- makepkg util: `/usr/share/makepkg/util/message.sh`.
- External commands: `nvchecker`, `jq`, `vercmp`, `grep`, `mktemp`, `mv`, `pushd/popd` shell builtins.
- Runtime inputs: `PKGBUILD`, `.nvchecker.toml`, optional nvchecker keyfile.

## Integration role
- Core read-only version-audit primitive used by other version subcommands.
- `setup.sh` invokes it after generating configs (`pkgctl_version_check --verbose ...`).
- `upgrade.sh` sources this file and reuses `get_upstream_version()` (shared upstream resolution + config policy checks).
- Exit codes provide machine-readable state for automation.

## Risks and edge cases
- Sources `./PKGBUILD` directly; malformed or side-effect-heavy PKGBUILDs can fail or behave unexpectedly.
- Strict `.nvchecker.toml` policy (single-pkgbase section, no additional sections) can reject valid-but-complex configs.
- JSON mode always returns shell success (`return 0`) even when entries include failures/outdated states; consumers must inspect payload.
- `grep`-based config checks are format-sensitive (e.g., unusual TOML spacing/comments may evade or over-trigger checks).
- Spinner uses temp files and `mv`; interrupted sessions can leave stale status dirs.

## Study notes
- This module is both policy enforcement (safe nvchecker usage) and output orchestration.
- Security stance is explicit: reject embedded secrets and command execution sources in project config.
- Good place to extend when adding output formats or richer status categories.
