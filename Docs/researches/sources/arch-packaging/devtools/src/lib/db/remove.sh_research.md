# Research: sources/arch-packaging/devtools/src/lib/db/remove.sh

## Purpose
Provides `pkgctl_db_remove`, the repository-removal command for package bases or partial package names. Default mode expands pkgbase inputs to all matching split packages and then calls remote `db-remove`.

## Important Symbols and Config
- Include guard: `DEVTOOLS_INCLUDE_DB_REMOVE_SH`.
- Core flags:
  - `--partial`: skip split-package expansion; remove only provided names.
  - `-a|--arch <arch>`: limit remote removal to one architecture.
  - `--noconfirm`: bypass confirmation prompt.
- Key locals:
  - `REPO`, `PKGBASES`, `pkgnames`, `partial`, `confirm`, `dbscripts_options`.
- Repo validation via `DEVTOOLS_VALID_REPOS`.
- Dynamic cache source selection based on repo suffix (`*-unstable`, `*-staging`, `*-testing`, default `multilib`).

## Dependencies
- `lib/common.sh`: `die`, `error`, messaging primitives.
- `lib/util/pacman.sh`: `update_pacman_repo_cache`, `get_pkgnames_from_repo_pkgbase`.
- `lib/util/term.sh`: terminal colors and `prompt` interactivity.
- `lib/valid-repos.sh`: authoritative valid repo list.
- External: `ssh`, remote `db-remove`, pacman metadata availability.

## Integration Role
Acts as the safety-focused removal entrypoint in packaging operations:
1. Parse and validate options.
2. Validate target repo.
3. In non-partial mode, resolve pkgbase to concrete package names from repo metadata.
4. Present removal preview and warnings.
5. Ask for confirmation unless disabled.
6. Execute remote dbscripts removal.

## Risks and Edge Cases
- `--partial` is explicitly dangerous: may leave debug packages and state-repo pkgbase records dangling.
- If metadata cache is stale/unavailable, expansion may fail or miss packages.
- Non-interactive `--noconfirm` can amplify operator mistakes.
- Unicode bullet output (`•`) may render inconsistently in some terminals, but is cosmetic only.
- Typo in message text (`explenation`) is harmless but indicates minor polish debt.

## Study Notes
- This file has the strongest local logic among the three db scripts.
- Safety model combines hard repo validation with human confirmation and explicit warning paths for partial removal.
- Remote dbscripts remain the source of truth for final mutation semantics.
