# Research: sources/multimedia/pipewire/spa/plugins/bluez5/modemmanager.h

Source group: `group-025590-85f306b39de1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/modemmanager.c`
- **Purpose:** Implements a ModemManager D-Bus proxy for BlueZ HFP AG telephony state and commands (service/signal/operator/calls, answer/hangup/dial/DTMF).
- **Important symbols/config:** `struct impl`, `struct modem`, `struct call`; `mm_ops` callbacks; D-Bus matches for `NameOwnerChanged`, `InterfacesAdded/Removed`, `PropertiesChanged`, voice/call signals; feature flags via `mm_supported_features()`.
- **Dependencies:** libdbus (`DBusMessage`, pending calls, filters), ModemManager DBus API (`ModemManager.h`), SPA helpers (`dbus-helpers`, list/log/string).
- **Integration role:** Bridges modem/call backend state into PipeWire BlueZ telephony logic through callback interface (`set_modem_*`, `set_call_*`, `send_cmd_result`), including async command replies.
- **Risks:** Heavy async state machine; multiple pending calls on shared objects; potential null-path comparisons depend on `spa_streq` null-safety; strict D-Bus signature assumptions; dropped modem/call state if daemon restarts mid-operation.
- **Study notes:** Trace flow from `mm_register()` → `add_filters()` → `GetManagedObjects()`; then signal-driven updates via `mm_filter_cb`; command path is `mm_*call()` + pending reply handlers.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/modemmanager.h`
- **Purpose:** Public interface and shared enums/structs for ModemManager backend.
- **Important symbols/config:** `enum cmee_error`, `enum call_setup/state/direction`, `struct call`, `struct mm_ops`, backend API (`mm_register`, call controls, query helpers).
- **Dependencies:** `spa/utils/list.h`, BlueZ defs in `defs.h`, `DBusPendingCall` type use in `struct call`.
- **Integration role:** Contract between backend implementation and higher-level HFP/telephony code.
- **Risks:** Error-code mapping must stay aligned with AT+CME expectations and telephony frontends.
- **Study notes:** `#ifdef HAVE_BLUEZ_5_BACKEND_NATIVE_MM` provides no-op fallbacks, so callsites must handle unavailable backend cleanly.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/org.bluez.xml`
- **Purpose:** BlueZ D-Bus introspection schema snapshot for adapter/device/GATT-related interfaces used by plugin codegen or reference.
- **Important symbols/config:** `org.bluez.Adapter1`, `Device1`, `GattManager1`, `GattProfile1`, `GattService1`, `GattCharacteristic1`, `GattDescriptor1`.
- **Dependencies:** D-Bus introspection format.
- **Integration role:** Defines expected method/property signatures for BlueZ interaction consistency.
- **Risks:** Schema drift vs runtime BlueZ version can break assumptions if this file is used for generated bindings.
- **Study notes:** Useful as canonical signature map when auditing D-Bus message marshaling in BlueZ plugin sources.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/player.c`
- **Purpose:** Exposes a minimal dummy MPRIS player over D-Bus so headsets requiring AVRCP player presence can perform volume sync.
- **Important symbols/config:** `PLAYER_INTERFACE`, `PLAYER_INTROSPECT_XML`, `struct impl`, `playing_count`, `PlaybackStatus` property.
- **Dependencies:** libdbus object-path handler, SPA dict/log helpers, BlueZ media API (`RegisterPlayer`/`UnregisterPlayer`).
- **Integration role:** Registers per-instance object path and forwards state changes as `PropertiesChanged`; registers with adapter media interface.
- **Risks:** `properties_get_all()` parses two string args although standard `GetAll` expects one (likely protocol bug); comment documents deliberate non-unregister-from-BlueZ behavior on destroy.
- **Study notes:** Key lifecycle is `spa_bt_player_new()` → `spa_bt_player_register()` → state transitions via `spa_bt_player_set_state()`.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/player.h`
- **Purpose:** Public API for dummy AVRCP player object.
- **Important symbols/config:** `enum spa_bt_player_state`, `struct spa_bt_player`, create/destroy/register/state APIs.
- **Dependencies:** Implicit `struct spa_log` and D-Bus connection pointer from caller.
- **Integration role:** Thin facade for modules that need to satisfy headset AVRCP expectations.
- **Risks:** Caller must maintain correct register/unregister/lifetime ordering with D-Bus connection.
- **Study notes:** `playing_count` behavior is internal; API presents simple stopped/playing transitions.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/plc.h`
- **Purpose:** Packet-loss concealment abstraction for SCO path, with optional SpanDSP backend.
- **Important symbols/config:** `plc_state_t`, `plc_rx`, `plc_fillin`, `plc_init`, `plc_free`; gated by `HAVE_SPANDSP`.
- **Dependencies:** SpanDSP when enabled; otherwise local stubs returning `-ENOTSUP`.
- **Integration role:** Lets call sites compile regardless of optional PLC dependency.
- **Risks:** Fallback `plc_init` returns a static singleton state; unsuitable for true multi-instance semantics if code assumes independent state.
- **Study notes:** Check callsites for handling `-ENOTSUP` and for concurrency assumptions when SpanDSP is absent.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/plugin.c`
- **Purpose:** SPA plugin entrypoint that enumerates BlueZ-related handle factories.
- **Important symbols/config:** `spa_handle_factory_enum()` switch over factory indices 0..9.
- **Dependencies:** SPA plugin ABI, externally defined factory symbols.
- **Integration role:** Loader discovery surface for all BlueZ5 module factories (dbus/device/a2dp/sco/midi/media).
- **Risks:** Index ordering is ABI-visible for enumeration behavior; adding/removing factories must preserve expected discovery semantics.
- **Study notes:** Simple file, but central for plugin composition.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/quirks.c`
- **Purpose:** Loads and applies hardware/kernel/device quirk rules to disable/force Bluetooth feature flags.
- **Important symbols/config:** `struct spa_bt_quirks`, `parse_feature()`, `do_match()`, `load_quirks()`, `spa_bt_quirks_get_features()`, force flags (`bluez5.enable-*`), DB path `bluez5/bluez-hardware.conf`.
- **Dependencies:** SPA JSON/dict/log utilities, regex, uname, BlueZ adapter/device metadata helpers.
- **Integration role:** Policy layer that gates codec/features (mSBC, hw-volume, faststream, sbc-xq, duplex, lc3-a127) per environment.
- **Risks:** Regex rule complexity and JSON syntax failures can silently reduce protection; rule precedence is first-match; force flags can override safety decisions globally.
- **Study notes:** Feature computation starts from all bits set, then removes by matched `no-features`, then applies explicit force overrides.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/rate-control.h`
- **Purpose:** Header-only timing/rate control utilities for Bluetooth stream clock drift and buffer targeting.
- **Important symbols/config:** `struct spa_bt_ptp` (windowed min/max), `struct spa_bt_rate_control`, `spa_bt_rate_control_update()` with `beta=duration/period` clamp.
- **Dependencies:** SPA math macros (`SPA_CLAMP`, `SPA_MIN/MAX`, `SPA_N_ELEMENTS`).
- **Integration role:** Reusable low-level control logic used by transport code to keep buffer levels stable with bounded correction.
- **Risks:** Parameter tuning sensitive (`period`, `rate_diff_max`); invalid duration/period inputs can degrade responsiveness or stability.
- **Study notes:** Extensive inline derivation explains control-law choice and stability rationale; useful for maintenance and retuning.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/rtp.h`
- **Purpose:** Defines packed RTP/A2DP header and payload bitfields with endian-specific layouts.
- **Important symbols/config:** `struct rtp_header`, `struct rtp_payload`; split for `__LITTLE_ENDIAN` vs `__BIG_ENDIAN`.
- **Dependencies:** Compiler bitfield packing behavior and correct `__BYTE_ORDER` macros.
- **Integration role:** Shared packet layout primitives for RTP encode/decode paths.
- **Risks:** Bitfield portability and strict alias/packing assumptions across compilers/architectures.
- **Study notes:** Originates from BlueZ code; treat as protocol layout contract.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/sco-io.c`
- **Purpose:** SCO socket I/O engine with packet-size heuristics, codec-aware keepalive generation, buffering, and loop integration.
- **Important symbols/config:** `struct spa_bt_sco_io`, `MAX_MTU`, `KEEPALIVE_NSEC`, `keepalive_send()`, `sco_io_on_ready()`, `spa_bt_sco_io_write()`.
- **Dependencies:** socket I/O (`send`, recvmsg helper), SPA loop/system abstractions, codec interface (`start_encode`/`encode`/`init`).
- **Integration role:** Real-time bridge between Bluetooth SCO transport fd and PipeWire audio flow, including silence keepalive for fragile devices.
- **Risks:** Packet-size heuristic tied to RX size; fragment/drop logic can lose buffered TX on size shifts; timing-sensitive keepalive behavior.
- **Study notes:** Core runtime behavior is event-driven via loop source; USB adapters intentionally delay packet-size lock-in until first RX.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/telephony.c`
- **Purpose:** Implements PipeWire telephony D-Bus service (`org.pipewire.Telephony`) with optional oFono-compatible surface, managing AG and Call objects.
- **Important symbols/config:** introspection XML constants, `struct impl/agimpl/callimpl`, method handlers (`Dial`, `HangupAll`, `SendTones`, transport `Activate`), property notification helpers, callback emit macros.
- **Dependencies:** libdbus, SPA dbus wrapper (`spa_dbus`), SPA callbacks/list/string/overflow helpers, BlueZ transport enums/volume IDs via `defs.h`.
- **Integration role:** External control plane and compatibility layer: receives D-Bus telephony operations and forwards to registered callbacks; emits object/property/call lifecycle signals.
- **Risks:** Callback contract is asynchronous and requires caller to send method replies; property/state caching must stay consistent; possible interface check bug in `call_properties_get()` (`spa_streq` condition appears inverted, causing wrong interface rejection).
- **Study notes:** Object model is hierarchical (`Manager` -> `AG` -> `Call`) with ObjectManager + Properties + oFono signal dual-emission.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/telephony.h`
- **Purpose:** Public API/types for telephony service, AG, and Call objects.
- **Important symbols/config:** error enums, call states, AG/call structs and callback vtables, lifecycle/register/notify/reply APIs.
- **Dependencies:** `defs.h`, DBus message types in callback signatures.
- **Integration role:** Defines embeddable abstraction used by BlueZ backend to publish telephony over D-Bus.
- **Risks:** API misuse around ownership of strings/state/callback timing can produce stale or invalid D-Bus state.
- **Study notes:** `telephony_send_dbus_method_reply()` is mandatory for callback-driven method completion.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/test-midi.c`
- **Purpose:** Unit-style regression tests for BLE MIDI packet parser and writer behavior.
- **Important symbols/config:** packet/event fixtures (`midi_1_*`, `midi_2_*`), `check_parser()`, `check_writer()`, roundtrip validation.
- **Dependencies:** `midi.h` parser/writer APIs, SPA assert/memcmp macros.
- **Integration role:** Guards timestamp handling, running-status behavior, sysex fragmentation/reassembly, and MTU-constrained packetization.
- **Risks:** Test coverage is finite; parser/writer corner cases outside fixtures may still regress.
- **Study notes:** Includes explicit Apple-style MTU behavior expectations and timestamp rollover/high-bit jump cases.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/upower.c`
- **Purpose:** UPower D-Bus proxy to track system battery percentage and expose simplified 0..5 level updates.
- **Important symbols/config:** `UPOWER_SERVICE`, display-device path, `update_battery_percentage()`, `upower_filter_cb()`, `set_battery_level` callback.
- **Dependencies:** libdbus, SPA D-Bus helpers/log/string.
- **Integration role:** Feeds battery indicator state into BlueZ/HFP-side logic via callback, with daemon appearance/disappearance handling.
- **Risks:** Uses rounded `percentage/20.0` mapping (coarse quantization); assumes DisplayDevice path/interface stability; missed signals can stale state until next update.
- **Study notes:** Startup does explicit `Properties.Get("Percentage")` and then relies on `PropertiesChanged` + `NameOwnerChanged`.

### FILE: `sources/multimedia/pipewire/spa/plugins/bluez5/upower.h`
- **Purpose:** Minimal public interface for UPower proxy registration lifecycle.
- **Important symbols/config:** `upower_register()`, `upower_unregister()`.
- **Dependencies:** `defs.h`, callback provided by caller.
- **Integration role:** Hook point for modules that want battery-level updates without embedding D-Bus logic.
- **Risks:** Caller must provide valid callback/userdata and preserve lifetime until unregister.
- **Study notes:** No feature/query API; behavior is callback-driven only.

