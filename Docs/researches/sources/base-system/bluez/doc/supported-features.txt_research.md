# File Research: sources/base-system/bluez/doc/supported-features.txt

## Purpose
Lists BlueZ-supported Bluetooth profiles/protocols, versions, and roles.

## Important Symbols / Config
- Covers core stack layers (GAP/L2CAP/SDP/GATT/RFCOMM/SPP) and many profile families (HFP/HSP/A2DP/AVRCP/PBAP/MAP/PAN/HID/HDP, etc.).
- Notes external-component dependencies for some roles (e.g., oFono, ConnMan).

## Dependencies
- Informational matrix tied to BlueZ feature set plus external daemons for full role support.

## Integration Role
High-level compatibility map for planning feature support and test scope.

## Risks
- No timestamp/version snapshot metadata; may drift from current implementation.
- Role support in table does not guarantee end-to-end availability without external integrations.

## Study Notes
- Treat as orientation document, then verify per-profile APIs and build-time/runtime flags.
