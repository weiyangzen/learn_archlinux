# Research: sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpluginloader.h

Source group: `group-025241-08cb3e86f239`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpluginloader.c`
- **Purpose**: Implements out-of-process plugin scanning/loading via `gst-plugin-scanner` child process, with crash isolation and plugin blacklist fallback.
- **Important symbols/config**
  - `loader_protocol_version = 3` plus `GST_MAGIC_BINARY_VERSION_STR` compatibility checks.
  - Packet protocol: `PACKET_EXIT`, `PACKET_LOAD_PLUGIN`, `PACKET_SYNC`, `PACKET_PLUGIN_DETAILS`, `PACKET_VERSION`; header uses `HEADER_MAGIC`.
  - `GstPluginLoader` state: child PID/FDs, tx/rx buffers, pending queue (`PendingPluginEntry`), sync flags.
  - `_priv_gst_plugin_loader_funcs` exposes create/destroy/load hooks to registry scanning code.
- **Dependencies**
  - GLib process/IPC (`g_spawn_async_with_pipes`, lists, memory), POSIX I/O/poll/waitpid.
  - GStreamer internals: registry chunk (de)serialization, plugin registry insertion, private relocation helpers, `GstPoll`.
- **Integration role**
  - Parent process enqueues load requests, exchanges packets, decodes plugin details into registry.
  - Child mode (`_gst_plugin_loader_client_run`) listens for load requests, calls `gst_plugin_load_file()`, serializes results back.
  - On scanner crash/corruption, replays pending loads synchronously and blacklists offending plugin file.
- **Risks**
  - IPC protocol/version mismatch disables helper path.
  - Assumes reply order by tag progression in pending list handling.
  - Buffer growth is bounded by `BUF_MAX_SIZE` on RX but TX growth is dynamic; large payload pressure still possible.
  - Complex restart/replay paths are sensitive to race/order issues.
- **Study notes**
  - Trace flow: `plugin_loader_load()` → `put_packet()` → `exchange_packets()` → `handle_rx_packet()`.
  - Focus on recovery path: `plugin_loader_replay_pending()` and blacklist creation semantics.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpluginloader.h`
- **Purpose**: Private interface defining plugin-loader function table for registry scanner integration.
- **Important symbols/config**
  - `GstPluginLoader` opaque type.
  - `GstPluginLoaderFuncs` (`create`, `destroy`, `load`).
  - `_priv_gst_plugin_loader_funcs` exported for internal use.
- **Dependencies**
  - GLib and `GstRegistry`; uses `off_t`/`time_t` in function signature.
- **Integration role**
  - Lets registry code swap or call a concrete plugin-loading backend without exposing implementation details.
- **Risks**
  - ABI expectations are internal; signature drift across components can break scanning.
- **Study notes**
  - Pair with `gstpluginloader.c` and registry scanner callsites to see lifecycle contract.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpoll.c`
- **Purpose**: Cross-platform FD/event waiting abstraction with restart/flush control (`GstPoll`).
- **Important symbols/config**
  - Modes: auto-select among `ppoll/poll/pselect/select` (or Windows event path).
  - Internal control wakeup mechanism (`control_read_fd/control_write_fd` or Win event) enables cancellable waits.
  - Atomic state macros: `waiting`, `flushing`, `rebuild`.
  - Public behaviors: add/remove fd, enable read/write/pri monitoring, wait, restart, set flushing, timer control I/O.
- **Dependencies**
  - GLib sync/arrays/atomics; POSIX poll/select/socketpair or Winsock events.
- **Integration role**
  - Core utility used by subsystems needing cancellable, thread-aware I/O waits (e.g., plugin loader IPC).
- **Risks**
  - Single-waiter rule for non-timer polls (`EPERM`) can surprise callers.
  - Rebuild/index bookkeeping (`find_index`, remove_fast) must stay consistent.
  - Platform-specific divergence (Windows ignored-event semantics vs POSIX) increases bug surface.
- **Study notes**
  - Read `gst_poll_wait()` carefully: mode choice, active set rebuild, wakeup release, restart loop.
  - Understand difference between non-timer controllable polls and timer polls.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpoll.h`
- **Purpose**: Public API for `GstPoll`/`GstPollFD`.
- **Important symbols/config**
  - `GstPollFD` (`fd`, private `idx`) and `GST_POLL_FD_INIT`.
  - API groups: lifecycle, FD membership/control, readiness checks, wait/control operations.
- **Dependencies**
  - GLib/GObject, `GstClockTime`.
- **Integration role**
  - Stable contract for users of poll abstraction across GStreamer core/plugins.
- **Risks**
  - API misuse: uninitialized FD structs, invalid ownership/threading assumptions around `gst_poll_wait`.
- **Study notes**
  - Cross-reference behavior constraints in `gstpoll.c` docs, especially timer vs non-timer semantics.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpreset.c`
- **Purpose**: Default `GstPreset` interface implementation for persisting/loading element property presets via `GKeyFile`.
- **Important symbols/config**
  - Header group/keys: `"_presets_"`, `"element-name"`, `"version"`.
  - Path tiers: user, app (`gst_preset_set_app_dir`), system, plus `GST_PRESET_PATH` overlays.
  - Type-qdata caches for paths and parsed keyfile (`preset_*_quark`).
  - Property alternative support (`prop[alternative]`) via locale-string lookup; new accessors in interface.
- **Dependencies**
  - GLib keyfile/filesystem APIs, GObject property introspection, `GstChildProxy`, value serialize/deserialize.
- **Integration role**
  - Shared preset store per element type; supports listing, load/save/rename/delete, metadata, property-level retrieval.
- **Risks**
  - Known race concerns (commented FIXME): concurrent writers, stale reads, non-atomic update strategy.
  - Merge/version precedence complexity across multiple preset sources.
  - Preset file corruption/wrong element-name yields silent fallback behavior.
- **Study notes**
  - Follow `preset_get_keyfile()` merge order and version comparison logic.
  - Inspect `gst_preset_default_get_property()` for bracket-suffix parsing and child-proxy lookup.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpreset.h`
- **Purpose**: Defines `GstPreset` interface API and vtable.
- **Important symbols/config**
  - `GstPresetInterface` methods for preset CRUD, metadata, and property retrieval APIs (`get_property`, `get_property_alternatives`).
  - Type macros and convenience wrappers.
- **Dependencies**
  - GObject, `gstconfig` for padding/versioned ABI.
- **Integration role**
  - Contract for elements/wrappers to override default preset behavior or expose read-only presets.
- **Risks**
  - Partial vtable overrides can produce inconsistent behavior if related methods are not implemented coherently.
- **Study notes**
  - Compare interface methods with default implementations in `gstpreset.c` to see extension points.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpromise.c`
- **Purpose**: Implements `GstPromise` miniobject for async producer/consumer result handoff.
- **Important symbols/config**
  - States: `PENDING`, `INTERRUPTED`, `REPLIED`, `EXPIRED`.
  - Synchronization via `GMutex` + `GCond`; single transition out of pending.
  - Optional one-shot change callback (`GstPromiseChangeFunc`) invoked on terminal transition.
  - Reply stored as immutable-parented `GstStructure`.
- **Dependencies**
  - GStreamer miniobject framework, GLib threading primitives, `GstStructure`.
- **Integration role**
  - Core async primitive used by promise-based APIs; supports waiting thread(s), callbacks, cancellation/expiry signaling.
- **Risks**
  - Misordered caller behavior triggers warnings (e.g., duplicate transition attempts).
  - Callback runs on caller thread of transition function, so thread-affinity assumptions are dangerous.
- **Study notes**
  - Validate transition rules in `gst_promise_reply/interupt/expire` and lifetime handling in `gst_promise_free`.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpromise.h`
- **Purpose**: Public `GstPromise` type/API declarations.
- **Important symbols/config**
  - `GstPromiseResult` enum contract.
  - Create/wait/reply/interrupt/expire/get_reply APIs.
  - Inline/non-inline ref/unref/clear variants depending on `GST_DISABLE_MINIOBJECT_INLINE_FUNCTIONS`.
- **Dependencies**
  - `gst/gst.h` (miniobject/types).
- **Integration role**
  - Consumer/producer-facing async API surface.
- **Risks**
  - Misuse of state machine (e.g., reading reply without `REPLIED`) is guarded but still runtime-error-prone.
- **Study notes**
  - Keep thread model in mind: callback thread is not guaranteed.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstprotection.c`
- **Purpose**: Implements encrypted-stream support helpers: `GstProtectionMeta` and decryptor capability selection.
- **Important symbols/config**
  - Meta API/type registration and transform logic (copy-only, full-buffer copy required).
  - `gst_buffer_add_protection_meta()` attaches ownership-transferred `GstStructure` info.
  - Decryptor selection/filtering scans factory pad-template caps for `GST_PROTECTION_SYSTEM_ID_CAPS_FIELD`.
- **Dependencies**
  - GStreamer meta/buffer/caps/factory registry APIs, GLib lists/strings.
- **Integration role**
  - Demuxers annotate encrypted samples; decryptors/apps use metadata + system-id matching to pick decryption path.
- **Risks**
  - Partial-buffer copy drops protection meta (`copy->region` path returns `FALSE`).
  - Selection relies on caps metadata correctness; malformed/missing system IDs break matching.
- **Study notes**
  - Inspect `gst_protection_factory_check()` for how caps templates are interpreted against UUID candidate list.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstprotection.h`
- **Purpose**: Public declarations for protection metadata and decryptor selection helpers.
- **Important symbols/config**
  - Caps field constant: `"protection-system"`.
  - `GST_PROTECTION_UNSPECIFIED_SYSTEM_ID` sentinel for streams without explicit system ID.
  - `GstProtectionMeta` struct and related API macros/functions.
- **Dependencies**
  - Core GStreamer headers/types.
- **Integration role**
  - Shared API for demuxers/decryptors/apps to exchange DRM-related per-buffer and system-selection info.
- **Risks**
  - Sentinel `unspecified-system-id` requires external policy to resolve actual DRM system.
- **Study notes**
  - Pair with `gstprotection.c` to understand discovery and filtering behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstquery.c`
- **Purpose**: Core `GstQuery` miniobject implementation plus constructors/setters/parsers for many query types.
- **Important symbols/config**
  - Query type mapping (`query_quarks`) for names/quarks/flags.
  - Internal payload model: each query owns a `GstStructure`.
  - Large helper surface for standard queries: position, duration, latency, convert, segment, formats, buffering, URI, allocation, scheduling, caps, context, bitrate, selectable, etc.
  - `ensure_array()` lazily creates typed `GArray` fields for complex query payloads.
- **Dependencies**
  - GStreamer miniobject/structure/value/caps/context/bufferpool/allocator APIs, GLib collections and varargs.
- **Integration role**
  - Fundamental control-plane data exchange between pads/elements for capabilities, timing, allocation, scheduling, and stream properties.
- **Risks**
  - Type-specific preconditions are strict (`GST_QUERY_TYPE` checks, writable checks); misuse yields runtime warnings/failures.
  - Array-backed substructures require index discipline and ownership correctness (pool/meta/allocator refs).
  - Some setters assume consistent formats/types already present in structure.
- **Study notes**
  - First learn lifecycle (`gst_query_new_custom`, copy/free, writable semantics), then domain-specific query families.
  - For allocation/buffering/scheduling queries, focus on add/parse/remove patterns and ownership transfer rules.

