# Research: `sources/arch-packaging/arch-install-scripts/completion/zsh/_pacstrap`

## Purpose
Comprehensive Zsh completion implementation for `pacstrap`, including option completion, target path completion, and repository/package name completion via `pacman`.

## Important Symbols And Config
- `#compdef pacstrap`: binds completion to `pacstrap`.
- Option arrays:
  - `_pacstrap_args`: base help option (`-h`).
  - `_pacstrap_args_nonh`: operational flags (`-C`, `-c`, `-D`, `-G`, `-i`, `-K`, `-M`, `-N`, `-P`, `-U`).
  - `_longopts`: currently `--help`.
- `_pacman_get_command()`:
  - Constructs `cmd=( pacman 2>/dev/null )`.
  - Scans prior words for `--config` or `--root` and forwards them to pacman completion queries.
- `_pacman_completions_all_packages()`:
  - Supports `repository/package` and plain `package` completion.
  - Uses `_call_program ... pacman -Sql` to fetch package lists.
  - Parses `/etc/pacman.conf` to derive repository names for `repo/` suggestions.
- `_pacstrap()`:
  - Branches on current token shape (`-*`, `--*`, positional).
  - Enables path completion and package completion for non-option positions.
  - Disables completion when help flag already present.
- `_install_scripts()` dispatcher invokes `_pacstrap` for service `pacstrap`.

## Dependencies
- Zsh completion internals: `_arguments`, `_call_program`, `_wanted`, `compadd`, `compset`.
- Runtime system inputs: `pacman` executable and `/etc/pacman.conf`.

## Integration Role
Acts as the primary intelligent completion layer for `pacstrap` in `arch-install-scripts`, bridging installer command usage with live package metadata from pacman repositories.

## Risks / Edge Cases
- Completion quality depends on `pacman -Sql` availability and performance; package lookups may be slow on constrained systems.
- Repository extraction from `/etc/pacman.conf` uses text pattern transforms that can be brittle with unusual formatting.
- `_pacstrap_none()` exists but is not used by the dispatcher, which may indicate legacy/dead code.
- Logic checks short help (`-h`) and long help (`--help`) explicitly; future aliases would require updates.

## Study Notes
- This is the only file in this group with dynamic completion (external command execution), making it the most behaviorally significant and operationally sensitive.
- It deliberately separates base options and non-help options to simplify command-state branching in `_pacstrap()`.
