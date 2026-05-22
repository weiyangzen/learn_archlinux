# Research: sources/arch-packaging/arch-install-scripts/completion/bash/arch-chroot

## Purpose
Bash completion definition for `arch-chroot`. It guides users toward valid flags first, then a directory argument (the new root), and conditionally suggests usernames for `-u`.

## Important symbols and config
- `_arch_chroot()`: completion function bound to `arch-chroot`.
- `_init_completion -n :`: initializes `cur`, `prev`, completion state with colon handling override.
- `opts="-N -u -r -h"`: hard-coded option list exposed by completion.
- `for i in "${COMP_WORDS[@]:1:COMP_CWORD-1}"; do ... [[ -d ${i} ]]`: once a directory argument already appears, completion exits to avoid extra directory prompting.
- `_usergroup -u`: delegates `-u` argument completion to bash-completion helper for users.
- `compopt +o dirnames` then `compopt -o dirnames`: toggles directory completion behavior based on parse position.

## Dependencies
- Requires bash-completion primitives: `_init_completion`, `_usergroup`, `compopt`, `compgen`, `COMPREPLY`, `COMP_WORDS`, `COMP_CWORD`.
- Implicitly depends on filesystem checks (`[[ -d ... ]]`) for positional behavior.

## Integration role
- Installed as part of `arch-install-scripts` shell completion assets.
- Improves install-environment ergonomics by reducing invalid completions for `arch-chroot` invocation flow.

## Risks
- Option list must track upstream command flags manually; drift can cause stale or missing suggestions.
- Directory detection is simple first-match logic and may mis-handle unusual argument ordering patterns.
- Assumes bash-completion helpers exist in runtime shell context.

## Study notes
- Behavior is intentionally minimalistic: prioritize one root directory arg and stop over-completing afterward.
- `-u` user completion is the only semantic option-aware branch; others are static flags.
