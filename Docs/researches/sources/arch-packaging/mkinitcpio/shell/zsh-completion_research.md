# Research: sources/arch-packaging/mkinitcpio/shell/zsh-completion

## Purpose
Implements Zsh completion for `mkinitcpio` and `lsinitcpio` using native `_arguments` grammar, including rich option docs and domain-specific argument completion.

## Important Symbols And Config
- `#compdef lsinitcpio mkinitcpio`: Registers one completion script for both commands.
- `_detect_kver()`: Same helper strategy as Bash completion; calls `functions run_mkinitcpio_func kver` through `MKINITCPIO_LIBRARY` or `@INITCPIO_LIBDIR@` fallback.
- `_find_kernel_versions()`: Scans `/boot/*`, validates non-symlink regular files, then `compadd` emits both versions and paths (deduplicated via `${(u)version}`).
- `hookdirs=('@INITCPIO_LIBDIR@/install')`: Search roots for hook-name/path completion.
- `case $service in ... )`: Splits completion behavior per invoked command.
- `lsinitcpio` branch:
  - `_arguments` definitions for core flags (`--analyze`, `--config`, `--list`, `--extract`, etc.)
  - Positional image path completion via `_files`.
- `mkinitcpio` branch:
  - Extensive `_arguments` list including UKI/ukify options.
  - Comma-separated hook sequence completion for `--addhooks` and `--skiphooks` via `_sequence -s ,`.
  - Preset completion from `@SYSCONFDIR@/mkinitcpio.d` using glob filtering.
  - Directory-only completion for flags expecting directories (`_files -/`).
- Build-time placeholders:
  - `@INITCPIO_LIBDIR@`
  - `@SYSCONFDIR@`

## Dependencies
- Zsh completion functions: `_arguments`, `_files`, `_path_files`, `_sequence`, `compadd`.
- External helper script contract for kernel version detection.
- Filesystem conventions for hooks, presets, and boot kernel images.

## Integration Role
- Provides Zsh-native completion UX with inline help descriptions for each flag.
- Aligns command-line discoverability with mkinitcpio/lsinitcpio feature surface, especially around UKI generation options.
- Complements Meson install output `_mkinitcpio` loaded by Zsh completion system.

## Risks
- CLI evolution risk: hand-maintained `_arguments` specs can diverge from real command options.
- `--no-ukify` argument annotation currently declares `:path:_files`; if the flag is truly no-argument, completion metadata may be inconsistent.
- `/boot` scanning and helper invocation may add latency in large or unusual boot layouts.
- Hook completion suggests path entries from hook dirs; user may see filesystem-oriented choices instead of strictly logical hook IDs.

## Study Notes
- Compared with Bash completion, Zsh version is more descriptive due to `_arguments` help strings and per-option typing.
- Completion logic deliberately includes both human-friendly metadata and practical file/path fallback behaviors.
