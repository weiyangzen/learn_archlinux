# Research: sources/multimedia/pipewire/pipewire-jack/jack/ringbuffer.h

Source group: `group-025535-9b456aac49c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/pipewire-jack/jack/control.h`
- **Purpose:** Declares JACK control-plane API for creating/configuring/starting/stopping a server, selecting drivers/internals, and manipulating typed parameters.
- **Important symbols/config:** `jackctl_server_t/driver_t/internal_t/parameter_t` opaque handles; `jackctl_param_type_t`; `jackctl_parameter_value` union; `JACK_PARAM_STRING_MAX`; driver roles `JackMaster/JackSlave`; signal helpers `jackctl_setup_signals()`.
- **Dependencies:** `jack/types.h`, `jack/jslist.h`, `jack/systemdeps.h`, `stdbool.h` (except sun guards).
- **Integration role:** Used by tools/wrappers that manage JACK daemon lifecycle and backend configuration rather than real-time client DSP.
- **Risks:** Heavy deprecated surface (`jackctl_server_create`); list returns are non-owning and immutable; parameter unions require strict type matching; some operations forbidden while running (slave add/remove).
- **Study notes:** Track call sequencing (`create -> open -> start -> stop -> close -> destroy`) and parameter constraint APIs (range/enum/strict/fake-value).

### `sources/multimedia/pipewire/pipewire-jack/jack/intclient.h`
- **Purpose:** API for JACK internal clients (plugins loaded into server process).
- **Important symbols/config:** `jack_internal_client_load/unload/handle`, `jack_get_internal_client_name`, varargs controlled by `JackLoadName`/`JackLoadInit`.
- **Dependencies:** `jack/types.h`.
- **Integration role:** Bridges normal clients and in-server modules (`jack_initialize`/`jack_finish` entry points).
- **Risks:** Internal clients run inside server address space, so faults can destabilize server; varargs/options misuse is easy; returned names must be `jack_free()`d.
- **Study notes:** Compare with deprecated equivalents in `jack.h` to avoid old APIs.

### `sources/multimedia/pipewire/pipewire-jack/jack/jack.h`
- **Purpose:** Primary public JACK client API: client lifecycle, callbacks, ports, graph connections, latency, timing, transport-facing queries, logging hooks.
- **Important symbols/config:** `jack_client_open/close/activate/deactivate`; callback registration family; port APIs; `jack_free`; weak-linkage markers (`JACK_OPTIONAL_WEAK_EXPORT`, `JACK_WEAK_EXPORT`).
- **Dependencies:** `jack/systemdeps.h`, `jack/types.h`, `jack/transport.h`, `jack/weakmacros.h`.
- **Integration role:** Core compatibility contract PipeWire-JACK must expose for existing JACK apps.
- **Risks:** Real-time callback constraints are strict; many deprecated calls remain; ownership rules vary (`jack_free` required on many return values); weak symbols require null-checking on older runtimes.
- **Study notes:** Distinguish RT-safe vs non-RT-safe calls and “cannot be called while activated” APIs.

### `sources/multimedia/pipewire/pipewire-jack/jack/jslist.h`
- **Purpose:** Lightweight singly-linked list utility adapted from old GLib (`GSList`-like).
- **Important symbols/config:** `JSList`, `JCompareFunc`, inline ops (`append/prepend/remove/find/sort/copy`).
- **Dependencies:** `stdlib.h`, `jack/systemdeps.h`; Sun-specific `__inline__` fallback.
- **Integration role:** Used in control API and potentially other metadata/list-return interfaces.
- **Risks:** No allocator abstraction or error propagation beyond NULL; shallow copy semantics; no thread-safety; `jack_slist_append` assumes allocation success.
- **Study notes:** Good to audit for unchecked allocations and ownership expectations in callers.

### `sources/multimedia/pipewire/pipewire-jack/jack/metadata.h`
- **Purpose:** Metadata key/value API for JACK subjects (ports/clients), including typed values and change notifications.
- **Important symbols/config:** `jack_property_t`, `jack_description_t`, property CRUD, `JackPropertyChangeCallback`, standard metadata keys (`JACK_METADATA_*` constants).
- **Dependencies:** `jack/types.h`.
- **Integration role:** Enables richer UI/semantic annotations beyond core audio graph model.
- **Risks:** Memory ownership is manual (`jack_free`, `jack_free_description`); type strings are loosely constrained (MIME/URI discipline expected, not enforced).
- **Study notes:** Standard keys are important interoperability points for patchbays and hosts.

### `sources/multimedia/pipewire/pipewire-jack/jack/midiport.h`
- **Purpose:** JACK MIDI event buffer read/write API.
- **Important symbols/config:** `jack_midi_event_t`, `jack_midi_event_get/write/reserve`, `jack_midi_clear_buffer`, event ordering by frame time.
- **Dependencies:** `jack/weakmacros.h`, `jack/types.h`, `stdlib.h`.
- **Integration role:** Shared contract for MIDI-capable JACK clients and PipeWire’s JACK shim.
- **Risks:** SysEx may be chunked; out-of-order writes are rejected; output buffer must be cleared each cycle; deprecated `jack_midi_reset_buffer`.
- **Study notes:** Emphasize normalized MIDI rules and lost-event accounting (`jack_midi_get_lost_event_count`).

### `sources/multimedia/pipewire/pipewire-jack/jack/net.h`
- **Purpose:** JACK netjack-style APIs for master/slave network audio/MIDI streaming plus experimental adapter API.
- **Important symbols/config:** `jack_slave_t`, `jack_master_t`, codec enum (`Float/Int/Celt/Opus`), default multicast/port/MTU constants, activate/deactivate callbacks.
- **Dependencies:** `jack/systemdeps.h`, `jack/types.h`, `jack/weakmacros.h`.
- **Integration role:** Optional distributed JACK graph support and buffer/sample-rate adaptation utilities.
- **Risks:** Network timing/packet errors, codec compatibility, restart/shutdown callback behavior differences, deprecated shutdown callback.
- **Study notes:** Clarify directionality fields (`audio_input/output`, `midi_input/output`) and partial-cycle slice APIs.

### `sources/multimedia/pipewire/pipewire-jack/jack/ringbuffer.h`
- **Purpose:** Lock-free single-producer/single-consumer ringbuffer utility for RT-safe inter-thread data transfer.
- **Important symbols/config:** `jack_ringbuffer_t`, read/write vector APIs, `mlock`, reset/resize, advance functions.
- **Dependencies:** `sys/types.h`.
- **Integration role:** Common primitive for moving control/MIDI/data between RT and non-RT threads in JACK clients.
- **Risks:** Correctness requires exactly one reader and one writer; `reset/reset_size` not thread-safe; misuse can corrupt state silently.
- **Study notes:** Vector APIs avoid copy and are key for high-performance paths.

### `sources/multimedia/pipewire/pipewire-jack/jack/session.h`
- **Purpose:** JACK session-management API (client + session manager sides), largely deprecated.
- **Important symbols/config:** `jack_session_event_t`, `JackSessionCallback`, `jack_session_notify`, `jack_reserve_client_name`, flags/event types.
- **Dependencies:** `jack/types.h`, `jack/weakmacros.h`.
- **Integration role:** Legacy session restore/save workflow; modern note explicitly points to NSM.
- **Risks:** Deprecated/unsupported status; asynchronous reply lifecycle (`jack_session_reply` and memory free) can be mishandled.
- **Study notes:** Keep only for compatibility; avoid introducing new dependencies on this API.

### `sources/multimedia/pipewire/pipewire-jack/jack/statistics.h`
- **Purpose:** Exposes XRUN/delay statistics from JACK backend.
- **Important symbols/config:** `jack_get_max_delayed_usecs`, `jack_get_xrun_delayed_usecs`, `jack_reset_max_delayed_usecs`.
- **Dependencies:** `jack/types.h`.
- **Integration role:** Runtime diagnostics/tuning for latency/period sizing.
- **Risks:** Values are diagnostic estimates, easy to over-interpret; context-sensitive (`xrun` callback relevance).
- **Study notes:** Useful for profiling system behavior after kernel/scheduler changes.

### `sources/multimedia/pipewire/pipewire-jack/jack/systemdeps.h`
- **Purpose:** Platform/compiler abstraction header for packing macros, fixed-width types, thread type alias, export visibility.
- **Important symbols/config:** `PRE_PACKED_STRUCTURE/POST_PACKED_STRUCTURE`, `jack_native_thread_t`, `JACK_LIB_EXPORT`, Windows type fallbacks.
- **Dependencies:** OS-specific system headers (`windows.h`, `pthread.h`, `inttypes.h`, etc.).
- **Integration role:** Foundation for ABI portability across Linux/macOS/Windows/Cygwin/Sun.
- **Risks:** Packed-struct behavior diverges by architecture/compiler; Windows include-order pitfalls (`winsock2.h`); license text references GPL while file otherwise used with LGPL-oriented headers.
- **Study notes:** Critical for ABI-sensitive structs in `types.h` and protocol-facing code.

### `sources/multimedia/pipewire/pipewire-jack/jack/thread.h`
- **Purpose:** Thread creation/scheduling helpers for JACK clients, especially realtime scheduling abstraction.
- **Important symbols/config:** `THREAD_STACK`, `jack_client_create_thread`, `jack_acquire/drop_real_time_scheduling`, thread stop/kill, optional custom creator hook.
- **Dependencies:** `jack/systemdeps.h`, `jack/weakmacros.h`.
- **Integration role:** Standardizes client thread behavior across platforms and JACK backends.
- **Risks:** Realtime privileges may fail (`EPERM`); stop/kill semantics can be abused; custom creator hook is niche and risky.
- **Study notes:** Separate “priority query” APIs from “scheduling mutation” APIs when auditing callsites.

### `sources/multimedia/pipewire/pipewire-jack/jack/transport.h`
- **Purpose:** Transport control/timebase synchronization API (start/stop/locate/query, sync and timebase callbacks).
- **Important symbols/config:** `jack_set_sync_callback`, `jack_set_timebase_callback`, `jack_transport_reposition/locate/query/start/stop`.
- **Dependencies:** `jack/types.h`, `jack/weakmacros.h`.
- **Integration role:** Coordinates global timeline among JACK clients.
- **Risks:** Slow-sync timeout behavior can cause late-joining clients; callback RT constraints apply; deprecated legacy transport-info functions still present.
- **Study notes:** Understand two-cycle effect semantics for reposition/locate and master handoff behavior.

### `sources/multimedia/pipewire/pipewire-jack/jack/types.h`
- **Purpose:** Central JACK type system and callback signatures; defines flags/options/status codes, transport and latency structs.
- **Important symbols/config:** `jack_nframes_t`, `jack_time_t`, `jack_options_t`, `jack_status_t`, `JackPortFlags`, `jack_position_t`, callback typedefs.
- **Dependencies:** `jack/systemdeps.h`.
- **Integration role:** ABI backbone shared by all JACK headers.
- **Risks:** Bit-value collision visible here (`JackPortIsCV` and `JackPortIsMIDI2` both `0x20`), likely intentional/compat quirk but high confusion risk; packed struct layout is ABI-critical.
- **Study notes:** This file is the best entry for understanding contract-wide semantics before deeper API study.

### `sources/multimedia/pipewire/pipewire-jack/jack/uuid.h`
- **Purpose:** UUID helpers for JACK object identifiers.
- **Important symbols/config:** `JACK_UUID_STRING_SIZE`, generate/parse/unparse/compare/copy/clear/empty helpers.
- **Dependencies:** `jack/types.h`.
- **Integration role:** Supports client/port identity persistence and metadata/session workflows.
- **Risks:** Potential confusion between numeric `jack_uuid_t` and string form; caller must manage buffers correctly for unparse/parse.
- **Study notes:** Pair with `jack.h` UUID-name mapping APIs for end-to-end identity flow.

### `sources/multimedia/pipewire/pipewire-jack/jack/weakjack.h`
- **Purpose:** Opt-in mechanism to make older JACK symbols weak-linked too, enabling runtime feature detection on mixed library versions.
- **Important symbols/config:** `JACK_OPTIONAL_WEAK_EXPORT`, `JACK_OPTIONAL_WEAK_DEPRECATED_EXPORT`, platform-specific weak attribute.
- **Dependencies:** Compiler/platform attribute support.
- **Integration role:** Compatibility strategy for applications targeting broad JACK version ranges.
- **Risks:** Requires disciplined null-checking before calls; behavior/toolchain differences across platforms.
- **Study notes:** Must be included before other JACK headers when full weak-link mode is desired.

### `sources/multimedia/pipewire/pipewire-jack/jack/weakmacros.h`
- **Purpose:** Default weak-link macro definitions used across JACK headers.
- **Important symbols/config:** `JACK_WEAK_EXPORT`, `JACK_OPTIONAL_WEAK_EXPORT`, `JACK_OPTIONAL_WEAK_DEPRECATED_EXPORT`, Windows special-casing.
- **Dependencies:** GCC-style attributes, `_WIN32` guards.
- **Integration role:** ABI/linkage policy layer that keeps newer APIs optional at runtime.
- **Risks:** Inconsistent behavior across compilers can break assumed optionality; on Windows weak export is intentionally neutral in places.
- **Study notes:** Read alongside `weakjack.h` to understand default vs opt-in weak-linking behavior.

