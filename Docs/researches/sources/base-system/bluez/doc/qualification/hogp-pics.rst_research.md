# Research: sources/base-system/bluez/doc/qualification/hogp-pics.rst

## Purpose
This file defines HOGP ICS/PICS selections (TCRL 2023-1, `HOGP.ICS.p7`) for HID over GATT qualification scope.

## Important symbols/config
- Top-level profile stance:
  - `TSPC_HOGP_0_1` (HOGP v1.0) selected.
  - Role: Report Host selected (`TSPC_HOGP_1_2`), HID Device and Boot Host unselected.
  - Transport: LE selected (`TSPC_HOGP_2_2`), BR/EDR excluded.
- Report Host-heavy selections include:
  - Service/characteristic discovery (`Table 9`, many `TSPC_HOGP_9_*` selected).
  - Feature set (`Table 11`): report map reads, report ref handling, notifications enablement, battery/PnP reads.
  - GATT requirements (`Table 13`) largely selected across discovery/read/write/notify primitives.
  - GAP host requirements (`Table 15`): Central role + LE security mode 1 level 2 selected.
- HID Device/Boot Host tables remain mostly unselected but encode conditional rules for future scope expansion.

## Dependencies
- LE GATT client behavior and HID service model.
- Battery service, device information service, scan parameters service assumptions.
- SIG conditional semantics (`M/O/C.x`) across many tables.

## Integration role
- Declares exact HOGP feature envelope that PTS runs should validate.
- Bridges HID semantic requirements to concrete GATT capability claims in BlueZ.

## Risks
- Large conditional matrix increases maintenance error risk if role selection changes.
- Report Host-only profile can hide regressions in unselected device/boot pathways.
- Security-level assumptions (unauthenticated pairing) may conflict with stricter deployment policies.

## Study notes
- This is one of the densest qualification config files; table indexing discipline is critical.
- Quick metrics: 140 `TSPC_` rows, 47 selected.
