# Research: sources/arch-packaging/packages/bash/system.bashrc

## Purpose
System-wide interactive bash initialization loaded from `/etc/bash.bashrc`.

## Important symbols/config
- Non-interactive guard: `[[ $- != *i* ]] && return`
- Double-source guard variable: `BASHRCSOURCED`
- Prompt fallback when bash default prompt detected
- Terminal-title updates via `PROMPT_COMMAND+=('printf ...')` for terminal families:
  - `Eterm/alacritty/aterm/foot/gnome/konsole/kterm/putty/rxvt/tmux/xterm`
  - `screen*` alternate escape format
- Conditional bash completion sourcing:
  - `/usr/share/bash-completion/bash_completion`

## Dependencies
- Enabled by compile-time path define `SYS_BASHRC` in `PKGBUILD` CFLAGS.
- Optional runtime dependency on `bash-completion` package file presence.

## Integration role
Central distro-level interactive behavior baseline for all bash users, complementing per-user dotfiles.

## Risks
- `PROMPT_COMMAND` array manipulation assumes array-compatible shell state.
- Terminal pattern matching may miss newer emulators unless updated.
- Global config changes affect all users and can introduce shell startup regressions.

## Study notes
- Uses careful prompt-default detection to avoid overriding user custom prompts unnecessarily.
