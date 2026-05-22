# Research: sources/base-system/bluez/client/scripts/preset-custom.bt

## Purpose
Defines custom endpoint presets for two UUIDs via interactive parameter entry, encoding codec/transport behavior for LE Audio endpoints.

## Important symbols/config
- `endpoint.presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06 custom`
- `endpoint.presets 00002bcb-0000-1000-8000-00805f9b34fb 0x06 custom`
- Repeated parameter tuple includes values such as:
- `48`, `10`, `3`, `100`
- `Low`, `10000`, `Unframed`, `2M`
- `200`, `3`, `10`, `20000`
- trailing `n` (likely no additional entries/confirmation branch).

## Dependencies
- BlueZ endpoint preset management support.
- Stable prompt ordering and accepted lexical values (`Low`, `Unframed`, `2M`).

## Integration role
Provides reusable custom preset definitions that other endpoint config commands can leverage for predictable stream configuration.

## Risks
- Semantic meaning of positional numeric inputs is implicit; hard to maintain without prompt reference.
- If BlueZ validation rules change, preset creation may fail silently in non-interactive runs.

## Study notes
This is the most parameter-dense script in the set and effectively encodes a profile template for later endpoint use.
