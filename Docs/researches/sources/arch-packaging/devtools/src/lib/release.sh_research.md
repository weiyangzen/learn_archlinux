# Research: sources/arch-packaging/devtools/src/lib/release.sh

## Purpose
Coordinates package release: target repo resolution, commit/tag/upload via `commitpkg`, and optional DB update.

## Important symbols/config
- Include guard: `DEVTOOLS_INCLUDE_RELEASE_SH`.
- Sources: `lib/db/update.sh`, `lib/util/pacman.sh`, `lib/valid-repos.sh`, `/usr/share/makepkg/util/util.sh`.
- `pkgctl_release_usage`: documents `--message`, `--repo`, `--staging`, `--testing`, `--db-update`.
- `pkgctl_release_check_option_group`: enforces mutual exclusion among repo-selection options.
- `pkgctl_release` workflow:
  - Parses options and package paths.
  - Defaults path list to current directory when none given.
  - Auto-updates pacman cache (`update_pacman_repo_cache multilib`) for detection if `--repo` absent.
  - For each pkgbase path: resolve official repo with `get_pacman_repo_from_pkgbuild PKGBUILD`.
  - Enforces rules: `--repo` forbidden for existing official packages unless unstable target; mandatory for new packages.
  - Warns when `.nvchecker.toml` is missing.
  - Applies staging/testing remap (and core defaults to `core-testing`).
  - Executes `commitpkg repo message`.
  - Optionally runs `pkgctl_db_update`.

## Dependencies
- External/submodule functions: `update_pacman_repo_cache`, `get_pacman_repo_from_pkgbuild`, `commitpkg`, `warning`, `msg`, `in_array`.

## Integration role
Primary production release orchestrator bridging package git repos and binary repo publication.

## Risks
- `pushd`/`popd` and per-path state can fail hard under `set -e` without recovery.
- Automatic `core -> core-testing` default can surprise users expecting direct core release.
- Depends on local PKGBUILD accuracy and repo cache freshness.

## Study notes
This file embeds policy gates (official-repo protections) rather than pure plumbing, making it a key governance point.
