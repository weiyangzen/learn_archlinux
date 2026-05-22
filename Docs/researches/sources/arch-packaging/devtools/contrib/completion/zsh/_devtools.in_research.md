# Research: `sources/arch-packaging/devtools/contrib/completion/zsh/_devtools.in`

## Purpose
This file is the Zsh completion definition for Arch `devtools` and `pkgctl` command families. It centralizes completion behavior for top-level tools (`archbuild`, `makechrootpkg`, `diffpkg`, etc.) and deeply nested `pkgctl` subcommands (`issue`, `repo`, `db`, `version`, `license`, `aur`, `auth`).

## Important Symbols and Configuration
- `#compdef ...`: Registers all command names this completion file serves, including aliases like `extra-x86_64-build=archbuild`.
- `_DEVTOOLS_LIBRARY_DIR=${_DEVTOOLS_LIBRARY_DIR:-@pkgdatadir@}`: Runtime location for sourced validation libraries; supports override via environment.
- `source .../lib/valid-*.sh`: Imports canonical value lists used by completion menus:
  - repos, tags, inspect modes, search formats, version formats, issue labels, build-install modes.
- Argument spec arrays (`_archbuild_args`, `_pkgctl_build_args`, `_pkgctl_issue_list_args`, etc.): Each array encodes options, help text, positional arguments, and dynamic completion targets.
- `_devtools_completions_all_packages()`: Dynamically fetches package names using `pacman -Sql`, deduplicates with `typeset -U`, and injects via `compadd`.
- `_pkgctl_*_cmds` arrays: Enumerate subcommand trees for `_handle_subcommands` dispatch.
- `_handle_subcommands()`: Generic recursive dispatcher using `typeset -p` introspection and Zsh `_arguments`/`_values` state machine.
- `_devtools()`: Entrypoint that maps invoked binary name (`$service`) to matching array namespace (`_${service//-/_}`) and delegates dispatch.

## Dependencies
- Zsh completion internals: `_arguments`, `_values`, `compadd`, `_files`, state variables like `line` and `state`.
- Devtools library scripts under `${_DEVTOOLS_LIBRARY_DIR}/lib/` for validated completion domains.
- Local pacman database availability for package-name completion (`pacman -Sql`).
- Correct packaging-time substitution of `@pkgdatadir@`.

## Integration Role
- UX layer for CLI tooling: this file does not perform packaging actions; it defines discoverability and safe option/value guidance.
- Bridges static command structure and dynamic runtime data:
  - static: option flags/subcommands and descriptions,
  - dynamic: repository/tag/label enums and package list queries.
- Supports new `pkgctl` surface area (issue, version, license, search, db actions) while still covering legacy devtools commands.

## Risks and Maintenance Notes
- Tight coupling to command-line interfaces: any flag or subcommand drift in devtools/pkgctl can cause stale or misleading completions.
- External lib contract risk: missing/renamed `valid-*.sh` files will break value completion domains.
- Runtime cost and environment dependence: `pacman -Sql` in completion context may be slow or unavailable in minimal containers/chroots.
- Potential arg-spec defects are easy to introduce in long arrays (quoting, positional index reuse, option exclusivity grouping).
- `_pkgctl_issue_move_args` declares two `1:` positional entries (`issue_iid` and `pkgbase`), which may indicate an ambiguity or typo in completion spec.

## Study Notes
- The design is intentionally data-driven: most maintenance happens by editing per-command `*_args` arrays rather than function logic.
- Recursive `_handle_subcommands` makes nesting depth cheap; extending command trees usually requires only new `*_cmds` + `*_args` arrays.
- For debugging completion mismatches, validate in this order:
  1. command/subcommand name normalization (`-` to `_`),
  2. existence of matching `*_cmds`/`*_args` arrays,
  3. sourced `DEVTOOLS_VALID_*` values,
  4. positional index definitions in `_arguments` specs.
