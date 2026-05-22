# Research: sources/base-system/bluez/mesh/keyring.c

## Purpose
Implements filesystem-backed key storage (`net_keys`, `app_keys`, `dev_keys`) and D-Bus export formatting.

## Important symbols/config
- Directory constants: `/dev_keys`, `/app_keys`, `/net_keys` under node storage path.
- File naming convention: net/app `%3.3x`, device `%4.4x`.
- `keyring_put_*` and `keyring_get_*` perform binary read/write of struct/key payloads.
- `keyring_finalize_app_keys` copies `new_key` -> `old_key` for appkeys bound to finalized subnet.
- Export pipeline builds dictionaries:
- NetKeys (`a(qaya{sv})`) with optional `Phase`/`OldKey`.
- AppKeys grouped under subnet and optional old key.
- DevKeys deduplicated by key value into minimal unicast anchors.

## Dependencies
- POSIX file APIs (`open/openat/read/write/remove/opendir`) + ELL queue/D-Bus helpers.

## Integration role
Durable key source for management operations, reprovisioning, and key export/import workflows.

## Risks
- Partial write/fs errors can desynchronize runtime state and keyring files.
- Binary format depends on host endianness/layout assumptions for structs.

## Study notes
Review `keyring_del_remote_dev_key_all` behavior: it only removes contiguous equal-key ranges after the first address.
