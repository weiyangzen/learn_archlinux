# Research: sources/desktop/kwin/autotests/integration/no_global_shortcuts_test.cpp

Source group: `group-010892-4da3a1125c07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/maximize_test.cpp`
- **Purpose:** Validates maximize/restore/fullscreen behavior for Wayland toplevel windows, including decoration signaling, focus/raise effects, and borderless-maximized policy.
- **Important symbols/config:** `TestMaximized`; `Workspace::slotWindowMaximize()`, `slotWindowRestore()`; `MaximizeMode`; `BorderlessMaximizedWindows` config flag; `KDecoration3` signals (`maximizedChanged`, `bordersChanged`).
- **Dependencies:** KWin workspace/window/input/output stack; Wayland test harness (`XdgToplevel`, `XdgDecorationV1`); Qt `QSignalSpy`.
- **Integration role:** Guards protocol-level configure/ack/render loop correctness and KWin state transitions (requested vs effective maximize, decoration mode, frame geometry).
- **Risks:** Signal ordering and async configure timing are brittle; assumptions about output geometry (`1280x1024`) and decoration border math can break with policy changes.
- **Study notes:** Pay attention to distinction between `maximizeMode()` and `requestedMaximizeMode()`, and to restoration semantics from both maximized and fullscreen states.

## `sources/desktop/kwin/autotests/integration/mouse_keys_test.cpp`
- **Purpose:** Verifies keyboard-driven mouse emulation (MouseKeys) for pointer movement and button selection/click emission.
- **Important symbols/config:** `MouseKeysTest`; `kaccessrc` (`[Mouse] MouseKeys=true`); keypad keycodes (`KEY_KP1..9`, `KEY_KP5`, `KEY_KPASTERISK`, `KEY_KPMINUS`, `KEY_KPSLASH`); expected BTN mappings.
- **Dependencies:** Input stack (`keyboard_input`, `pointer_input`), Linux input key/button codes, Wayland seat pointer events.
- **Integration role:** Ensures accessibility path translates key events into consistent pointer motion/button events visible to Wayland clients.
- **Risks:** Fixed movement deltas (5 px) and default button assumptions may change with acceleration/settings refactors.
- **Study notes:** This test is a good reference for end-to-end input synthesis (`Test::keyboardKeyPressed/Released`) and validating emitted `WlPointer` events.

## `sources/desktop/kwin/autotests/integration/mouseactions_test.cpp`
- **Purpose:** Covers window mouse-command policies for click-to-activate/raise timing, including release-triggered raise and modal-child interactions.
- **Important symbols/config:** `options->setCommandWindow1(...)`; `Options::MouseActivate`, `MouseActivateAndRaise`, `MouseActivateRaiseOnReleaseAndPassClick`; stacking assertions via `workspace()->stackingOrder()`.
- **Dependencies:** Workspace activation/raising APIs, pointer event injection, XDG dialog/modal interface (`XdgDialogV1`) for modal test.
- **Integration role:** Protects UX-critical focus/raise semantics and prevents regressions where windows raise too early/late or wrong window raises after pointer movement.
- **Risks:** Behavior depends on precise press/move/release sequence and overlap geometry; subtle input pipeline changes can flip expected order.
- **Study notes:** Modal case demonstrates parent-child activation coupling and is useful for debugging transient/modal raise policies.

## `sources/desktop/kwin/autotests/integration/move_resize_window_test.cpp`
- **Purpose:** Broad regression suite for interactive move/resize, packing/grow/shrink shortcuts, constraints (struts, multi-monitor bounds), virtual keyboard adjustments, and desktop/output interactions.
- **Important symbols/config:** `MoveResizeWindowTest`; helper methods `showWindow()` and `addPanel()`; interactive signals (`interactiveMoveResizeStarted/Stepped/Finished`); `QuickTileMode`, `MaximizeMode`; per-output virtual desktops toggles.
- **Dependencies:** Placement/workspace/cursor/input subsystems, LayerShell panels for struts, XDG toplevel+decoration, virtual desktop manager.
- **Integration role:** High-coverage protection of window-management core state machine, including cancellation restore behavior and output-desktop coupling during in-flight move.
- **Risks:** Very timing-sensitive configure/ack/render expectations; macro helpers and extensive state assertions can be fragile under protocol scheduling changes.
- **Study notes:** Key scenarios: cancellation restoring pre-move tile/maximize state, restricted movement against struts, and per-output desktop behavior when crossing outputs.

## `sources/desktop/kwin/autotests/integration/no_global_shortcuts_test.cpp`
- **Purpose:** Confirms that disabling global shortcut support (`NoGlobalShortcuts`) suppresses keyboard, pointer-button, pointer-axis, and screen-edge shortcut actions.
- **Important symbols/config:** `kwinApp()->setSupportsGlobalShortcuts(false)`; `KGlobalAccel::setShortcut`; `input()->registerPointerShortcut/registerAxisShortcut`; screen edge `approaching` signal.
- **Dependencies:** Input manager, KGlobalAccel, screen edge subsystem, Linux input key/button codes.
- **Integration role:** Safety guard for restricted environments (e.g., lock/session contexts) where global accelerators must not trigger.
- **Risks:** False positives from event-loop timing (`processEvents`, short waits) and environment keymap setup (`KWIN_XKB_DEFAULT_KEYMAP`, `XKB_DEFAULT_RULES`).
- **Study notes:** Useful minimal examples for “negative” shortcut testing (assert no trigger despite valid gesture/key combo).

## `sources/desktop/kwin/autotests/integration/outputchanges_test.cpp`
- **Purpose:** Large suite validating output hotplug/reconfigure behavior: window evacuation/restoration, tiling/maximize/fullscreen persistence, scale changes, config generation/restoration, autorotation, mirroring, DPMS, lid-switch, per-output desktops.
- **Important symbols/config:** `OutputConfiguration`/`OutputChangeSet`; `workspace()->applyOutputConfiguration`; `OutputConfigurationStore::queryConfig`; `VirtualBackend` output injection; `LidSwitch` mock `InputDevice`; many data-driven tests.
- **Dependencies:** Output backend/core output model, workspace/window geometry logic, tile manager, virtual desktops, orientation sensor, optional X11 path (`KWIN_BUILD_X11`), EDID fixtures.
- **Integration role:** Core reliability net for dynamic display topology handling and persisted display settings matching across connector/EDID/MST identity edge cases.
- **Risks:** Extremely broad and stateful; prone to flaky failures from async configure cycles and persistent config residue (mitigated by explicit store clearing/removal). EDID parsing/identity heuristics are complex and regression-prone.
- **Study notes:** Focus on invariants: window keeps relative position to owning output, restoration respects user moves, and configuration matching remains stable under reordered/partially missing outputs.

## `sources/desktop/kwin/autotests/integration/placement_test.cpp`
- **Purpose:** Verifies placement policies (`Smart`, `Maximizing`, `Centered`, `UnderMouse`, `ZeroCornered`, `Random`) plus cascade-if-covering adjustments and “titlebar stays on-screen” rule.
- **Important symbols/config:** `setPlacementPolicy()` writing `Windows/Placement`; `createAndPlaceWindow()` helper capturing initial configure size/states vs final geometry; tests for panel-exclusive-zone effect.
- **Dependencies:** Placement subsystem, workspace client area/cascade offset logic, LayerShell for panel struts, pointer position for under-mouse placement.
- **Integration role:** Ensures policy-level placement decisions and initial configure hints to clients stay consistent across roles and constrained work areas.
- **Risks:** Random and cascade behavior can become brittle if policy heuristics or work-area calculation changes; depends on fixed output geometry.
- **Study notes:** Distinguish compositor-suggested initial size/state from final committed geometry after client render.

## `sources/desktop/kwin/autotests/integration/plasma_surface_test.cpp`
- **Purpose:** Tests PlasmaShell-specific role semantics on generic xdg toplevels: desktop scope, focus acceptance, OSD positioning, panel activation policy, movability/resizability constraints.
- **Important symbols/config:** `PlasmaSurfaceTest`; `KWayland::Client::PlasmaShellSurface::Role`; `setPanelTakesFocus`; role-driven checks (`isOnAllDesktops`, `wantsInput`, `isMovable`, `windowType`).
- **Dependencies:** PlasmaShell Wayland interface, workspace/window role mapping, output geometry for OSD placement.
- **Integration role:** Protects KDE Plasma shell-surface behavior contract between clients (plasmashell users) and KWin window classification/policy enforcement.
- **Risks:** Role assignment order (before/after xdg surface) and placement recalculation on output changes can regress silently.
- **Study notes:** OSD tests are key for default auto-placement vs explicit manual `setPosition()` behavior and non-placeable semantics.

