# Research: sources/desktop/kwin/autotests/integration/effects/toplevel_open_close_animation_test.cpp

Source group: `group-010904-b4bf67371b26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/effects/CMakeLists.txt`
- **Purpose:** Registers KWin integration tests for effect behavior under `autotests/integration/effects`.
- **Important symbols/config:** Repeated `integrationTest(...)` macro calls; most use `BUILTIN_EFFECTS`. `testScriptedEffects` is marked `RUN_SERIAL TRUE`.
- **Dependencies:** Optional `KF6::GlobalAccel`, `KF6::I18n`, `KDecoration3::KDecoration3Private`, and X11-only `XCB::ICCCM`.
- **Integration role:** Central test manifest controlling which effect tests are built and linked; gates `translucency_test.cpp` behind `KWIN_BUILD_X11`.
- **Risks:** Missing link libs or wrong build flags can silently exclude coverage (especially X11 path); serial-only scripted test suggests global/shared state sensitivity.
- **Study notes:** Use this file first to map test surface and platform split (Wayland-focused suite plus one X11-dependent regression test).

## `sources/desktop/kwin/autotests/integration/effects/desktop_switching_animation_test.cpp`
- **Purpose:** Verifies desktop-switch animation effects actually activate and complete for global and per-output desktop switching.
- **Important symbols/config:** `DesktopSwitchingAnimationTest`; test cases for `fadedesktop` and `slide`; `VirtualDesktopManager::setPerOutputVirtualDesktops`; `effects->activeFullScreenEffect()`.
- **Dependencies:** Wayland test harness (`kwin_wayland_test.h`), `EffectHandler/EffectLoader`, `VirtualDesktopManager`, `Workspace`, `Window`, KWayland surfaces.
- **Integration role:** Exercises effect lifecycle around desktop changes, including concurrent window add/move/delete during active animation (explicit crash-regression scenario).
- **Risks:** Async timing (`QTRY_VERIFY`) can be flaky under slow CI/GPU; relies on two outputs configured in `initTestCase`; assumes effect names remain stable.
- **Study notes:** Good reference for per-output desktop semantics and for reproducing “effect active while window topology changes” edge cases.

## `sources/desktop/kwin/autotests/integration/effects/maximize_animation_test.cpp`
- **Purpose:** Validates maximize effect animation on maximize and restore transitions.
- **Important symbols/config:** `testMaximizeRestore`; `workspace()->slotWindowMaximize()`; xdg configure/ack flow assertions; checks `Window::maximizeMode()` and `effect->isActive()`.
- **Dependencies:** Wayland surface + xdg toplevel protocol, `Compositor`/`WorkspaceScene` includes, effect system, window state signals.
- **Integration role:** Connects protocol-level configure state changes to compositor/effect activation, ensuring window-state transitions trigger visual effect lifecycle.
- **Risks:** Sensitive to configure ordering/count assumptions; depends on fixed output size (`1280x1024`) for expected maximize configure.
- **Study notes:** Useful model for testing stateful Wayland window negotiations alongside effect assertions.

## `sources/desktop/kwin/autotests/integration/effects/minimize_animation_test.cpp`
- **Purpose:** Confirms minimize effects animate both minimize and unminimize paths.
- **Important symbols/config:** Data-driven effects `magiclamp` and `squash`; sets minimized geometry through `PlasmaWindow::setMinimizedGeometry`; creates dock panel via LayerShell.
- **Dependencies:** Additional Wayland interfaces `LayerShellV1` and `WindowManagement`; KWayland PlasmaWindowManagement client API; effect system + workspace/window.
- **Integration role:** Validates that taskbar/panel geometry plumbing is sufficient for minimize effects that require icon target geometry.
- **Risks:** `squash` behavior depends on minimized geometry being propagated; timing and protocol flush (`Test::flushWaylandConnection`) are critical.
- **Study notes:** Key test for cross-component coupling: shell surface + panel + plasma window metadata + animation effect.

## `sources/desktop/kwin/autotests/integration/effects/popup_open_close_animation_test.cpp`
- **Purpose:** Ensures popup animation effect (`fadingpopups`) activates for popup classes: xdg popups, user actions menu, and decoration tooltips.
- **Important symbols/config:** `testAnimatePopups`, `testAnimateUserActionsPopup`, `testAnimateDecorationTooltips`; uses `workspace()->showWindowMenu`, `decoratedWindow()->requestShowToolTip`.
- **Dependencies:** Wayland XdgDecorationV1 interface, internal window types (`InternalWindow`), user actions subsystem, Linux input keycodes for ESC close.
- **Integration role:** Covers both client-side and internal KWin popup creation paths under one effect.
- **Risks:** Input-driven close path may be timing-sensitive; tooltip path depends on server-side decoration mode negotiation.
- **Study notes:** Strong reference for distinguishing popup types and verifying effect behavior across internal vs client-originated windows.

## `sources/desktop/kwin/autotests/integration/effects/scripted_effects_test.cpp`
- **Purpose:** Broad API-level validation of scripted effects runtime: signals, context, shortcuts, animation control, fullscreen effect state, keepAlive, grab/ungrab, redirect, complete.
- **Important symbols/config:** `ScriptedEffectWithDebugSpy` helper; JS bridge via `sendTestResponse`; private-registration workaround invoking `EffectLoader::effectLoaded`; extensive `QSignalSpy`-driven assertions.
- **Dependencies:** Scripting (`ScriptedEffect`, `QJSEngine`), effect internals (`anidata_p.h`, animation state), KGlobalAccel, Wayland surfaces, virtual desktops.
- **Integration role:** Primary contract test for JS effect API surface and effect-engine interaction semantics.
- **Risks:** Uses private/internal behavior (class-name match + `invokeMethod("effectLoaded")`), making it brittle to loader refactors; serial execution requirement in CMake indicates shared global state risk.
- **Study notes:** This file is the highest-value map of scripted effect capabilities and expected engine invariants.

## `sources/desktop/kwin/autotests/integration/effects/slidingpopups_test.cpp`
- **Purpose:** Regression test for slidingpopups grabbing `WindowAddedGrabRole` regardless of effect load order (BUG 336866), using Wayland Slide protocol.
- **Important symbols/config:** `testWithOtherEffectWayland_data` permutations; `effects->loadEffect(...)`; `KWayland::Client::SlideManager` and `Slide::setLocation`.
- **Dependencies:** Effect loader/signals (`AbstractEffectLoader::effectLoaded`), Wayland registry and slide protocol, multiple built-in effects (fade/scale/glide/wobbly/fallapart).
- **Integration role:** Verifies inter-effect arbitration and window-added handling priority under mixed effect stacks.
- **Risks:** Coverage of some rows conditional on OpenGL compositing; race potential around active-state checks and close/delete sequencing.
- **Study notes:** Good targeted test for effect ordering conflicts and protocol-tagged popup/window behavior.

## `sources/desktop/kwin/autotests/integration/effects/toplevel_open_close_animation_test.cpp`
- **Purpose:** Checks that toplevel open/close effects animate normal windows but not popups.
- **Important symbols/config:** Data-driven `fade`, `glide`, `scale`; separate tests `testAnimateToplevels` and `testDontAnimatePopups`.
- **Dependencies:** Wayland toplevel/popup creation helpers, effect system, workspace/window lifecycle signals.
- **Integration role:** Defines boundary between toplevel animation effects and popup animation effects, preventing category bleed.
- **Risks:** Effect activation assertions are binary and timing-based; behavior changes in window classification could break expectations.
- **Study notes:** Use this as baseline behavioral spec before reading popup-specific tests.

## `sources/desktop/kwin/autotests/integration/effects/translucency_test.cpp`
- **Purpose:** X11-specific regressions for translucency effect lifecycle: move-after-desktop-change (BUG 366081) and dialog-close cleanup (BUG 342716).
- **Important symbols/config:** Loads `translucency` effect per-test; sets `Effect-translucency/Dialogs=90`; creates/manages raw XCB windows; uses `NETWinInfo` dialog type.
- **Dependencies:** X11 stack (`x11window.h`, `xcb_icccm`, `netwm`), pointer input warp/move operations, virtual desktop manager, compositor/effect handler.
- **Integration role:** Ensures legacy X11 window paths still correctly start/stop translucency animations under interactive move and destruction.
- **Risks:** Highly timing-sensitive waits (`qWait`, `QTRY_VERIFY`); platform-gated in build; depends on interactive move internals and pointer warp behavior.
- **Study notes:** Critical for understanding why X11 test coverage remains necessary in mostly Wayland-oriented effect suite.

