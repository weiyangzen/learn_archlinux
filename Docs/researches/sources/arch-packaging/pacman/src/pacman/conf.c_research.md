# Research: sources/arch-packaging/pacman/src/pacman/conf.c

## Purpose
Central configuration subsystem: parses `pacman.conf` (including includes), resolves defaults/sysroot behavior, prepares repository definitions, and initializes libalpm with callbacks/options.

## Important Symbols / Config Mechanics
- Global: `config_t *config`.
- Lifecycle: `config_new`, `config_free`, `config_repo_free`.
- Parsing pipeline:
  - INI directive dispatch: `_parse_directive`, `_parse_options`, `_parse_repo`
  - Include recursion and glob handling: `process_include`, `globdir`, max depth=10
  - Helpers: `setrepeatingoption`, `parse_number`, `process_siglevel`, `process_cleanmethods`, `process_usage`
- Variable expansion and path shaping:
  - Repo URL variables: `replace_server_vars`, `replace_server_list_vars`
  - Sysroot path rewriting: `prepend_sysroot`
  - Default finalization: `setdefaults`
- libalpm setup: `setup_libalpm` (registers callbacks, DBs, siglevels, hook/cache dirs, download sandbox options, assume-installed deps).
- External fetch path: `download_with_xfercommand` using `systemvp` and `%u`/`%o` token substitution.

## Dependencies
- `ini.c` parser callback contract.
- `callback.c` for UI/log/event integration with libalpm.
- `util.*` path/printing helpers.
- libalpm handle/options/database registration APIs and sandbox/fetch capabilities.

## Integration Role
- Called by main CLI startup (`pacman.c:parseconfig`) and by `pacman-conf` tool (`parseconfigfile`, `setdefaults`) to build a consistent runtime configuration.
- Owns precedence merge between CLI-provided values, config file directives, and compile-time defaults.

## Risks
- Large option surface and stateful precedence handling are error-prone during refactors.
- `XferCommand` execution path has process/signal complexity and relies on correct quoting/splitting.
- Include recursion and globbing can be hard to reason about with deeply nested configs.
- Sysroot prepending mutates many paths/URLs; subtle path bugs can affect chroot/guest operations.

## Study Notes
- `parseconfig()` performs parse -> defaults -> libalpm setup, then frees transient repo config list.
- Color strings are configured centrally (`enable_colors`) and consumed across output modules.
