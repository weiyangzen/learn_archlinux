# Research: `sources/base-system/bluez/profiles/audio/csip.c`

## Purpose
`csip.c` implements CSIP (Coordinated Set Identification Profile) support, enabling grouped-device coordination semantics (for example, coordinated earbuds/speakers) in BlueZ audio flows.

## Important symbols/config
- Set/member context structures storing SIRK-derived identity and rank/order metadata.
- Service discovery and characteristic parse logic for coordinated set data.
- Registration callbacks that notify higher audio modules when device grouping changes.
- Validation paths for set identity, lock/control state, and member updates.

## Dependencies
- GATT client parsing of CSIP service characteristics/descriptors.
- Shared device database and audio profile coordination hooks.
- LE Audio modules (`bap.c`, `mcp.c`, etc.) that consume group context for coordinated behavior.

## Integration role
- Adds group-awareness to otherwise per-device audio logic.
- Enables policy layers to route operations to a logical set rather than isolated peers.

## Risks and maintenance concerns
- Group membership churn under reconnect conditions can desynchronize cached set context.
- Identity parsing/normalization mistakes can merge unrelated devices or split true sets.
- Coordinated operation ordering (lock/operate/unlock style flows) can deadlock if callbacks race.

## Study notes
- Trace how set identifiers map into device keys used elsewhere in audio stack.
- Test with multi-member scenarios; single-device testing will miss most CSIP-specific failure modes.

