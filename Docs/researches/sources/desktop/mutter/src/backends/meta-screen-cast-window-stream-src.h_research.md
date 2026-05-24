# Research: sources/desktop/mutter/src/backends/meta-screen-cast-window-stream-src.h

Source group: `group-011629-6cdafab4f886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/backends/meta-screen-cast-window-stream-src.c`
- **Purpose:** Implements `MetaScreenCastStreamSrc` for a single window stream: frame capture, cursor embedding/metadata, and capture scheduling.
- **Key symbols/config:** `MetaScreenCastWindowStreamSrc` state tracks signal handlers, `queue_record_source`, `queue_record_flags`, cursor invalidation, and last cursor metadata. Uses fixed `frame_rate = 60.0f`.
- **Dependencies:** `MetaScreenCastWindow` interface (`capture_into`, `blit_to_framebuffer`, cursor transforms), backend cursor tracker/renderer, Clutter/Cogl/Cairo, stream/session types.
- **Integration role:** Connects to window actor `damaged`/`destroy`, cursor tracker signals, and stage `prepare_frame`; drives `meta_screen_cast_stream_src_maybe_record_frame()` and metadata APIs for PipeWire cursor meta.
- **Risks:** Scheduling logic uses sentinel `-1` in enum-typed flags; cursor metadata naming typo (`last_cursor_matadata`) may propagate confusion; potential race/ordering issues across damage vs cursor-only queue paths; assumes ARGB32 stride/layout in software path.
- **Study notes:** Compare `record_to_buffer` vs `record_to_framebuffer` paths; inspect how cursor mode (`HIDDEN/EMBEDDED/METADATA`) changes behavior and bandwidth/latency tradeoffs.

## `sources/desktop/mutter/src/backends/meta-screen-cast-window-stream-src.h`
- **Purpose:** Public declaration of window stream source type and constructor.
- **Key symbols/config:** `META_TYPE_SCREEN_CAST_WINDOW_STREAM_SRC`, `meta_screen_cast_window_stream_src_new()`.
- **Dependencies:** Inherits `MetaScreenCastStreamSrc`; forward-declares `MetaScreenCastWindowStream`.
- **Integration role:** Factory entry used by `MetaScreenCastWindowStream` to instantiate source backend.
- **Risks:** Minimal; API shape tightly couples constructor to `MetaScreenCastWindowStream`.

## `sources/desktop/mutter/src/backends/meta-screen-cast-window-stream.c`
- **Purpose:** Implements screen-cast stream object for an individual `MetaWindow`.
- **Key symbols/config:** Holds `window`, immutable stream dimensions (`stream_width/height`) derived from logical monitor at init, `window_unmanaged_handler_id`.
- **Dependencies:** `MetaScreenCastStream` base, `MetaScreenCastWindowStreamSrc`, monitor/logical-monitor internals, `MetaEisViewport` interface, `MetaWindowActor`.
- **Integration role:** Creates source (`create_src`), publishes stream params (`size`), handles coordinate transforms for remote input, closes stream when window unmanaged.
- **Risks:** Stream size intentionally not tied to live window resize; consumers must crop/transform appropriately. Initialization fails if no main logical monitor.
- **Study notes:** Important design: stable stream dimensions are monitor-sized, not window-sized, to satisfy immutable stream constraints.

## `sources/desktop/mutter/src/backends/meta-screen-cast-window-stream.h`
- **Purpose:** Type/API declaration for window-scoped screen-cast stream.
- **Key symbols/config:** Constructor accepts `session`, D-Bus connection, `MetaWindow`, cursor mode, flags; getters for window and stream dimensions.
- **Dependencies:** `MetaScreenCastStream`, `MetaWindow`.
- **Integration role:** External creation point for window capture sessions.
- **Risks:** None beyond constraints inherited from implementation.

## `sources/desktop/mutter/src/backends/meta-screen-cast-window.c`
- **Purpose:** Thin interface dispatch wrappers for `MetaScreenCastWindow`.
- **Key symbols/config:** Calls vfuncs for bounds, transforms, capture, blit, damage, usage refcounting.
- **Dependencies:** Interface implementers (typically window actor side).
- **Integration role:** Decouples stream code from concrete window actor implementation.
- **Risks:** No fallback checks for missing vfuncs; assumes implementers provide complete interface.

## `sources/desktop/mutter/src/backends/meta-screen-cast-window.h`
- **Purpose:** Defines `MetaScreenCastWindow` interface contract for window capture.
- **Key symbols/config:** Vfuncs include buffer bounds, relative/cursor transforms, CPU capture, GPU blit, damage, usage inc/dec.
- **Dependencies:** Clutter cursor, Cogl framebuffer, MTK rectangles.
- **Integration role:** Central abstraction consumed by window stream source and stream coordinate mapping.
- **Risks:** Implementations must keep transform/capture semantics consistent or cursor/data alignment breaks.

## `sources/desktop/mutter/src/backends/meta-screen-cast.c`
- **Purpose:** Top-level screen-cast service manager (D-Bus + PipeWire + dmabuf modifier handling).
- **Key symbols/config:** D-Bus service/path/version (`org.gnome.Mutter.ScreenCast`, API v4), optional native backend render-device selection, PipeWire one-time `pw_init`.
- **Dependencies:** `MetaDbusSessionManager`, `MetaScreenCastSession`, remote-desktop session manager, Cogl renderer dmabuf APIs, native DRM helpers under `HAVE_NATIVE_BACKEND`.
- **Integration role:** Creates sessions, optionally links to remote-desktop session, negotiates modifiers and dmabuf handles for efficient transport.
- **Risks:** Modifier negotiation complexity (fallback/removal loop), backend conditional paths diverge by build/runtime support, D-Bus error handling must stay precise.
- **Study notes:** Focus on `meta_screen_cast_get_preferred_modifier()` loop and implicit-modifier handling for compatibility/perf.

## `sources/desktop/mutter/src/backends/meta-screen-cast.h`
- **Purpose:** Public API/types for screen-cast manager.
- **Key symbols/config:** `MetaScreenCastCursorMode`, `MetaScreenCastFlag`, dmabuf query/creation helpers, enable/device-id queries.
- **Dependencies:** Backend/session manager internals and Cogl pixel formats.
- **Integration role:** Shared header for session/stream code paths.
- **Risks:** Enum/API stability matters for D-Bus and plugin-like consumers.

## `sources/desktop/mutter/src/backends/meta-settings-private.h`
- **Purpose:** Private settings API for compositor/backend runtime configuration.
- **Key symbols/config:** Experimental feature bitmask (`KMS_MODIFIERS`, `AUTOCLOSE_XWAYLAND`), Xwayland extension bitmask, getters/setters for scaling/privacy/Xwayland policies.
- **Dependencies:** `GSettings`-backed implementation in `.c`, backend types.
- **Integration role:** Central config surface used across rendering, Xwayland, privacy.
- **Risks:** Header has typo `scaing_factor` param name; private API may shift with schema changes.

## `sources/desktop/mutter/src/backends/meta-settings.c`
- **Purpose:** Implements live settings synchronization from multiple GSettings schemas.
- **Key symbols/config:** Signals for UI/global scaling, font DPI, experimental features, privacy screen, Xwayland scaling; env override `MUTTER_DEBUG_EXPERIMENTAL_FEATURES`; default rules macro `XWAYLAND_GRAB_DEFAULT_ACCESS_RULES`.
- **Dependencies:** `org.gnome.desktop.interface/privacy`, `org.gnome.mutter`, `org.gnome.mutter.wayland`, monitor manager/logical monitor, Clutter settings.
- **Integration role:** Propagates settings changes into compositor behavior (font DPI, scale factors, security/grab rules, Xwayland behavior).
- **Risks:** Multi-source state coupling can create ordering issues; pattern-rule parsing accepts unknown feature strings with warning only; 0 scaling-factor semantics used as “unset”.
- **Study notes:** Track signal chaining (`global -> ui -> font_dpi`) and monitor-change post-init hookup.

## `sources/desktop/mutter/src/backends/meta-sprite.c`
- **Purpose:** Backend-aware `ClutterSprite` subclass that synchronizes cursor renderer state.
- **Key symbols/config:** Construct-only `backend` property; override `update_cursor`; helper `meta_sprite_sync_cursor()`.
- **Dependencies:** Backend cursor renderer and cursor tracker, Clutter sprite internals.
- **Integration role:** Bridges UI sprite cursor updates with compositor cursor rendering and pointer visibility policy.
- **Risks:** No-op if sprite lacks current focus actor; behavior differs for pointer role vs other roles (intentional but subtle).
- **Study notes:** Pointer-role path also updates tracker current cursor, not just renderer cursor.

## `sources/desktop/mutter/src/backends/meta-sprite.h`
- **Purpose:** Type and helper declarations for `MetaSprite`.
- **Key symbols/config:** Derivable type over `ClutterSprite`; backend getter and sync API.
- **Dependencies:** Clutter mutter headers, backend private type.
- **Integration role:** Exposes sprite abstraction to backend components.
- **Risks:** Uses private backend header, so intended for internal use.

## `sources/desktop/mutter/src/backends/meta-stage-impl-private.h`
- **Purpose:** Private declaration of `MetaStageImpl` (`ClutterStageWindow` implementation).
- **Key symbols/config:** Stores stage wrapper pointer; exposes backend getter, onscreen frame-info hook, rebuild-views API.
- **Dependencies:** Clutter stage window APIs and backend types.
- **Integration role:** Lower-level rendering/windowing glue below `MetaStage`.
- **Risks:** Legacy-style type macros + private API imply tight internal coupling.

## `sources/desktop/mutter/src/backends/meta-stage-impl.c`
- **Purpose:** Core stage-window rendering loop: redraw clipping, damage tracking, swaps, scanout, frame counters.
- **Key symbols/config:** `global_frame_counter`, clipped redraw decision logic (`should_use_clipped_redraw`), buffer-age repair, optional debug overlays for damage regions.
- **Dependencies:** Cogl/Clutter rendering internals, `MetaStageView` damage history, monitor transforms, optional profiler tracing.
- **Integration role:** Executes per-view paint/swap policy, supports direct scanout fallback to normal compositing, manages frame info publication.
- **Risks:** Complex region transform math (scale/offset/rotate) is regression-prone; buffer-age history validity critical; static debug pipelines are global and long-lived.
- **Study notes:** High-value reading: `meta_stage_impl_redraw_view_primary()` and buffer-age repair path.

## `sources/desktop/mutter/src/backends/meta-stage-private.h`
- **Purpose:** Private `MetaStage` API: stage creation, cursor overlay control, paint watchers, view rebuild.
- **Key symbols/config:** `MetaStageWatchPhase` lifecycle points from before-paint to skipped-paint; overlay update/visibility APIs.
- **Dependencies:** Stage/view/frame types, rectangles, backend types.
- **Integration role:** Observer and overlay extension points for backend/render subsystems.
- **Risks:** Watch callback timing assumptions can break if paint pipeline changes.

## `sources/desktop/mutter/src/backends/meta-stage-view-private.h`
- **Purpose:** Private additions to `MetaStageView`.
- **Key symbols/config:** Accessor for `ClutterDamageHistory`; fake-swap presenter helper.
- **Dependencies:** Public `meta-stage-view.h`.
- **Integration role:** Used by stage impl to maintain damage history and synthetic frame presentation.
- **Risks:** Private API tightly bound to stage impl internals.

## `sources/desktop/mutter/src/backends/meta-stage-view.c`
- **Purpose:** `ClutterStageView` subclass with damage history, frame callback handling, and cursor-overlay inhibition state.
- **Key symbols/config:** `damage_history`, onscreen frame callback closure, `inhibit_cursor_overlay_count`; fake swap via high-priority idle source.
- **Dependencies:** Cogl frame events/info, Clutter stage view notifications.
- **Integration role:** Supplies frame-presented/ready notifications and damage history consumed by stage impl swap strategy.
- **Risks:** Callback lifecycle must match onscreen lifetime; idle-based fake presentation can race if priorities change.
- **Study notes:** Cursor overlay inhibition maps directly to default paint flag `CLUTTER_PAINT_FLAG_NO_CURSORS`.

## `sources/desktop/mutter/src/backends/meta-stage-view.h`
- **Purpose:** Public-facing `MetaStageView` type plus cursor-overlay inhibition APIs.
- **Key symbols/config:** `inhibit/uninhibit/is_inhibited`.
- **Dependencies:** Clutter mutter APIs.
- **Integration role:** Allows callers to suppress cursor overlays for selected views/passes.
- **Risks:** Callers must balance inhibit/uninhibit counts.

## `sources/desktop/mutter/src/backends/meta-stage.c`
- **Purpose:** Implements `MetaStage` behavior on top of `ClutterStage`: watchers, cursor overlays, paint-phase hooks, rebuild handling.
- **Key symbols/config:** `MetaOverlay` pipeline/texture/matrix/current rect + per-view painted state; watcher arrays by phase; power-save redraw behavior.
- **Dependencies:** Backend/monitor manager, stage-view APIs, Cogl pipeline drawing.
- **Integration role:** Mid-layer between scene graph painting and low-level stage impl; hosts software cursor overlays and instrumentation hooks.
- **Risks:** Overlay redraw invalidation correctness depends on per-view tracked painted rects and rounding behavior; watcher callbacks can introduce side effects during paint.
- **Study notes:** `queue_redraw_for_cursor_overlay()` is key to minimizing cursor redraw regions.

## `sources/desktop/mutter/src/backends/meta-udev.c`
- **Purpose:** Udev integration for DRM/backlight device discovery and hotplug event routing.
- **Key symbols/config:** Signals `hotplug`, `lease`, `device-added/removed`, `backlight-changed`; seat filtering; device tag helpers (`ignore`, `disable-kms-modifiers`, `preferred-primary`).
- **Dependencies:** GUdev, backend launcher/seat id, DRM/backlight sysfs properties.
- **Integration role:** Feeds monitor/device lifecycle updates into backend; resolves backlight device selection heuristics.
- **Risks:** Sysfs/property conventions vary by driver; seat filtering assumptions (`seat0` default) and tag recursion can misclassify edge devices.
- **Study notes:** Backlight selection order differs for internal vs external displays and connector-specific matching.

## `sources/desktop/mutter/src/backends/meta-udev.h`
- **Purpose:** Public declarations for udev backend helper/type.
- **Key symbols/config:** Device classification helpers, DRM device listing, backlight discovery, pause/resume uevent processing.
- **Dependencies:** GUdev and backend types.
- **Integration role:** Shared API surface for monitor/render backends.
- **Risks:** Test/exported helpers imply ABI expectations for tests and internal modules.

## `sources/desktop/mutter/src/backends/meta-viewport-info.c`
- **Purpose:** Immutable-ish container for multi-view geometry/scale metadata and neighbor queries.
- **Key symbols/config:** `ViewInfo { rect, scale }`, `is_views_scaled`, APIs for point lookup, neighbor in direction, extents.
- **Dependencies:** MTK rectangle ops, display direction enum.
- **Integration role:** Used where viewport topology and coordinate routing are needed (pointer/navigation/stream transforms).
- **Risks:** Neighbor detection requires exact edge adjacency; floating-point positions are only used for point containment, not fuzzy adjacency.
- **Study notes:** Extents compute bounding box over all views, not union area.

## `sources/desktop/mutter/src/backends/meta-viewport-info.h`
- **Purpose:** Header for viewport topology/query object.
- **Key symbols/config:** Constructor accepts arrays of view rects/scales and `is_views_scaled`.
- **Dependencies:** `meta/display.h`, `mtk`.
- **Integration role:** Shared geometry query API for backend components.
- **Risks:** Caller must keep semantics of `is_views_scaled` aligned with actual coordinates passed in.

## `sources/desktop/mutter/src/backends/meta-virtual-monitor.c`
- **Purpose:** Abstract virtual monitor base + utility structs for virtual mode/monitor descriptors.
- **Key symbols/config:** `MetaVirtualModeInfo`, `MetaVirtualMonitorInfo`, construct-only `crtc`/`output` properties, `destroy` signal on dispose, virtual `set_modes`.
- **Dependencies:** CRTC/mode/output backend objects.
- **Integration role:** Foundation for implementations that expose software/remote/virtual outputs and mode sets.
- **Risks:** `destroy` emitted during dispose requires listeners to avoid re-entrancy pitfalls; mode list ownership/copy semantics must be respected.
- **Study notes:** `meta_virtual_monitor_get_crtc_mode()` reads current CRTC config mode directly, so it reflects live state.

## `sources/desktop/mutter/src/backends/meta-virtual-monitor.h`
- **Purpose:** Public API for virtual monitor abstractions and mode/monitor info lifecycle helpers.
- **Key symbols/config:** Mode fields include optional preferred scale; monitor info includes vendor/product/serial + mode list; class vfunc `set_modes`.
- **Dependencies:** Backend type forward declarations and GLib.
- **Integration role:** Contract used by concrete virtual monitor implementations and test helpers (`META_EXPORT_TEST` functions).
- **Risks:** Callers must free duplicated/new mode and monitor info correctly; vfunc implementation required in subclasses for mode changes.

