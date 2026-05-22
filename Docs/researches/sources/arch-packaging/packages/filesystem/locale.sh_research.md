# Research: sources/arch-packaging/packages/filesystem/locale.sh

## Purpose
Profile snippet that initializes locale environment variables for login shells.

## Important symbols/config
- Conditional sourcing priority when `LANG` is unset:
- `$XDG_CONFIG_HOME/locale.conf`
- `$HOME/.config/locale.conf`
- `/etc/locale.conf`
- Defaults `LANG=${LANG:-C.UTF-8}`.
- Exports full locale variable set (`LANGUAGE`, `LC_*`).

## Dependencies
- Sourced from `/etc/profile` via `/etc/profile.d/*.sh`.
- Designed to coexist with systemd locale behavior (comment references FS#56688).

## Integration role
Provides user/session-level locale fallback and overrides in shell environments.

## Risks
- Sourcing user-controlled files affects environment determinism; malformed locale values can break apps.

## Study notes
- This file is executable but functionally acts as sourced shell fragment.
