# Research: sources/desktop/mutter/src/meta/meta-remote-access-controller.h

Source group: `group-011649-300b6b1ea3b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/meta/barrier.h`
- **Purpose:** Public pointer-barrier API (`MetaBarrier`) for constraining cursor crossing in selected directions.
- **Important symbols/config:** `MetaBarrierDirection` bitflags (must match XFixes), `MetaBarrierFlags` (`STICKY`), constructor `meta_barrier_new(...)`, lifecycle (`is_active/destroy/release`), and refcounted `MetaBarrierEvent` payload shape.
- **Dependencies/integration/risks/study notes:** Depends on GObject and `MetaBackend`/`MetaDisplay`; integrates with input routing and possibly X11/Xwayland barrier capability. Risk: direction/flag ABI semantics and “keep in sync with XFixes” drift; verify event ownership/refcount contract in `.c` and signal docs.

## FILE: `sources/desktop/mutter/src/meta/boxes.h`
- **Purpose:** Lightweight geometric structs for struts and edges used in workarea/window-boundary logic.
- **Important symbols/config:** `MetaStrut {MtkRectangle, MetaSide}`, `MetaEdgeType` (window/monitor/screen), `MetaEdge` (1-pixel edge geometry), autoptr cleanup for `MetaStrut`.
- **Dependencies/integration/risks/study notes:** Depends on `meta/common.h` enums and rectangle types; integrates with workspace strut calculations and snap/edge logic. Risk: implicit invariant “edge width/height should be 1” is comment-only, not type-enforced.

## FILE: `sources/desktop/mutter/src/meta/common.h`
- **Purpose:** Shared core constants/types and scheduler priority conventions used broadly across Mutter.
- **Important symbols/config:** core device IDs, `META_CURRENT_TIME`, button layout structs, frame border structs + `meta_frame_borders_clear`, and priority macros (`META_PRIORITY_*`) with starvation guidance.
- **Dependencies/integration/risks/study notes:** Pulls `clutter`, `meta-base`, `meta-enums`; central integration hub for many headers. Risk: comment says “keep in sync with GSettings schemas”; priority misuse can cause redraw starvation/order bugs.

## FILE: `sources/desktop/mutter/src/meta/compositor.h`
- **Purpose:** Public compositor object interface and effect/state enums for window animation/stacking pipeline.
- **Important symbols/config:** `MetaCompEffect`, `MetaSizeChange`, accessors for stage/groups/backend/laters/window actors, unredirect toggles.
- **Dependencies/integration/risks/study notes:** Depends on `window/workspace/boxes/types`; integrates plugin effects and rendering lifecycle. Risk: unredirect enable/disable balancing errors can cause performance or presentation regressions.

## FILE: `sources/desktop/mutter/src/meta/display.h`
- **Purpose:** Main display/session coordination API (focus, windows, keybindings, monitor layout, pad OSD, selection/startup/sound access).
- **Important symbols/config:** large enum surface (`MetaTabList`, `MetaDisplayDirection`, corners, pad features), keybinding registration/grab APIs, time helpers, monitor geometry/scale/fullscreen APIs.
- **Dependencies/integration/risks/study notes:** Central dependency on prefs/common/workspace/compositor/input types; integrates nearly all WM operations. Risks: huge API surface and legacy macros imply ABI sensitivity; timestamp ordering (`xserver_time_is_before`) correctness is critical for focus/input races.

## FILE: `sources/desktop/mutter/src/meta/keybindings.h`
- **Purpose:** Introspection and custom handler override API for resolved keybindings.
- **Important symbols/config:** `meta_key_binding_get_*` accessors and `meta_keybindings_set_custom_handler(...)`.
- **Dependencies/integration/risks/study notes:** Built atop `MetaDisplay` and keybinding types from prefs/common; integrates action dispatch customization. Risk: custom handler injection can conflict with built-ins if naming/registration order assumptions are wrong.

## FILE: `sources/desktop/mutter/src/meta/main.h`
- **Purpose:** Minimal process-level API for Mutter exit behavior.
- **Important symbols/config:** `MetaExitCode` and `meta_exit()` (`G_GNUC_NORETURN`).
- **Dependencies/integration/risks/study notes:** Depends on `meta-context/common`; used by top-level runtime control. Risk: immediate exit bypasses graceful teardown paths unless caller coordinates cleanup.

## FILE: `sources/desktop/mutter/src/meta/meson.build`
- **Purpose:** Declares/install public headers and generates enum GType code.
- **Important symbols/config:** `mutter_public_headers` list, conditional Xwayland headers, `install_headers(...)`, `gnome.mkenums(...)` templates.
- **Dependencies/integration/risks/study notes:** Build-system integration point for ABI/public SDK packaging. Risk: forgetting header list updates breaks installs and enum type generation coverage.

## FILE: `sources/desktop/mutter/src/meta/meta-backend.h`
- **Purpose:** Backend abstraction (renderer/input/monitor/platform services) with capability flags.
- **Important symbols/config:** `MetaBackendCapabilities` (`BARRIERS`), async keymap APIs, getters for stage/dnd/settings/idle/monitor/orientation/remote-access/cursor/current logical monitor.
- **Dependencies/integration/risks/study notes:** Core bridge between context/display and platform-specific backend. Risks: async keymap call/finish misuse; capability checks required before feature use.

## FILE: `sources/desktop/mutter/src/meta/meta-background-actor.h`
- **Purpose:** Clutter actor specialized to paint desktop background per monitor.
- **Important symbols/config:** final type `MetaBackgroundActor`, constructor `meta_background_actor_new(display, monitor)`.
- **Dependencies/integration/risks/study notes:** Depends on Clutter and `MetaBackground`; integrates with window group occlusion optimization. Risk: monitor-index assumptions and lifecycle sync with display reconfiguration.

## FILE: `sources/desktop/mutter/src/meta/meta-background-content.h`
- **Purpose:** `ClutterContent` wrapper for wallpaper rendering effects and clipping.
- **Important symbols/config:** set background source plus gradient/vignette/rounded-clip parameters.
- **Dependencies/integration/risks/study notes:** Depends on Clutter + graphene rect + `MetaBackground`; used by background actors for final paint content. Risk: visual-effect parameter combinations may impact performance/precision.

## FILE: `sources/desktop/mutter/src/meta/meta-background-group.h`
- **Purpose:** Actor container type for grouping background actors.
- **Important symbols/config:** derivable `MetaBackgroundGroup`, constructor `meta_background_group_new()`.
- **Dependencies/integration/risks/study notes:** Depends on Clutter/common; integration point in scene graph layering. Risk: subclass hooks are available but class has no documented virtuals here; behavior inferred from implementation.

## FILE: `sources/desktop/mutter/src/meta/meta-background-image.h`
- **Purpose:** Background image object + shared cache API for loading/purging wallpaper textures.
- **Important symbols/config:** loaded/success/texture getters; singleton cache `get_default`, `load`, `purge`.
- **Dependencies/integration/risks/study notes:** Uses GIO `GFile`, Cogl texture, display context; integrates with background pipeline reuse. Risks: cache invalidation and async load-state races (API exposes loaded/success checks).

## FILE: `sources/desktop/mutter/src/meta/meta-background.h`
- **Purpose:** Background model object controlling solid/gradient/file/blended wallpaper state.
- **Important symbols/config:** `meta_background_new`, `refresh_all`, setters for color/gradient/file/blend with `GDesktopBackgroundStyle/Shading`.
- **Dependencies/integration/risks/study notes:** Depends on Cogl colors, GIO files, display; feeds background content/actors. Risk: global `refresh_all` suggests shared state impacts; verify thread/main-loop assumptions.

## FILE: `sources/desktop/mutter/src/meta/meta-backlight.h`
- **Purpose:** Abstraction for monitor backlight brightness control.
- **Important symbols/config:** derivable `MetaBacklight`, brightness range/query/set API.
- **Dependencies/integration/risks/study notes:** GObject/GIO/common; surfaced via `MetaMonitor`. Risk: no async/error-return in setter/getter here; backend failures likely handled out-of-band.

## FILE: `sources/desktop/mutter/src/meta/meta-base.h`
- **Purpose:** Defines export visibility macro for public ABI.
- **Important symbols/config:** `META_EXPORT`.
- **Dependencies/integration/risks/study notes:** Used by almost all public headers. Risk: visibility macro changes can silently break symbol export/ABI.

## FILE: `sources/desktop/mutter/src/meta/meta-close-dialog.h`
- **Purpose:** Interface for compositor-provided “force close” dialogs on unresponsive windows.
- **Important symbols/config:** interface virtuals `show/hide/focus`, response enum (`WAIT/FORCE_CLOSE`), visibility/response helpers.
- **Dependencies/integration/risks/study notes:** Depends on `MetaWindow`; usually created by plugin hooks. Risk: contract relies on external UI implementation; response flow must be consistent with window liveness checks.

## FILE: `sources/desktop/mutter/src/meta/meta-context.h`
- **Purpose:** Application lifecycle/context orchestration (options, setup, start, main loop, termination).
- **Important symbols/config:** `meta_create_context`, configure/setup/start/run sequence, plugin selection setters, readiness/termination APIs, RLIMIT helpers.
- **Dependencies/integration/risks/study notes:** Integrates backend/display/debug-control and process bootstrapping. Risk: state-machine ordering is implicit; wrong call order likely causes partial initialization failures.

## FILE: `sources/desktop/mutter/src/meta/meta-cursor-tracker.h`
- **Purpose:** Cursor sprite/position/visibility tracking API.
- **Important symbols/config:** hot spot, sprite texture, scale, pointer coords+modifiers, visibility inhibit/uninhibit.
- **Dependencies/integration/risks/study notes:** Depends on Clutter/Cogl/workspace types; retrieved from backend. Risk: inhibit/uninhibit calls must balance; otherwise persistent hidden/forced-visible cursor state.

## FILE: `sources/desktop/mutter/src/meta/meta-debug-control.h`
- **Purpose:** DBus-exposed debug control object type.
- **Important symbols/config:** final type derives from `MetaDBusDebugControlSkeleton`; `set_exported()` toggles bus exposure.
- **Dependencies/integration/risks/study notes:** Depends on generated DBus skeleton header and base export macro. Risk: exporting debug controls in production contexts could widen attack/diagnostic surface.

## FILE: `sources/desktop/mutter/src/meta/meta-debug.h`
- **Purpose:** Debug-topic bitmask taxonomy and conditional verbose logging macro machinery.
- **Important symbols/config:** `MetaDebugTopic` flags, `meta_is_topic_enabled`, `meta_topic(...)` macro compiled to no-op unless `WITH_VERBOSE_MODE`.
- **Dependencies/integration/risks/study notes:** Core instrumentation layer used via `util.h`. Risks: compile-time mode changes logging semantics; topic mask extension must avoid bit conflicts.

## FILE: `sources/desktop/mutter/src/meta/meta-dnd.h`
- **Purpose:** Declares drag-and-drop controller object type (`MetaDnd`).
- **Important symbols/config:** final GObject type declaration only.
- **Dependencies/integration/risks/study notes:** Used by backend getter; implementation details intentionally hidden. Study note: behavior surface is in `.c`/internal headers, not public API.

## FILE: `sources/desktop/mutter/src/meta/meta-enum-types.c.in`
- **Purpose:** `glib-mkenums` C template for generated enum/flags GType registration.
- **Important symbols/config:** `g_once_init_enter/leave`, static value table emission, `g_enum_register_static` / `g_flags_register_static`.
- **Dependencies/integration/risks/study notes:** Consumed by Meson `gnome.mkenums`; drives runtime type introspection for public enums. Risk: template mismatch can break all generated enum types at build time.

## FILE: `sources/desktop/mutter/src/meta/meta-enum-types.h.in`
- **Purpose:** `glib-mkenums` header template for generated enum type declarations/macros.
- **Important symbols/config:** per-enum `*_get_type()` prototype and `META_TYPE_*` macro emission.
- **Dependencies/integration/risks/study notes:** Includes `meta/common.h`; used by installed SDK. Risk: header-generation drift vs enum sources can produce missing/extra type declarations.

## FILE: `sources/desktop/mutter/src/meta/meta-enums.h`
- **Purpose:** Canonical core enums/bitfields for WM operations, directions, layers, key a11y, and constraint flags.
- **Important symbols/config:** complex `MetaGrabOp` bit encoding, `MetaDirection/MetaSide` value coupling, `MetaStackLayer` ordering constraints, many ABI-visible enums.
- **Dependencies/integration/risks/study notes:** Widely imported foundation header. Risks: changing numeric values breaks protocol/logic assumptions (comments call out hard requirements); high ABI/API stability pressure.

## FILE: `sources/desktop/mutter/src/meta/meta-external-constraint.h`
- **Purpose:** Interface for external participants to constrain window move/resize proposals.
- **Important symbols/config:** `MetaExternalConstraintInfo` (`new_rect`, flags, gravity), interface vfunc `constrain(...)` returning whether fully constrained.
- **Dependencies/integration/risks/study notes:** Integrated through `MetaWindow` add/remove constraint APIs and move/resize pipeline. Risks: in-place rect mutation ordering among multiple constraints can be subtle.

## FILE: `sources/desktop/mutter/src/meta/meta-idle-monitor.h`
- **Purpose:** Idle-time monitoring and watch registration API.
- **Important symbols/config:** watch flags (`UNINHIBITABLE`, `START_NOW`), add/remove idle/user-active watches, idletime query.
- **Dependencies/integration/risks/study notes:** backend exposes core idle monitor; callbacks are async/event-driven. Risk: watch lifecycle leaks if IDs aren’t removed; inhibitor semantics need careful policy alignment.

## FILE: `sources/desktop/mutter/src/meta/meta-inhibit-shortcuts-dialog.h`
- **Purpose:** Interface for user confirmation dialog when apps request shortcut inhibition.
- **Important symbols/config:** `show/hide` virtuals and response enum (`ALLOW/DENY`), response helper.
- **Dependencies/integration/risks/study notes:** Typically used via plugin dialog factory hook. Risk: UX/security-sensitive decision path; wrong default handling can overgrant shortcut suppression.

## FILE: `sources/desktop/mutter/src/meta/meta-keymap-description.h`
- **Purpose:** Refcounted keymap descriptor object for layout/model/variant/options metadata.
- **Important symbols/config:** creation from rules, `ref/unref`, lock/equality checks, autoptr cleanup.
- **Dependencies/integration/risks/study notes:** used by backend async keymap-set APIs. Risk: locking/equality semantics determine dedup/update behavior; validate direct-equal meaning in implementation.

## FILE: `sources/desktop/mutter/src/meta/meta-later.h`
- **Purpose:** Scheduled deferred work API with compositor-specific phases.
- **Important symbols/config:** `MetaLaterType` phases (resize, calc_showing, before_redraw, idle), `meta_laters_add/remove`.
- **Dependencies/integration/risks/study notes:** tightly coupled to priority guidance in `common.h`; accessed via compositor/context. Risk: wrong phase choice can cause ordering glitches or starvation.

## FILE: `sources/desktop/mutter/src/meta/meta-launch-context.h`
- **Purpose:** Launch context extension for timestamp/workspace-aware app launching.
- **Important symbols/config:** final type deriving `GAppLaunchContext`, setters for timestamp/workspace.
- **Dependencies/integration/risks/study notes:** produced by startup-notification subsystem. Risk: missing timestamp/workspace propagation can break focus-stealing prevention expectations.

## FILE: `sources/desktop/mutter/src/meta/meta-logical-monitor.h`
- **Purpose:** Logical monitor object API (grouping physical monitors and identity number).
- **Important symbols/config:** getters for member monitor list and logical monitor number.
- **Dependencies/integration/risks/study notes:** consumed via monitor manager/backend current logical monitor APIs. Risk: caller ownership of returned lists must be checked in implementation/docs.

## FILE: `sources/desktop/mutter/src/meta/meta-monitor-manager.h`
- **Purpose:** Monitor topology/configuration control API.
- **Important symbols/config:** switch-config enum, power-save reason enum, APIs for connector lookup, builtin display state, switch support/current mode, timeout, orientation-managed flag, monitor/logical monitor lists.
- **Dependencies/integration/risks/study notes:** central to display reconfiguration and plugin display-change confirmation flow. Risk: asynchronous user confirmation/timeout path can revert configs unexpectedly if not completed.

## FILE: `sources/desktop/mutter/src/meta/meta-monitor.h`
- **Purpose:** Public monitor object describing identity/state/capabilities.
- **Important symbols/config:** active/primary/builtin/virtual booleans, vendor/product/serial/connector strings, backlight getter.
- **Dependencies/integration/risks/study notes:** integrates monitor-manager and backlight control. Risk: string lifetime/ownership and hotplug validity windows need confirmation.

## FILE: `sources/desktop/mutter/src/meta/meta-multi-texture-format.h`
- **Purpose:** Enum catalog for multi-plane and YUV-like texture formats plus alpha/coefficient metadata.
- **Important symbols/config:** large `MetaMultiTextureFormat` set, alpha modes, color conversion coefficient enums, chroma-location enum.
- **Dependencies/integration/risks/study notes:** consumed by `MetaMultiTexture` and rendering pipelines. Risk: format/plane interpretation errors yield color corruption; enum growth must preserve compatibility.

## FILE: `sources/desktop/mutter/src/meta/meta-multi-texture.h`
- **Purpose:** Container API for one-or-more texture planes and shader sampling setup.
- **Important symbols/config:** constructors (`new`, `new_simple`), format/plane dimension queries, string conversion, `add_pipeline_sampling(...)` for coefficients/alpha handling.
- **Dependencies/integration/risks/study notes:** depends on Cogl and format enums; used by shaped/window texture rendering paths. Risk: plane count/format mismatches and incorrect sampling configuration.

## FILE: `sources/desktop/mutter/src/meta/meta-orientation-manager.h`
- **Purpose:** Device/display orientation tracking and transform conversion.
- **Important symbols/config:** `MetaOrientation` enum, accelerometer presence, orientation getter, transform conversion, tracking inhibit/uninhibit.
- **Dependencies/integration/risks/study notes:** ties monitor orientation policy to sensor input and monitor transforms. Risk: inhibit/uninhibit imbalance and undefined orientation fallback behavior.

## FILE: `sources/desktop/mutter/src/meta/meta-plugin.h`
- **Purpose:** Public compositor plugin interface for window/workspace effects and shell UI hooks.
- **Important symbols/config:** extensive vfunc table (`start/map/minimize/destroy/switch_workspace/...`), completion callbacks (`*_completed`), dynamic module helper macros (`META_PLUGIN_DECLARE*`), dialog creation hooks.
- **Dependencies/integration/risks/study notes:** primary extension boundary between compositor core and shell/plugin implementation. Risks: plugin must always call completion callbacks; failure can stall compositor transitions.

## FILE: `sources/desktop/mutter/src/meta/meta-remote-access-controller.h`
- **Purpose:** APIs to manage remote-access sessions and controller-level inhibition.
- **Important symbols/config:** derivable `MetaRemoteAccessHandle` with `stop` vfunc and animation-disable query; final `MetaRemoteAccessController` inhibit/uninhibit methods.
- **Dependencies/integration/risks/study notes:** backend exposes controller; integrates screen-cast/remote-desktop policy. Risk: unbalanced inhibit calls may permanently block remote access.

## FILE: `sources/desktop/mutter/src/meta/meta-selection-source-memory.h`
- **Purpose:** In-memory concrete implementation of selection source.
- **Important symbols/config:** final type deriving `MetaSelectionSource`, constructor from MIME type + `GBytes`.
- **Dependencies/integration/risks/study notes:** used by selection ownership/transfer APIs for clipboard-like payloads. Risk: MIME/content validation errors surfaced through `GError`.

## FILE: `sources/desktop/mutter/src/meta/meta-selection-source.h`
- **Purpose:** Abstract selection data provider interface (clipboard/primary/dnd backends).
- **Important symbols/config:** `MetaSelectionType` enum, vfuncs for activation, mimetypes, async read/finish; wrapper APIs and active-state query.
- **Dependencies/integration/risks/study notes:** plugs into `MetaSelection` broker object. Risk: async contract and stream ownership errors can deadlock or truncate transfers.

## FILE: `sources/desktop/mutter/src/meta/meta-selection.h`
- **Purpose:** Selection manager for ownership and data transfer by selection type.
- **Important symbols/config:** create with `MetaDisplay`, set/unset owner, query mimetypes, async transfer/finish API.
- **Dependencies/integration/risks/study notes:** coordinates display-side clipboard/primary/dnd semantics via `MetaSelectionSource`. Risk: owner replacement races and cancellation behavior need careful handling.

## FILE: `sources/desktop/mutter/src/meta/meta-settings.h`
- **Purpose:** Minimal public settings queries for UI scale and font DPI.
- **Important symbols/config:** `meta_settings_get_ui_scaling_factor`, `meta_settings_get_font_dpi`.
- **Dependencies/integration/risks/study notes:** settings object comes from backend; used by UI/layout/render scaling decisions. Risk: stale reads during live config changes if not signaled/observed elsewhere.

## FILE: `sources/desktop/mutter/src/meta/meta-shaped-texture.h`
- **Purpose:** Texture abstraction supporting shape/mask and optional mipmap creation for window content.
- **Important symbols/config:** set mipmap policy, get `MetaMultiTexture`, set mask texture, extract cairo image for clip.
- **Dependencies/integration/risks/study notes:** links Cogl/Clutter/cairo and multi-texture formats. Risk: readback (`get_image`) and mipmaps have performance/memory cost tradeoffs.

## FILE: `sources/desktop/mutter/src/meta/meta-sound-player.h`
- **Purpose:** Sound playback helper for theme/file sounds.
- **Important symbols/config:** final type and two play APIs (`from_theme`, `from_file`) with cancellable.
- **Dependencies/integration/risks/study notes:** accessible via `MetaDisplay`; integrates feedback sounds for WM events. Risk: async cancellation and backend availability differences across environments.

## FILE: `sources/desktop/mutter/src/meta/meta-stage.h`
- **Purpose:** Custom final `ClutterStage` subtype used by Mutter.
- **Important symbols/config:** type declaration only.
- **Dependencies/integration/risks/study notes:** scene-root integration point for compositor. Study note: behavior extensions are implementation-only, not visible in header.

## FILE: `sources/desktop/mutter/src/meta/meta-startup-notification.h`
- **Purpose:** Startup sequence tracking and launcher creation API.
- **Important symbols/config:** `MetaStartupNotification` and derivable `MetaStartupSequence`, sequence getters (id/name/workspace/timestamp/icon/app-id/wmclass), completion API.
- **Dependencies/integration/risks/study notes:** ties launch context to focus/activation UX and app startup feedback. Risk: stale/uncompleted sequences can mislead shell indicators.

## FILE: `sources/desktop/mutter/src/meta/meta-wayland-client.h`
- **Purpose:** Represents/manages compositor-launched Wayland client subprocesses.
- **Important symbols/config:** spawn via `new_subprocess`, fetch subprocess/pid, ownership check for `MetaWindow`.
- **Dependencies/integration/risks/study notes:** depends on context/display/window abstractions and GSubprocess. Risk: ownership checks across process/window lifetime races.

## FILE: `sources/desktop/mutter/src/meta/meta-wayland-compositor.h`
- **Purpose:** Public handle to Wayland compositor instance and native `wl_display`.
- **Important symbols/config:** getter from `MetaContext`, getter for `struct wl_display*`.
- **Dependencies/integration/risks/study notes:** bridge between high-level context and low-level Wayland server internals. Risk: exposing raw pointer requires strict lifetime discipline by consumers.

## FILE: `sources/desktop/mutter/src/meta/meta-wayland-surface.h`
- **Purpose:** Public type for Wayland surface with link to backing `MetaWindow`.
- **Important symbols/config:** final type, `meta_wayland_surface_get_window`.
- **Dependencies/integration/risks/study notes:** integration boundary for protocol surface to WM entity mapping. Risk: mapping may be null/invalid during teardown transitions.

## FILE: `sources/desktop/mutter/src/meta/meta-window-actor.h`
- **Purpose:** Scene-graph actor wrapper for a window’s rendered representation.
- **Important symbols/config:** get bound `MetaWindow`/texture, visibility sync, destruction state, snapshot APIs (`get_image`, `paint_to_content`), freeze/thaw.
- **Dependencies/integration/risks/study notes:** compositor/plugin animations operate heavily on this type. Risks: freeze/thaw imbalance and expensive readback/snapshot usage.

## FILE: `sources/desktop/mutter/src/meta/meta-window-config.h`
- **Purpose:** Mutable object describing window geometry/state proposals/configuration.
- **Important symbols/config:** rect/position/size getters/setters, `is_initial`, fullscreen flag.
- **Dependencies/integration/risks/study notes:** likely used during configure/placement flows and protocol negotiation. Risk: inconsistent partial updates (rect vs position/size) if callers mix APIs carelessly.

## FILE: `sources/desktop/mutter/src/meta/meta-window-group.h`
- **Purpose:** Final Clutter actor grouping window actors.
- **Important symbols/config:** type declaration only.
- **Dependencies/integration/risks/study notes:** key layer in scene graph composition ordering. Study note: operational semantics are implementation-side.

## FILE: `sources/desktop/mutter/src/meta/meta-workspace-manager.h`
- **Purpose:** API for workspace collection, active workspace, ordering, and layout overrides.
- **Important symbols/config:** get list/count/by-index, append/remove/reorder, active index/object, grid layout override and query.
- **Dependencies/integration/risks/study notes:** works with display/prefs/workspace objects; consumed by shell workspace UI/actions. Risk: layout override settings can desync user expectations if not reset/coordinated.

## FILE: `sources/desktop/mutter/src/meta/meta-x11-display.h`
- **Purpose:** X11-specific display bridge for event hooks, root display access, and X window mapping.
- **Important symbols/config:** access X `Display`/root `Window`, add/remove event callbacks, redirect windows, map `MetaWindow` to XID, get X11 display from `MetaDisplay`.
- **Dependencies/integration/risks/study notes:** optional Xwayland/X11 integration path. Risks: callback lifetime management and threading assumptions with X event loop.

## FILE: `sources/desktop/mutter/src/meta/meta-x11-group.h`
- **Purpose:** X11 window-group APIs for group lookup and enumeration.
- **Important symbols/config:** `meta_window_x11_get_group`, `meta_group_list_windows`.
- **Dependencies/integration/risks/study notes:** depends on X11-specific forward types. Risk: nullable group return requires caller null-handling.

## FILE: `sources/desktop/mutter/src/meta/meta-x11-types.h`
- **Purpose:** Forward declarations for X11-facing public types.
- **Important symbols/config:** `MetaX11Display`, `MetaGroup`.
- **Dependencies/integration/risks/study notes:** reduces include coupling across X11 headers. Risk is low; primarily compile-time dependency hygiene.

## FILE: `sources/desktop/mutter/src/meta/prefs.h`
- **Purpose:** Global preferences API and keybinding/action enums tied to GSettings-backed behavior.
- **Important symbols/config:** `MetaPreference` enum (“keep in sync” note), listener registration, many getters/setters, very large `MetaKeyBindingAction`, flags, handler typedef.
- **Dependencies/integration/risks/study notes:** central policy/config layer affecting focus/workspaces/input/window actions. Risks: schema-enum drift, large static action enum maintenance burden, global-state test complexity.

## FILE: `sources/desktop/mutter/src/meta/types.h`
- **Purpose:** Core forward-declaration header for major public types.
- **Important symbols/config:** opaque structs for backend/context/display/window/workspace/etc.
- **Dependencies/integration/risks/study notes:** foundational include to avoid heavy header dependency chains. Risk: adding/removing forward declarations affects API compile ergonomics.

## FILE: `sources/desktop/mutter/src/meta/util.h`
- **Purpose:** Misc utility API: fatal/bug logging, debug paint flags, hashes, string helpers, async fd byte reads, accelerator name formatting.
- **Important symbols/config:** `MetaDebugPaintFlag`, topic add/remove helpers, `meta_read_bytes` async pair.
- **Dependencies/integration/risks/study notes:** used cross-cutting across core and compositor/debug subsystems. Risks: low-level utilities can become hidden dependency sink; async fd reading must handle lifecycle/cancellation carefully.

## FILE: `sources/desktop/mutter/src/meta/window.h`
- **Purpose:** Primary public `MetaWindow` API for geometry, focus/state transitions, workspace/monitor movement, stacking, constraints, and capability queries.
- **Important symbols/config:** key enums (`MetaWindowType`, maximize flags, client type), very broad methods (activate/move/resize/maximize/fullscreen/kill/focus/grab ops/work areas/external constraints/inhibit mapping/etc.).
- **Dependencies/integration/risks/study notes:** central integration object across display/compositor/workspace/plugin/input/protocol layers. Risks: huge mutable surface means high regression potential; timestamp correctness and state transition ordering are critical.

## FILE: `sources/desktop/mutter/src/meta/workspace.h`
- **Purpose:** Public workspace API for indexing, activation, window listing, workarea computation, and neighbor navigation.
- **Important symbols/config:** `meta_workspace_activate[_with_focus]`, workarea getters, built-in strut setter, neighbor by motion direction.
- **Dependencies/integration/risks/study notes:** used by display/workspace-manager/window placement flows. Risk: strut/workarea calculations depend on accurate edge/monitor metadata and can regress layout behavior.

