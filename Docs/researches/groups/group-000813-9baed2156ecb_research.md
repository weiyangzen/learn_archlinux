# Group Research: `group-000813-9baed2156ecb`

## Scope Summary
This group covers BlueZ Scan Parameters profile sources in `profiles/scanparam/`, including:
- daemon plugin implementation (`scan.c`) using `gatt_db`/`bt_gatt_client`.
- legacy client helper implementation (`scpp.c`) using `GAttrib` ATT/GATT APIs.
- public header contract (`scpp.h`) for the helper object.

Together they show the same protocol behavior across two BlueZ architectural layers: writing scan interval/window defaults and reacting to scan-refresh notifications.

## Cross-File Integration Highlights
- Shared protocol constants and semantics:
  - Scan Interval Window characteristic UUID `0x2A4F`.
  - Scan Refresh characteristic UUID `0x2A31`.
  - Refresh trigger value `0x00` causes parameter rewrite.
- `scan.c` is a plugin/profile endpoint integrated with `btd_service` lifecycle.
- `scpp.c`/`scpp.h` form a reusable library-style component for older attribute-based clients.
- Both implementations default to interval/window `0x0060`/`0x0030` unless overridden.

## Common Risks
- Notification callback payload indexing (`value[3]`/`pdu[3]`) is done without local length checks.
- Limited validation for discovered descriptor/characteristic list assumptions.
- Weak input validation on configurable interval/window values in legacy helper.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/profiles/scanparam/scan.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/scanparam/scpp.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/scanparam/scpp.h_research.md`
