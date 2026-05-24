# Research: sources/multimedia/pipewire/spa/plugins/bluez5/media-source.c

Source group: `group-025589-09d5d40d7ac4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/bluez5/media-sink.c`
- **Purpose:** PipeWire SPA node that consumes raw audio and transmits Bluetooth media (A2DP/BAP/ASHA/HFP), handling encode, packetization, scheduling, and transport lifecycle.
- **Important symbols/config:** `struct impl` (full runtime state), `struct port`/`struct buffer`, `flush_data()`, `media_iso_rate_match()`, `transport_start()/transport_stop()`, `impl_node_process()`, `ASHA_CONN_INTERVAL`, `RATE_CTL_DIFF_MAX`, `RESYNC_CYCLES`.
- **Dependencies:** SPA node/loop/system APIs, BlueZ transport abstraction (`defs.h`), codec abstraction (`media-codecs.h`), RTP helpers, ISO I/O (`iso-io.h`), BT latency helpers (`bt-latency.h`), Linux socket/timerfd/ioctl (`TIOCOUTQ`).
- **Integration role:** Exposes `spa_media_sink_factory` (plus compatibility factories) and reacts to transport state/delay callbacks from BlueZ-side transport objects.
- **Risks:** Complex timing across main/data loop and atomics, packet-delay estimation is heuristic, aggressive bitpool adaptation on `EAGAIN` can oscillate quality, ASHA dual-stream sync relies on shared global list/timing assumptions.
- **Study notes:** Trace flow as `Start -> do_start -> transport_start -> process/flush_data`; then compare per-codec branch behavior (ISO vs ASHA vs SCO vs classic socket flush).

## `sources/multimedia/pipewire/spa/plugins/bluez5/media-source.c`
- **Purpose:** PipeWire SPA node that receives Bluetooth media packets, decodes to PCM, buffers/jitter-corrects, and outputs audio buffers.
- **Important symbols/config:** `struct impl`, `spa_bt_decode_buffer` use in `process_buffering()`, PLC path (`produce_plc_data()`), latency logic (`get_bap_server_latency()`, `update_transport_delay()`), ingest path (`media_on_ready_read()`, `decode_data()`).
- **Dependencies:** SPA node/loop/system APIs, BlueZ transport abstraction, codec API, ISO/SCO helpers (`iso-io.h`), packet receive metadata (`spa_bt_recvmsg`), decode-buffer utility.
- **Integration role:** Exposes `spa_media_source_factory` (plus compatibility factories); synchronizes transport delay and node/port latency with graph timing.
- **Risks:** BAP latency math depends on assumptions about kernel timestamp semantics, PLC masking can hide packet-loss severity, decode-buffer target tuning is delicate for sync vs latency tradeoff.
- **Study notes:** Follow `transport_start()` setup of decode buffer and source callbacks, then inspect how follower/driver mode splits work between timeout handler and `impl_node_process()`.

## `sources/multimedia/pipewire/spa/plugins/bluez5/meson.build`
- **Purpose:** Build definition for BlueZ5 SPA plugin, codec sub-plugins, optional backends, generated D-Bus bindings, and tests.
- **Important symbols/config:** `HAVE_BLUEZ_5_*` `cdata` flags, `bluez5_sources`, `gnome.gdbus_codegen()` for `org.bluez.xml`, conditional codec/backends via Meson options (`bluez5-codec-*`, `bluez5-backend-*`), `-Wl,-z,nodelete`.
- **Dependencies:** `bluez`, `spa_dep`, codec libs (`sbc`, `fdk-aac`, `aptx`, `ldac`, `lc3`, `opus`, etc.), optional telephony stack deps (`libusb`, `modemmanager`, `ofono`, `hsphfpd`).
- **Integration role:** Produces core `spa-bluez5` shared library and separate codec plugin shared libraries installed under `spa_plugindir/bluez5`; installs BlueZ hardware config and midi test app.
- **Risks:** Large optional-feature matrix can produce subtle runtime capability differences; codec availability is dependency-driven and may silently vary per build env.
- **Study notes:** Start from enabled Meson options to predict compiled feature surface and expected runtime codec discovery.

## `sources/multimedia/pipewire/spa/plugins/bluez5/midi-enum.c`
- **Purpose:** D-Bus monitor/enumerator that discovers BLE MIDI characteristics and emits/removes PipeWire device objects for MIDI bridge nodes.
- **Important symbols/config:** `MidiEnumCharacteristicProxy`, `check_chr_node()`, `read_probe()` (`ReadValue` probe), descriptor fetch (`read_dsc()`), profile export at `/midi/profile`, manager registration (`RegisterApplication`).
- **Dependencies:** GLib/GDBus, generated BlueZ interfaces (`bluez5-interface-gen.h`), monitor utility (`dbus-monitor.h`), SPA device interface APIs.
- **Integration role:** Exposes `spa_bluez5_midi_enum_factory`; feeds node creation metadata (`SPA_NAME_API_BLUEZ5_MIDI_NODE`) when device/service/characteristic readiness criteria pass.
- **Risks:** Async cancellation/lifetime complexity, repeated full object-manager scans can be expensive at scale, availability gating depends on multiple mutable BlueZ properties.
- **Study notes:** Understand the emit gate as: connected + services resolved + MIDI service/characteristic UUID + successful characteristic read probe (+ optional descriptor read).

## `sources/multimedia/pipewire/spa/plugins/bluez5/midi-node.c`
- **Purpose:** Runtime BLE MIDI node implementing bidirectional MIDI bridge (input and output SPA ports), in client or server role.
- **Important symbols/config:** `enum node_role`, per-port acquire paths (`AcquireNotify`/`AcquireWrite`), event ringbuffer (`midi_event_ringbuffer_*`), timestamp sync/DLL (`struct time_sync`, `spa_dll_*`), `process_output()` and `process_input()`.
- **Dependencies:** SPA node/loop/system/control APIs, BlueZ GATT proxies, parser/writer utilities (`midi-parser.c` via `midi.h`), optional local GATT server (`midi-server.c`).
- **Integration role:** Exposes `spa_bluez5_midi_node_factory`; consumes metadata from midi-enum and can also host a local BLE MIDI characteristic in server mode.
- **Risks:** Clock sync is heuristic and can drift/jump under jitter bursts, ringbuffer overflow drops MIDI events, async acquire/release ordering is failure-prone across main/data loops.
- **Study notes:** Read startup path separately for client vs server role; then map event lifecycle from socket receive -> parser -> ringbuffer -> SPA control sequence.

## `sources/multimedia/pipewire/spa/plugins/bluez5/midi-parser.c`
- **Purpose:** Stateless BLE MIDI packet parser/writer core for translating BLE MIDI framing to normalized MIDI events and back.
- **Important symbols/config:** `midi_event_info()`, timestamp unwrap helpers, `spa_bt_midi_parser_parse()`, `spa_bt_midi_writer_write()`, running-status and SysEx handling.
- **Dependencies:** Minimal (`midi.h`, SPA defs); no loop/node logic.
- **Integration role:** Shared utility used by `midi-node.c` RX/TX paths.
- **Risks:** Malformed packet paths return `-EINVAL` and require caller recovery policy; writer API requires strict flush/retry contract when return value is `1`.
- **Study notes:** Verify edge handling for timestamp rollover, SysEx with interleaved realtime bytes, and running-status suppression in writer packing.

## `sources/multimedia/pipewire/spa/plugins/bluez5/midi-server.c`
- **Purpose:** Exposes a local BLE MIDI GATT service/characteristic/descriptor over D-Bus and bridges BlueZ acquire calls to node callbacks.
- **Important symbols/config:** exported object paths (`/midiserver%u/...`), `chr_handle_acquire_*()`, socketpair fd handoff, registration on each `GattManager1`, acquired state flags.
- **Dependencies:** GLib/GDBus, generated BlueZ interfaces, D-Bus monitor utility, MIDI server callback contract from `midi.h`.
- **Integration role:** Backend used by MIDI node server role (`spa_bt_midi_server_new()`); decouples BlueZ GATT plumbing from node data-path logic.
- **Risks:** Acquire state synchronization can desync on partial failures; BlueZ restarts require explicit release/reset handling (implemented in `on_name_owner_change`).
- **Study notes:** Follow callback contract: BlueZ acquire -> socketpair -> callback hands one fd to node, one fd returned to BlueZ via Unix FD list.

## `sources/multimedia/pipewire/spa/plugins/bluez5/midi.h`
- **Purpose:** Shared BLE MIDI constants, UUIDs, parser/writer structs/APIs, and MIDI server interface used by all MIDI BlueZ5 modules.
- **Important symbols/config:** BlueZ interface name macros, BLE MIDI UUIDs, `MIDI_CLOCK_PERIOD_*`, `spa_bt_midi_parser`, `spa_bt_midi_writer`, `spa_bt_midi_server_cb`.
- **Dependencies:** GLib/GIO types for D-Bus fd passing, SPA log/defs.
- **Integration role:** Contract header connecting `midi-parser`, `midi-node`, `midi-enum`, and `midi-server`.
- **Risks:** Fixed buffer sizes (`MIDI_BUF_SIZE`, `MIDI_MAX_MTU`) imply truncation/`ENOSPC` behavior that callers must handle.
- **Study notes:** Use this file first to understand expected parser/writer calling pattern and server lifecycle API.

