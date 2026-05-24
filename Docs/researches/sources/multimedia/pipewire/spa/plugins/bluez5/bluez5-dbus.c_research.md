# Research: sources/multimedia/pipewire/spa/plugins/bluez5/bluez5-dbus.c

Source group: `group-025587-f1e0bb2ddfd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/bluez5-dbus.c`

### Purpose
Implements PipeWire SPA’s BlueZ5 DBus monitor and endpoint service. It bridges BlueZ object/state changes (adapters, devices, endpoints, transports) into SPA device objects, manages codec negotiation/configuration (A2DP, BAP, ASHA, HFP/HSP), and owns transport acquire/release/volume/delay behavior.

### Important symbols and configuration
- Core state container: `struct spa_bt_monitor`.
- Object models:
  - `spa_bt_adapter`, `spa_bt_device`, `spa_bt_remote_endpoint`, `spa_bt_transport`.
  - BAP broadcast config models: `spa_bt_big`, `spa_bt_bis`, `spa_bt_metadata`.
- DBus handlers:
  - Endpoint methods: `endpoint_set_configuration`, `endpoint_select_configuration`, `endpoint_select_properties`, `endpoint_clear_configuration`.
  - Object managers: `object_manager_handler_*`, `object_manager_handler_bap_adv`.
  - Global signal filter: `filter_cb`.
- Transport logic:
  - Acquire/release path: `spa_bt_transport_acquire`, `transport_acquire_reply`, `spa_bt_transport_release`.
  - Timers: release defer (`TRANSPORT_RELEASE_TIMEOUT_MSEC`), volume debounce (`TRANSPORT_VOLUME_TIMEOUT_MSEC`), reconnect/profile timers.
- Codec switching:
  - `spa_bt_device_ensure_media_codec`, `codec_switch_*` flow with rate limiting (`BLUEZ_ACTION_RATE_MSEC`).
- Runtime settings parsed from `info`:
  - `bluez5.codecs`, `bluez5.roles`, `bluez5.hfphsp-backend`, `bluez5.default.rate`, `bluez5.default.channels`.
  - BAP server capabilities/contexts/features (`bluez5.bap-server-*`).
  - Broadcast source config (`bluez5.bcast_source.config`).
  - `api.bluez5.connection-info`, `bluez5.dummy-avrcp-player`.

### Dependencies
- BlueZ DBus interfaces (`org.bluez.*`) and DBus C API.
- SPA subsystems: loop, system/timerfd, dbus wrapper, plugin loader, device hooks.
- Media codec plugin interfaces (`codec-loader.h`) and backend modules (native/ofono/hsphfpd).
- ISO/SCO IO helpers (`iso-io.h`, `player.h`, quirks tables).

### Integration role
- Exposes SPA handle factory `spa_bluez5_dbus_factory` (`SPA_NAME_API_BLUEZ5_ENUM_DBUS`).
- Registers local DBus object paths for media endpoint/object manager/LE advertisement so BlueZ can call into PipeWire.
- Maintains live mirror of BlueZ topology via `GetManagedObjects` + signal subscriptions.
- Emits SPA device/object updates and profile/codec state changes to session manager.
- Coordinates backend profile registration and failover (`BACKEND_NATIVE/OFONO/HSPHFPD`).

### Risks and fragility points
- High async/state complexity: DBus callbacks + timers + linked transport groups can race if ordering assumptions break.
- Resource/lifetime sensitivity: many manual `malloc/free` and list manipulations across object teardown paths.
- Potential logic defects worth auditing:
  - `register_media_application`: `bool le_audio;` appears uninitialized before use.
  - `append_le_service_data`: allocates `adv` but does not free it (likely leak per request).
  - `parse_broadcast_source_config`: `max_transport_latency` bounds check uses `&&` instead of expected `||`.
  - `parse_broadcast_source_config`: reads some BIS ints from `it[2]` while iterating `it[1]` (suspicious iterator mix).
- Error handling mostly logs and continues; partial state may persist after DBus failures.

### Study notes
- Best reading order:
  1. `impl_init` / `impl_clear` for lifecycle.
  2. `filter_cb` + `interfaces_added/removed` for state synchronization.
  3. `endpoint_*` methods for negotiation/configuration path.
  4. `transport_*` for runtime stream control.
  5. `codec_switch_*` for dynamic codec reconfiguration.
- For debugging live issues, focus on:
  - device `connected_profiles` transitions,
  - transport `state/acquire_refcount`,
  - BlueZ action throttling and pending DBus calls,
  - per-device/profile settings merged in `SelectProperties` path.

