# Research: sources/arch-packaging/packages/filesystem/shells

## Purpose
Whitelist of valid login shells (`/etc/shells`).

## Important symbols/config
- Lists `/bin/sh`, `/bin/bash`, `/bin/rbash`, plus merged-usr equivalents under `/usr/bin`.

## Dependencies
- Consulted by login/chsh/FTP-like services for shell validity checks.

## Integration role
Aligns shell policy with merged-usr symlink layout and legacy paths.

## Risks
- Missing legitimate shells can block account shell changes or service access.

## Study notes
- Duplicated path forms are intentional compatibility coverage.
