# Research: sources/arch-packaging/arch-install-scripts/completion/bash/pacstrap

## Purpose
Bash completion for `pacstrap` that combines option completion, directory completion for the target root, and package-name completion by reusing pacman completion helpers.

## Important symbols and config
- Preload guard:
- `if ! declare -F _pacman_pkg > /dev/null; then _completion_loader pacman; fi`
- Ensures pacman completion function is available before defining `pacstrap` completion.
- `_pacstrap()`: main completion function.
- `opts="-C -c -D -G -i -K -M -N -P -U -h"`: static flag list.
- Directory-first parse loop over prior args:
- When a directory arg is already present, calls `_pacman_pkg Slq` to complete package names.
- `case ${prev}`:
- `-h`: stop completion.
- `-C`: switch to default file completion (`compopt -o default`) for config path.
- Final fallback `compopt -o dirnames`: if no root directory yet, prefer directory candidates.

## Dependencies
- Bash-completion core plus pacman completion stack: `_completion_loader`, `_pacman_pkg`, `compopt`, `compgen`, and standard completion variables.
- Runtime dependency on pacman completion definitions being installed/loadable.

## Integration role
- Bridges `pacstrap` and pacman ecosystem completion so users can pick packages after selecting install root.
- Important quality-of-life piece in interactive Arch bootstrap sessions.

## Risks
- Tight coupling to pacman completion internals (`_pacman_pkg Slq` signature); upstream changes could break package suggestions.
- Static option list can drift from actual `pacstrap` behavior.
- Parsing logic assumes first directory-like arg indicates transition from flags to packages.

## Study notes
- This is the most integrated script among the three because it composes another completion provider rather than only static `compgen` lists.
- Completion mode changes dynamically: options -> directory -> package names.
