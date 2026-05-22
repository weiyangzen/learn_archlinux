# Research: sources/base-system/bluez/doc/hcitool.rst

## Purpose
Manual for `hcitool`, a broad legacy utility for connection management, inquiry, low-level HCI command injection, and LE operations.

## Important symbols/config
- Discovery/info commands: `dev`, `inq`, `scan`, `name`, `info`.
- Connection controls: `cc`, `dc`, `sr`, `con`, `auth`, `enc`, `key`.
- Link metrics/tuning: `rssi`, `lq`, `tpl`, `afh`, `lp`, `lst`.
- Raw HCI command path: `cmd <ogf> <ocf> [params]`.
- LE command set: scanning, accept/resolving list management, LE create/disconnect/update.

## Dependencies
- HCI controller support for invoked procedures.
- Active adapter (`-i hciX`) and permissions.

## Integration role
Power-user and testing utility reference for direct command-line exercising of classic and LE control paths.

## Risks
- Arbitrary `cmd` usage can produce disruptive controller state changes.
- Legacy tooling may bypass newer daemon-managed policy paths.
- Decimal vs hex conventions (e.g., disconnect reason) can cause operator error.

## Study notes
- Useful for script-driven lab diagnostics.
- Option richness makes it easy to test specific controller behaviors quickly.
