# Research: sources/desktop/kwin/src/org.kde.KWin.VirtualDesktopManager.xml

Source group: `group-011231-bfa5bfd6b4a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/main.h`
- **Purpose:** Defines `KWin::Application`, the core process object for KWin startup/shutdown, config, platform/session wiring, and high-level subsystem creation/destruction.
- **Important symbols/config:** `Application` lifecycle methods (`start()`, `performStartup()`), config handles (`config`, `kxkbConfig`, `inputConfig`, `kdeglobals`), X11 properties behind `KWIN_BUILD_X11`, feature toggles (`supportsLockScreen`, `supportsGlobalShortcuts`, activities).
- **Dependencies:** Qt app framework, KConfig (`KSharedConfigPtr`), optional XCB, plus KWin subsystems (`OutputBackend`, `Session`, `PluginManager`, `InputMethod`, `WorkspaceScene`, etc.).
- **Integration role:** Base class used by concrete entrypoints (e.g., Wayland app) to initialize compositor, workspace, input stack, plugins, and platform-specific features.
- **Risks:** Many raw/nullable subsystem pointers and strict teardown order requirements; compile-time feature flags create divergent code paths; X11 connection/root window must be set before X11-dependent usage.
- **Study notes:** Track where each `create*`/`destroy*` function is implemented and verify signal emission order (`workspaceCreated`, `x11ConnectionAboutToBeDestroyed`) across shutdown paths.

### `sources/desktop/kwin/src/main_wayland.cpp`
- **Purpose:** Wayland executable entrypoint and `ApplicationWayland` implementation.
- **Important symbols/config:** `bumpNofileLimit()`/`restoreNofileLimit()`, CLI options (backend selection, socket FDs, Xwayland, lockscreen/global-shortcuts, locale1), backend factory switch (DRM/X11-windowed/Wayland-windowed/Virtual), `performStartup()` sequencing.
- **Dependencies:** Wayland server/display, compositor/workspace/input subsystems, Xwayland (optional), `KCrash`, `KSignalHandler`, `QProcess`, `QDBus`.
- **Integration role:** Wires environment setup, signal handling, backend/session creation, Wayland socket registration, optional Xwayland startup, and session/app launching.
- **Risks:** FD parsing/ownership and CLOEXEC correctness are critical; backend auto-selection by env vars may surprise users; startup/teardown ordering is fragile (effects/Xwayland/workspace/input).
- **Study notes:** Verify command-line precedence interactions and behavior when both socket-name and socket-fd are supplied.

### `sources/desktop/kwin/src/main_wayland.h`
- **Purpose:** Declares `ApplicationWayland`, Wayland-specific subclass of `Application`.
- **Important symbols/config:** Xwayland control setters (`setStartXwayland`, listen FDs/display/xauthority/env/fd passing), session/app/input-method startup args, `performStartup()`.
- **Dependencies:** `main.h`, `KConfigWatcher`, optional `Xwl::Xwayland`, `FileDescriptor`.
- **Integration role:** Holds per-process startup state parsed in `main()` and consumed during startup.
- **Risks:** State is mutable until startup; wrong ordering of setter usage can silently change runtime behavior.
- **Study notes:** Trace where each setter is called from CLI parsing to ensure full coverage in tests.

### `sources/desktop/kwin/src/mousebuttons.cpp`
- **Purpose:** Translates between Linux evdev button codes and `Qt::MouseButton`.
- **Important symbols/config:** `s_buttonToQtMouseButton`, `qtMouseButtonToButton()`, `buttonToQtMouseButton()`.
- **Dependencies:** `linux/input-event-codes.h`, Qt `QHash`.
- **Integration role:** Normalizes button state handling in input paths.
- **Risks:** Reverse lookup via `QHash::key()` can return `0` for unmapped Qt buttons; unknown kernel codes collapse to `Qt::ExtraButton24`.
- **Study notes:** Confirm callers only require coarse “pressed or not” semantics for high extra buttons.

### `sources/desktop/kwin/src/mousebuttons.h`
- **Purpose:** Public declarations for mouse button conversion helpers.
- **Important symbols/config:** `qtMouseButtonToButton`, `buttonToQtMouseButton`.
- **Dependencies:** Qt namespace types.
- **Integration role:** Shared utility API for input components.
- **Risks:** Minimal; behavior caveats are in cpp defaults.
- **Study notes:** Check include usage to ensure consistent mapping across backends.

### `sources/desktop/kwin/src/multigpuswapchain.cpp`
- **Purpose:** Implements cross-GPU copy swapchain for scanout-compatible buffers via Vulkan or EGL.
- **Important symbols/config:** `MultiGpuSwapchain::create()`, `chooseFormat()`, copy paths `copyWithVulkan()`/`copyWithEGL()`, damage reuse via `DamageJournal`, reset handling (`handleGpuReset`, `needsRecreation`).
- **Dependencies:** DRM formats/devices, `RenderDevice`, Vulkan/EGL swapchain abstractions, sync fences (`FileDescriptor`, `SyncReleasePoint`), render-time queries.
- **Integration role:** Bridges render device output to target DRM device when direct scanout/rendering device differ.
- **Risks:** Context/queue ownership transitions are delicate; GPU reset/device removal invalidates resources; partial-damage logic must stay correct with buffer age.
- **Study notes:** Validate fence propagation end-to-end (import sync, completion fd, release point) and behavior when damage is empty.

### `sources/desktop/kwin/src/multigpuswapchain.h`
- **Purpose:** Declares `MultiGpuSwapchain` API and state.
- **Important symbols/config:** `Ret` (buffer+sync+releasePoint), `create()` guidance comment about migration/perf risks, `resetDamageTracking()`, `needsRecreation()`.
- **Dependencies:** DRM format map, region/damage journal, EGL/Vulkan forward declarations.
- **Integration role:** Abstraction consumed by output composition/presentation code.
- **Risks:** Lifetime and pointer validity (`RenderDevice*`, `DrmDevice*`) are externally managed.
- **Study notes:** Map callers that recreate swapchain when `needsRecreation()` flips true.

### `sources/desktop/kwin/src/net.hadess.SensorProxy.xml`
- **Purpose:** D-Bus introspection spec for `net.hadess.SensorProxy` and `.Compass`.
- **Important symbols/config:** Sensor availability/reading properties; claim/release methods for accelerometer/light/proximity/compass.
- **Dependencies:** External sensor-proxy service contract.
- **Integration role:** Defines runtime API KWin can bind to for orientation/light/proximity features.
- **Risks:** Clients must correctly claim/release to avoid power drain; property semantics are service-defined strings/numbers.
- **Study notes:** Match orientation string vocabulary with KWin orientation enums/converters.

### `sources/desktop/kwin/src/netinfo.cpp`
- **Purpose:** Implements X11 EWMH/NETWM root and window protocol handling.
- **Important symbols/config:** `RootInfo::create/destroy`, supported NET properties/types/states/actions, handlers for activate/restack/close/move-resize/ping/showing-desktop, `WinInfo::changeState`.
- **Dependencies:** XCB, NETWM, `Workspace`, `VirtualDesktopManager`, `X11Window`, `WaylandWindow`.
- **Integration role:** Translates external X11 client requests on root/window properties into workspace/window operations.
- **Risks:** Activation security/policy correctness is critical; root support window creation/lowering failure can break compliance.
- **Study notes:** Review `changeActiveWindow()` source trust logic (`FromApplication` vs `FromTool`) and timestamp checks.

### `sources/desktop/kwin/src/netinfo.h`
- **Purpose:** Declarations for `RootInfo` and `WinInfo`.
- **Important symbols/config:** `#error` guard for non-X11 builds, singleton accessor `rootInfo()`, NET override hooks.
- **Dependencies:** `NETWM`, XCB, X11-only build config.
- **Integration role:** Public interface for NETWM bridge.
- **Risks:** X11-only header; accidental inclusion in non-X11 paths is compile-time fatal by design.
- **Study notes:** Confirm singleton lifecycle (`create/destroy`) is aligned with X11 connection lifetime.

### `sources/desktop/kwin/src/onscreennotification.cpp`
- **Purpose:** Implements QML-based on-screen notification widget with hover fade behavior.
- **Important symbols/config:** `OnScreenNotification`, timer-driven auto-hide, `OnScreenNotificationInputEventSpy`, QML path from config group `OnScreenNotification/QmlPath`.
- **Dependencies:** Qt Quick/QML, KConfig, input event spy system.
- **Integration role:** Runtime OSD component used by higher-level `OSD` helper.
- **Risks:** If QML load fails, notification silently no-ops; input spy lifecycle must be cleaned when hidden.
- **Study notes:** Check behavior when timeout is `0` and when pointer enters/leaves notification during hide animation.

### `sources/desktop/kwin/src/onscreennotification.h`
- **Purpose:** API for on-screen notification state and bindings.
- **Important symbols/config:** Q_PROPERTIES (`visible`, `message`, `iconName`, `timeout`), QML/context setup hooks, pointer-hover handling.
- **Dependencies:** QObject, KSharedConfig, QQml classes.
- **Integration role:** Bindable model for notification QML.
- **Risks:** Requires both config and engine to be set before first show.
- **Study notes:** Ensure ownership of `m_mainItem` and destruction path for `QQuickWindow` is stable.

### `sources/desktop/kwin/src/options.cpp`
- **Purpose:** Implements `Options` runtime settings model, load/reload logic, and string-to-enum command parsing.
- **Important symbols/config:** `loadConfig()`, `syncFromKcfgc()`, many setter side-effects (e.g., autoRaise implies clickRaise), config watcher reactions (`KDE/AnimationDurationFactor`, `Xwayland`).
- **Dependencies:** `Settings` (kcfg), `Workspace`, KConfig, optional `KCMRULES` compile mode.
- **Integration role:** Central policy/state source for focus, snapping, mouse commands, Xwayland behavior, compositing defaults.
- **Risks:** Complex interdependent setters can cause subtle state coupling; env override `KWIN_COMPOSE` bypasses config backend choice.
- **Study notes:** Audit invariants across focus policy + auto-raise + focus stealing prevention transitions.

### `sources/desktop/kwin/src/options.h`
- **Purpose:** Declares `Options` properties, enums, defaults, and signals.
- **Important symbols/config:** Large Q_PROPERTY surface exported to QML/DBus-adjacent logic; enums for focus/placement/operations/mouse commands/Xwayland policies.
- **Dependencies:** `main.h`, renderloop/compositing types, KConfigWatcher.
- **Integration role:** Global configuration object (`extern Options *options`) consumed broadly by workspace/input/UI.
- **Risks:** API consistency issues worth scrutiny: `cornerBarrier` property typed `int` but stored/set as bool; `opMaxButtonLeftClick` default initialized from `defaultOperationMaxButtonRightClick()`.
- **Study notes:** Validate these two potential mismatches against intended behavior and upstream issue history.

### `sources/desktop/kwin/src/org.freedesktop.DBus.Properties.xml`
- **Purpose:** Standard D-Bus `org.freedesktop.DBus.Properties` interface definition.
- **Important symbols/config:** `Get`, `GetAll`, `Set`, `PropertiesChanged`; Qt type-name annotations for `a{sv}` maps.
- **Dependencies:** Standard DBus contract.
- **Integration role:** Reused introspection schema for property-capable DBus objects.
- **Risks:** None specific; correctness depends on implementation side.
- **Study notes:** Ensure generated/adapted bindings preserve QVariantMap annotations.

### `sources/desktop/kwin/src/org.freedesktop.a11y.xml`
- **Purpose:** D-Bus interface spec for assistive-technology keyboard monitoring/grabbing.
- **Important symbols/config:** `GrabKeyboard`, `WatchKeyboard`, `SetKeyGrabs`, `KeyEvent` signal payload semantics.
- **Dependencies:** External a11y manager contract and XKB key/mask semantics.
- **Integration role:** Contract for compositor-to-AT keyboard event mediation.
- **Risks:** High sensitivity/security impact if grabs leak or suppress normal input incorrectly.
- **Study notes:** Verify per-client lifetime cleanup when DBus connection closes.

### `sources/desktop/kwin/src/org.kde.KWin.InputDeviceManager.xml`
- **Purpose:** DBus API for enumerating and monitoring input devices.
- **Important symbols/config:** `devicesSysNames`, `ListPointers/Keyboards/Touch`, `deviceAdded/deviceRemoved`.
- **Dependencies:** KWin input device manager implementation.
- **Integration role:** External tooling/clients can inspect device topology.
- **Risks:** Sysname stability and hotplug race handling.
- **Study notes:** Check whether `devicesSysNames` ordering is stable across sessions.

### `sources/desktop/kwin/src/org.kde.KWin.Plugins.xml`
- **Purpose:** DBus control surface for KWin plugins.
- **Important symbols/config:** `LoadedPlugins`, `AvailablePlugins`, `LoadPlugin`, `UnloadPlugin`.
- **Dependencies:** Plugin manager implementation.
- **Integration role:** Runtime plugin management by scripts/tools.
- **Risks:** Dynamic load/unload can destabilize state if plugin lifecycle hooks are weak.
- **Study notes:** Confirm expected behavior when unloading active-effect-like plugins.

### `sources/desktop/kwin/src/org.kde.KWin.Session.xml`
- **Purpose:** DBus session-management interface for KWin.
- **Important symbols/config:** `setState`, `loadSession`, `aboutToSaveSession`, `finishSaveSession`, `quit`, `closeWaylandWindows`.
- **Dependencies:** Session management subsystem.
- **Integration role:** Coordinates compositor behavior with desktop/session manager.
- **Risks:** State transitions during shutdown/save are timing-sensitive.
- **Study notes:** Validate `closeWaylandWindows` semantics before hard quit paths.

### `sources/desktop/kwin/src/org.kde.KWin.VirtualDesktopManager.xml`
- **Purpose:** DBus API for virtual desktop model and mutations.
- **Important symbols/config:** properties `count/current/rows/navigationWrappingAround/desktops`; signals for desktop lifecycle and updates; mutators create/remove/rename.
- **Dependencies:** Virtual desktop manager implementation.
- **Integration role:** External control and observation of desktop topology.
- **Risks:** ID vs position consistency and race conditions during rapid updates.
- **Study notes:** Ensure custom Qt DBus type annotations match registered metatypes.

### `sources/desktop/kwin/src/org.kde.KWin.xml`
- **Purpose:** Primary `org.kde.KWin` DBus interface.
- **Important symbols/config:** control methods (`reconfigure`, `killWindow`, desktop navigation, `replace`), diagnostics (`supportInformation`, window info query), showing-desktop property/signal.
- **Dependencies:** Core workspace/compositor services.
- **Integration role:** Main remote admin/control interface for KWin.
- **Risks:** `NoReply` fire-and-forget methods can hide failures.
- **Study notes:** Trace compatibility between integer desktop methods and newer desktop-ID APIs.

### `sources/desktop/kwin/src/org.kde.kappmenu.xml`
- **Purpose:** DBus interface for appmenu popup/reconfigure signaling.
- **Important symbols/config:** `showMenu`, `reconfigure`, signals `showRequest/menuShown/menuHidden`.
- **Dependencies:** Global menu integration components.
- **Integration role:** Connects appmenu requesters and KWin/menu host behavior.
- **Risks:** Service/object path validity from clients is untrusted input.
- **Study notes:** Check coordinate space assumptions for `showMenu(x,y)`.

### `sources/desktop/kwin/src/org.kde.kwin.Compositing.xml`
- **Purpose:** DBus introspection for compositing state and reinit.
- **Important symbols/config:** properties for active/possible/reason/OpenGL state/type/interfaces; `compositingToggled`; `reinitialize`.
- **Dependencies:** Compositor backend capabilities.
- **Integration role:** External diagnostics and compositor restart hook.
- **Risks:** Reinitialize path must be robust under GPU failure.
- **Study notes:** Correlate `compositingType` strings with `CompositingType` enum values.

### `sources/desktop/kwin/src/org.kde.kwin.Effects.xml`
- **Purpose:** DBus interface for effect inspection/control.
- **Important symbols/config:** list properties, load/unload/toggle/reconfigure methods, support/debug info methods.
- **Dependencies:** Effects subsystem.
- **Integration role:** Runtime effect administration and scripting entrypoint.
- **Risks:** On-demand loading and toggling can expose lifecycle bugs in effects.
- **Study notes:** Note method `debug` has duplicate arg name `name`; verify codegen tolerance.

### `sources/desktop/kwin/src/osd.cpp`
- **Purpose:** Thin global helper API for showing/hiding OSD notifications.
- **Important symbols/config:** lazy singleton `osd()`, `show()` overloads, thread hop to GUI thread via `QTimer::singleShot`, `hide(HideFlags)`.
- **Dependencies:** `OnScreenNotification`, `workspace()`, scripting QML engine.
- **Integration role:** Convenience façade used by diverse components to emit user-facing OSD.
- **Risks:** Static singleton lifetime tied to workspace/QCoreApplication lifetime.
- **Study notes:** Verify thread-hop path cannot recurse indefinitely during shutdown.

### `sources/desktop/kwin/src/osd.h`
- **Purpose:** Public OSD helper declarations.
- **Important symbols/config:** `show` overloads, `HideFlag::SkipCloseAnimation`, `HideFlags`.
- **Dependencies:** Qt core types.
- **Integration role:** Stable lightweight API around OSD service.
- **Risks:** None beyond underlying notification implementation.
- **Study notes:** Check call sites for ambiguity between `show(message, int)` and `show(message, icon)` overloads.

### `sources/desktop/kwin/src/outline.cpp`
- **Purpose:** Implements outline visualization for move/resize feedback via QML window.
- **Important symbols/config:** `Outline` geometry/active state, `OutlineVisual::show/hide`, config key `Outline/QmlPath`.
- **Dependencies:** QML engine from scripting subsystem, `QStandardPaths`, KConfig.
- **Integration role:** UI feedback primitive used by workspace/effects during interactive geometry changes.
- **Risks:** If QML file missing or invalid, outline silently unavailable; repeated show/hide creates/destroys quick window.
- **Study notes:** Confirm `__kwin_outline` property usage in scene/effects filtering.

### `sources/desktop/kwin/src/outline.h`
- **Purpose:** Declarations for outline model (`Outline`) and renderer helper (`OutlineVisual`).
- **Important symbols/config:** Q_PROPERTIES (`geometry`, `visualParentGeometry`, `unifiedGeometry`, `active`), show/hide APIs.
- **Dependencies:** `Rect` type, QObject, QQml forward declarations.
- **Integration role:** Exposes outline state to QML and workspace logic.
- **Risks:** Visual helper lifetime is manual (`unique_ptr`) and lazily initialized.
- **Study notes:** Track who owns a single `Outline` instance and how concurrent show requests are serialized.

### `sources/desktop/kwin/src/outputconfigurationstore.cpp`
- **Purpose:** Persistent store + generator for output layouts/configs (`kwinoutputconfig.json`), including matching, fallback generation, mirroring, and auto-rotation adjustments.
- **Important symbols/config:** `queryConfig`, `storeConfig`, `findOutputIndex` matching heuristics (EDID id/hash, MST path, connector), `generateConfig`, `chooseMode`, `chooseScale`, `load/save` JSON schema (`outputs` + `setups`).
- **Dependencies:** Backend output model, ICC profile loading, KScreen integration fallback, input devices (lid detection), orientation sensor enums.
- **Integration role:** Central policy engine for restoring or generating sane display configurations across reconnects and hardware changes.
- **Risks:** Heuristic matching can mis-associate outputs on similar monitors; JSON repair logic may drop setups; scale/mode heuristics may pick surprising defaults.
- **Study notes:** High-value area for regression tests: duplicated monitors, MST docks, lid-close transitions, mirroring scale/offset math, and pre-6.6.5 mode-flag fallback.

### `sources/desktop/kwin/src/outputconfigurationstore.h`
- **Purpose:** Declares `OutputConfigurationStore` interface and persisted structs.
- **Important symbols/config:** `ConfigType` (Preexisting/Generated), `OutputState`, `SetupState`, `Setup`, querying/storing APIs, auto-rotate/brightness checks.
- **Dependencies:** `BackendOutput` and related output config types.
- **Integration role:** Contract used by output backend/session management for config restore and persistence.
- **Risks:** Struct growth increases migration complexity for JSON compatibility.
- **Study notes:** Keep schema evolution docs aligned with load-time fallback behavior.

### `sources/desktop/kwin/src/placeholderinputeventfilter.cpp`
- **Purpose:** Input filter for placeholder-output state that swallows most input.
- **Important symbols/config:** All pointer/touch events return `true`; `keyboardKey` allows only media keys to pass (`!isMediaKey` consumed).
- **Dependencies:** Input event types, key classification utility.
- **Integration role:** Prevents normal interaction when only placeholder output is active while still permitting hardware media controls.
- **Risks:** Over-filtering can make recovery paths inaccessible if media-key classification is incomplete.
- **Study notes:** Verify filter order (`InputFilterOrder::PlaceholderOutput`) relative to lockscreen/emergency handlers.

### `sources/desktop/kwin/src/placeholderinputeventfilter.h`
- **Purpose:** Declarations for placeholder input filter overrides.
- **Important symbols/config:** overrides for pointer/button/axis/keyboard/touch handlers.
- **Dependencies:** `input.h` filter base class.
- **Integration role:** Plug-in filter component in input chain.
- **Risks:** None beyond cpp behavior.
- **Study notes:** Confirm all relevant event categories are covered (tablet/gesture paths if present elsewhere).

### `sources/desktop/kwin/src/placeholderoutput.cpp`
- **Purpose:** Implements a dummy `BackendOutput` used as placeholder with inhibited render loop.
- **Important symbols/config:** Constructor creates synthetic mode at 60Hz, marks output as `placeholder`, enabled state toggled off in destructor.
- **Dependencies:** `BackendOutput`, `RenderLoop`, `OutputMode`.
- **Integration role:** Keeps compositor/output model alive when no real desktop outputs are available.
- **Risks:** Placeholder naming is fixed (`Placeholder-1`); any assumptions of uniqueness need external handling.
- **Study notes:** Check how placeholder output interacts with output config store (it is explicitly filtered there).

### `sources/desktop/kwin/src/placeholderoutput.h`
- **Purpose:** Declaration for `PlaceholderOutput`.
- **Important symbols/config:** overrides `testPresentation`, `present`, and `renderLoop`.
- **Dependencies:** backend output interfaces.
- **Integration role:** Exposes placeholder implementation to backend/output management.
- **Risks:** `present/testPresentation` hard-false behavior must be tolerated by callers.
- **Study notes:** Confirm caller paths correctly branch when presentation is unsupported.

