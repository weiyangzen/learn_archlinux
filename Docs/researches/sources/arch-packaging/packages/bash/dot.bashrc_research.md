# Research: sources/arch-packaging/packages/bash/dot.bashrc

## Purpose
Default per-user interactive bash configuration skeleton.

## Important symbols/config
- Early non-interactive guard: `[[ $- != *i* ]] && return`
- Default aliases:
  - `alias ls='ls --color=auto'`
  - `alias grep='grep --color=auto'`
- Prompt default: `PS1='[\u@\h \W]\$ '`

## Dependencies
- Installed as `/etc/skel/.bashrc`.
- Behavior depends on user shell session flags and available coreutils/grep color support.

## Integration role
Sets usable baseline prompt and colorized command behavior for newly created accounts.

## Risks
- Alias behavior can surprise scripts if sourced manually in nonstandard contexts.
- Prompt may be overridden by system/user later config order.

## Study notes
- Keeps scope intentionally small compared to feature-heavy distro defaults.
