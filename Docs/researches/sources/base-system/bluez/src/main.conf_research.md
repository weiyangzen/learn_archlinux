# Research: `sources/base-system/bluez/src/main.conf`

## Purpose
Template/default configuration file for `bluetoothd`, documenting supported keys, value domains, and operational semantics across daemon feature groups.

## Important Config Areas
- `[General]`: identity, discoverability/pairability timeouts, privacy, secure connections, experimental/testing toggles, kernel experimental UUIDs.
- `[BR]` / `[LE]`: transport-specific default MGMT parameters.
- `[GATT]`: cache policy, client enablement, key size, MTU, ATT channel count, export policy, test security level.
- `[ChannelSounding]`, `[CSIS]`, `[AVDTP]`, `[AVRCP]`, `[Policy]`, `[AdvMon]`: feature-specific policy defaults.

## Dependencies
Consumed by `main.c` parser (`load_config`, `parse_*`). Unknown groups/keys are warned at runtime.

## Integration Role
Acts as operator-facing policy contract; comments explain constraints and intended behavior more fully than code-level diagnostics.

## Risks
- Mostly-commented file means effective behavior is code defaults unless admins explicitly set keys.
- Typos or unsupported keys are non-fatal; daemon may run with unintended defaults.

## Study Notes
Use together with `main.c` to distinguish documented intentions from parser-implemented validation ranges.
