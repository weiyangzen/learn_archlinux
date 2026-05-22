# Research: sources/arch-packaging/packages/gnupg/0021-Add-keyboxd-systemd-support.patch

## Purpose
Add sample systemd user unit/socket files for `keyboxd` into documentation/examples build set.

## Important Symbols/Config
- `doc/Makefile.am` now ships:
  - `doc/examples/systemd-user/keyboxd.service`
  - `doc/examples/systemd-user/keyboxd.socket`
- Service uses `/usr/lib/gnupg/keyboxd --supervised` and `gpgconf --reload keyboxd`.
- Socket listens on `%t/gnupg/S.keyboxd` with 0600 permissions.

## Dependencies
- `keyboxd` supervised-mode support (patch `0006`).
- systemd user session environment.

## Integration Role
Completes documented systemd coverage by adding keyboxd next to gpg-agent/dirmngr templates.

## Risks
- If binary path differs by distro packaging, sample units need adaptation.

## Study Notes
- Marked `Forwarded: not-needed` in header, indicating downstream-oriented patching.
