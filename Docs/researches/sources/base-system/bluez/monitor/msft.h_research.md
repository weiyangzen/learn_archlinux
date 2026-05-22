# Research: `sources/base-system/bluez/monitor/msft.h`

## Purpose
Defines Microsoft vendor extension command/response/event constants and packed payload structures used by monitor decoders.

## Important symbols/config
- Subcommand IDs:
  - `MSFT_SUBCMD_READ_SUPPORTED_FEATURES` (0x00)
  - monitor RSSI / cancel / LE monitor adv / enable / read abs RSSI.
- Feature bits: `MSFT_MONITOR_*` bitfield macros.
- Monitor advertisement filter types:
  - pattern/UUID/IRK/address structures.
- Event IDs:
  - `MSFT_SUBEVT_RSSI`, `MSFT_SUBEVT_MONITOR_DEVICE`.
- Exports:
  - `msft_vendor_ocf()`, `msft_vendor_evt()`, `msft_event_code_valid(...)`.

## Dependencies
- Depends on `BIT(...)` macro definition from shared utility include chain.
- Forward-declares `struct vendor_ocf` and `struct vendor_evt`.

## Integration role
Data-contract header shared by vendor decode logic (`msft.c`) and generic vendor dispatch plumbing.

## Risks
- Packed structures with variable-length tails require careful bounds checking in users.
- Typo in macro name `MSFT_MONITOR_LE_ADV_CONTINUOS` may propagate if copied.

## Study notes
- Header captures protocol schema cleanly; when extending support, this is first place to add new subcommand/event structs.

