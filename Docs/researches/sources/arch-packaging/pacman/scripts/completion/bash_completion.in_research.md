# Research: sources/arch-packaging/pacman/scripts/completion/bash_completion.in

## Purpose
Bash completion template for `pacman`, `makepkg`, and `pacman-key`. It provides context-aware options and argument suggestions for Arch packaging workflows.

## Important Symbols / Config
- Core helper functions:
  - `_arch_compgen`: builds `COMPREPLY` and removes already-used flags.
  - `_arch_ptr2comp`: expands dual long/short option tables into completion candidates.
  - `_arch_incomp`: tests whether a specific operation flag appears in the current command line.
- Command-specific functions:
  - `_pacman`: top-level completion dispatch for pacman operations (`-D/-F/-Q/-R/-S/-U`).
  - `_makepkg`: completion logic for makepkg short and long options.
  - `_pacman_key`: completion logic for pacman-key commands and key IDs.
  - `_pacman_keyids`: extracts key IDs/emails from `pacman-key --list-keys` output.
  - `_pacman_pkg`, `_pacman_repo_list`, `_pacman_file`: package/repo/file candidate providers.
- Registration:
  - `complete -F _pacman pacman`
  - `complete -F _makepkg makepkg`
  - `complete -F _pacman_key -o default pacman-key`

## Dependencies
- Bash completion framework primitives: `_init_completion`, `compopt`, `compgen`, `_filedir`.
- External commands: `pacman`, `pacman-conf`, `pacman-key`, `awk`, `cut`, `sort`.
- Assumes command output formats used for parsing (notably `pacman-key --list-keys`).

## Integration Role
This file is the editable bash completion source in pacman packaging scripts. It integrates CLI metadata (operation flags, modifiers, argument types) with live system state queries (installed packages, repo lists, keys), improving operator ergonomics for package management tasks.

## Risks
- Option drift: hardcoded option tables can become stale as pacman/makepkg/pacman-key evolve.
- Parsing fragility: key extraction depends on textual `pacman-key` output format and awk/shell parsing behavior.
- Performance/UX: invoking pacman queries during completion may feel slow on large package databases or constrained systems.
- Context heuristics: `_arch_incomp` regex matching can mis-detect edge command lines.

## Study Notes
- The design favors compact option table encoding (`(long-list, short-list)` pairs) then expansion via `_arch_ptr2comp`.
- Behavior is intentionally permissive for some contexts (`compopt +o default`) to fall back to filesystem completion when semantic completion is ambiguous.
- Cross-compare with `zsh_completion.in` to track parity gaps and shell-specific behavior differences.
