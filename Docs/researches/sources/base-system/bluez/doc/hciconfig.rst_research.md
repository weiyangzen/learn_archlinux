# Research: sources/base-system/bluez/doc/hciconfig.rst

## Purpose
Legacy command reference for configuring local HCI adapters and link-level settings.

## Important symbols/config
- Device lifecycle commands: `up`, `down`, `reset`, `rstat`.
- Security/scan controls: `auth/noauth`, `encrypt/noencrypt`, `piscan/iscan/pscan/noscan`.
- Radio/profile settings: packet types, class/name/voice, inquiry/page params, AFH/SSP modes.
- LE-specific actions: `lerandaddr`, `leadv/noleadv`, `lestates`.
- Diagnostic queries: `commands`, `features`, `version`, `revision`.

## Dependencies
- HCI command support on target controller.
- Kernel compatibility with classic and LE settings toggled by tool.

## Integration role
Operational utility documentation for direct adapter tuning and quick diagnostics.

## Risks
- Being a legacy interface, behavior may diverge on modern BlueZ paths managed through MGMT.
- Some commands assume classic stack defaults that may not apply on LE-only hardware.

## Study notes
- Good catalog of low-level knobs useful for controlled test setups.
- `lm`/link mode semantics are subtle and tied to baseband behavior.
