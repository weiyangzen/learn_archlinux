# Research: sources/multimedia/pipewire/src/modules/module-combine-stream.c

Source group: `group-025620-38e044b4e778`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/src/modules/flatpak-utils.h`
- **Purpose:** Inline helpers to detect whether a client PID runs in Flatpak and optionally extract `.flatpak-info` metadata (`app_id`, `instance_id`, `devices`).
- **Important symbols/config:** `pw_check_flatpak_parse_metadata()`, `pw_check_flatpak()`, compile gates `__linux__`, `HAVE_GLIB2`; returns `1` (Flatpak-like), `0` (host/not sandboxed), or negative errno on hard failure.
- **Dependencies:** `/proc/<pid>/root`, `openat`, `fstat`, `mmap`; GLib `GKeyFile` parser when enabled; PipeWire/SPA logging and cleanup helpers.
- **Integration role:** Consumed by `module-access.c` to set security/access properties (`pipewire.sec.flatpak`, portal app/instance IDs).
- **Risks:** Error paths are intentionally conservative (some parse/stat failures still treated as sandboxed); behavior changes if GLib is unavailable (`-ENOTSUP` parse path); trusts `.flatpak-info` size for mmap.
- **Study notes:** Track exact return semantics carefully; caller logic depends on nonzero meaning “treat as Flatpak”.

## FILE: `sources/multimedia/pipewire/src/modules/meson.build`
- **Purpose:** Central build manifest for PipeWire modules in `src/modules`, with optional-feature gating and install metadata.
- **Important symbols/config:** `module_sources`; many `shared_library(...)` targets; feature toggles (`flatpak_support`, `avahi_dep.found()`, `dbus_dep.found()`, `roc`, `avb`, etc.); `summary(...)` reports; shared RTP common static lib reuse.
- **Dependencies:** Core deps (`pipewire_dep`, `spa_dep`, `mathlib`, `dl_lib`, `rt_lib`) plus optional deps (GLib, D-Bus, Avahi, Opus custom mode, FFADO, OpenSSL, ROC, X11, Snap/AppArmor, GSettings).
- **Integration role:** Defines which module binaries exist on a build and which optional protocol/features are compiled in.
- **Risks:** Large copy/paste surface (variable reuse/overwrites, duplicated source entries, subtle optional-branch interactions); optional feature matrix can hide regressions.
- **Study notes:** For behavior debugging, first confirm whether the module was built/installed by checking the matching `build_module_*` condition path.

## FILE: `sources/multimedia/pipewire/src/modules/module-access.c`
- **Purpose:** Access-control gate run once per client connection; assigns `PW_KEY_ACCESS` and optionally grants unrestricted permissions.
- **Important symbols/config:** `context_check_access`; `access.socket`, `access.legacy`; constants `ACCESS_UNRESTRICTED`, `ACCESS_FLATPAK`, `ACCESS_DEFAULT`; `parse_socket_args()` JSON object parsing.
- **Dependencies:** PipeWire impl client/context/module APIs; `flatpak-utils.h`; SPA JSON and string helpers.
- **Integration role:** Early policy hook between client connect and session-manager permission model; sets properties consumed by policy/session components.
- **Risks:** Legacy mode logic is deprecated but still default in some paths; Flatpak detection treats any nonzero result as sandboxed (includes some failures); deprecated args still alter behavior.
- **Study notes:** Understand modern socket-based mode vs legacy mode before changing policy defaults.

## FILE: `sources/multimedia/pipewire/src/modules/module-adapter.c`
- **Purpose:** Exposes `adapter` factory that wraps a follower SPA node into a PipeWire adapter node.
- **Important symbols/config:** Factory implementation `create_object`; `adapt.follower.node` / `adapt.follower.spa-node`; `PW_KEY_OBJECT_LINGER`, `PW_KEY_OBJECT_REGISTER`; rule action `update-props`.
- **Dependencies:** PipeWire factory/node/resource APIs; SPA node handle loading (`pw_context_load_spa_handle`); adapter helpers in `module-adapter/adapter.h`.
- **Integration role:** Generic adapter creation path used by other modules/components that need wrapped nodes.
- **Risks:** Lifecycle complexity (resource-bound destroy vs linger); pointer-based follower properties are sensitive/misuse-prone; rule-driven property mutation can be hard to trace.
- **Study notes:** Follow `node_initialized()` binding path and cleanup callbacks (`destroy`, `free`) together; ownership is split across adapter/follower/handle/resource.

## FILE: `sources/multimedia/pipewire/src/modules/module-avb.c`
- **Purpose:** Thin module wrapper that instantiates AVB subsystem object.
- **Important symbols/config:** `pw_avb_new(context, props, 0)`; minimal module args handling (`args` string -> properties).
- **Dependencies:** `module-avb/avb.h`, PipeWire module/context APIs.
- **Integration role:** Entry point to AVB networking support when built/enabled from Meson option path.
- **Risks:** Minimal validation and sparse control flow mean most failure/behavior detail is delegated to `pw_avb_*` implementation.
- **Study notes:** Real AVB behavior lives in `module-avb/*`; this file is mostly module lifecycle glue.

## FILE: `sources/multimedia/pipewire/src/modules/module-client-device.c`
- **Purpose:** Enables client export/control of remote devices via `client-device` factory and SPA device export type.
- **Important symbols/config:** Factory `create_object`; export registration `export_spadevice` with `pw_core_spa_device_export`; protocol extension init `pw_protocol_native_ext_client_device_init`.
- **Dependencies:** PipeWire factory/resource/client APIs; `module-client-device/client-device.h`.
- **Integration role:** Bridge between client-side `SPA_TYPE_INTERFACE_Device` and server-side impl device/resource.
- **Risks:** Duplicate export-type registration if module loaded multiple times; resource/property allocation failures rely on detailed error propagation paths.
- **Study notes:** Compare with `module-client-node.c` for the same pattern applied to nodes.

## FILE: `sources/multimedia/pipewire/src/modules/module-client-node.c`
- **Purpose:** Enables client export/control of remote processing nodes via `client-node` factory.
- **Important symbols/config:** Registers two export types (`PW_TYPE_INTERFACE_Node`, `SPA_TYPE_INTERFACE_Node`); `create_object` uses `pw_impl_client_node_new(...)`; version `0` explicitly rejected (`ENOTSUP`).
- **Dependencies:** PipeWire impl APIs and client-node protocol extension init.
- **Integration role:** Core interoperability path for client-created nodes (used by higher-level APIs and compatibility layers).
- **Risks:** Double-loading can conflict on export-type registration; error handling must keep export link removal balanced on partial init failure.
- **Study notes:** Track cleanup order in `error_remove` and module destroy to avoid stale export registration assumptions.

## FILE: `sources/multimedia/pipewire/src/modules/module-combine-stream.c`
- **Purpose:** Builds virtual combined sink/source/capture/playback/monitor streams; supports rule-based target selection and on-demand stream creation.
- **Important symbols/config:** `combine.mode`, `combine.latency-compensate`, `combine.on-demand-streams`, `combine.props`, `stream.props`, `stream.rules`; stream structs with remap/delay/ringbuffers; metadata key prefix `combine.on-demand-stream.*`.
- **Dependencies:** PipeWire core/registry/metadata/stream APIs; SPA audio format/latency/tag helpers; ringbuffer utilities.
- **Integration role:** Dynamic aggregation layer that creates a virtual node and attaches/removes child streams based on registry matches or metadata updates.
- **Risks:** High complexity in dual-loop timing (main/data loops), delay compensation, and remap logic; race-sensitive stream lifecycle; latency behavior depends on runtime stream timing quality.
- **Study notes:** Start with mode-specific processing functions (`combine_input_process` vs `combine_output_process`) and then latency/update paths.

## FILE: `sources/multimedia/pipewire/src/modules/module-echo-cancel.c`
- **Purpose:** Implements echo-cancel pipeline with four streams (capture/source/sink/playback) and pluggable SPA AEC backend.
- **Important symbols/config:** `library.name`, `aec.args`, `monitor.mode`, `buffer.max_size`, `buffer.play_delay`; AEC init path (`spa_audio_aec_init`/`init2`), ringbuffers for rec/play/out, runtime props (`debug.aec.wav-path`).
- **Dependencies:** PipeWire streams/core; SPA audio AEC interface + plugin loader; optional wav debug writer.
- **Integration role:** Virtual source/sink module for conferencing use-cases; syncs capture and sink cycles, runs AEC, exposes cleaned source output.
- **Risks:** Real-time buffer/cycle synchronization is intricate; mis-sized delay/buffer settings can degrade quality; VLA work buffers scale with AEC blocksize and channel count; plugin ABI/version mismatch handling is critical.
- **Study notes:** Understand `process()` dataflow and state transitions (`capture_state_changed`/`sink_state_changed`) before modifying DSP or latency behavior.

## FILE: `sources/multimedia/pipewire/src/modules/module-example-filter.c`
- **Purpose:** Reference filter module showing bidirectional capture/playback stream wiring.
- **Important symbols/config:** `capture.props`, `playback.props`; trigger model (`capture_process` triggers playback); latency propagation via `SPA_PARAM_Latency`.
- **Dependencies:** PipeWire stream/core APIs; SPA format and latency helpers.
- **Integration role:** Template/example for custom filter development rather than production feature module.
- **Risks:** Pass-through behavior is simplistic; minimal guards around format/processing assumptions.
- **Study notes:** Good minimal example of stream lifecycle callbacks and property inheritance patterns.

## FILE: `sources/multimedia/pipewire/src/modules/module-example-sink.c`
- **Purpose:** Reference virtual sink module consuming input stream buffers.
- **Important symbols/config:** `stream.props`, default audio format/rate/channels/position, `calc_frame_size()`, `playback_stream_process()`.
- **Dependencies:** PipeWire stream/core; SPA audio format parsing/building.
- **Integration role:** Demonstration skeleton for sink implementation and module option plumbing.
- **Risks:** Process callback only logs received buffers (not real sink I/O); excessive logging in RT path if used as-is.
- **Study notes:** Useful for understanding format negotiation + buffer dequeue/queue loop for sink direction.

## FILE: `sources/multimedia/pipewire/src/modules/module-example-source.c`
- **Purpose:** Reference virtual source module producing output stream buffers.
- **Important symbols/config:** `stream.props`, format defaults, `calc_frame_size()`, `capture_stream_process()` fill path.
- **Dependencies:** PipeWire stream/core; SPA audio format helpers.
- **Integration role:** Demonstration skeleton for source-side buffer production and module lifecycle.
- **Risks:** Placeholder processing only logs/fills metadata; no real signal generation; RT logging overhead if unchanged.
- **Study notes:** Pair with example-sink to compare output vs input stream setup and buffer semantics.

## FILE: `sources/multimedia/pipewire/src/modules/module-fallback-sink.c`
- **Purpose:** Dynamically creates/removes a dummy fallback sink when no non-fallback sinks are present (PulseAudio compatibility behavior).
- **Important symbols/config:** `sink.name`, `sink.description`; bitmap tracking (`sink_ids`, `fallback_sink_ids`); sync-based debounce (`schedule_check`, `check_seq`, `core_done`).
- **Dependencies:** PipeWire core/registry/proxy APIs; adapter factory creation (`support.null-audio-sink` via `pw_core_create_object`).
- **Integration role:** Runtime availability safety net so audio clients still see an output sink when hardware/real sinks disappear.
- **Risks:** Depends on media.class classification from registry props; race/flap sensitivity during rapid node churn; fallback identification relies on bound props bookkeeping.
- **Study notes:** Follow event order: registry changes -> scheduled core sync -> `check_sinks()` decision -> create/destroy fallback proxy.

