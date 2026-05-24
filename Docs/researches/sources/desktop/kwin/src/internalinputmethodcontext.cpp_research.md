# Research: sources/desktop/kwin/src/internalinputmethodcontext.cpp

Source group: `group-011230-52c39f9bb08c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/input.h`
- **Purpose:** Core input routing API (`InputRedirection`) plus base abstractions for filters (`InputEventFilter`) and per-device focus handlers (`InputDeviceHandler`).
- **Important symbols/config:** `InputRedirection` singleton (`KWIN_SINGLETON`), filter ordering enum `InputFilterOrder::Order`, typed event pass-through methods `processFilters()` (short-circuit) and `processSpies()` (observe-all), device capability flags (`m_hasKeyboard`, `m_hasPointer`, etc.), optional lockscreen filter behind `KWIN_BUILD_SCREENLOCKER`.
- **Dependencies:** Workspace/window model, Wayland seat/devices, shortcut manager, config watcher (`KConfigWatcher`), keyboard/pointer/tablet/touch redirection classes.
- **Integration role:** Central hub every backend/device feeds into; downstream modules (shortcuts, effects, lockscreen, IM, DnD, decorations, internal windows) plug via filters/spies.
- **Risks/study notes:** Filter order is behavior-critical; ownership/lifetime is mixed raw + `unique_ptr`; singleton/global access (`input()`) increases coupling.

### `sources/desktop/kwin/src/input_event.cpp`
- **Purpose:** Translation unit for input event structs.
- **Important symbols/config:** Only includes `input_event.h`; no logic.
- **Integration role:** Keeps event type definitions in a dedicated TU for build/link organization.
- **Risks/study notes:** None functionally; changes belong in header.

### `sources/desktop/kwin/src/input_event.h`
- **Purpose:** Defines typed event payload structs for all input classes (pointer/keyboard/touch/gesture/tablet/switch).
- **Important symbols/config:** `KeyboardKeyEvent`, `Pointer*Event`, `Tablet*Event`, timestamps in `std::chrono::microseconds`, fields for modifiers relevant to global shortcuts.
- **Dependencies:** `input.h` enums/types, `InputDevice`, `InputDeviceTabletTool`, Qt types.
- **Integration role:** Shared contract between backends, spies, filters, and redirection handlers.
- **Risks/study notes:** Struct layout changes are high-impact across many consumers; naming differs slightly (`timestamp` vs `time`) by event type.

### `sources/desktop/kwin/src/input_event_spy.cpp`
- **Purpose:** Default no-op implementations for `InputEventSpy`.
- **Important symbols/config:** Destructor auto-uninstalls spy from `InputRedirection` if `input()` exists.
- **Dependencies:** `input.h` for uninstall call.
- **Integration role:** Convenience base so derived spies override only needed hooks.
- **Risks/study notes:** Auto-uninstall relies on singleton availability during teardown ordering.

### `sources/desktop/kwin/src/input_event_spy.h`
- **Purpose:** Non-filtering observer interface for all input events.
- **Important symbols/config:** Virtual hook set mirrors filter/event coverage; no return values (cannot consume events).
- **Dependencies:** Forward declarations of all event structs.
- **Integration role:** Used for telemetry/state tracking (modifiers, repeats, lid switch, cursor hide, user activity, etc.) before filters run.
- **Risks/study notes:** Spy side effects must stay lightweight to avoid input latency.

### `sources/desktop/kwin/src/inputmethod.cpp`
- **Purpose:** Implements Wayland input method v1 orchestration and virtual keyboard lifecycle.
- **Important symbols/config:** `VirtualKeyboardVisibility` policy, panel visibility logic, v2/v3 text-input bridging, preedit buffering (`preedit`, `m_pendingText`), crash-restart backoff (`m_inputMethodCrashTimer`, max 5/20s), environment shaping (`WAYLAND_SOCKET`, `QT_QPA_PLATFORM`, `MALIIT_ENABLE_ANIMATIONS`).
- **Dependencies:** `InputRedirection`, `InternalInputMethodContext`, Wayland seat/textinput/inputmethod interfaces, `InputPanelV1Window`, effects keyboard grab, xkb mapping.
- **Integration role:** Bridge among focused client, IM process, internal context, and on-screen panel; translates protocol differences (v1 IM to v2/v3 text-input).
- **Risks/study notes:** Complex fallback paths (text commit vs synthetic key events), protocol semantic mismatches (`deleteSurroundingText`), and focus/panel race sensitivity.

### `sources/desktop/kwin/src/inputmethod.h`
- **Purpose:** Public QObject API/state for input method manager.
- **Important symbols/config:** Signals for active/visible/mode/panel/window state, `ForwardModifiersForce`, slots for text-input and input-context events.
- **Dependencies:** `input_event.h`, `textinput_v2.h`, `InternalInputMethodContext`.
- **Integration role:** Entry point for app-wide IM control (`kwinApp()->inputMethod()`).
- **Risks/study notes:** Many responsibilities in one class; protocol and UI state are tightly coupled.

### `sources/desktop/kwin/src/inputpanelv1integration.cpp`
- **Purpose:** Registers input-panel-v1 shell interface and creates panel windows.
- **Important symbols/config:** `InputPanelV1Interface`, `windowCreated` emission with new `InputPanelV1Window`.
- **Dependencies:** Wayland display/server, inputmethod v1 API.
- **Integration role:** Factory glue between protocol surfaces and KWin window objects.
- **Risks/study notes:** Minimal; correctness depends on window lifecycle in `InputPanelV1Window`.

### `sources/desktop/kwin/src/inputpanelv1integration.h`
- **Purpose:** Declaration of integration/factory class for input panel v1.
- **Important symbols/config:** `createWindow(InputPanelSurfaceV1Interface *)`.
- **Integration role:** Hooked into shell integration framework.
- **Risks/study notes:** None beyond factory behavior.

### `sources/desktop/kwin/src/inputpanelv1window.cpp`
- **Purpose:** Window implementation for virtual keyboard/overlay panel placement and visibility.
- **Important symbols/config:** Modes (`VirtualKeyboard`, `Overlay`), `maybeShow()` gate with `m_allowed` + `m_requestedToBeShown`, geometry logic against maximize/fullscreen areas and cursor rectangle, scale-resync timer.
- **Dependencies:** Workspace/output geometry, surface mapping state, `InputMethod` cursor and panel callbacks.
- **Integration role:** Concrete UI surface controlled by `InputMethod`; updates overlap/virtual-keyboard geometry effects.
- **Risks/study notes:** Placement math is policy-sensitive; hidden/mapped transitions and rescaling timers can cause subtle visual races.

### `sources/desktop/kwin/src/inputpanelv1window.h`
- **Purpose:** Interface for input panel window behavior/constraints.
- **Important symbols/config:** Non-interactive window overrides (`isMovable=false`, `wantsInput=false`), mode/query APIs, scale/transform hooks.
- **Integration role:** Specialized `WaylandWindow` subtype for IM panels.
- **Risks/study notes:** Hardcoded non-focus behavior must stay aligned with protocol expectations.

### `sources/desktop/kwin/src/internalinputmethodcontext.cpp`
- **Purpose:** Internal QPA input context for KWin-owned UI text input bridging.
- **Important symbols/config:** `isEnabled()` via `QGuiApplication::focusObject`, query/update propagation, preedit/commit/delete event synthesis to focused object, UTF-8 index conversion helper `indexFromWayland`.
- **Dependencies:** Qt input method APIs (`QPlatformInputContext`, `QInputMethodEvent`, query events).
- **Integration role:** Enables internal windows to participate in IM flow when no external text-input client protocol path exists.
- **Risks/study notes:** Index conversion correctness is critical for multi-byte text; minor typo/comment quality suggests recent/new code path.

### `sources/desktop/kwin/src/internalinputmethodcontext.h`
- **Purpose:** Declaration of internal IM context bridge class and signals.
- **Important symbols/config:** QPA overrides + handlers `handlePreeditText`, `handleCommitString`, `handleDeleteSurroundingText`.
- **Integration role:** Used by `InputMethod` as third backend alongside text-input-v2/v3.
- **Risks/study notes:** State fields (`m_cursor`, hints/purpose) appear partially unused in shown code.

### `sources/desktop/kwin/src/internalwindow.cpp`
- **Purpose:** Implements compositor-managed internal Qt windows as `Window` objects.
- **Important symbols/config:** Hit testing with mask/transparency properties, geometry sync via `QWindowSystemInterface`, decoration policy management, mapping/present path (`present()` + `InternalWindowFrame`), properties like `org_kde_ksld_emergency` and `__kwin_outline`.
- **Dependencies:** Workspace, decoration bridge, scene item, QWindow/QPA event system.
- **Integration role:** Lets KWin’s own UI surfaces participate in stacking, decoration, rendering, and input routing.
- **Risks/study notes:** QPA event injection and geometry feedback loops are delicate; dynamic properties are implicit contracts with callers.

### `sources/desktop/kwin/src/internalwindow.h`
- **Purpose:** Interface for internal window wrapper and presentation API.
- **Important symbols/config:** `InternalWindowFrame`, overrides for window semantics, `presented` signal.
- **Integration role:** Core type used when KWin-hosted windows are managed like normal windows.
- **Risks/study notes:** Semantics diverge from external clients (`acceptsFocus=false`, `wantsInput=false`), so caller assumptions must be explicit.

### `sources/desktop/kwin/src/keyboard_input.cpp`
- **Purpose:** Keyboard input pipeline implementation (state tracking, focus routing, repeat, modifiers, filters/spies).
- **Important symbols/config:** `KeyboardInputRedirection::processKey()`, `m_pressedKeys`/`m_filteredKeys`, key repeat spy, accessibility monitor gate, focus selection (`pickFocus`) with lockscreen/tabbox/window selection exceptions.
- **Dependencies:** Xkb, Wayland seat/keyboard, input method, workspace/effects, keyboard layout subsystem.
- **Integration role:** Converts raw key transitions into shared `KeyboardKeyEvent` and drives both compositor behavior and client delivery.
- **Risks/study notes:** Ordering between xkb updates, filters, and modifier forwarding is subtle; filtering must stay consistent to avoid stuck keys/modifier desync.

### `sources/desktop/kwin/src/keyboard_input.h`
- **Purpose:** Declaration for keyboard redirection component.
- **Important symbols/config:** APIs for pressed/filtered/unfiltered keys, reconfigure/update/process path, `ledsChanged` signal.
- **Integration role:** Consumed by `InputRedirection` and IM/layout/repeat modules.
- **Risks/study notes:** Filtered key tracking correctness is central for inhibition/shortcut behavior.

### `sources/desktop/kwin/src/keyboard_layout.cpp`
- **Purpose:** Keyboard layout switching UX, shortcuts, config watching, and DBus interface.
- **Important symbols/config:** Global shortcut actions (Meta+Alt+K/L), `SwitchMode` policy integration, OSD notification (`kbdLayoutChanged`), per-layout shortcut loading via translated action names.
- **Dependencies:** `Xkb`, `KeyboardLayoutSwitching::Policy`, KConfigWatcher, KGlobalAccel, DBus.
- **Integration role:** High-level layout control layer over xkb; exposes control and notifications to desktop components.
- **Risks/study notes:** Reliance on translated action names and DBus service naming is brittle across localization/config drift.

### `sources/desktop/kwin/src/keyboard_layout.h`
- **Purpose:** Declarations for layout manager and DBus adapter.
- **Important symbols/config:** `layoutChanged`, `layoutsReconfigured`, `KeyboardLayoutDBusInterface::LayoutNames`.
- **Integration role:** Public shape for layout control and external DBus clients (`org.kde.KeyboardLayouts`).
- **Risks/study notes:** DBus ABI stability matters for tooling/applets.

### `sources/desktop/kwin/src/keyboard_layout_switching.cpp`
- **Purpose:** Implements layout persistence/switching policies (Global, Desktop, Window, WinClass).
- **Important symbols/config:** `Policy::create()`, per-policy caches (`QHash` by desktop/window/app), session save/load hooks writing config keys with `LayoutDefault*`.
- **Dependencies:** Workspace activation events, virtual desktops, session manager, window application matching.
- **Integration role:** Decides which layout applies on focus/desktop/app changes.
- **Risks/study notes:** Cache invalidation and object lifetime (window/desktop destroy hooks) are critical; policy name strings are user-config entry points.

### `sources/desktop/kwin/src/keyboard_layout_switching.h`
- **Purpose:** Policy class declarations for layout switching strategies.
- **Important symbols/config:** Abstract `Policy`, concrete `GlobalPolicy`, `VirtualDesktopPolicy`, `WindowPolicy`, `ApplicationPolicy`.
- **Integration role:** Strategy layer selected by config (`SwitchMode`).
- **Risks/study notes:** Config key compatibility depends on stable policy `name()` values.

### `sources/desktop/kwin/src/keyboard_repeat.cpp`
- **Purpose:** Implements software key repeat timer behavior.
- **Important symbols/config:** Starts on press if repeatable and delay nonzero; emits `keyRepeat`; interval adjusted from seat keyboard rate.
- **Dependencies:** Wayland seat keyboard repeat settings, Xkb repeatability.
- **Integration role:** Feeds repeated key events back into keyboard processing path.
- **Risks/study notes:** Depends on global `waylandServer()` inside helper; timestamp reuse (`m_time`) is simplistic.

### `sources/desktop/kwin/src/keyboard_repeat.h`
- **Purpose:** Declaration of key repeat helper.
- **Important symbols/config:** `keyboardKey()` state input, `keyRepeat` signal payload.
- **Integration role:** Owned by `KeyboardInputRedirection`.
- **Risks/study notes:** Behavior tied to external seat config; no standalone policy controls.

### `sources/desktop/kwin/src/killprompt.cpp`
- **Purpose:** Launches external “kill helper” UI process for force-close confirmation.
- **Important symbols/config:** Chooses binary from build dir fallback to `KWIN_KILLER_BIN`; assembles args (`--pid`, `--wid`, `--applicationname`, etc.); Wayland path exports foreign handle and strips `QT_WAYLAND_RECONNECT`.
- **Dependencies:** Window subclasses (X11/XDG), wayland foreign export, process startup environment.
- **Integration role:** Safe user-facing escalation path before killing unresponsive apps.
- **Risks/study notes:** Argument/env correctness differs by platform path; window handle export lifetime should match helper usage.

### `sources/desktop/kwin/src/killprompt.h`
- **Purpose:** Simple wrapper API for kill helper process lifecycle.
- **Important symbols/config:** `start()`, `quit()`, `isRunning()`.
- **Integration role:** Called by window-management flows requiring interactive kill prompt.
- **Risks/study notes:** Assumes passed `Window*` is supported subtype.

### `sources/desktop/kwin/src/killwindow.cpp`
- **Purpose:** Implements interactive “select window to kill” mode.
- **Important symbols/config:** Shows OSD instruction, uses `startInteractiveWindowSelection`, blocks killing `plasmashell`.
- **Dependencies:** OSD service, application input selection API.
- **Integration role:** User-triggered force-close feature within compositor UI.
- **Risks/study notes:** Hardcoded `plasmashell` exception is policy embedded in code.

### `sources/desktop/kwin/src/killwindow.h`
- **Purpose:** Declaration for interactive kill-window command object.
- **Important symbols/config:** `start()` entrypoint only.
- **Integration role:** Small action class likely bound to shortcut/command.
- **Risks/study notes:** Minimal.

### `sources/desktop/kwin/src/kscreenintegration.cpp`
- **Purpose:** Imports saved KScreen output configs (primarily Xorg-to-Wayland continuity).
- **Important symbols/config:** Output hashing (`edid hash` or `name`), setup hash (`connectedOutputsHash`), JSON parse/match, transform mapping (`Rotation` -> `OutputTransform`), validation preventing disabling all/primary outputs.
- **Dependencies:** `BackendOutput`, `OutputConfiguration`, KScreen JSON files under `GenericDataLocation/kscreen`.
- **Integration role:** Bootstraps output arrangement/scale/rotation/VRR/RGB settings into KWin.
- **Risks/study notes:** Matching duplicates by connector name is heuristic; stale/bad JSON yields silent fallback; migration-only logic may become obsolete.

### `sources/desktop/kwin/src/kscreenintegration.h`
- **Purpose:** Public API for reading KScreen-derived output configuration.
- **Important symbols/config:** `readOutputConfig(outputs, isLidClosed)`.
- **Integration role:** Called during output setup decisions.
- **Risks/study notes:** Function intentionally transitional per comment.

### `sources/desktop/kwin/src/kwin-index.qdoc`
- **Purpose:** QDoc landing page index linking effects, C++ API, and scripting types.
- **Integration role:** Documentation navigation entry.
- **Risks/study notes:** Documentation-only.

### `sources/desktop/kwin/src/kwin.kcfg`
- **Purpose:** Central typed configuration schema for KWin settings.
- **Important symbols/config:** Groups like `MouseBindings`, `Windows`, `ElectricBorders`, `Compositing`, `Wayland`, `Xwayland`; enums tied to C++ types; defaults and bounds (e.g., `FocusStealingPreventionLevel`, `ElectricBorderCornerRatio`).
- **Dependencies:** Generated config accessors; compile-time options in default expressions (`KWIN_BUILD_DECORATIONS`).
- **Integration role:** Canonical source for runtime policy defaults and KCM persistence contract.
- **Risks/study notes:** Schema evolution must preserve compatibility; string-valued command entries are fragile across rename/localization.

### `sources/desktop/kwin/src/kwin.notifyrc`
- **Purpose:** Notification metadata and i18n strings for KWin events.
- **Important symbols/config:** Events include `graphicsreset`, `xwaylandcrash`, `brokentabbox`; action is `Popup`.
- **Integration role:** Drives desktop notifications through KDE infrastructure.
- **Risks/study notes:** Translation-heavy resource; event ids must stay stable.

### `sources/desktop/kwin/src/kwin.qdoc`
- **Purpose:** QDoc module declarations for C++ and QML API domains.
- **Integration role:** Documentation module metadata.
- **Risks/study notes:** Documentation-only.

### `sources/desktop/kwin/src/kwin.qdocconf`
- **Purpose:** QDoc configuration file (sources/headers, deps, landing page, tag file).
- **Important symbols/config:** Includes KDE qt-module defaults; dependencies `qtcore`, `qtgui`, `qtquick`, `kcoreaddons`.
- **Integration role:** Build-time documentation generation setup.
- **Risks/study notes:** Documentation tooling config only.

### `sources/desktop/kwin/src/layers.cpp`
- **Purpose:** Core stacking and layering engine in `Workspace` (unconstrained vs constrained order, raising/lowering, constraint application).
- **Important symbols/config:** `updateStackingOrder()`, `constrainedStackingOrder()`, `blockStackingUpdates()`, layer computation with X11 group nuance, X11 propagation (`_NET_CLIENT_LIST[_STACKING]`), transient/app-aware restacking helpers.
- **Dependencies:** Workspace/window model, focus chain, virtual desktops, optional X11 internals.
- **Integration role:** Determines visible z-order and exports stacking to X11 world when applicable.
- **Risks/study notes:** Constraint traversal and mixed layer semantics are high-risk for regressions; operations assume consistent window lifetimes and non-deleted checks.

### `sources/desktop/kwin/src/layershellv1integration.cpp`
- **Purpose:** Wayland layer-shell v1 integration and per-output rearrangement trigger.
- **Important symbols/config:** Creates windows for `LayerSurfaceV1Interface`; `rearrangeLayer()` computes geometry from anchors/margins/exclusive zones and updates work area.
- **Dependencies:** Workspace outputs, layer-shell protocol interfaces, server window list.
- **Integration role:** Policy engine placing panels/background/overlays and reserving usable workspace.
- **Risks/study notes:** Placement/exclusive-zone math must be exact; incorrect ordering can break panel/input expectations.

### `sources/desktop/kwin/src/layershellv1integration.h`
- **Purpose:** Declaration for layer-shell integration control (`create/recreate/destroy/rearrange`).
- **Integration role:** Adapter between protocol events and `LayerShellV1Window` lifecycle.
- **Risks/study notes:** Lifecycle ordering with `destroyWindow`/`recreateWindow` is sensitive.

### `sources/desktop/kwin/src/layershellv1window.cpp`
- **Purpose:** Window implementation for layer-shell surfaces including configure handshake, focus/input policy, struts, and auto-hide screen-edge integration.
- **Important symbols/config:** Scope-to-window-type mapping, `belongsToLayer()` mapping protocol layers to KWin layers, configure serial queue (`m_configureEvents`), virtual keyboard avoidance, screen-edge reserve/unreserve flow.
- **Dependencies:** Layer-shell protocol objects, workspace/screen edges, wayland surface state, output lifecycle.
- **Integration role:** Runtime object representing bars/OSDs/backgrounds/etc., feeding geometry and stacking into workspace.
- **Risks/study notes:** Configure ack queue handling and rescale timing are race-prone; typo in scope map key (`crititical-notification`) is notable.

### `sources/desktop/kwin/src/layershellv1window.h`
- **Purpose:** Declaration of layer-shell window subtype and behaviors.
- **Important symbols/config:** Window capability overrides, `installAutoHideScreenEdgeV1`, configure event tracking struct.
- **Integration role:** Specialized `WaylandWindow` for zwlr layer-shell surfaces.
- **Risks/study notes:** Many async callbacks; deletion safety handled via `QPointer` and explicit disconnects.

### `sources/desktop/kwin/src/lidswitchtracker.cpp`
- **Purpose:** Tracks laptop lid switch state from input switch events.
- **Important symbols/config:** Installs as `InputEventSpy`; updates `m_isLidClosed` on `device->isLidSwitch()` with `SwitchState::On`.
- **Dependencies:** Input event stream and `InputDevice` capabilities.
- **Integration role:** Shared state provider for features needing lid-aware behavior (e.g., output config decisions).
- **Risks/study notes:** Assumes switch semantics map directly to closed/open.

### `sources/desktop/kwin/src/lidswitchtracker.h`
- **Purpose:** Declaration of lid state tracker QObject + spy.
- **Important symbols/config:** `lidStateChanged` signal, `isLidClosed()` accessor.
- **Integration role:** Observable lid state source.
- **Risks/study notes:** Uses private inheritance style (`QObject, InputEventSpy`) but functional via override.

### `sources/desktop/kwin/src/main.cpp`
- **Purpose:** Application bootstrap and global subsystem lifecycle for KWin.
- **Important symbols/config:** Creates/destroys workspace/input/plugins/inputmethod/scene/output backend/session; command-line options (`--lock`, `--crashes`); config setup (`kwinrc`, `kxkbrc`, `kcminputrc`); X11 event filter dispatch (conditional); Xwayland scale writeback to config; cursor image capture from scene.
- **Dependencies:** Nearly all core subsystems (input, compositor, scene, options, output backend, plugins, X11/Wayland bridges).
- **Integration role:** Central orchestrator wiring startup order, shutdown order, and cross-subsystem global services.
- **Risks/study notes:** Startup/teardown ordering is critical; global singletons and conditional compilation paths increase complexity and platform divergence.

