# Research: sources/arch-packaging/pacman/src/pacman/pacman-conf.c

## Purpose
Standalone CLI utility to query parsed `pacman.conf` values (`pacman-conf`).

## Important Symbols
- Program globals: `directives`, `repo_name`, `repo_list`, `verbose`, separator `sep`.
- CLI parsing: `parse_opts` (`--config`, `--rootdir`, `--sysroot`, `--repo`, `--repo-list`, etc.).
- Output helpers: `show_bool`, `show_str`, `show_int`, `show_list_str`, `show_cleanmethod`, `show_siglevel`, `show_usage`.
- Dump/query paths: `dump_config`, `dump_repo`, `list_directives`, `list_repo_directives`, `list_repos`.

## Dependencies
- Reuses core config engine from `conf.c` (`config_new`, `parseconfigfile`, `setdefaults`).
- Uses libalpm enums for siglevel/usage formatting.

## Integration Role
- Introspection/debug tool for config state; not part of package transaction execution.
- Shares config semantics with main pacman by using the same parser/defaulting logic.

## Risks
- Directive mapping is manual and lengthy; duplicates/typos can cause mismatched query behavior.
- Includes a repeated `DisableSandbox` branch in directive checks, worth validating for intent.

## Study Notes
- Verbose mode auto-enables when querying multiple directives to preserve key context.
