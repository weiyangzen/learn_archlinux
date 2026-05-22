# Research: sources/arch-packaging/packages/gnupg/0005-avoid-systemd-deprecation-warning.patch

## Purpose
Suppress upstream warning message that marks `--supervised` as deprecated for `gpg-agent` and `dirmngr`.

## Important Symbols/Config
- Removes `log_info("WARNING: \"--supervised\" is a deprecated option")` blocks in:
  - `agent/gpg-agent.c`
  - `dirmngr/dirmngr.c`

## Dependencies
- Runtime supervised mode entry points.

## Integration Role
Keeps systemd-supervised operation noise-free in logs for downstream that intentionally relies on supervision.

## Risks
- Hides upstream signal that feature may change/degrade long-term.

## Study Notes
- Packaging stance favors practical systemd integration over deprecation messaging.
