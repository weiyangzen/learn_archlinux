# Research: sources/arch-packaging/packages/gnupg/keyboxd.8

## Purpose
Manual page for `keyboxd`, the GnuPG public-key management daemon (SQLite-backed key database service).

## Important Symbols/Config
- Operation modes: `--server`, `--daemon`, `--supervised`.
- Config and home selection: `--options`, `--homedir`.
- Debug controls: `--debug-level`, `--debug`, `--debug-all`, `--log-file`.
- Documents key data files: `keyboxd.conf`, `pubring.db`.

## Dependencies
- Installed binary `/usr/lib/gnupg/keyboxd`.
- Related tooling `gpgconf --launch keyboxd`.

## Integration Role
User/operator reference for socket-activated and supervised keyboxd deployments.

## Risks
- Manpage timestamp/version string (`kbxutil 2.4.1`) can lag packaged gnupg version.
- Operational misunderstandings around `--supervised` vs `--daemon` can break systemd integration.

## Study Notes
- Packaging explicitly installs this page and ships systemd units that align with documented supervised mode.
