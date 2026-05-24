# Research: sources/multimedia/pipewire/src/tools/pw-mididump.c

Source group: `group-025661-953918547d4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/tools/pw-dot.c`
- **Purpose:** Builds a Graphviz `.dot` graph of PipeWire objects (live via registry/core or offline from `pw-dump` JSON).
- **Important symbols/config:** `struct data` (runtime/options), `struct global` (per-object proxy/info/draw fn), `draw_*` functions for Port/Node/Link/Client/Device/Factory/Module, options `--all`, `--smart`, `--detail`, `--lr`, `--90`, `--json`.
- **Dependencies:** PipeWire core/registry/proxy APIs, SPA dict/json helpers, object info update/free functions (`pw_*_info_update/free`), POSIX file/mmap/signal.
- **Integration role:** Visualization companion for `pw-dump`; can ingest dump JSON and emit DOT for topology/debug tooling.
- **Risks:** DOT buffer growth is manual; failures in `dot_data_ensure_max_size` silently truncate output paths. Graph grouping uses static `group_id` (stateful across calls). Offline JSON parsing assumes expected schema/fields.
- **Study notes:** Track `registry_event_global -> bind -> object listeners -> info_update`; final rendering pipeline is `draw_graph()` with filtering (`show_all`, `show_smart`, grouping by `PW_KEY_NODE_LINK_GROUP`).

## `sources/multimedia/pipewire/src/tools/pw-dump.c`
- **Purpose:** Emits JSON snapshots (or monitor stream) of PipeWire global objects, including params/permissions/metadata.
- **Important symbols/config:** `struct class` dispatch table per interface type; `put_pod_value()` recursive SPA pod-to-JSON serializer; `object_update_params()` + pending param queues; CLI `--monitor`, `--recurse`, `--spa`, `--raw`, `--color`.
- **Dependencies:** PipeWire registry/core and all major object interfaces, `pipewire/extensions/metadata.h`, SPA JSON builder and pod/type debug metadata.
- **Integration role:** Canonical machine-readable introspection tool; upstream input for tools like `pw-dot`.
- **Risks:** Large param payloads can be expensive in monitor mode; async param sequencing is subtle (`seq` reconciliation). Pattern matching mixes ID/type/path/serial/name semantics and may surprise users.
- **Study notes:** Read lifecycle in order: `registry_event_global`, object-class listener updates, `core_sync`, `on_core_done -> object_update_params -> dump_objects`.

## `sources/multimedia/pipewire/src/tools/pw-link.c`
- **Purpose:** Lists ports/links, creates links, or disconnects links between PipeWire ports/nodes.
- **Important symbols/config:** `enum mode` (`CONNECT`, `DISCONNECT`, `LIST`), `struct object` cache of node/port/link globals, `create_link_proxies()` matching logic, regex filters for list mode, `--wait` behavior.
- **Dependencies:** PipeWire registry/core/link creation (`pw_core_create_object` with `link-factory`), port latency params (`SPA_PARAM_Latency`), POSIX regex.
- **Integration role:** Operational control CLI for graph wiring; combines discovery and mutation in one tool.
- **Risks:** Name matching is heuristic (`atoi` fallback + string comparisons) and can ambiguate numeric names. Connect-by-node auto-pairs by `port.id` string index and may skip non-dense numbering.
- **Study notes:** For connect path, follow `on_core_done -> create_link_proxies -> target_link state tracking`; for list monitor, follow object states (`NEW/CHANGED/DELETE`) and `do_list()` cleanup.

## `sources/multimedia/pipewire/src/tools/pw-loopback.c`
- **Purpose:** Loads `libpipewire-module-loopback` with constructed JSON args for capture->playback loopback nodes.
- **Important symbols/config:** Defaults (`48000`, `2ch`, `"[ FL, FR ]"`), capture/playback property objects, options for latency/delay/channel-map/target objects.
- **Dependencies:** PipeWire impl/module loading APIs, SPA JSON builder, properties parser (`pw_properties_update_string_checked`).
- **Integration role:** Thin convenience launcher around module loading; avoids writing raw config fragments.
- **Risks:** Mostly trusts user-provided property JSON; malformed maps/values can fail at module load/runtime. `latency` conversion assumes `DEFAULT_RATE`.
- **Study notes:** Core flow is argument assembly in JSON memstream, then `pw_context_load_module()` and wait on module destroy listener.

## `sources/multimedia/pipewire/src/tools/pw-metadata.c`
- **Purpose:** List, monitor, set, or delete metadata entries in a selected PipeWire metadata object.
- **Important symbols/config:** `opt_name` default `"default"`, positional args `[id [key [value [type]]]]`, `--list`, `--monitor`, `--delete`.
- **Dependencies:** PipeWire metadata extension (`pw_metadata_*`), registry discovery by `PW_KEY_METADATA_NAME`.
- **Integration role:** Administrative interface for metadata plane used by session/control components.
- **Risks:** Operates on first matching metadata when not in list mode; multiple metadata objects are only warned and ignored. Deletion semantics differ for key/null combinations.
- **Study notes:** Decision branch in `registry_event_global()` controls set/delete/listen behavior; sync completion in `on_core_done` determines exit vs monitor.

## `sources/multimedia/pipewire/src/tools/pw-mididump.c`
- **Purpose:** Dumps MIDI events either from MIDI file/clip input or live PipeWire MIDI/UMP stream via filter node.
- **Important symbols/config:** `dump_file()` fallback to `dump_clip()`, live `on_process()` parses SPA control sequence (`SPA_CONTROL_Midi`/`SPA_CONTROL_UMP`), `--force-midi midi|ump`.
- **Dependencies:** Local `midifile.h`/`midiclip.h`, PipeWire filter API, SPA pod parser/control/audio format keys.
- **Integration role:** Debug/inspection utility bridging file formats and real-time transport.
- **Risks:** Live dump assumes buffer layout and valid pod sequence; malformed data is skipped quietly. CLI invalid `--force-midi` currently returns `0` (success-like) after error message.
- **Study notes:** For runtime behavior, inspect `dump_filter()` setup and `on_process()` event timing (`clock_time` + control offsets).

## `sources/multimedia/pipewire/src/tools/pw-mon.c`
- **Purpose:** Human-readable monitor of registry object add/change/remove events with optional params/properties and change markers.
- **Important symbols/config:** `struct proxy_data` per bound object, pending sync queue for deferred param prints, per-interface print/event handlers, CLI `--hide-props`, `--hide-params`, color controls.
- **Dependencies:** PipeWire core/registry plus all major interfaces, SPA debug format/pod/type utilities, ANSI coloring.
- **Integration role:** Textual counterpart to `pw-dump`; optimized for operators watching incremental changes.
- **Risks:** High event volume can produce heavy output. Pending param logic depends on sync sequence correctness; if disrupted, prints can be delayed/misaligned.
- **Study notes:** Key mechanism is `add_pending()/on_core_done()` to print object only after param enumeration completes.

## `sources/multimedia/pipewire/src/tools/pw-profiler.c`
- **Purpose:** Subscribes to PipeWire profiler extension and logs timing/CPU/latency data as TSV-style log or JSON-like stream.
- **Important symbols/config:** `struct point` (driver + followers), parser functions for profiler pod blocks, `dump_point()` tabular output, script generation (`Timing*.plot`, `Timings.html`), options `--json`, `--iterations`, `--output`.
- **Dependencies:** PipeWire profiler extension, SPA pod parser/json helpers, module autoload (`PW_EXTENSION_MODULE_PROFILER`).
- **Integration role:** Performance analysis pipeline; produces raw logs and plotting artifacts for latency/scheduling diagnosis.
- **Risks:** Fixed follower cap (`MAX_FOLLOWERS=64`); overflow drops extra followers. JSON mode emits trailing sentinel object (`{ } ]`) rather than strict array of homogeneous entries.
- **Study notes:** Understand schema from `process_*` functions; non-JSON path assumes single driver ID and clamps anomalous timing spikes in `dump_point()`.

## `sources/multimedia/pipewire/src/tools/pw-reserve.c`
- **Purpose:** CLI around DBus ReserveDevice1 API to acquire/monitor/release named device reservations.
- **Important symbols/config:** `rd_device` callbacks (`acquired/release/busy/available`), options `--name`, `--priority`, `--monitor`, `--release`.
- **Dependencies:** SPA DBus support (`spa_dbus`), libdbus, local `reserve.h` API, PipeWire mainloop/context for event integration.
- **Integration role:** Device arbitration tool for cooperating audio apps/services.
- **Risks:** Explicit note says DBus reconnection is not handled. Behavior on busy device depends on peer implementing release protocol.
- **Study notes:** Startup chain is `spa_dbus_get_connection -> rd_device_new -> rd_device_acquire/request_release`; shutdown optionally calls `rd_device_release`.

## `sources/multimedia/pipewire/src/tools/reserve.c`
- **Purpose:** Implements ReserveDevice1 protocol helper (`rd_device`) over DBus: ownership, release requests, property/introspection handlers.
- **Important symbols/config:** DBus service/object naming (`org.freedesktop.ReserveDevice1.*`), `object_handler` for `RequestRelease`/`Properties.Get`/`Introspect`, `filter_handler` for `NameAcquired/NameLost/NameOwnerChanged`, `rd_device_*` API implementation.
- **Dependencies:** libdbus low-level message API, SPA string helpers, PipeWire logging.
- **Integration role:** Shared backend used by `pw-reserve`; encapsulates protocol and callback-driven policy hooks.
- **Risks:** `application_device_name` property is optional and mutable; consumers must handle null/empty. Signal/filter logic is stateful (`owning`, `acquiring`, `registered`) and susceptible to edge-case ordering from DBus.
- **Study notes:** Pay attention to ownership lifecycle (`rd_device_acquire`, DBus signals, object path registration) and deferred reply handling via `d->reply` + `rd_device_complete_release`.

## `sources/multimedia/pipewire/src/tools/reserve.h`
- **Purpose:** Public C API contract for DBus device reservation helper.
- **Important symbols/config:** `struct rd_device_callbacks`, constructors/actions (`rd_device_new`, `rd_device_acquire`, `rd_device_request_release`, `rd_device_release`, `rd_device_destroy`), validation/setter helpers.
- **Dependencies:** `<dbus/dbus.h>`, standard integer/bool types; C++ compatibility guards.
- **Integration role:** Interface boundary between CLI/user code and protocol implementation in `reserve.c`.
- **Risks:** Ownership and callback sequencing expectations are implicit; callers must keep DBus connection valid for object lifetime.
- **Study notes:** Minimal header; pair with `reserve.c` to understand callback semantics and return-code conventions (negative errno style).

