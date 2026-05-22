# Research: sources/arch-packaging/packages/gnupg/dirmngr.service

## Purpose
Systemd user service unit for supervised `dirmngr` startup.

## Important Symbols/Config
- `ExecStart=/usr/bin/dirmngr --supervised`
- `ExecReload=/usr/bin/gpgconf --reload dirmngr`
- `Requires=dirmngr.socket`

## Dependencies
- Paired socket unit and `gpgconf` tooling.

## Integration Role
Daemon process endpoint for socket activation flow.

## Risks
- Depends on continued support of `--supervised` mode in daemon binary.

## Study Notes
- Minimal service; all exposure is via socket unit.
