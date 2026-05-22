# Research: `sources/base-system/bluez/src/shared/bass.c`

## Purpose
Implements Broadcast Audio Scan Service (BASS) shared logic: local DB creation, Broadcast Audio Scan Control Point (CP) handling, Broadcast Receive State parsing/serialization, source tracking, and callback notifications for source changes.

## Important Symbols and Config
- Core structs: `bt_bass`, `bt_bass_db`, `bt_bcast_src`, `bt_bass_subgroup_data`.
- Global registries: `bass_db`, `bass_cbs`, `sessions`.
- CP handlers:
  - `bass_bcast_audio_scan_cp_write()` dispatches opcode handlers.
  - Per-op handlers: add/modify/remove source, set broadcast code, remote scan started/stopped.
- Parser/serializer:
  - `bass_build_bcast_src()` parses Receive State value.
  - `bass_parse_bcast_src()` builds notification/read payload.
- Public mutators for runtime state updates:
  - `bt_bass_set_pa_sync()`, `bt_bass_set_bis_sync()`, `bt_bass_clear_bis_sync()`, `bt_bass_set_enc()`.
- DB population: `bass_new()`, `bcast_recv_new()`, `bt_bass_add_db()`.

## Dependencies
- BlueZ shared utilities and GATT/ATT stack: `queue.h`, `util.h`, `att.h`, `gatt-db.h`, `gatt-client.h`, `bass.h`.
- Bluetooth UUID/address helpers.

## Integration Role
- Provides both server behavior (handling incoming CP writes, notifying state) and client behavior (discovering remote BASS chars, reads + notifications).
- Serves as a stateful bridge between external broadcast control logic (via CP handler callbacks) and GATT-visible BASS state.
- Exposes observer callbacks for source changes to higher layers that drive BIG/PA synchronization.

## Risks and Edge Cases
- `bt_bass_new()` with `rdb == NULL` leaves `bass->rdb` unset, but `bt_bass_attach()` with client enumerates `bass->rdb->db`; callers must pass remote DB when acting as client.
- Add-source path pushes new source before all validations/allocations complete; some failure paths can leave partially initialized objects.
- Fixed `NUM_BCAST_RECV_STATES` (2) means overflow strategy overwrites existing source mapping when full.
- CP length and subgroup validation are robust, but metadata allocation/free paths are complex and worth fuzzing.

## Study Notes
- Follow source lifecycle in this order: CP write -> source object update -> GATT notify -> source-change callbacks.
- Distinguish `pending_bis_sync` (requested) vs `bis_sync` (effective).
- For interop debugging, inspect opcode-specific behavior around synchronization preconditions in remove/modify handlers.
