# Research: sources/arch-packaging/pacman/scripts/completion/zsh_completion.in

## Purpose
Comprehensive Zsh completion definition for `pacman`, `pacman-conf`, `pacman-key`, and `makepkg`, with rich subcommand-aware argument completion using Zsh’s `_arguments` framework.

## Important Symbols / Config
- Command scope declaration:
  - `#compdef pacman pacman.static=pacman pacman-conf pacman-key makepkg`
- Main option/behavior tables:
  - `_pacman_opts_commands`, `_pacman_opts_common`
  - `_pacman_opts_query_actions`, `_pacman_opts_query_modifiers`
  - `_pacman_opts_sync_actions`, `_pacman_opts_sync_modifiers`
  - `_pacman_opts_remove`, `_pacman_opts_database`, `_pacman_opts_files`, `_pacman_opts_pkgfile`
- Pacman dispatch and actions:
  - `_pacman_zsh_comp` routes by selected operation/flags.
  - `_pacman_action_*` handlers provide context-specific `_arguments` specifications.
- Dynamic completion providers:
  - `_pacman_completions_all_packages`, `_pacman_completions_installed_packages`
  - `_pacman_completions_all_groups`, `_pacman_completions_installed_groups`
  - `_pacman_completions_repositories`, `_pacman_all_packages`
  - `_pacman_get_command` propagates selected `--config` / `--root` to query subprocesses.
- Pacman-conf support:
  - `_pacman_conf_*` tables and handlers, including repo-aware directive completion.
  - Includes hidden directive easter egg completion `ILoveCandy`.
- Pacman-key and makepkg support:
  - `_pacman_key_shortopts`, `_pacman_key_longopts`, `_pacman_key_options`, `_pacman_key_list`
  - `_makepkg_shortopts`, `_makepkg_longopts`, `_makepkg`
- Install-time placeholders to be substituted:
  - `@sysconfdir@`, `@localstatedir@`, `@keyringdir@`

## Dependencies
- Zsh completion internals: `_arguments`, `_call_program`, `_alternative`, `_wanted`, `_sequence`, `compset`, `_describe`, `_files`, `_path_files`.
- External commands: `pacman`, `pacman-conf`, `pacman-key`, `awk`, `sed`, `uniq`.
- Relies on filesystem layout for installed package database under substituted `@localstatedir@/lib/pacman/local`.

## Integration Role
This is the canonical Zsh completion template used by pacman packaging/install workflows. It mirrors CLI capabilities across multiple commands and supplies live, environment-sensitive completions (repositories, packages, groups, keyring material), including support for alternate config/root options.

## Risks
- High maintenance surface: many hardcoded option lists across four tools can desynchronize from upstream CLI behavior.
- Parsing fragility: `_pacman_key_list` parses human-readable key listings; output-format changes may break candidate extraction.
- Potential logic smell: duplicate `T*` case branches in `_pacman_zsh_comp` increase ambiguity and maintenance risk.
- Template substitution risk: unresolved placeholders (`@...@`) will break path-based completions if install/render steps fail.
- Runtime cost: frequent subprocess calls for completion can impact responsiveness on slower hosts.

## Study Notes
- The script is structured as declarative option tables plus dispatcher/action functions, making it readable but broad.
- `_pacman_get_command` is a key integration detail ensuring completion queries respect user-selected config/root context.
- `pacman-conf` completion includes directive-level completion, not just option flags, which is deeper than typical command completion scripts.
