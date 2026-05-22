# Research: `sources/base-system/bluez/src/shared/ad.c`

## Purpose
Implements BlueZ shared Advertisement Data (`bt_ad`) builder/parser logic for BLE/extended advertising payloads. It supports ingesting raw AD bytes (`bt_ad_new_with_data`), maintaining typed fields in queues, serializing back into AD structures (`bt_ad_generate`), and simple pattern matching for monitor/filter use cases.

## Important Symbols / Configuration
- `struct bt_ad`: owns max length, name, appearance, and queues for UUIDs/manufacturer/service/custom data.
- `bt_ad_new`, `bt_ad_unref`: lifecycle and queue cleanup.
- `bt_ad_new_with_data`: parses AD elements from raw bytes into internal containers.
- `bt_ad_length`, `bt_ad_generate`: computes and serializes final payload.
- `bt_ad_add_*` / `bt_ad_remove_*` / `bt_ad_clear_*`: mutators per AD field family.
- `type_reject_list`: prevents `bt_ad_add_data` from overwriting reserved/structured AD types.
- `bt_ad_pattern_new`, `bt_ad_pattern_match`: pattern matching helper across manufacturer/service/custom data.

## Dependencies
- BlueZ shared primitives: `queue.h`, `util.h` (`util_iov_*`, `util_memdup`, string helpers), `eir.h`.
- Bluetooth UUID handling: `bluetooth/uuid.h` functions (`bt_uuid*_create`, `bt_uuid_cmp`, `bt_uuid_to_le`).
- HCI constants for name handling (`bluetooth/hci.h`).

## Integration Role
- Core helper used by advertising manager and clients (`src/advertising.c`, `client/btpclient`, emulator `bthost.c`).
- Parsed AD object is also consumed by monitor logic (`src/adv_monitor.c`) for pattern filtering.
- Acts as boundary between high-level ad configuration and byte-level on-air payload formatting.

## Risks / Observations
- `manuf_match` appears incorrect: it dereferences `elem` as struct and also treats it as integer user-data, which can break manufacturer-data removal semantics and may be unsafe.
- Multiple `realloc` paths (`ad_replace_data`, manufacturer/service data updates) do not check `NULL` return before `memcpy`, risking crash on allocation failure.
- `bt_ad_add_name` does not validate `name != NULL` before `strdup`.

## Study Notes
- Serialization groups UUIDs by width and emits one AD element per UUID width class.
- `name` is auto-shortened to fit remaining space by switching AD type to `BT_AD_NAME_SHORT`.
- `bt_ad_is_empty` mirrors the fields that affect serialization output.
