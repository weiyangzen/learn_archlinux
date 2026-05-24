# Research: sources/multimedia/pipewire/spa/plugins/bluez5/hfp-codec-lc3-a127.c

Source group: `group-025588-8bc9538f54a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/bluez5/bluez5-device.c`
- **Purpose:** Core SPA `Device` implementation for BlueZ5 audio devices; maps Bluetooth profiles/transports/codecs into PipeWire device nodes, routes, params, and runtime events.
- **Important symbols/config:** `struct impl`, `struct node`, `struct dynamic_node`, `struct device_set`; profile enums (`DEVICE_PROFILE_*`), route enums (`ROUTE_*`), codec ordering (`CODEC_ORDER_*`); param indexes (`IDX_*`); `set_profile()`, `emit_nodes()`, `build_profile()`, `build_route()`, `impl_enum_params()`, `impl_set_param()`.
- **Dependencies:** SPA device/pod/param APIs, BlueZ transport/device abstractions from `defs.h`, codec metadata from `media-codecs.h`, i18n/logging.
- **Integration role:** Central policy layer between BlueZ backend state and session manager-facing PipeWire objects; handles profile switching, codec switching, volume sync (HW/SW), offload toggling, BAP/ASHA device-set aggregation, dynamic node lifecycle.
- **Risks:** High state complexity (profile+codec+device-set transitions), many async callbacks (`profiles_changed`, `codec_switched`, transport events), potential stale transport pointers during reconfiguration, subtle volume semantics across duplex/HW-volume/device-set paths.
- **Study notes:** Trace `set_initial_profile()` → `set_profile()` → `emit_nodes()` first; then inspect route/profile builders and `impl_set_param()` mutation paths to understand user/session-manager controls.

## `sources/multimedia/pipewire/spa/plugins/bluez5/bt-latency.h`
- **Purpose:** Header-only TX latency tracking using socket timestamp/error queue for Bluetooth ISO transport.
- **Important symbols/config:** `struct spa_bt_latency`; `spa_bt_latency_init/reset/recv_errqueue/flush`; constants for new kernel timestamping API (`NEW_SOF_TIMESTAMPING_TX_COMPLETION`, `NEW_SCM_TSTAMP_COMPLETION`).
- **Dependencies:** Linux socket timestamping (`SO_TIMESTAMPING`, errqueue), `rate-control.h` (`spa_bt_ptp` smoothing), SPA ratelimit/log APIs, `spa_bt_transport`.
- **Integration role:** Used by ISO send path to estimate transport latency, queue depth, unsent payload, and detect missing completion reports.
- **Risks:** Kernel/firmware behavior varies; missing completion notifications can stall accounting; fallback cleanup logic is heuristic and may mask device-specific timing bugs.
- **Study notes:** Focus on pending-slot lifecycle (`snd` vs `completion`) and recovery path for “too old pending” entries.

## `sources/multimedia/pipewire/spa/plugins/bluez5/codec-loader.c`
- **Purpose:** Dynamically loads codec plugins and exposes a sorted codec list for BlueZ5 device logic.
- **Important symbols/config:** `load_media_codecs_from()`, `load_media_codecs()`, `free_media_codecs()`, `codec_order_cmp`; mandatory codec checks for SBC and CVSD.
- **Dependencies:** SPA plugin loader/handle interface, private codec interface `SPA_TYPE_INTERFACE_Bluez5CodecMedia`, `media-codecs.h`.
- **Integration role:** Runtime codec discovery layer; bridges plugin shared libraries to in-process `media_codec` descriptors.
- **Risks:** ABI mismatch or missing plugin silently reduces capability; hard failure if SBC/CVSD missing; duplicate-endpoint filtering depends on endpoint naming/cap handlers.
- **Study notes:** Validate plugin list ordering and endpoint dedupe behavior when adding new codec plugins.

## `sources/multimedia/pipewire/spa/plugins/bluez5/codec-loader.h`
- **Purpose:** Public loader API declaration for codec discovery lifecycle.
- **Important symbols/config:** `load_media_codecs()`, `free_media_codecs()`.
- **Dependencies:** SPA plugin-loader and codec type headers.
- **Integration role:** Narrow interface consumed by monitor/device code to obtain codec catalog.
- **Risks:** Ownership contract is implicit (`free_media_codecs` must match allocator layout).
- **Study notes:** Keep this API stable if loader internals change.

## `sources/multimedia/pipewire/spa/plugins/bluez5/dbus-monitor.c`
- **Purpose:** Generic GLib DBus object/interface monitor with typed proxy callbacks.
- **Important symbols/config:** `dbus_monitor_init/clear`; callbacks `on_interface_added/removed`, `on_g_properties_changed`, `get_proxy_type`, `init_done`.
- **Dependencies:** GIO `GDBusObjectManagerClient`, SPA logging/string helpers.
- **Integration role:** Reusable observer for BlueZ DBus state; dispatches per-proxy-type update/remove hooks.
- **Risks:** Async init and teardown ordering; potential duplicate signal wiring avoided via `"dbus-monitor-signals-connected"` marker.
- **Study notes:** Check startup path where existing objects are manually replayed to callback handlers.

## `sources/multimedia/pipewire/spa/plugins/bluez5/dbus-monitor.h`
- **Purpose:** Type definitions and API for DBus monitor abstraction.
- **Important symbols/config:** `struct dbus_monitor_proxy_type`, `struct dbus_monitor`, `DBUS_MONITOR_MAX_TYPES`, `dbus_monitor_manager()`.
- **Dependencies:** GLib DBus and SPA utils/log.
- **Integration role:** Contract for modules mapping interface names to proxy GTypes and lifecycle hooks.
- **Risks:** Fixed max type count; callers must provide `G_TYPE_INVALID` terminator.
- **Study notes:** `on_update` is used for both add and property-change events.

## `sources/multimedia/pipewire/spa/plugins/bluez5/decode-buffer.h`
- **Purpose:** Header-only decode buffer plus adaptive rate/latency control for Bluetooth source streams.
- **Important symbols/config:** `struct spa_bt_decode_buffer`; init/compact/read/write/process/set_next/recover; auto latency heuristics (`BUFFERING_*`, `BUFFERING_RATE_DIFF_MAX`).
- **Dependencies:** SPA overflow helpers, `rate-control.h` (`spa_bt_rate_control`, `spa_bt_ptp`), socket timestamp constants for RX helper.
- **Integration role:** Stabilizes jittery packet arrival and controls resampling correction factor (`corr`) to avoid underrun/overrun.
- **Risks:** Heuristic tuning sensitive to device jitter patterns; aggressive drop/rebuffer can impact continuity; buffer math must stay overflow-safe.
- **Study notes:** Understand `level` definition and how `process()` + `set_next()` cooperate each cycle.

## `sources/multimedia/pipewire/spa/plugins/bluez5/defs.h`
- **Purpose:** Core BlueZ5 plugin shared definitions: constants, profile bitmasks, key structs, utility inlines, and backend/transport APIs.
- **Important symbols/config:** DBus interface/path constants; `enum spa_bt_profile`; `struct spa_bt_adapter/device/transport`; event interfaces (`spa_bt_device_events`, `spa_bt_transport_events`); volume conversion helpers.
- **Dependencies:** SPA monitor/dbus/log/loop APIs, BlueZ DBus headers.
- **Integration role:** Central contract header tying monitor, backend, device, transport, codecs, HFP/BAP subsystems together.
- **Risks:** Wide coupling; profile bitmask semantics must remain consistent across modules; struct layout changes are high impact.
- **Study notes:** Treat this as the canonical semantic map for profile capability and transport lifecycle.

## `sources/multimedia/pipewire/spa/plugins/bluez5/hci.c`
- **Purpose:** HCI capability probe for mSBC support on adapters (or stub when HCI support is disabled).
- **Important symbols/config:** `spa_bt_adapter_has_msbc()`; compile-time branch on `HAVE_BLUEZ_5_HCI`.
- **Dependencies:** BlueZ HCI libs (`hci_read_local_ext_features`) when enabled.
- **Integration role:** Backend capability detection feeding HFP codec decisions.
- **Risks:** Adapter path parsing assumptions (`/hci%d`), probe failures surfaced as errno-style negatives.
- **Study notes:** Cache fields `msbc_probed`/`has_msbc` prevent repeated HCI queries.

## `sources/multimedia/pipewire/spa/plugins/bluez5/hfp-codec-caps.h`
- **Purpose:** HFP codec ID constants and packet-size constants.
- **Important symbols/config:** `HFP_AUDIO_CODEC_*`, `HFP_H2_PACKET_SIZE`.
- **Dependencies:** SPA Bluetooth audio param header.
- **Integration role:** Shared constants across HFP codec negotiation/implementation.
- **Risks:** Numeric IDs must match external HFP negotiation expectations.
- **Study notes:** Keep synchronized with codec implementations’ `codec_id`.

## `sources/multimedia/pipewire/spa/plugins/bluez5/hfp-codec-cvsd.c`
- **Purpose:** HFP CVSD codec plugin (largely passthrough PCM framing with validation).
- **Important symbols/config:** `hfp_codec_cvsd`; fixed format 8kHz mono S16; simple `encode/decode`, `start_decode` packet sanity checks.
- **Dependencies:** codec plugin framework (`media-codecs.h`), H2 helpers (`hfp-h2.h` for zero-packet check).
- **Integration role:** Baseline mandatory narrowband HFP codec.
- **Risks:** Accepts adapter quirks via minimal decoding; malformed packets are dropped by coarse checks only.
- **Study notes:** Note block size capping to MTU-derived limit and non-standard packet handling comments.

## `sources/multimedia/pipewire/spa/plugins/bluez5/hfp-codec-lc3-a127.c`
- **Purpose:** Apple-style HFP LC3 24kHz codec plugin (`codec_id` 127).
- **Important symbols/config:** `hfp_codec_a127`; `LC3_A127_BLOCK_SIZE`; LC3 encode/decode setup at 7.5ms/24kHz; custom two-byte framing.
- **Dependencies:** `lc3` library, codec plugin API, H2 zero-packet helper.
- **Integration role:** Adds super-wideband HFP option for compatible peers.
- **Risks:** Strict framing assumptions (`buf[1]` length byte), sequence reconstruction edge cases, LC3 allocation/setup failure paths.
- **Study notes:** Compare with LC3-SWB module; this one is fixed packet shape without streaming H2 reader.

## `sources/multimedia/pipewire/spa/plugins/bluez5/hfp-codec-lc3-swb.c`
- **Purpose:** HFP LC3-SWB codec plugin at 32kHz with H2 stream packet parsing.
- **Important symbols/config:** `LC3_SWB_BLOCK_SIZE`; `h2_reader` use; `stream_pkt=true`; PLC via `lc3_decode(NULL)` path.
- **Dependencies:** `lc3` library, `hfp-h2.h`, codec plugin framework.
- **Integration role:** Alternative wideband/super-wideband HFP codec with packetized stream handling.
- **Risks:** H2 reassembly state handling required for fragmented/concatenated socket data; decode failures are silent-per-packet (debug log only).
- **Study notes:** `start_decode`/`decode` separation is key for stream packet mode.

## `sources/multimedia/pipewire/spa/plugins/bluez5/hfp-codec-msbc.c`
- **Purpose:** HFP mSBC codec plugin with H2 framing and PLC integration.
- **Important symbols/config:** `hfp_codec_msbc`; `MSBC_BLOCK_SIZE`; `sbc_init_msbc`; H2 stream reader; `plc_state_t` usage.
- **Dependencies:** `libsbc`, local `plc` helper, `hfp-h2.h`, codec plugin API.
- **Integration role:** Standard wideband HFP codec for many devices.
- **Risks:** Decode errors are tolerated to keep stream moving; packet loss concealment quality depends on prior good frames.
- **Study notes:** Track endianness setup (`SBC_LE`) and how PLC is fed after successful decode.

## `sources/multimedia/pipewire/spa/plugins/bluez5/hfp-h2.h`
- **Purpose:** Shared H2 packet framing/parsing helpers for HFP codecs.
- **Important symbols/config:** `struct h2_reader`; `h2_reader_read()`, `h2_write()`, `is_zero_packet()`, `H2_PACKET_SIZE`.
- **Dependencies:** none beyond basic types/macros.
- **Integration role:** Normalizes SCO/HFP packet boundary recovery and sequence tracking across codecs.
- **Risks:** Byte-by-byte parser resets aggressively; malformed streams can cause repeated resync and concealment reliance.
- **Study notes:** `seq` normalization logic (`while (seq != this->seq % 4)`) is important for loss detection continuity.

## `sources/multimedia/pipewire/spa/plugins/bluez5/iso-io.c`
- **Purpose:** BAP ISO group I/O engine for synchronized multi-stream TX/RX scheduling, latency monitoring, and RX clock alignment.
- **Important symbols/config:** `struct group`, `struct stream`, timer-driven `group_on_timeout()`, `spa_bt_iso_io_*` APIs, group resync heuristics (`FLUSH_WAIT`, `MIN_FILL`, imbalance PTPs).
- **Dependencies:** data-loop/system timerfd, `decode-buffer.h`, `bt-latency.h`, codec `get_interval/init/encode`, transport metadata from `defs.h`.
- **Integration role:** Real-time transport coordinator ensuring streams in a CIG/BIG are sent in lockstep and source streams converge toward aligned playback.
- **Risks:** Complex timing heuristics; firmware/kernel timestamp quality heavily affects behavior; resync/flush policies can trade latency for continuity.
- **Study notes:** Read in order: group lifecycle, timeout send loop, then RX sync (`spa_bt_iso_io_recv` + `spa_bt_iso_io_check_rx_sync`).

## `sources/multimedia/pipewire/spa/plugins/bluez5/iso-io.h`
- **Purpose:** Public interface for ISO I/O control and stream synchronization helpers.
- **Important symbols/config:** `struct spa_bt_iso_io` fields (`now`, `duration`, `resync`, `need_resync`, buffer/timestamp); callbacks and attach/destroy/control functions.
- **Dependencies:** SPA loop/log/audio format; forward declarations for transport/decode buffer.
- **Integration role:** API boundary between transport logic and codec/node processing paths.
- **Risks:** Caller must honor threading notes (“data thread” expectations in implementation).
- **Study notes:** Distinguish sink pull-callback path from source decode-buffer/sync path.

## `sources/multimedia/pipewire/spa/plugins/bluez5/media-codecs.c`
- **Purpose:** Shared codec utility routines plus codec-plugin factory glue (`#ifdef CODEC_PLUGIN`).
- **Important symbols/config:** `media_codec_select_config()`, `media_codec_get_config()`, `media_codec_check_caps()`, LTV writer helpers; plugin handle factory for `SPA_TYPE_INTERFACE_Bluez5CodecMedia`.
- **Dependencies:** Bluetooth endian helpers, SPA handle/plugin APIs.
- **Integration role:** Common selection/serialization utilities used by multiple codec modules; exposes codec arrays when compiled as plugin.
- **Risks:** Capability matching semantics differ by codec kind (BAP allows partial behavior); selection scoring can bias unexpectedly if priorities misconfigured.
- **Study notes:** LTV helpers are foundational for LE Audio metadata/caps packing paths.

## `sources/multimedia/pipewire/spa/plugins/bluez5/media-codecs.h`
- **Purpose:** Master codec interface definition for BlueZ5 media codec plugins.
- **Important symbols/config:** `struct media_codec` with extensive function pointers (caps/config, props, encode/decode, PLC, ABR, delay), `enum media_codec_kind`, interface/version (`SPA_VERSION_BLUEZ5_CODEC_MEDIA`), plugin export macro `MEDIA_CODEC_EXPORT_DEF`.
- **Dependencies:** SPA audio/bluetooth/pod/plugin/log APIs and codec caps headers.
- **Integration role:** Contract between core BlueZ5 plugin and dynamically loaded codec implementations.
- **Risks:** Private ABI versioned at 16; any semantic mismatch across modules causes runtime incompatibility.
- **Study notes:** For new codecs, implement minimal required callbacks (`enum_config`, `validate_config`, `init/deinit`, block/encode/decode paths) and set `kind/id/codec_id` consistently.

