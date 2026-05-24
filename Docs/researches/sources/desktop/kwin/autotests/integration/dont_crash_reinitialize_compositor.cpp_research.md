# Research: sources/desktop/kwin/autotests/integration/dont_crash_reinitialize_compositor.cpp

Source group: `group-010890-8b4e640d2c14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/autotests/integration/dnd_test.cpp`
- **Purpose:** End-to-end Wayland drag-and-drop regression suite across pointer, touch, and tablet paths.
- **Important symbols/config:** `readMimeTypeData()`, `waitFuture()`, `DndTest`; two-output setup; tablet tool pre-registration in `initTestCase()`.
- **Dependencies:** KWayland client DnD APIs (`DataDevice`, `DataOffer`, `DataSource`), input simulation helpers (`Test::*`), Linux input codes, Qt concurrency/futures.
- **Integration role:** Verifies compositor-side DnD contract: serial validity, offer lifecycle, action negotiation (`Copy/Move/Ask`), subsurface origin routing, drop completion, cancellation behavior.
- **Risks:** High async/timing sensitivity (`wait(10)` patterns), heavy duplication across pointer/touch/tablet can drift, behavior can be brittle under backend scheduling variance.
- **Study notes:** Treat as canonical matrix for DnD semantics and invariants (accepted mime + selected action required for successful drop).

## FILE: `sources/desktop/kwin/autotests/integration/dont_crash_aurorae_destroy_deco.cpp`
- **Purpose:** Regression for Aurorae decoration crash when maximizing borderless-maximized windows (BUG 362772).
- **Important symbols/config:** Forces Aurorae decoration library in config, `KWIN_COMPOSE=O2`, `BorderlessMaximizedWindows=true`, finds QML `maximizeButton`.
- **Dependencies:** X11 window creation via XCB, KDecoration3, pointer injection, workspace reconfigure.
- **Integration role:** Exercises decoration UI event path through maximize transition and later X11 teardown.
- **Risks:** Brittle on decoration internals (`className` / child object name), requires render node + OpenGL path.

## FILE: `sources/desktop/kwin/autotests/integration/dont_crash_cancel_animation.cpp`
- **Purpose:** Regression test for crash when animation data is canceled/deleted during animation-end handling.
- **Important symbols/config:** Dynamically creates scripted effect (`effect.js`) and injects it through `EffectLoader` signal path.
- **Dependencies:** `ScriptedEffect`, `EffectHandler`, compositor/effects subsystem, Wayland test window lifecycle.
- **Integration role:** Validates effect/window deletion interaction during disappearing-window animations.
- **Risks:** Uses fixed waits (`qWait(200)`), so pass/fail can depend on timing rather than strict state checks.

## FILE: `sources/desktop/kwin/autotests/integration/dont_crash_empty_deco.cpp`
- **Purpose:** Regression for crash on unmap after invalid resize with decoration renderer copy-to-deleted path (BUG 361551).
- **Important symbols/config:** OpenGL forced (`KWIN_COMPOSE=O2`), X11 decorated window, `moveResize({0,0,0,0})`.
- **Dependencies:** XCB/X11 integration, decoration pipeline, window close handling.
- **Integration role:** Ensures invalid geometry does not crash decoration rendering teardown.
- **Risks:** Mostly “no-crash” assertion; limited behavioral assertions beyond close signal.

## FILE: `sources/desktop/kwin/autotests/integration/dont_crash_glxgears.cpp`
- **Purpose:** Regression for crash when closing a GLX client window via decoration controls.
- **Important symbols/config:** Launches external `glxgears`, synthesizes hover/press/release directly on decoration object.
- **Dependencies:** System `glxgears` binary, X11 windowing, KDecoration3 event handling.
- **Integration role:** Covers real external GLX app close path through decoration input handlers.
- **Risks:** External binary dependency; close-button position heuristic is decoration-dependent (explicit TODO in file).

## FILE: `sources/desktop/kwin/autotests/integration/dont_crash_reinitialize_compositor.cpp`
- **Purpose:** Ensures compositor reinit does not crash while a closing animation is active.
- **Important symbols/config:** Disables all effects in config, then loads one test effect (`fade`, `glide`, `scale`), forces animations.
- **Dependencies:** `Compositor::reinitialize()`, effects loader/handler, Wayland window teardown.
- **Integration role:** Stress case for effect destruction/recreation during active animation lifecycle.
- **Risks:** “Effect active” check is indirect; hardware/render-path dependent.

## FILE: `sources/desktop/kwin/autotests/integration/dont_crash_useractions_menu.cpp`
- **Purpose:** Regression for show-hide-show crash in user actions menu (BUG 382063, Breeze style path).
- **Important symbols/config:** Forces Breeze style; `workspace()->showWindowMenu(...)`; ESC to dismiss.
- **Dependencies:** User actions menu subsystem, keyboard input simulation.
- **Integration role:** Validates menu lifetime/state reset across repeated invocation.
- **Risks:** UI state timing (`QTRY_VERIFY`) can still be flaky under slow event loops.

## FILE: `sources/desktop/kwin/autotests/integration/drm_test.cpp`
- **Purpose:** Deep DRM backend integration tests: modesets, presentation, cursor planes, direct scanout, overlays, DPMS.
- **Important symbols/config:** `DrmCrtcState/DrmPlaneState/DrmConnectorState/DrmOutputState`, `DmabufWindow`, `findBufferOnPlane()`, env toggles (`KWIN_USE_OVERLAYS`, legacy/modifier macros).
- **Dependencies:** libdrm (`drmMode*`, ioctls), dmabuf feedback/presentation protocols, compositor output layers, output configuration APIs.
- **Integration role:** Correlates KWin output/layer decisions with kernel DRM object state, not just compositor-level signals.
- **Risks:** Driver/hardware variability, 5s retry loops, legacy-vs-atomic behavior splits, low-level handle/ioctl fragility.
- **Study notes:** Key reference for how KWin verifies plane assignment and scanout eligibility under dmabuf feedback and scaling.

## FILE: `sources/desktop/kwin/autotests/integration/fakeinput_test.cpp`
- **Purpose:** Validates fake input protocol gating and event translation across pointer/touch/keyboard.
- **Important symbols/config:** `FakeInputTest`, required `authenticate()`, keysym path via `keyboard_keysym`.
- **Dependencies:** `InputDevice` signals, Wayland fake input + seat interfaces, xkb keysyms.
- **Integration role:** Security + correctness check: unauthenticated events must be ignored; authenticated events must map precisely.
- **Risks:** Text/keysym end-to-end test may be timing-sensitive due asynchronous client text updates.
- **Study notes:** Good map of expected semantics for bogus touch ids and repeated touch-down suppression.

## FILE: `sources/desktop/kwin/autotests/integration/fractional_repaint_test.cpp`
- **Purpose:** Regression for fractional-scaling repaint gap on bottom row with odd logical/physical rounding.
- **Important symbols/config:** OnePlus-like output config (`1080x2280`, scale `2.65`), `VirtualEglLayer::texture()->toImage()` exact comparisons.
- **Dependencies:** Virtual EGL backend, compositor texture readback, presentation-time path.
- **Integration role:** Verifies full-frame correctness at fractional boundaries after maximize/repaint transitions.
- **Risks:** Strict pixel-equality checks can be backend-sensitive; requires stable no-effects rendering.

## FILE: `sources/desktop/kwin/autotests/integration/fractional_scaling_test.cpp`
- **Purpose:** Tests `fractional-scale-v1` preferred scale propagation for toplevel and popup across mixed-scale outputs.
- **Important symbols/config:** Preferred scale expressed in 120ths; output scales `1.25` and `2.0`.
- **Dependencies:** Fractional scale manager protocol, xdg toplevel/popup positioning, output transitions.
- **Integration role:** Ensures client-facing scale hints track output changes correctly, including popup inheritance.
- **Risks:** Assumes exact event counts; extra legitimate scale notifications could break strict count checks.

## FILE: `sources/desktop/kwin/autotests/integration/gamecontroller_test.cpp`
- **Purpose:** Tests gamecontroller plugin mappings and idle-reset behavior using virtual uinput devices.
- **Important symbols/config:** `KWIN_GAMECONTROLLER_TEST=true`, plugin reload per test, libevdev/uinput device synthesis, mapping data tables.
- **Dependencies:** Plugin manager, idle detector, Wayland keyboard/pointer clients, `/dev/uinput` permissions.
- **Integration role:** Verifies controller-to-keyboard/pointer emulation and idle activity integration.
- **Risks:** Contains suspicious assertions likely to be flaky/incorrect (e.g., clearing spy then expecting count `1`; waiting for motion then expecting count `0`; short idle wait vs 1s timeout).
- **Study notes:** Cross-check with plugin mapping implementation (`EmulatedInputDevice`) before trusting failures as product regressions.

## FILE: `sources/desktop/kwin/autotests/integration/generic_scene_opengl_test.cpp`
- **Purpose:** Shared OpenGL scene-test fixture.
- **Important symbols/config:** `GenericSceneOpenGLTest`, `m_envVariable` for `KWIN_COMPOSE`, disables all built-in effects.
- **Dependencies:** Compositor/render backend init, effect loader config, Wayland server bootstrap.
- **Integration role:** Provides deterministic OpenGL compositing baseline for derived integration tests.
- **Risks:** Requires render node and specific environment setup; derived tests inherit these assumptions.

## FILE: `sources/desktop/kwin/autotests/integration/generic_scene_opengl_test.h`
- **Purpose:** Declaration for reusable OpenGL fixture class.
- **Important symbols/config:** Protected ctor with env selector, slots for `initTestCase()` and `cleanup()`.
- **Dependencies:** `kwin_wayland_test.h`, Qt object model.
- **Integration role:** Abstraction boundary so subclasses can select compose mode while reusing bootstrap logic.
- **Risks:** Minimal; mainly coupling to fixture lifecycle semantics.

## FILE: `sources/desktop/kwin/autotests/integration/globalshortcuts_test.cpp`
- **Purpose:** Broad shortcut regression suite for layout handling, consumed modifiers, repeats, menu shortcuts, keypad semantics, and window-specific shortcuts.
- **Important symbols/config:** XKB env setup (`us,ru`), `KGlobalAccel`, `workspace()->userActionsMenu()`, per-window shortcut assignment and setup dialog path.
- **Dependencies:** Keyboard/pointer input stack, xkb state/layout switching, X11 and Wayland window lifecycles, internal shortcut dialog UI.
- **Integration role:** Validates global and per-window accelerator behavior across complex modifier/layout edge cases.
- **Risks:** Timing-heavy (`QTRY`, repeat delays, explicit `qWait(2000)`), asynchronous shortcut unregister paths can induce flakes.
- **Study notes:** Strong reference for consumed-modifier behavior (Alt+F3, Shift-consumed symbols) and numlock/keypad disambiguation.

## FILE: `sources/desktop/kwin/autotests/integration/idle_inhibition_test.cpp`
- **Purpose:** Verifies when idle-inhibit requests should and should not be honored.
- **Important symbols/config:** Checks `input()->idleInhibitors()` across visibility states, virtual desktops (global/per-output), minimization, unmap/remap, subsurface attachment order.
- **Dependencies:** Idle-inhibit-v1 protocol, virtual desktop manager, window lifecycle/state transitions.
- **Integration role:** Encodes compositor policy: inhibitors only active when associated content is effectively visible/relevant.
- **Risks:** Statefulness across tests; cleanup reset of desktop config is essential to avoid cross-test contamination.
- **Study notes:** Useful policy matrix for inhibitor eligibility conditions.

## FILE: `sources/desktop/kwin/autotests/integration/input_capture_test.cpp`
- **Purpose:** Integration tests for EIS input capture via D-Bus control object and libei transport.
- **Important symbols/config:** `InputCapture` helper (`addInputCapture`, `connectToEIS`, `enable`, `release`, `removeInputCapture`), portal capability enum, hardcoded screen-edge barriers.
- **Dependencies:** `eis` plugin, DBus session bus, libei receiver event stream, Wayland seat pointer/keyboard.
- **Integration role:** Validates capture routing (events diverted to EI), release restoration to KWin, cleanup on EI disconnect, modifier synchronization.
- **Risks:** Event-order assumptions are strict; one code path appears to access EI event data after `ei_event_unref()` in the device setup loop, which is a potential test bug/UB.
- **Study notes:** Core reference for KWin’s EIS handoff lifecycle and capture security boundary behavior.

