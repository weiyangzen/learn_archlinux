# Research: sources/base-system/bluez/client/player.c

## Purpose
Large BlueZ `bluetoothctl` client module implementing three submenus: `player`, `endpoint`, and `transport`. It acts as an interactive test/control surface for AVRCP media control, MediaEndpoint registration/configuration (A2DP + BAP/LC3), and MediaTransport acquisition/stream I/O over D-Bus interfaces under `org.bluez`.

## Important symbols and configuration
- Global state and caches:
  - `default_player`, `medias`, `players`, `folders`, `items`, `endpoints`, `local_endpoints`, `transports`, `ios`.
  - `auto_acquire`, `auto_select`, broadcast default `bcast_code`.
- D-Bus interface constants:
  - `org.bluez.Media1`, `MediaPlayer1`, `MediaFolder1`, `MediaItem1`, `MediaEndpoint1`, `MediaTransport1`.
- Key structs:
  - `struct endpoint`: local endpoint registration/config runtime, capabilities/metadata, context/location/QoS-related flags, pending message pointers, transport tracking queues.
  - `struct transport`: acquired transport FD/socket/io/timer state for send/receive.
  - `struct codec_preset` + `struct preset`: built-in and custom codec configuration presets.
  - `struct endpoint_config`: temporary `SetConfiguration` payload builder.
- Capability/preset data:
  - Static `caps[]` for common endpoint capability templates (SBC A2DP, LC3 PAC/Broadcast).
  - SBC and LC3 unicast/broadcast preset arrays with QoS defaults.
- Menus and commands:
  - `player_menu`: play/pause/stop/navigation, EQ/repeat/shuffle/scan, folder browsing/search/queue/item show.
  - `endpoint_menu`: list/show/register/unregister/config/presets.
  - `transport_menu`: list/show/acquire/release/send/receive/volume/select/unselect/metadata/desync.

## Dependencies
- Internal BlueZ/shared:
  - `src/shared/shell.h`, `util.h`, `io.h`, `queue.h`, `timeout.h`, `bap-debug.h`, `lc3.h`.
  - `profiles/audio/a2dp-codecs.h` for codec bitfields/structures.
- D-Bus/GLib stack:
  - `gdbus/gdbus.h`, `glib.h`, raw `DBusMessageIter` operations.
- Linux/Bluetooth runtime:
  - timerfd, socket send/read, `BT_ISO_QOS` getsockopt, `sockaddr_iso`, UUID/ISO headers.

## Integration role
- Registers as bluetoothctl submenus via `player_add_submenu()`; lifecycle begins in `player_menu_pre_run()` by creating a shared `GDBusClient` and binding proxy add/remove/property-change callbacks.
- Tracks remote BlueZ object graph and prints event-driven updates (NEW/CHG/DEL).
- Exposes local MediaEndpoint implementation (`endpoint_methods`, `endpoint_properties`) and can auto-register endpoints when `AUTO_REGISTER_ENDPOINT` env var is set.
- Bridges control-plane (D-Bus method/property calls) with data-plane testing:
  - `Acquire`/`Release` and optional file-backed stream send/receive.
  - transport selection/linking for multi-stream and broadcast code handling.

## Risks and edge cases
- Memory/lifetime complexity: many manual queues and pointers (`ep->msg`, custom presets, transport queues); correctness depends on callback ordering.
- Async behavior pitfalls: auto-acquire/select plus property-change triggers can race with transport removal or partially linked streams.
- Input parsing trust: many `strtol`/byte-array conversions; malformed user input handled, but coverage is broad and easy to regress.
- Protocol subtleties:
  - Channel allocation/location merging and dynamic SDU scaling are non-trivial; wrong preset metadata can yield invalid QoS.
  - Broadcast code setting path is conditional on QoS dictionary inspection and may fail if remote schema differs.
- Minor correctness smells observed during reading:
  - several user-facing error texts appear copy/paste inconsistent (e.g., some "Failed to answer" for non-answer paths), indicating maintainability risk.

## Study notes
- Primary areas by concern:
  - AVRCP/media control commands: roughly early section (`cmd_play` .. `cmd_queue`).
  - Endpoint registration and endpoint D-Bus server methods: middle section around `endpoint_methods`/`endpoint_register`.
  - Preset customization/QoS prompt chain: `custom_*` callbacks.
  - Transport data path: `transport_new`, `transport_send_seq`, timer-driven send, metadata/volume/desync property setters.
- For future deep-dive, trace end-to-end command flows:
  - `endpoint register -> SetConfiguration/SelectProperties -> transport state pending -> Acquire`.
