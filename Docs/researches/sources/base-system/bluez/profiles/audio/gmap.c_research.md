# Research: `sources/base-system/bluez/profiles/audio/gmap.c`

## Purpose
`gmap.c` implements GMAP (Gaming Audio Profile) capability/role integration in BlueZ LE Audio profiles. It exposes and interprets role feature bits relevant for gaming-oriented audio scenarios (low latency, chat/media role differentiation).

## Important symbols/config
- Role/feature bit parsing and publication helpers for GMAP service data.
- Profile registration hooks that bind GMAP support to per-device audio capabilities.
- Small mapping utilities translating raw characteristic flags into internal role enums/capability sets.

## Dependencies
- GATT discovery/read logic for GMAP characteristics.
- Shared audio capability model consumed by higher-level policy in LE Audio modules.
- Device/profile registry for attaching GMAP feature state.

## Integration role
- Optional capability augmentation layer; primarily influences policy and routing decisions rather than transport mechanics.
- Complements BAP/MCP by describing what role combinations a peer supports in gaming contexts.

## Risks and maintenance concerns
- Bitfield mapping mistakes are easy to miss and can silently degrade feature negotiation.
- Because module is compact, regressions often surface as “capability mismatch” rather than clear runtime errors.

## Study notes
- Verify each GMAP flag conversion against spec tables and test vectors.
- Correlate advertised GMAP roles with actual profile behavior during interop testing.

