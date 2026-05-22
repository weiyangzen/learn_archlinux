# Research: sources/base-system/bluez/src/shared/rap.c

## Purpose
Ranging Profile (RAP/RAS) implementation: GATT RAS service registration plus Channel Sounding HCI event ingestion and segmentation into RAS characteristic notifications.

## Important symbols/config
- Protocol structs: segmentation/ranging/subevent headers, `cs_procedure_data`, `cstracker`, `ras`.
- Service creation: `register_ras_service` adds features, realtime/ondemand data, control point, data-ready, data-overwritten chars and CCCs.
- HCI callbacks: `bt_rap_hci_cs_*_callback` populate tracker/procedure state.
- Serialization/segmentation helpers: `serialize_*`, `ras_maybe_prepend_ranging_header`, `send_ras_segment_data`.
- Mode processors: `process_cs_mode_zero/one/two/three` convert raw step data into wire payload.

## Dependencies
- GATT/ATT/client/server shared modules.
- Bluetooth HCI + mgmt-related CS event data (via `rap.h` structs).

## Integration role
Bridges controller CS results to BLE RAS data characteristics; central for distance/ranging feature exposure.

## Risks
- Control point write handler is marked `implementation TBD`; server-side CP semantics incomplete.
- Complex partial-result and segmentation state machine is high-risk for boundary bugs (MTU sizing, abort flags, CONT/result stitching).
- Multiple paths assume certain db/session initialization order; null checks are uneven.

## Study notes
- Enforces mutual exclusivity between realtime and ondemand CCC enablement (`BT_ERROR_CCC_IMPROPERLY_CONFIGURED`).
- Uses cached header fields from RESULT to interpret CONT events.
