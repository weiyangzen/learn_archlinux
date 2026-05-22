# Research: sources/base-system/bluez/client/btpclient/gatt.c

## Purpose
Implements BTP GATT service commands on top of cached BlueZ GATT proxy objects: discovery by UUID, descriptor listing, read/read-by-UUID, write/write-without-response.

## Important symbols/config
- `static struct btp *btp`, `static bool gatt_service_registered`.
- UUID helpers:
  - `create_uuid(...)`, `match_attribute_uuid(...)`, `match_attribute_handle(...)`.
- Command handlers:
  - `btp_gatt_discover_prim_uuid`
  - `btp_gatt_discover_charac_uuid`
  - `btp_gatt_discover_all_desc`
  - `btp_gatt_read`
  - `btp_gatt_read_uuid`
  - `btp_gatt_write_without_rsp`
  - `btp_gatt_write`
- D-Bus method marshalling callbacks:
  - `gatt_read_setup/reply`, `gatt_read_uuid_reply`, `gatt_write_setup/reply`.

## Dependencies
- Uses attribute queues (`services`, `characteristics`, `descriptors`) built in `btpclient.c` proxy-added path.
- D-Bus methods/properties of `org.bluez.GattCharacteristic1`/descriptor proxies.
- BTP structures/opcodes from `src/shared/btp.h`.

## Integration role
Provides test-facing data plane for GATT operations once GATT service is registered via CORE. It converts BTP command payloads to BlueZ method calls and serializes results back into BTP replies.

## Risks
- Requests use `cp` pointer from inbound BTP frame in async write callbacks (`struct gatt_write_req` stores `cp` directly); lifetime assumptions may be unsafe if buffer ownership changes.
- Some heap objects (`req`) are never explicitly freed in success/error callbacks shown, suggesting leaks.
- `discover_prim_uuid` currently sets `end_handle = start_handle` with TODO; discovery fidelity is incomplete.

## Study notes
Design assumes local mirror of GATT hierarchy is already populated and consistent; module does not perform active discovery synchronization itself.
