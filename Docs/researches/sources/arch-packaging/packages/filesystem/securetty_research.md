# Research: sources/arch-packaging/packages/filesystem/securetty

## Purpose
Root TTY allowlist for direct login (`/etc/securetty`).

## Important symbols/config
- Permits `console`, `tty1`-`tty6`, `ttyS0`, `hvc0`.

## Dependencies
- Enforced by PAM/login programs that consult `securetty`.

## Integration role
Constrains where root may log in directly on local/serial/hypervisor consoles.

## Risks
- Overly broad list increases attack surface; overly strict list can lock out emergency console access.

## Study notes
- Sensible default for physical and common virtual consoles.
