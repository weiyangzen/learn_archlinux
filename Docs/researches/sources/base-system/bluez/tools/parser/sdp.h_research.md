# Research: `sources/base-system/bluez/tools/parser/sdp.h`

## Purpose
Defines SDP assigned-number constants used by the parser: protocol UUIDs, service class UUIDs, and attribute IDs.

## Important Symbols / Config
- Protocol UUID constants (`SDP_UUID_RFCOMM`, `SDP_UUID_OBEX`, `SDP_UUID_L2CAP`, etc.).
- Service class UUID constants (Serial Port, DUN, PAN roles, A2DP/AVRCP, SAP, PBAP, etc.).
- Attribute ID constants for standard SDP attributes and profile-specific extensions.

## Dependencies
- No function dependencies; consumed as a constants header by `sdp.c` and `rfcomm.c`.

## Integration Role
- Canonical numeric vocabulary for decoding and naming SDP content.
- Enables cross-module routing decisions through shared UUID values.

## Risks / Edge Cases
- Header is static assigned-number data; primary risk is staleness versus newer Bluetooth profiles.
- Contains overlapping/reused numeric IDs for profile-specific meanings (expected in SDP but easy to misread).

## Study Notes
- This file is lookup metadata, not parsing logic.
- Names are tuned for trace readability and historical BlueZ compatibility.
