# Research: sources/multimedia/pipewire/doc/dox/internals/session-manager.dox

Source group: `group-025525-2ef106bc17c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/doc/dox/internals/access.dox`
- **Purpose:** Defines PipeWire per-client object permissions (`R/W/X/M`) and the control flow for initial client suspension/resume.
- **Important symbols/config:** `PW_KEY_ACCESS`, `PW_KEY_MEDIA_CATEGORY="Manager"`, `check_access` context event, core-object `R` as gate to message processing.
- **Dependencies:** Access module (`page_module_access`), session manager (`page_session_manager`), optional permission store / user consent logic.
- **Integration role:** Core security handshake: daemon emits access check, module labels client, session manager assigns graph/object permissions and resumes client.
- **Risks:** Mis-set core `R` can deadlock clients; over-granting manager rights breaks sandbox expectations; missing `M` controls allows metadata-based rerouting.
- **Study notes:** Permissioning is dynamic at runtime; suspension is a first-class state, not just connect-time filtering.

## `sources/multimedia/pipewire/doc/dox/internals/audio.dox`
- **Purpose:** Explains audio device representation, conversion strategy, and policy responsibilities.
- **Important symbols/config:** SPA `Device`/`Node`, adapter node, `PortConfig`, passthrough mode, `PW_KEY_PRIORITY_SESSION`, `PW_KEY_PRIORITY_DRIVER`.
- **Dependencies:** ALSA udev enumerator (`SPA_NAME_API_ALSA_ENUM_UDEV`), DBus reservation, session manager policy.
- **Integration role:** Session manager instantiates device nodes and wraps them in adapters to normalize channel/format exposure and handle exclusive/passthrough cases.
- **Risks:** Wrong adapter mode causes unnecessary conversions or broken exclusive access; poor priority assignment destabilizes driver selection.
- **Study notes:** Adapter is central policy boundary between hardware-native format and graph-canonical format.

## `sources/multimedia/pipewire/doc/dox/internals/daemon.dox`
- **Purpose:** Describes daemon architecture, startup config loading, and logging controls.
- **Important symbols/config:** Socket `$XDG_RUNTIME_DIR/pipewire-0`; config lookup and `.conf.d` merge order; sections `context.properties`, `context.spa-libs`, `context.modules`, `context.objects`, `context.exec`; env vars `PIPEWIRE_CONFIG_*`, `PIPEWIRE_DEBUG`, `PIPEWIRE_LOG*`.
- **Dependencies:** `module-protocol-native`, modules/objects launched from config, session manager launched via `context.exec`.
- **Integration role:** Central runtime composition point for modules, factories, and policy-process bootstrap.
- **Risks:** Layered config precedence can silently override values; verbose logging settings can affect RT behavior/perf.
- **Study notes:** Compact JSON-like syntax allows comments and relaxed quoting; arrays append while properties override.

## `sources/multimedia/pipewire/doc/dox/internals/design.dox`
- **Purpose:** High-level design goals and extensibility model.
- **Important symbols/config:** SPA plugin API, native protocol similarity to Wayland, modules vs extensions split.
- **Dependencies:** Protocol-native module, SPA helpers/utilities, dynamically loaded modules/extensions.
- **Integration role:** Frames PipeWire as graph engine + IPC object model with policy and capability extension points.
- **Risks:** Conceptual doc only; implementation details live elsewhere and can diverge.
- **Study notes:** Security/policy is explicitly modular, not hardcoded into media graph mechanics.

## `sources/multimedia/pipewire/doc/dox/internals/dma-buf.dox`
- **Purpose:** Detailed DMA-BUF negotiation/operation guide including modifiers, fallback, explicit sync, and device-ID negotiation.
- **Important symbols/config:** `SPA_DATA_DmaBuf`, `SPA_FORMAT_VIDEO_modifier`, `SPA_POD_PROP_FLAG_DONT_FIXATE`, `SPA_PARAM_Format/Buffers/Meta`, `SPA_META_SyncTimeline`, `PW_CAPABILITY_DEVICE_ID_NEGOTIATION`, `SPA_FORMAT_VIDEO_deviceId`.
- **Dependencies:** Producer/consumer cooperation, graphics API allocator behavior, DRM syncobj capabilities, optional v4l2 special case.
- **Integration role:** Defines negotiation contract used through `pw_stream`/filter hooks (`param_changed`, `add_buffer`, `on_event`) to safely choose DMA-BUF vs SHM.
- **Risks:** Incorrect fixation or plane/block counts breaks import; mmap assumptions are unsafe for many DMA-BUFs; explicit sync fd handling errors can cause stalls/data hazards.
- **Study notes:** This is one of the most implementation-critical internals docs; includes practical fallback choreography and capability versioning.

## `sources/multimedia/pipewire/doc/dox/internals/driver.dox`
- **Purpose:** Driver timing model and clock-domain translation requirements.
- **Important symbols/config:** `spa_io_clock` fields (`nsec`, `rate`, `position`, `duration`, `rate_diff`, `next_nsec`), `SPA_IO_CLOCK_FLAG_DISCONT`, `spa_node_call_ready`.
- **Dependencies:** Data-loop thread scheduling, timer/interrupt source, optional DLL/PID/Kalman-style drift control.
- **Integration role:** Driver starts graph cycles and provides canonical monotonic timestamps even when hardware/internal clocks differ.
- **Risks:** Bad drift compensation or discontinuity handling causes jitter/xruns/timestamp inconsistency; misuse of `position` semantics can break downstream buffer indexing.
- **Study notes:** Distinguishes ideal sample position from actual clock time; that separation is key to stable graph behavior.

## `sources/multimedia/pipewire/doc/dox/internals/index.dox`
- **Purpose:** Table-of-contents hub for internals/components/backends pages.
- **Important symbols/config:** `\subpage` map for design/audio/access/etc.
- **Dependencies:** Doxygen page IDs across internals docs.
- **Integration role:** Navigation entrypoint, no runtime semantics.
- **Risks:** Broken/outdated `\subpage` references degrade discoverability.
- **Study notes:** Useful for dependency reading order when onboarding.

## `sources/multimedia/pipewire/doc/dox/internals/latency.dox`
- **Purpose:** Latency propagation model for ports/nodes, including async-link extra quantum.
- **Important symbols/config:** `Latency` params with direction/min/max, `ProcessLatency`, `SPA_DIRECTION_INPUT/OUTPUT`, async link `link.async=true`.
- **Dependencies:** Link propagation logic, scheduler async semantics, node param updates.
- **Integration role:** Provides graph-wide delay accounting used for alignment and mismatch detection.
- **Risks:** Min/max aggregation across fanout paths can be misunderstood; async-link implicit +1 quantum may surprise node authors.
- **Study notes:** Output latency = upstream aggregate; input latency = downstream aggregate; both update dynamically.

## `sources/multimedia/pipewire/doc/dox/internals/library.dox`
- **Purpose:** Core API/object model reference for PipeWire library and protocol semantics.
- **Important symbols/config:** `pw_loop` variants, `pw_context`, `pw_core`, `pw_registry`, `pw_node/port/link`, helper APIs `pw_stream`/`pw_filter`, async result macros.
- **Dependencies:** Native protocol plugin, server daemon, shared memory transport (`memfd`/DMA-BUF), permission bits.
- **Integration role:** Contract between client/server object lifecycle, state streaming, and plugin-extensible features.
- **Risks:** Asynchronous error/result handling can be mishandled; permission assumptions can fail under portals/session policy.
- **Study notes:** No “query current state” RPC style; clients are expected to cache state from events/registry.

## `sources/multimedia/pipewire/doc/dox/internals/midi.dox`
- **Purpose:** MIDI transport model over generic control ports and current format direction.
- **Important symbols/config:** Media type `"application/control"`, `spa_pod_sequence`, `SPA_CONTROL_Midi`, `SPA_CONTROL_UMP`, SysEx split rules (RFC 6295 style), ALSA seq bridge plugin.
- **Dependencies:** Session manager node creation/routing, JACK compatibility translation rules, ALSA sequencer access `/dev/snd/seq`.
- **Integration role:** Maps MIDI/UMP events into sample-accurate graph scheduling and cross-API interoperability.
- **Risks:** Version-era format preference notes (UMP vs Midi1) can confuse implementers; SysEx fragmentation/reassembly bugs are likely.
- **Study notes:** Explicitly states as-of version preference shifts; treat as historically evolving policy.

## `sources/multimedia/pipewire/doc/dox/internals/objects.dox`
- **Purpose:** Conceptual taxonomy for media graph and session-management graph objects.
- **Important symbols/config:** Node/Port/Link vs Endpoint/EndpointStream/EndpointLink; mapping tables (ALSA/UCM/Pulse/JACK).
- **Dependencies:** Session manager policy model, underlying device APIs.
- **Integration role:** Bridges low-level graph objects with user-visible routing concepts and policy abstractions.
- **Risks:** Marked proposal/fixme areas indicate non-final mappings; implementations may differ.
- **Study notes:** Crucial for understanding why session logic can’t be inferred from media graph alone.

## `sources/multimedia/pipewire/doc/dox/internals/portal.dox`
- **Purpose:** Access-control flow for sandboxed clients via XDG Desktop Portal.
- **Important symbols/config:** Client props `pipewire.access.portal.is_portal`, `.app_id`, `.media_roles`; `PW_KEY_ACCESS="portal"`.
- **Dependencies:** Portal DBus service, portal module (`page_module_portal`), session manager permission assignment, PermissionStore.
- **Integration role:** Two-connection pattern (portal unrestricted + app restricted) enabling sandbox mediation.
- **Risks:** Mis-tagging portal connections can overexpose graph objects; role filtering limited if session policy is weak.
- **Study notes:** Portal pre-sets minimal permissions; session manager is still the policy engine for object visibility.

## `sources/multimedia/pipewire/doc/dox/internals/protocol.dox`
- **Purpose:** Wire-level native protocol specification (headers, object methods/events, footer generation semantics).
- **Important symbols/config:** 16-byte message header fields (`Id/opcode/size/seq/n_fds`), core/registry/client/node/port/client-node interfaces, footer opcodes for registry/client generation.
- **Dependencies:** `module-protocol-native`, SPA POD encoding, fd passing, registry generation tracking server/client.
- **Integration role:** Authoritative IPC contract for client libraries and compatibility layers.
- **Risks:** Incorrect ID reuse handling without generation awareness causes stale-object races (`ESTALE`); complexity of ClientNode transport/buffer choreography is high.
- **Study notes:** Registry generation mechanism is key to safe async object-id reuse; clients should use object serial for stable identity.

## `sources/multimedia/pipewire/doc/dox/internals/pulseaudio.dox`
- **Purpose:** Notes on PulseAudio compatibility mapping across ALSA/session abstractions.
- **Important symbols/config:** Device/card and endpoint/sink-source/profile/port mapping constraints.
- **Dependencies:** Session manager API, ALSA UCM/fallback probing, PulseAudio compatibility layer.
- **Integration role:** Describes translation layer semantics and known model mismatch (PA profile limitations).
- **Risks:** Sparse/high-level doc; “one active profile” mismatch can hide simultaneous-stream concepts.
- **Study notes:** Best read with `objects.dox` and session manager docs to resolve terminology.

## `sources/multimedia/pipewire/doc/dox/internals/running.dox`
- **Purpose:** Rules for when nodes become runnable and how groups are formed.
- **Important symbols/config:** `port.passive` modes (`false/true/follow/follow-suspend`), `node.passive`, `node.group`, `node.link-group`, `node.want-driver`, `node.always-process`, `node.sync-group`, `node.sync`.
- **Dependencies:** Scheduler (`page_scheduling`), link relationships, driver selection policies.
- **Integration role:** Pre-scheduling policy layer deciding active graph subset and group coupling.
- **Risks:** Passive-mode matrix is nontrivial; wrong defaults can either waste CPU or mute expected flows.
- **Study notes:** `follow` vs `follow-suspend` distinction is central for monitor/filter behaviors.

## `sources/multimedia/pipewire/doc/dox/internals/scheduling.dox`
- **Purpose:** Data-thread scheduling algorithm, dependency accounting, driver cycle progression, async/lazy modes.
- **Important symbols/config:** Activation record (`status/pending/required`), eventfd signaling, `node.async`, `link.async`, `spa_io_async_buffers`, `node.supports-lazy`, `node.supports-request`.
- **Dependencies:** Runnable-node selection (`page_running`), driver clock behavior, shared-memory/eventfd transport for remote nodes.
- **Integration role:** Execution engine semantics from trigger to graph completion, including remote and lazy-triggered operation.
- **Risks:** Dependency bookkeeping errors lead to deadlocks/xruns; async buffering assumptions require >=2 buffers; lazy mode needs capability pairing.
- **Study notes:** Strong complement to `driver.dox`; together explain timing + dependency execution.

## `sources/multimedia/pipewire/doc/dox/internals/session-manager.dox`
- **Purpose:** Defines session manager responsibilities and why policy is external to daemon core.
- **Important symbols/config:** References permission system (`page_access`), object model (`page_objects_design`), device/link policy duties.
- **Dependencies:** Daemon/framework, concrete managers (Media Session, WirePlumber).
- **Integration role:** Policy/control plane for client permissions, device activation/config, endpoint grouping, routing decisions.
- **Risks:** Intentionally generic; behavior differs materially by session manager implementation.
- **Study notes:** Minimal but foundational; read before manager-specific code/docs.

## `sources/multimedia/pipewire/doc/dox/internals/tag.dox`
- **Purpose:** Stream metadata propagation model via directional Tag params.
- **Important symbols/config:** Tag object with direction + dictionary list; `SPA_DIRECTION_INPUT/OUTPUT`.
- **Dependencies:** Port/link propagation machinery and node-side tag transformation logic.
- **Integration role:** Carries upstream/downstream descriptive metadata through graph, including merge behavior on fan-in/fan-out.
- **Risks:** Dictionary append/merge semantics can create duplication or ambiguous precedence unless nodes normalize.
- **Study notes:** Mirrors latency propagation concepts but for metadata instead of timing.

