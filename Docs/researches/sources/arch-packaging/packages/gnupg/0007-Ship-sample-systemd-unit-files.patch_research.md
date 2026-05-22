# Research: sources/arch-packaging/packages/gnupg/0007-Ship-sample-systemd-unit-files.patch

## Purpose
Restore and ship sample user-level systemd service/socket units for `dirmngr` and `gpg-agent` plus socket variants.

## Important Symbols/Config
- Adds `doc/examples/systemd-user/*` files and includes them in `doc/Makefile.am` install examples list.
- README documents global/user enablement workflows and session migration tips.
- Units use `--supervised` and socket `ListenStream=%t/gnupg/...` with secure modes.

## Dependencies
- systemd user sessions and `gpgconf` reload command availability.

## Integration Role
Supplies upstream-adjacent canonical unit templates that downstream packaging reuses/adapts.

## Risks
- Reintroduces integration upstream deemed complex/racy; requires downstream confidence in race handling.

## Study Notes
- Explicitly framed as reverting systemd-related removals from an upstream commit.
