# Research: sources/base-system/bluez/profiles/input/input.conf

## Purpose
Template configuration for BlueZ input plugins (Classic HID + LE HoG behavior knobs).

## Important Config Keys
- `[General]` section:
  - `IdleTimeout` (seconds): disconnect/remove idle Classic HID device; default disabled (`0`).
  - `UserspaceHID`: `persist` / `true` / `false` to control UHID userspace vs kernel HIDP path.
  - `ClassicBondedOnly`: restrict Classic HID connections to bonded peers; default true.
  - `LEAutoSecurity`: auto-upgrade ATT security for HoG; default true.

## Dependencies
- Parsed by `manager.c` (Classic HID options) and `hog.c` (`LEAutoSecurity`, persist check).

## Integration Role
Central operator-facing policy surface balancing compatibility vs security for input profiles.

## Risks
- Disabling `ClassicBondedOnly` lowers Classic HID trust requirements.
- `UserspaceHID=false` changes code path to kernel HIDP and can alter report handling behavior.
- Misconfigured low timeout can aggressively disconnect active-but-quiet devices.

## Study Notes
- Distinguish Classic and LE options: not every key affects both plugins.
