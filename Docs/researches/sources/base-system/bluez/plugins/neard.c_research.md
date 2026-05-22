# Research: `sources/base-system/bluez/plugins/neard.c`

## Purpose
Implements BlueZ-side NFC handover integration with `neard` by exposing `org.neard.HandoverAgent` methods for OOB exchange (`RequestOOB`, `PushOOB`) and managing agent registration lifecycle.

## Important symbols/config
- D-Bus constants:
  - `NEARD_NAME` = `org.neard`
  - `NEARD_MANAGER_INTERFACE` = `org.neard.Manager`
  - `AGENT_INTERFACE` = `org.neard.HandoverAgent`
  - `AGENT_PATH` = `/org/bluez/neard_handover_agent`
- Global lifecycle flags: `watcher_id`, `neard_service`, `agent_register_postpone`.
- `struct oob_params`: parsed remote NFC/OOB payload (address/class/name/services/hash/randomizer/pin/state).
- Parsers:
  - `process_message()` for `a{sv}` input,
  - `process_eir()` for standard EIR OOB,
  - `process_nokia_com_bt()` and `process_nokia_*()` for legacy Nokia extension.
- Async flow callbacks:
  - `read_local_complete()`
  - `bonding_complete()`
  - `register_agent_cb()`

## Dependencies
- BlueZ adapter/device/agent APIs (`btd_adapter_*`, `adapter_create_bonding`, OOB handler APIs).
- EIR utilities (`eir_create_oob`, `eir_parse_oob`, `eir_data_free`).
- GLib D-Bus wrappers (`g_dbus_*`) and raw DBus iterators.
- mgmt/pairing state and capability checks from BlueZ core.

## Integration role
- Registers a D-Bus service watch for `org.neard`; on appearance:
  - registers local handover agent interface,
  - registers agent with neard manager (new signature first, legacy fallback).
- Handles inbound handover requests:
  - validates sender (`neard_service` owner check),
  - parses OOB payload,
  - populates/updates `btd_device` metadata and remote OOB hash,
  - triggers bonding or local OOB read as needed,
  - returns async reply/error via D-Bus.
- Cleans up registration when neard disappears or plugin exits.

## Risks
- High severity lifetime issue: `register_agent_cb()` calls `dbus_message_unref(reply)` before `dbus_message_get_sender(reply)`; dereferencing `reply` after unref is a use-after-free hazard.
- Parser accepts multiple formats with strict assumptions; malformed dictionaries can clear partial state and return generic `EINVAL`, which may obscure diagnostics.
- `pin` data from Nokia extension is parsed but not actively consumed for secure pairing (`TODO` path), so behavior for PIN-based NFC records is limited.

## Study notes
- `State` field is treated as optional but must not appear alone without address-bearing data.
- If OOB action is in progress when neard appears, registration is postponed (`agent_register_postpone`) until handler completes.
- `RequestOOB` can return adapter power state metadata even without EIR payload, enabling NFC peer decisions.
