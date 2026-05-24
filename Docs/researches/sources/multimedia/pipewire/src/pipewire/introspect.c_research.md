# Research: sources/multimedia/pipewire/src/pipewire/introspect.c

Source group: `group-025654-6dee5fc7a824`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/pipewire/impl-node.c`
- **Purpose:** Core server-side implementation of `pw_impl_node`: node lifecycle, graph scheduling, driver/follower behavior, state transitions, params, and client resource binding.
- **Important symbols/config:** `struct impl`, `pw_impl_node_set_state`, `process_node`, `node_ready`, `check_properties`, `pw_impl_node_register/destroy`, `DEFAULT_SYNC_TIMEOUT`, `MAX_COMMAND`, `global_keys`.
- **Dependencies:** Heavy use of SPA (`spa_node`, loop/system/eventfd, pod/params, atomics), plus PipeWire internals (`pw_impl_port`, `pw_impl_link`, `pw_global`, `pw_work_queue`, context graph recalc).
- **Integration role:** Central glue between control-plane objects (globals/resources/properties) and real-time data-plane execution (activation state, trigger propagation, transport sync, xrun handling).
- **Risks:** Complex concurrency/atomic state machine; subtle async/sync command ordering; property-driven behavior can alter scheduling topology; many lifecycle paths (remote/exported/driver) increase regression surface.
- **Study notes:** Trace `check_properties` → graph recalc triggers; trace `pw_impl_node_set_state` + work queue completion; understand driver handoff (`pw_impl_node_set_driver`) and `pending_request_process` path.

### `sources/multimedia/pipewire/src/pipewire/impl-node.h`
- **Purpose:** Public internal API contract for node implementation objects and event hooks.
- **Important symbols/config:** `struct pw_impl_node_events`, `struct pw_impl_node_rt_events`, creation/register/state/param/port APIs.
- **Dependencies:** Includes SPA node/event types and `pipewire/impl.h`.
- **Integration role:** Defines how modules/links/ports and policy code observe and control node behavior.
- **Risks:** Event versioning (`PW_VERSION_IMPL_NODE_EVENTS`) and callback compatibility are ABI-sensitive.
- **Study notes:** Map each callback to emit sites in `impl-node.c` before changing event semantics.

### `sources/multimedia/pipewire/src/pipewire/impl-port.c`
- **Purpose:** Server-side implementation of `pw_impl_port`: port lifecycle, param propagation, mixing/tee behavior, buffer negotiation, latency/tag/capability aggregation.
- **Important symbols/config:** `struct impl`, `pw_impl_port_add/destroy/set_param/use_buffers`, `setup_mixer`, `schedule_mix_node`, `schedule_tee_node(_reliable)`, `check_properties`, `emit_params`.
- **Dependencies:** SPA param/audio/tag/peer helpers, SPA node methods, PipeWire link/node/control/global/resource internals.
- **Integration role:** Bridges node ports to links and mixer nodes; drives negotiation and runtime IO fan-in/fan-out.
- **Risks:** Format/buffer renegotiation paths are stateful and error-prone; control vs data ports diverge; async buffer cycles and reliable tee mode can hide subtle timing bugs.
- **Study notes:** Follow `SPA_PARAM_Format` flow (`pw_impl_port_set_param` → mixer setup → `use_buffers`); inspect latency/tag/capability recompute functions for graph-wide effects.

### `sources/multimedia/pipewire/src/pipewire/impl-port.h`
- **Purpose:** Internal API and event contract for implementation ports.
- **Important symbols/config:** `enum pw_impl_port_state`, `struct pw_impl_port_events` (version 4), constructors/getters/add/listener functions.
- **Dependencies:** Pulls in `pipewire/impl.h` and SPA hook primitives.
- **Integration role:** Shared interface for node/link negotiation and observers of port state/info.
- **Risks:** Event/version drift and state machine assumptions across modules.
- **Study notes:** Keep `state_changed`, `param_changed`, `latency/tag/capability_changed` semantics aligned with `impl-port.c` emit points.

### `sources/multimedia/pipewire/src/pipewire/impl.h`
- **Purpose:** Umbrella internal header re-exporting major implementation-layer types/APIs.
- **Important symbols/config:** Includes impl-core/client/device/factory/link/metadata/module/node/port/work-queue.
- **Dependencies:** `pipewire/pipewire.h` and multiple impl headers.
- **Integration role:** Convenience include for internal components needing cross-object APIs.
- **Risks:** Broad include surface can increase coupling/compile dependencies.
- **Study notes:** Use targeted headers in new code when possible to reduce transitive dependency cost.

### `sources/multimedia/pipewire/src/pipewire/introspect.c`
- **Purpose:** String helpers for enum states and merge/update/free utilities for exported info structs (`core/node/port/factory/module/device/client/link`).
- **Important symbols/config:** `pw_*_state_as_string`, `pw_*_info_merge`, `pw_*_info_update`, `pw_*_info_free`, internal dict copy/destroy helpers.
- **Dependencies:** SPA POD/dict primitives; PipeWire public info structs.
- **Integration role:** Canonical client-side/state-sync utility layer for incremental info updates.
- **Risks:** Ownership and deep-copy correctness; realloc failure paths zero/clear param arrays; `user` field semantics in `spa_param_info` are subtle.
- **Study notes:** Compare `reset=true/false` behavior in merge helpers when debugging stale change masks.

### `sources/multimedia/pipewire/src/pipewire/keys.h`
- **Purpose:** Canonical property-key registry (`PW_KEY_*`) for PipeWire object metadata/configuration.
- **Important symbols/config:** Security keys (`pipewire.sec.*`), node/port/link scheduling keys (`node.*`, `port.*`, `link.*`), media/app/device/module keys.
- **Dependencies:** Public utility/header layer only.
- **Integration role:** Shared schema across daemon, clients, modules, and policy/session managers.
- **Risks:** Key misuse can change scheduling/security behavior (e.g., driver/passive/sync/transport keys); many keys are interpreted dynamically in node/port code.
- **Study notes:** Cross-reference with `check_properties` in impl-node/impl-port for keys with runtime side effects.

### `sources/multimedia/pipewire/src/pipewire/link.h`
- **Purpose:** Public interface for link objects, states, info struct, and listener method table.
- **Important symbols/config:** `enum pw_link_state`, `struct pw_link_info`, `PW_VERSION_LINK`, `PW_LINK_PERM_MASK`, `pw_link_add_listener`.
- **Dependencies:** SPA defs/hooks and PipeWire proxy interface layer.
- **Integration role:** Contract used by clients and internals to observe negotiated link state/format/properties.
- **Risks:** ABI/version compatibility of info struct and methods.
- **Study notes:** Link state strings come from `introspect.c`; behavior/state transitions are implemented in impl-link code (not in this file).

### `sources/multimedia/pipewire/src/pipewire/log.c`
- **Purpose:** Logging backend glue: global logger, topic registry, per-topic pattern levels, and logging dispatch helpers.
- **Important symbols/config:** `pw_log_level`, `PW_LOG_TOPIC(...)` declarations, `pw_log_topic_register/unregister`, `pw_log_set_level_string`, `parse_log_string`.
- **Dependencies:** SPA log implementation and debug helpers, pthread mutex, fnmatch.
- **Integration role:** Centralized logging policy for all PipeWire components, including dynamic topic-based verbosity.
- **Risks:** Global mutable state + concurrency around topic/pattern lists; pattern parsing accepts mixed level formats and may silently ignore bad tokens.
- **Study notes:** Understand precedence: explicit topic pattern level overrides global level; inspect `parse_log_level` for accepted symbolic letters.

### `sources/multimedia/pipewire/src/pipewire/log.h`
- **Purpose:** Logging API and macros for topics, levels, and fast-path trace behavior.
- **Important symbols/config:** `PW_LOG_TOPIC_*` macros, `pw_log_topic_enabled`, `pw_log_*` convenience macros, `pw_log_trace_fp`.
- **Dependencies:** SPA log interfaces and compiler format attributes.
- **Integration role:** Compile-time and runtime logging ergonomics used across the codebase.
- **Risks:** Macro-heavy API can obscure runtime cost; topic registration/unregistration must match object/plugin lifetime.
- **Study notes:** `PW_LOG_TOPIC_STATIC` auto-registers via constructor/destructor; use cautiously in unloadable modules.

### `sources/multimedia/pipewire/src/pipewire/loop.c`
- **Purpose:** Concrete `pw_loop` constructor/destructor around SPA system + loop handles.
- **Important symbols/config:** `pw_loop_new`, `pw_loop_destroy`, `pw_loop_set_name`, internal `struct impl`.
- **Dependencies:** SPA support interfaces (`System`, `Loop`, `LoopControl`, `LoopUtils`) loaded via SPA handles.
- **Integration role:** Foundation event loop wrapper consumed by main loop and data-loop users.
- **Risks:** Handle/interface acquisition failures and partial cleanup paths; requires loop implementation with `iterate`.
- **Study notes:** Properties may select alternate system/loop libraries via `PW_KEY_LIBRARY_NAME_SYSTEM/LOOP`.

### `sources/multimedia/pipewire/src/pipewire/loop.h`
- **Purpose:** Public wrapper type and inline forwarding helpers for loop/system/control/utils operations.
- **Important symbols/config:** `struct pw_loop`, inline wrappers (`pw_loop_invoke`, `pw_loop_locked`, timers/io/event helpers, lock/wait/signal APIs).
- **Dependencies:** SPA loop APIs.
- **Integration role:** Thin compatibility layer used throughout PipeWire instead of direct SPA calls.
- **Risks:** Misuse of lock/invoke variants can cause threading bugs; inline wrappers hide underlying blocking semantics.
- **Study notes:** Distinguish `pw_loop_invoke` (optional blocking) vs `pw_loop_locked` (execute under loop lock).

### `sources/multimedia/pipewire/src/pipewire/main-loop.c`
- **Purpose:** High-level run/quit lifecycle around `pw_loop` for a process main event loop.
- **Important symbols/config:** `pw_main_loop_new/destroy/run/quit`, `do_stop`, `loop_new`.
- **Dependencies:** `pw_loop` APIs and logging.
- **Integration role:** Common entry point for applications/daemons that need blocking loop execution.
- **Risks:** `run` loop only exits on quit/error; callers must handle signal/quit orchestration.
- **Study notes:** `pw_main_loop_quit` uses `pw_loop_invoke` to stop safely from other threads/contexts.

### `sources/multimedia/pipewire/src/pipewire/main-loop.h`
- **Purpose:** Public API for main-loop object creation, listener registration, execution, and shutdown.
- **Important symbols/config:** `struct pw_main_loop_events`, `pw_main_loop_run`, `pw_main_loop_quit`.
- **Dependencies:** Depends on `pipewire/loop.h`.
- **Integration role:** Minimal interface layer for app-facing event loop usage.
- **Risks:** API is intentionally small; misuse typically comes from threading assumptions outside this header.
- **Study notes:** `run` returns `0` on normal stop; negative on failures.

### `sources/multimedia/pipewire/src/pipewire/map.h`
- **Purpose:** Inline sparse ID→pointer map with freelist reuse, built atop `pw_array`.
- **Important symbols/config:** `struct pw_map`, `PW_MAP_INIT`, `pw_map_insert_new`, `pw_map_insert_at`, `pw_map_remove`, `pw_map_lookup`, freelist bit-encoding (`next` LSB).
- **Dependencies:** `pipewire/array.h`, SPA defs/macros.
- **Integration role:** Core utility used by node/port/link internals for stable object ID indexing.
- **Risks:** Caller must treat removed IDs as invalid; `insert_at` behavior differs for free vs existing slots; map size != active item count.
- **Study notes:** Understand freelist encoding (`(id<<1)|1`) to reason about debug output and corruption checks.

