# Research: sources/base-system/bluez/profiles/deviceinfo/dis.c

## Purpose
This file provides a reusable Device Information Service client object (`struct bt_dis`) for reading the PNP ID characteristic, handling discovery when needed, and exposing parsed values through a notification callback.

## Important Symbols And Config
- `DIS_UUID16` (`0x180a`): DIS service UUID.
- `PNP_ID_SIZE` (`7`): expected PNP ID payload size.
- `struct bt_dis`: core state (`handle`, parsed PNP fields, `GAttrib` link, optional primary range, callback, outstanding GATT op queue, refcount).
- `struct gatt_request`: tracks ATT/GATT async op id + owning `bt_dis` ref for safe cancellation/lifetime.
- Constructors:
- `bt_dis_new(struct gatt_db *db)`: scans DB for DIS/PNPID handle immediately.
- `bt_dis_new_primary(void *primary)`: initializes from discovered primary range for later on-wire char discovery.
- Lifecycle:
- `bt_dis_ref(...)` / `bt_dis_unref(...)` (atomic builtins).
- `bt_dis_attach(...)` / `bt_dis_detach(...)` (bind/unbind ATT transport and cancel in-flight ops).
- I/O callbacks:
- `configure_deviceinfo_cb(...)`: discovers characteristics, picks `PNPID_UUID`, triggers read.
- `read_pnpid_cb(...)`: decodes ATT read response (`dec_read_resp`, `get_le16`) and calls registered notifier.
- Callback registration:
- `bt_dis_set_notification(...)` sets `bt_dis_notify` target + userdata.

## Dependencies
- Shared infrastructure: `src/shared/queue.h`, `src/shared/util.h`, `src/shared/gatt-db.h`, `src/shared/att.h`.
- Legacy ATT/GATT APIs: `attrib/gattrib.h`, `attrib/att.h`, `attrib/gatt.h`.
- Bluetooth UUID/SDP helpers: `bluetooth/uuid.h`, `bluetooth/sdp.h`.
- Public API declaration: `profiles/deviceinfo/dis.h`.

## Integration Role
- Serves as a mid-level DIS client abstraction for components that operate on `GAttrib` links.
- Encapsulates discovery/read/cancel behavior and PNP ID parsing so higher layers only consume parsed fields via callback.
- Coexists conceptually with plugin-side direct handling (`deviceinfo.c`), indicating two integration styles in the codebase.

## Risks And Edge Cases
- Uses GCC atomic builtins (`__sync_*`), which are old-style primitives and may be less expressive than modern atomics.
- Only first DIS instance is used (`dis->handle` short-circuits additional services/chars).
- If queue insertion fails after dispatch, request is canceled, but error handling is log-only.
- `bt_dis_attach` assumes `primary` is valid when `handle` is unset; misuse could dereference invalid primary data.
- Characteristic matching is strict string equality to `PNPID_UUID` during discovery callback.

## Study Notes
- Good example of BlueZ async operation hygiene: requests are reference-counted, stored, and canceled on detach.
- The split between `gatt_db` scan path and runtime discovery path supports both pre-indexed DB and live ATT discovery workflows.
