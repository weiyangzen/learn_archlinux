# Research: sources/arch-packaging/archiso/configs/releng/airootfs/usr/local/bin/Installation_guide

## Purpose
Small launcher script in the ArchISO releng live environment that opens the official Arch Wiki installation guide in the user’s default URL handler.

## Important Symbols / Config
- `exec xdg-open 'https://wiki.archlinux.org/title/Installation_guide'`: replaces the shell process and delegates URL opening.
- Shebang: `#!/bin/sh` (POSIX shell compatibility).

## Dependencies
- `xdg-open` must be present in the live image.
- Requires an available browser/URL handler in the user session.

## Integration Role
Acts as a convenience entrypoint under `/usr/local/bin` for live users, likely tied to onboarding/help UX in the ISO session.

## Risks
- Fails silently or with runtime error if `xdg-open` or a browser backend is unavailable.
- Depends on network connectivity for useful guide access.

## Study Notes
- No argument handling, branching, or local fallback documentation path.
- GPL-3.0-or-later SPDX header is present.
