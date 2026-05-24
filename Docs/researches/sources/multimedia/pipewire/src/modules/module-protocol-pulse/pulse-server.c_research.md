# Research: sources/multimedia/pipewire/src/modules/module-protocol-pulse/pulse-server.c

Source group: `group-025639-9f161276cd8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/pulse-server.c`
- **Purpose:** Core PulseAudio-protocol server logic on top of PipeWire: command handlers, stream lifecycle, metadata/default device handling, info/list replies, sample cache, module load/unload, and protocol event bridging.
- **Important symbols/config:** large `commands[COMMAND_MAX]` dispatch table; protocol/version gates (`client->version >= ...`); defaults (`DEFAULT_*` macros, `load_defaults()`); buffer/latency shaping (`fix_*_buffer_attr`, `set_*_buffer_attr`); temporary move and latency-offset side data (`temporary_move_data`, `latency_offset_data`).
- **Dependencies:** deep coupling to `client`, `stream`, `server`, `module`, `manager`, `message`, `reply`, `sample`, `volume`, SPA POD/JSON/ringbuffer helpers, PipeWire core/metadata APIs.
- **Integration role:** translation layer between libpulse wire commands and PipeWire graph/object model, including policy-like behavior for compatibility quirks and event semantics.
- **Risks:** very large stateful surface; many async paths (manager sync, stream state changes, module loading callbacks); protocol-version branching can drift; ringbuffer/latency arithmetic sensitive to overflow/rounding; temporary move claim/timeout logic can expose transient mismatch behavior.
- **Study notes:** start with `commands[]` → `do_*` handlers, then stream process path (`stream_process`/`do_process_done`), then manager event callbacks (`manager_added/updated/metadata`) and metadata/default-device handling.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/pulse-server.h`
- **Purpose:** Public entry points for creating/destroying the Pulse protocol server object.
- **Important symbols/config:** `PW_PROTOCOL_PULSE_DEFAULT_*` constants; `pw_protocol_pulse_new/get_user_data/destroy`.
- **Dependencies:** `pw_context`, `pw_properties`, SPA hook/defs.
- **Integration role:** module boundary API consumed by module bootstrap code.
- **Risks:** minimal; mostly ABI surface.
- **Study notes:** pair with `pw_protocol_pulse_new()` implementation in `pulse-server.c`.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/quirks.c`
- **Purpose:** Applies per-client compatibility overrides from `pulse.rules`.
- **Important symbols/config:** `parse_quirks()` string→bitmask; `apply_match()` actions: `update-props`, `quirks`; `client_update_quirks()`.
- **Dependencies:** PipeWire config rule matcher, JSON parser, client properties.
- **Integration role:** injects behavior flags used by command handlers (block volume/stream creation, force format behavior).
- **Risks:** unknown quirk strings silently ignored (map returns `0`); replacing `client->quirks` each match may surprise if rules expected additive behavior.
- **Study notes:** inspect `pulse.rules` configs to see real policy behavior.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/quirks.h`
- **Purpose:** Quirk flag definitions and updater declaration.
- **Important symbols/config:** `QUIRK_*` bit flags used throughout `pulse-server.c`.
- **Dependencies:** `client.h`.
- **Integration role:** shared contract between rule application and command behavior.
- **Risks:** bit allocation collisions if extended carelessly.
- **Study notes:** track all `client->quirks & ...` checks in handlers.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/remap.c`
- **Purpose:** Static key/value remap tables between PipeWire properties and PulseAudio-style properties/roles.
- **Important symbols/config:** `media_role_map`, `props_key_map`.
- **Dependencies:** `pipewire/keys.h`, local `str_map`.
- **Integration role:** normalization layer for property interoperability.
- **Risks:** duplicate semantic mapping (`"Movie"` appears twice) can create ambiguity depending on lookup direction.
- **Study notes:** verify call sites of `str_map_find()` for pw→pa vs pa→pw direction.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/remap.h`
- **Purpose:** `str_map` type and lookup helper.
- **Important symbols/config:** `str_map_find(map, pw, pa)`; supports nested `child` maps.
- **Dependencies:** SPA string helpers.
- **Integration role:** utility used by metadata/property translation code.
- **Risks:** linear scan; relies on NULL-terminated tables.
- **Study notes:** safe/simple; check for call-site expectations around precedence.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/reply.c`
- **Purpose:** Builds standard protocol replies and error packets.
- **Important symbols/config:** `reply_new()`, `reply_error()`, errno→protocol error conversion via `res_to_err`.
- **Dependencies:** message allocator/encoder, command metadata names, logging.
- **Integration role:** uniform response path used by server command execution.
- **Risks:** error logging level policy may hide high-frequency issues as info.
- **Study notes:** combine with `handle_packet()` flow in `server.c`.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/reply.h`
- **Purpose:** Reply API + inline ACK helper.
- **Important symbols/config:** `reply_simple_ack()`.
- **Dependencies:** `client.h`, message struct forward decl.
- **Integration role:** lightweight helper used across handlers.
- **Risks:** ACK alloc failure path depends on deeper queue allocator behavior.
- **Study notes:** trivial interface.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/sample-play.c`
- **Purpose:** Plays cached sample buffers through a temporary PipeWire stream.
- **Important symbols/config:** stream event callbacks; start timeout (`STREAM_CREATE_TIMEOUT`); emits `ready`/`done` via hook list.
- **Dependencies:** `sample`, `format`, PipeWire stream API, timer queue.
- **Integration role:** backend for Pulse “play sample” command path.
- **Risks:** timeout and state transitions can race with destruction; relies on stream destroy callback to drop sample ref.
- **Study notes:** follow ownership: `sample_ref` on create, `sample_unref` in destroy callback.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/sample-play.h`
- **Purpose:** API/data model for one-shot sample playback helper.
- **Important symbols/config:** `sample_play_events`, `sample_play` struct fields (`timer`, `offset`, `stride`).
- **Dependencies:** PipeWire core types and SPA hooks/lists.
- **Integration role:** evented helper object consumed by pending-sample logic.
- **Risks:** consumer must respect lifecycle and callbacks.
- **Study notes:** inspect listeners in caller module for completion semantics.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/sample.c`
- **Purpose:** Frees cached sample objects and updates cache accounting.
- **Important symbols/config:** `sample_free()`.
- **Dependencies:** impl stats/map, properties.
- **Integration role:** terminal destructor used by refcounting wrapper.
- **Risks:** assumes `sample->impl` and counters remain valid during teardown ordering.
- **Study notes:** verify map/index invariants with `do_finish_upload_stream`.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/sample.h`
- **Purpose:** Sample object definition + refcount helpers.
- **Important symbols/config:** `struct sample`; `sample_ref/unref`.
- **Dependencies:** audio format types.
- **Integration role:** shared cache/playback data contract.
- **Risks:** non-atomic refcount (single-thread/event-loop assumptions).
- **Study notes:** track cross-module ownership transitions carefully.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/server.c`
- **Purpose:** Socket server runtime: parse addresses, create/listen sockets, accept clients, read/decode frames, dispatch commands/memblocks.
- **Important symbols/config:** `handle_packet`, `handle_memblock`, `do_read`, `on_client_data`, `on_connect`; address parsing (`tcp:`/`unix:`), limits (`LISTEN_BACKLOG`, frame size checks), socket activation for Unix sockets.
- **Dependencies:** network syscalls, PipeWire loop, client/message/stream/reply helpers, sandbox helpers (Flatpak/Snap).
- **Integration role:** transport/front-door for Pulse protocol server.
- **Risks:** network parsing/IO error handling is security-sensitive; stale socket handling and chmod 0777 on unix socket are policy-sensitive; backpressure and EMFILE handling can starve accepts.
- **Study notes:** start with frame model (`desc` header + payload) and memblock seek semantics.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/server.h`
- **Purpose:** Server struct and lifecycle declarations.
- **Important symbols/config:** `struct server` fields (`clients`, limits, `activated` flag); `servers_create_and_start`, `server_free`.
- **Dependencies:** socket types, SPA list/hook.
- **Integration role:** shared type between accept loop and higher-level impl.
- **Risks:** mutable counters/flags need consistent update in client attach/detach paths.
- **Study notes:** match with `client` module for `n_clients/wait_clients` behavior.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/snap-policy.c`
- **Purpose:** Determines Snap sandbox audio permissions from AppArmor and snapd interfaces.
- **Important symbols/config:** `pw_snap_get_audio_permissions`; checks `pulseaudio`, `audio-playback`, `audio-record`; special handling when pipewire-pulse itself runs inside snap.
- **Dependencies:** `snapd-glib`, `glib`, AppArmor APIs, client fd peer context.
- **Integration role:** used at client connect to set access-related properties.
- **Risks:** dependency/runtime availability, nuanced fallback paths (kernel mediation missing => broad access), policy correctness/security impact.
- **Study notes:** review all early-return branches; they encode trust defaults.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/snap-policy.h`
- **Purpose:** Snap permission bitmask enum and property keys.
- **Important symbols/config:** `PW_SANDBOX_ACCESS_*`, `PW_KEY_SNAP_*`.
- **Dependencies:** client declaration in function signature.
- **Integration role:** shared interface for connect-time policy enrichment.
- **Risks:** enum semantics must match callers’ interpretation.
- **Study notes:** map flags to property writes in `server.c`.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/stream.c`
- **Purpose:** Stream object lifecycle and protocol-side signaling (request/underflow/overflow/moved/suspended/etc.), buffer bookkeeping, pause/cork/flush behavior.
- **Important symbols/config:** `stream_new/free/created`, `stream_pop_missing`, `stream_send_*`, `stream_update_minreq`, `stream_update_tag_param`, create timeout.
- **Dependencies:** PipeWire stream/work-loop APIs, ringbuffer, message queue, defs/properties.
- **Integration role:** reusable stream state machine used by pulse command handlers and real-time process callbacks.
- **Risks:** ringbuffer index math and requested/missing accounting are subtle; async destruction/work-queue ordering sensitive; dynamic minreq/tlength updates can affect latency unexpectedly.
- **Study notes:** trace `requested`, `read_index`, `write_index`, and prebuf state transitions.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/stream.h`
- **Purpose:** Stream data model and API.
- **Important symbols/config:** `buffer_attr`, `stream_type`, large `struct stream` state flags/counters.
- **Dependencies:** PipeWire stream types, format/volume structs.
- **Integration role:** central per-stream shared contract.
- **Risks:** many bitfields/state fields increase invalid-state risk without strict sequencing.
- **Study notes:** keep a field map grouped by lifecycle, IO counters, and user-visible status.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/utils.c`
- **Purpose:** Environment/runtime helpers: runtime dir, Flatpak detection, peer PID, server naming, pid file, startup notification fd.
- **Important symbols/config:** `get_runtime_dir`, `check_flatpak`, `get_client_pid`, `get_server_name`, `create_pid_file`, `notify_startup`.
- **Dependencies:** env vars (`PULSE_RUNTIME_PATH`, `XDG_RUNTIME_DIR`, `PIPEWIRE_REMOTE`, `PIPEWIRE_PULSE_NOTIFICATION_FD`), `/proc`, filesystem/syscalls.
- **Integration role:** support utilities used during startup and client admission.
- **Risks:** environment/path trust and failure behavior affect startup robustness; container edge cases (FUSE/toolbox) handled heuristically.
- **Study notes:** inspect callers for how negative returns are tolerated vs fatal.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/utils.h`
- **Purpose:** Utility function declarations.
- **Important symbols/config:** helper APIs above.
- **Dependencies:** `pid_t`, forward declarations.
- **Integration role:** shared helper header.
- **Risks:** none beyond caller misuse.
- **Study notes:** straightforward.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/volume.c`
- **Purpose:** Compare and parse volume/mute related SPA params into internal `volume_info`.
- **Important symbols/config:** `volume_compare`, `volume_parse_param`; monitor-specific property handling (`SPA_PROP_monitor*`).
- **Dependencies:** SPA pod iteration and audio/props enums.
- **Integration role:** normalizes device/stream volume state used in info replies and control ops.
- **Risks:** float exact-compare in `volume_compare` can be brittle; missing props leave defaults and may mask partial availability.
- **Study notes:** validate monitor vs non-monitor branching and hardware flag updates.

## `sources/multimedia/pipewire/src/modules/module-protocol-pulse/volume.h`
- **Purpose:** Volume structs, defaults, validation helpers, parser/compare declarations.
- **Important symbols/config:** `struct volume`, `struct volume_info`, `VOLUME_HW_*` flags, `volume_valid`, `volume_make`.
- **Dependencies:** format/channel map types.
- **Integration role:** shared representation for volume across command paths.
- **Risks:** channel count bounds are only lightly validated at use sites.
- **Study notes:** connect with `get_device_info` producers and set-volume handlers for end-to-end behavior.

