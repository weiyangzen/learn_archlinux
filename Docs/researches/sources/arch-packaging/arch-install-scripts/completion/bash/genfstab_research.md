# Research: sources/arch-packaging/arch-install-scripts/completion/bash/genfstab

## Purpose
Bash completion script for `genfstab`, offering flag completion, constrained value completion for `-t`, and directory handling for the target mountpoint input.

## Important symbols and config
- `_genfstab()`: function registered via `complete -F _genfstab genfstab`.
- `opts="-f -L -p -P -t -U -h"`: exposed flag set.
- `case ${prev}` branches:
- `-f`: returns early (expects file path; leaves default behavior).
- `-t`: completes one of `LABEL UUID PARTLABEL PARTUUID`.
- `if [[ ${cur} = -* ]]`: only suggest options for dash-prefixed current token.
- Directory short-circuit loop over previous args: if a directory already provided, disable dirnames with `compopt +o dirnames` and return.

## Dependencies
- Bash-completion helpers and shell completion globals: `_init_completion`, `compopt`, `compgen`, `COMPREPLY`, `COMP_WORDS`, `COMP_CWORD`.
- Filesystem directory test (`[[ -d ... ]]`) influences completion mode.

## Integration role
- Complements `genfstab` during Arch installation workflow by accelerating common option/value usage.
- Encodes command semantics (`-t` accepted token set) directly into CLI UX.

## Risks
- Maintained option/value tables can become outdated if `genfstab` gains or changes flags.
- Early return for `-f` relies on caller/default completion behavior and may vary by shell setup.
- Positional directory detection is heuristic and can be brittle under atypical ordering.

## Study notes
- The script is mostly static, with a single semantic value completion branch for `-t`.
- Uses a conservative strategy: once a mountpoint directory is present, stop suggesting more directories/options.
