# Research: sources/base-system/bluez/src/shared/lc3.h

## Purpose
Large macro catalog for LC3 codec capability/configuration/QoS presets used in LE Audio BAP setup.

## Important symbols/config
- Codec identifiers and LTV types: `LC3_ID`, `LC3_FREQ`, `LC3_DURATION`, `LC3_FRAME_LEN`, etc.
- Capability builders: `LC3_CAPABILITIES(...)`, `LC3_CONFIG(...)`, `LC3_CONFIG_*_AC`.
- Frame-length presets across rates/durations (`LC3_CONFIG_FRAME_LEN_*`).
- BASE payload constructors for BIS/BIG advertising (`BASE_LC3_*`, `BASE_VS*`).
- Unicast/Broadcast QoS preset families (`LC3_QOS_*`, with latency/RTN/SDU multipliers).

## Dependencies
- Internal defs: `src/shared/bap-defs.h` (`BT_BAP_CONFIG_*`, PHY constants, etc.).

## Integration role
Acts as a compile-time profile library for upper LE Audio policy/config code; no runtime logic here.

## Risks
- Macro-heavy file is error-prone for silent copy/paste bugs; one visible inconsistency is `LC3_CONFIG_22_AC` using `LC3_CONFIG(...)` shape with `_ac` argument mismatch.
- Changes are hard to validate without exhaustive preset tests.

## Study notes
- Encodes both baseline profiles and gaming/chat low-latency variants (`*_GS`, `*_GR`).
- Designed for direct initializer usage (e.g., QoS structs and advertising BASE arrays).
