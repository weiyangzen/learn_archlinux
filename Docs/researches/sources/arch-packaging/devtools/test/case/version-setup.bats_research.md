# Research: sources/arch-packaging/devtools/test/case/version-setup.bats

## Purpose
This file is a Bats test suite validating `pkgctl_version_setup` behavior from devtools' version library. It ensures the command generates `.nvchecker.toml` correctly for many upstream source URL patterns and enforces overwrite safety semantics.

## Important Symbols And Config
- `bats_require_minimum_version 1.5.0`: pins test runtime features/compatibility.
- `export _DEVTOOLS_LIBRARY_DIR="${PWD}/src"`: points tests at in-repo library code, avoiding system-installed copies.
- `_pkgctl_version_setup()`: wrapper that sources `src/lib/version/setup.sh` and invokes `pkgctl_version_setup`.
- `setup_and_check_config()`: reusable helper that enters a fixture directory, runs setup with `--force --no-check` (plus optional flags), and diffs produced `.nvchecker.toml` against `nvchecker.assert.toml`.
- `@test "opt-no-force"`: negative test; pre-creates `.nvchecker.toml` and asserts command fails without `--force`.
- `@test "opt-url"`: validates explicit `--url` handling with a crates.io download URL.
- Remaining `@test` blocks: matrix coverage across host/source forms:
  - GitHub tarball/git (+ `--prefer-platform-api` variants)
  - GitLab archlinux and multi-group URLs (+ API preference variants)
  - Codeberg, PyPI mirrors, npm, RubyGems, CPAN, crates endpoints, Hackage, custom git, dotted pkgbase

## Dependencies
- Bats test framework (`@test`, `run`, assertion behavior).
- Local shell library: `src/lib/version/setup.sh` providing `pkgctl_version_setup`.
- Fixture tree under `test/fixture/version/setup/*` with expected output snapshots (`nvchecker.assert.toml`).
- Shell tools used directly: `pushd`, `popd`, `diff`, `touch`.

## Integration Role
- Serves as regression coverage for URL/source-type inference logic in `pkgctl_version_setup`.
- Protects CLI behavior around destructive writes (`--force`) and network-check disabling (`--no-check`) in deterministic test runs.
- Anchors fixture-driven expectations so refactors in version parsing/platform selection can be validated quickly.

## Risks And Edge Cases
- Heavy dependence on fixture directory naming and expected snapshots; stale fixtures can mask logic drift if not updated carefully.
- `source ${_DEVTOOLS_LIBRARY_DIR}/lib/version/setup.sh` is unquoted; path spaces would break (likely acceptable in CI but still a shell fragility).
- Tests focus on generated config diffing, not deeper semantic validation of downstream nvchecker runtime behavior.
- Broad URL matrix is good coverage, but missing cases may still exist for new forge patterns or redirect styles.

## Study Notes
- The suite intentionally centralizes invocation through `setup_and_check_config`, making scenario extension low effort.
- `--prefer-platform-api` is treated as a key behavioral switch and receives paired coverage across GitHub/GitLab fixture families.
- `opt-no-force` is the principal safety contract test; keep it intact when modifying overwrite logic.
