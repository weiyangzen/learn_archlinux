# Research: sources/desktop/mutter/src/backends/meta-screen-cast-virtual-stream-src.c

Source group: `group-011628-c3f208987bef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/backends/meta-screen-cast-monitor-stream.c`
- **Purpose**: Implements monitor-targeted screencast stream type (`MetaScreenCastMonitorStream`) on top of `MetaScreenCastStream`, plus `MetaEisViewport` mapping data for input remoting.
- **Important symbols/config**:
  - `meta_screen_cast_monitor_stream_new()`: validates active monitor, constructs stream, wires monitor-change handling.
  - `update_monitor()` / `on_monitors_changed()`: keep monitor/logical-monitor references valid; close stream on topology mismatch.
  - Stream vfuncs: `create_src`, `set_parameters` (`position`, `size`, `output-name`), `transform_position`.
  - EIS viewport hooks: position/size/scale/mapping-id exports.
- **Dependencies**: `MetaMonitor`, `MetaLogicalMonitor`, `MetaMonitorManager`, `MetaScreenCastMonitorStreamSrc`, `MetaEisViewport`, Clutter stage.
- **Integration role**: Used by session `record_monitor` path to expose one physical monitor as a PipeWire source and provide coordinate/scale metadata for remote input mapping.
- **Risks**:
  - Assumes logical monitor remains geometry-compatible; any rect change force-closes stream.
  - Potential null logical monitor handling is mostly defensive but closure behavior can be abrupt for clients.
- **Study notes**: Compare with virtual/window/area stream variants to understand why monitor streams encode connector name and absolute layout.

## `sources/desktop/mutter/src/backends/meta-screen-cast-monitor-stream.h`
- **Purpose**: Public declaration for monitor stream type and constructor/accessors.
- **Important symbols**:
  - `G_DECLARE_FINAL_TYPE (MetaScreenCastMonitorStream, ...)`
  - `meta_screen_cast_monitor_stream_new(...)`
  - Accessors: `get_stage()`, `get_monitor()`.
- **Dependencies**: Monitor manager private types, base screencast stream/session APIs.
- **Integration role**: Interface consumed by session creation logic and monitor stream source implementation.
- **Risks**: Header exposes `ClutterStage*` accessor; lifetime ownership expectations must be inferred from implementation.
- **Study notes**: Pair with `.c` to see property contract (`monitor` construct-only).

## `sources/desktop/mutter/src/backends/meta-screen-cast-session.c`
- **Purpose**: Central DBus session object managing screencast lifecycle, authorization, stream creation (monitor/window/area/virtual), and remote-access handle integration.
- **Important symbols/config**:
  - `MetaScreenCastSession` fields: `session_manager`, `peer_name`, `streams`, `session_type`, `remote_desktop_session`, `handle`.
  - DBus handlers: `handle_start/stop`, `handle_record_monitor/window/area/virtual`.
  - `create_mode_infos()`: validates virtual monitor modes; enforces one preferred mode.
  - Signals: `stream-added`, `stream-removed`.
  - `meta_screen_cast_session_close()`: disposes streams, emits closed, unexports DBus object, notifies remote access handle stopped.
- **Dependencies**: DBus skeleton/watcher/session manager layers, backend/display/window lookup, all stream subclasses, virtual monitor types, remote desktop/session controller.
- **Integration role**: Orchestrator between DBus API and concrete stream objects; enforces sender permission and session-type rules (normal vs remote-desktop-owned).
- **Risks**:
  - In normal session mode, closing any stream closes entire session (intentional but surprising if multi-stream expected).
  - `global_session_number`/object-path uniqueness is process-local only.
  - Strong dependence on property variants; malformed DBus inputs return generic failures.
- **Study notes**: This file defines the API contract and policy; stream files mostly implement capture mechanics.

## `sources/desktop/mutter/src/backends/meta-screen-cast-session.h`
- **Purpose**: Session and session-handle type declarations plus core API surface.
- **Important symbols**:
  - `MetaScreenCastSessionType` enum (`NORMAL`, `REMOTE_DESKTOP`).
  - Type declarations for `MetaScreenCastSession` and `MetaScreenCastSessionHandle`.
  - Accessors (`get_object_path`, `get_peer_name`, `get_session_type`, etc.), lifecycle (`start`, `is_active`), stream list APIs.
- **Dependencies**: Base screencast types, remote access controller/session types.
- **Integration role**: Shared interface for stream objects, session manager, and remote desktop coupling.
- **Risks**: Returns mutable `char*`/`GList*` style pointers from internal state; caller must respect ownership semantics.
- **Study notes**: Read with DBus-generated interfaces to map exported methods/signals to internal helpers.

## `sources/desktop/mutter/src/backends/meta-screen-cast-stream-src.c`
- **Purpose**: Core PipeWire source engine for screencast streams: format negotiation, buffer allocation (DMA-BUF/memfd), frame recording, cursor metadata, damage metadata, timing, and explicit sync handling.
- **Important symbols/config**:
  - Private state: PipeWire loop/core/stream, negotiated video format, damage region, modifiers cache, DMA-BUF handles, sync timelines, processing flags.
  - Negotiation builders: `build_format_params()`, `build_tag_params()`, `build_capability_params()`, `on_format_param_changed()`.
  - Recording path: `meta_screen_cast_stream_src_record_frame_with_timestamp()` + `maybe_record_frame_with_timestamp()`.
  - Cursor metadata helpers: set/unset/position/sprite handling via SPA cursor meta.
  - Native backend explicit sync: `SPA_META_SyncTimeline`, DRM timeline/syncobj create/set/check.
- **Dependencies**: PipeWire (`pw_*`), SPA POD/params/meta, Clutter/Cogl rendering, Mutter monitor/region primitives, optional native DRM backend.
- **Integration role**: Base class used by monitor/window/area/virtual stream-src subclasses; subclasses provide actual pixel capture and policy via vfuncs.
- **Risks**:
  - Complex state machine across PipeWire callbacks; easy to regress with lifecycle/order bugs.
  - DMA-BUF + explicit sync paths are platform-conditional and harder to test broadly.
  - Damage/cursor optimization logic can cause stale metadata if subclass hooks are incomplete.
- **Study notes**: Treat as the critical “transport and buffers” layer; subclass files are best read after understanding this one.

## `sources/desktop/mutter/src/backends/meta-screen-cast-stream-src.h`
- **Purpose**: Declares derivable `MetaScreenCastStreamSrc` API and extensibility contract.
- **Important symbols**:
  - Record flags/results and paint phases enums.
  - `MetaScreenCastFormat` (pixel format + optional color state).
  - Vfunc table: `enable/disable`, `record_to_buffer/framebuffer`, `dispatch`, `queue_follow_up`, cursor hooks, tag hooks, format hooks.
  - Public helpers: frame recording APIs, process trigger, renegotiation, cursor metadata helpers, color state getter.
- **Dependencies**: GObject, Clutter/Cogl, backend renderer/cursor infra, Mtk geometry types.
- **Integration role**: Abstraction boundary between generic PipeWire source runtime and stream-type-specific capture behavior.
- **Risks**: Subclasses must satisfy several optional/required hooks correctly; partial implementations can silently degrade behavior.
- **Study notes**: Use this header as checklist when auditing any `*-stream-src` subclass.

## `sources/desktop/mutter/src/backends/meta-screen-cast-stream.c`
- **Purpose**: Base DBus stream object handling export, start/stop RPCs, source object lifecycle, and stream parameter publication.
- **Important symbols/config**:
  - Properties: `session`, `connection`, `cursor-mode`, `flags`, `is-configured`.
  - `meta_screen_cast_stream_start()` creates source once and binds `ready/closed` signals.
  - `on_stream_src_ready()` emits `PipeWireStreamAdded(node_id)` DBus signal to session peer.
  - `meta_screen_cast_stream_initable_init()`: builds parameters vardict, acquires optional remote-desktop mapping-id, exports DBus path.
  - `meta_screen_cast_stream_close()`: drops src and emits local `closed` signal.
- **Dependencies**: DBus screencast stream skeleton, session object, remote desktop session mapping-id allocator.
- **Integration role**: Common control-plane for all stream subclasses; delegates capture details to vfuncs.
- **Risks**:
  - Permission checks are sender-string based; assumes stable peer identity.
  - `global_stream_number` DBus path generation is process-local.
- **Study notes**: Understand this file before subclass files; it defines when sources are instantiated and announced.

## `sources/desktop/mutter/src/backends/meta-screen-cast-stream.h`
- **Purpose**: Base stream type declaration and virtual method interface.
- **Important symbols**:
  - `MetaScreenCastStreamClass` vfuncs: `create_src`, `set_parameters`, `transform_position`.
  - Public APIs: start/close/getters for source, object path, cursor mode, flags, mapping-id, configured state.
- **Dependencies**: Stream source API, screencast/session DBus types.
- **Integration role**: Contract implemented by monitor/window/area/virtual stream classes.
- **Risks**: `transform_position` semantics depend on subclass; callers must handle FALSE return.
- **Study notes**: Cross-reference with session handlers to see object construction flow.

## `sources/desktop/mutter/src/backends/meta-screen-cast-virtual-stream-src.c`
- **Purpose**: Virtual-stream source subclass that captures a virtual monitor/stage view, manages cursor metadata updates, and drives capture via frame clock integration.
- **Important symbols/config**:
  - State: `virtual_monitor`, optional `mode_infos`, cursor metadata cache/invalid flag, stage watches, layout binding, monitor-change hooks, passive frame clock driver.
  - Capture hooks: `record_to_buffer`, `record_to_framebuffer`, `dispatch`, `queue_follow_up`.
  - Cursor path: visibility/intersection checks, coordinate translation into stream space, metadata validity short-circuit.
  - Virtual monitor lifecycle: `ensure_virtual_monitor()`, `create_virtual_monitor()`, mode updates from negotiated params.
  - Tag handling: emits `org.gnome.scale`, reads `org.gnome.preferred-scale`.
- **Dependencies**: Base `MetaScreenCastStreamSrc`, virtual monitor manager APIs, stage/watch/frame-clock APIs, cursor tracker/renderer, EIS viewport notifications.
- **Integration role**: Implements “record virtual output” backend used by session `record_virtual`; bridges negotiated PipeWire format to dynamic virtual monitor creation/resizing.
- **Risks**:
  - Sensitive to monitor topology changes; re-setup and renegotiation needed on `monitors-changed`.
  - Cursor metadata correctness depends on invalidation signals and cached state consistency.
  - Passive frame clock driver path can be subtle for timing/throughput bugs.
- **Study notes**: Key file for understanding remote-desktop-style virtual display export in Mutter.

## `sources/desktop/mutter/src/backends/meta-screen-cast-virtual-stream-src.h`
- **Purpose**: Declaration of virtual stream source subclass and helper accessors.
- **Important symbols**:
  - Constructor: `meta_screen_cast_virtual_stream_src_new(virtual_stream, mode_infos, error)`.
  - Accessors: `get_view()`, `logical_monitor()`.
- **Dependencies**: Base stream-src and virtual-stream types.
- **Integration role**: Used by virtual stream object and potentially EIS/monitor-mapping logic needing view/logical monitor access.
- **Risks**: Exposes internal view/logical-monitor retrieval that may be NULL during reconfiguration.
- **Study notes**: Minimal API; behavior is in `.c`.

## `sources/desktop/mutter/src/backends/meta-screen-cast-virtual-stream.c`
- **Purpose**: Stream subclass for virtual outputs; creates `MetaScreenCastVirtualStreamSrc` and provides EIS viewport mapping based on virtual monitor logical layout.
- **Important symbols/config**:
  - `meta_screen_cast_virtual_stream_new()` with optional `mode_infos` copy.
  - `create_src()` passes `mode_infos` into src.
  - `transform_position()` maps stream-local coordinates to stage-space via current view layout.
  - EIS hooks for mapping-id, position, size, physical scale.
- **Dependencies**: Base stream class, virtual stream source, logical monitor/virtual monitor/EIS interfaces.
- **Integration role**: Control-plane wrapper around virtual-stream-src capture implementation and input coordinate mapping.
- **Risks**:
  - `get_position/get_size/get_physical_scale` assume src/logical monitor availability; timing during startup/reconfigure can matter.
  - Empty `set_parameters()` means most negotiation metadata is delegated to src/tags.
- **Study notes**: Thin wrapper; most operational logic sits in `meta-screen-cast-virtual-stream-src.c`.

## `sources/desktop/mutter/src/backends/meta-screen-cast-virtual-stream.h`
- **Purpose**: Public declaration of virtual stream type and constructor.
- **Important symbols**:
  - `G_DECLARE_FINAL_TYPE (MetaScreenCastVirtualStream, ...)`
  - `meta_screen_cast_virtual_stream_new(session, connection, cursor_mode, mode_infos, flags, error)`.
- **Dependencies**: Base stream type.
- **Integration role**: Entry point used by session `handle_record_virtual`.
- **Risks**: `mode_infos` semantics (copy/validation) depend on session-side parsing and src-side creation.
- **Study notes**: Read alongside `create_mode_infos()` in session for end-to-end virtual mode validation flow.

