# Research: sources/arch-packaging/packages/bash/dot.bash_profile

## Purpose
Skeleton login-shell profile for new users, delegating to `.bashrc` when present.

## Important symbols/config
- Key line: `[[ -f ~/.bashrc ]] && . ~/.bashrc`

## Dependencies
- Installed as `/etc/skel/.bash_profile` by package recipe.
- Runtime depends on user-managed `~/.bashrc` contents.

## Integration role
Ensures login shells load interactive setup in `.bashrc` using common bash practice.

## Risks
- If users remove/rename `.bashrc`, login initialization becomes minimal.

## Study notes
- Very conservative default avoids embedding distro-specific policy in user profile.
