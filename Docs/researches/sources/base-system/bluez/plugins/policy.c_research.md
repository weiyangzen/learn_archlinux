# Research: `sources/base-system/bluez/plugins/policy.c`

## Purpose
Implements Bluetooth connection policy orchestration: profile chaining (A2DP/AVRCP/HFP-HSP), retry timers, auto-enable behavior, and disconnect-triggered auto-reconnection with configurable backoff.

## Important symbols/config
- Timer/retry constants: `CONTROL_CONNECT_TIMEOUT`, `*_RETRY_TIMEOUT`, `*_RETRIES`.
- Reconnect defaults:
  - UUID list: `HSP_AG`, `HFP_AG`, `A2DP_SOURCE`, `A2DP_SINK`
  - attempts: `7`
  - intervals: `1,2,4,8,16,32,64` seconds
  - resume delay: `2` seconds
- Core structs:
  - `struct policy_data`: per-device timers and retry counters for source/sink/controller/target/hs.
  - `struct reconnect_data`: per-device reconnect state, tracked services, attempt counter, timer, resume flag.
- State callbacks:
  - `sink_cb`, `source_cb`, `controller_cb`, `target_cb`, `hs_cb`
  - global `service_cb` dispatches by `profile->remote_uuid`.
- Reconnect entry points:
  - `disconnect_cb` (timeout/suspend reasons)
  - `conn_fail_cb` (retry progression or reset)
  - `policy_adapter_resume` (resume-triggered reconnection).

## Dependencies
- BlueZ service/profile/device/adapter APIs and mgmt disconnect status codes.
- Shared timeout scheduler (`timeout_add_seconds`, `timeout_remove`).
- Main config (`btd_get_main_conf`) via `GKeyFile`.
- UUID comparison and util helpers.

## Integration role
- Registers global service-state callback (`btd_service_add_state_cb`).
- Registers adapter driver (`policy_driver`) for probe/resume handling.
- On profile connections/disconnections, coordinates companion profile connect/disconnect behavior.
- Optional reconnection subsystem tracks eligible auto-connect profiles per device and schedules reconnect attempts with configured intervals.
- Optional adapter auto-power restore (`AutoEnable`).

## Risks
- `reconnect_set_timer()` uses a `static int interval_timeout`; shared mutable state across devices can leak prior interval values and produce cross-device timing anomalies.
- Policy complexity creates many timer transitions; edge cases can lead to redundant connect/disconnect attempts during unstable links.
- Reconnect behavior depends on mgmt reason/status mapping; unsupported or unexpected reasons skip recovery by design.

## Study notes
- Reconnection feature is effectively disabled if `ReconnectUUIDs` empty or `ReconnectAttempts == 0`.
- Only profiles with `profile->auto_connect == true` are tracked for reconnect.
- Resume reconnection may be delayed either in `disconnect_cb` or in `policy_adapter_resume`, depending on kernel resume-event support.
- Cleanup is comprehensive: removes disconnect/fail callbacks, frees service refs and per-device policy state, unregisters adapter driver.
