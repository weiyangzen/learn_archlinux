# Research: `sources/arch-packaging/devtools/src/lib/aur/drop-from-repo.sh`

## Purpose
Implements the `pkgctl` helper that migrates an Arch package repository from official repos to AUR: rewrites/sets AUR remote, ensures branch and metadata compatibility, pushes to AUR, optionally disowns package, and removes package from official pacman repo.

## Important symbols and config
- Include guard: `DEVTOOLS_INCLUDE_AUR_DROP_FROM_REPO_SH` prevents double sourcing.
- Library root: `_DEVTOOLS_LIBRARY_DIR` defaulting to `@pkgdatadir@`.
- Public functions:
  - `pkgctl_aur_drop_from_repo_usage`: prints CLI help.
  - `pkgctl_aur_drop_from_repo`: main workflow.
- Option flags:
  - `--no-disown` sets `DISOWN=0`.
  - `-f|--force` sets `FORCE=1` and uses `AUR_OVERWRITE=1` with SSH env forwarding.
- External config/vars:
  - `AUR_URL_SSH` for SSH remote target (`${AUR_URL_SSH}:${pkgbase}.git`).

## Dependencies
- Sourced devtools libs:
  - `lib/common.sh` (`die`, `msg`, `msg2`, `warning` utilities).
  - `lib/db/remove.sh` (`pkgctl_db_remove`).
  - `lib/util/pacman.sh` (`get_pacman_repo_from_pkgbuild`).
- Sourced makepkg message helper: `/usr/share/makepkg/util/message.sh` (`stat_busy`, `stat_done`).
- External tools: `realpath`, `git`, `makepkg`, `ssh`, shell builtins (`pushd/popd`, `basename`).

## Integration role
- Lives in devtools AUR library layer and is intended to be sourced by a higher-level `pkgctl aur drop-from-repo` command wrapper.
- Bridges two systems:
  - AUR Git workflow (`origin` remote, branch expectations, `.SRCINFO`, push/disown).
  - Official repository maintenance (`pkgctl_db_remove` after successful AUR handling).
- Supports multi-path invocation; if no args and current dir has `PKGBUILD`, defaults to `.`.

## Behavior notes
- Validates each path via canonical `realpath`; non-directories are skipped silently.
- Derives `pkgbase` from directory basename, stripping optional `.git` suffix.
- Requires Git repo and `PKGBUILD` in target directory; otherwise hard-fails with `die`.
- If current branch is `main`, renames to `master` and updates branch merge config.
- Creates and commits `.SRCINFO` only if not already tracked in `HEAD`.
- Sets local remote HEAD to `master` after push for future clone consistency.
- Auto-detects pacman repo from `PKGBUILD`; warns for manual deletion if undetectable.

## Risks and edge cases
- Partial migration risk: push/disown may succeed while later repo removal fails (no transaction/rollback).
- Branch assumption risk: only handles `main -> master`; other default branch names are not normalized.
- Implicit commit side effect: auto-generated `.SRCINFO` is committed, which mutates local history.
- `origin` is overwritten/repointed unconditionally; can disrupt existing remote topology.
- Non-directory manifest entries are silently ignored, which may hide user mistakes.

## Study notes
- This script encodes Arch’s AUR convention that upload branch is `master`.
- Force push path depends on SSH env forwarding (`SendEnv=AUR_OVERWRITE`), so SSH client/server policy must permit it.
- Official repo cleanup is delegated, so safety/permissions are governed by `pkgctl_db_remove` implementation and caller environment.
