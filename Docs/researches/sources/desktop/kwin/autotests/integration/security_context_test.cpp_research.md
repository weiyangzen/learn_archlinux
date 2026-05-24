# Research: sources/desktop/kwin/autotests/integration/security_context_test.cpp

Source group: `group-010894-7a3abd2dcb82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/screenedges_test.cpp`
- **Purpose:** Validates screen-edge behavior for pointer and touch: reservation, activation timing, reactivation cooldown, and pointer pushback distance.
- **Important symbols/config:** `ScreenEdgesTest`, `TestObject::callback`, `ElectricBorder`; config keys `TouchEdges/*` and `Windows/ElectricBorderPushbackPixels`; effects are globally disabled in `initTestCase()`.
- **Dependencies:** `workspace()->screenEdges()`, `input()->pointer()`, `Cursors::self()`, Wayland test helpers (`Test::touch*`, `Test::pointerMotion`), Qt test data tables.
- **Integration role:** Guards KWin edge-trigger logic used by scripts/effects/actions and touch gestures.
- **Risks:** Timing-sensitive checks (`+160`, `+50`, `+110`, etc.) and hardcoded geometry (`1280x1024`) can be flaky/fragile; assumes 8 edges and current reservation defaults.
- **Study notes:** Compare expected timing semantics against `ScreenEdges` debounce/reactivation constants and edge trigger state machine.

## `sources/desktop/kwin/autotests/integration/screens_test.cpp`
- **Purpose:** Tests active output selection rules: cursor-follow mode vs explicit active-output selection.
- **Important symbols/config:** `testActiveOutputFollowsMouse()` toggles `EdgeBarrier` settings; `testCurrentPoint()` disables `Windows/ActiveMouseScreen`; `purge()` wipes config groups during cleanup.
- **Dependencies:** `workspace()->outputs()`, pointer warp, `Test::setOutputConfig()` with cloned/adjacent/gapped layouts.
- **Integration role:** Verifies multi-output focus routing logic and reconfigure path correctness.
- **Risks:** “gap” expectations depend on fallback heuristics (which output wins when point is in no geometry); behavior may change with output selection policy updates.
- **Study notes:** Cross-check with output hit-testing and nearest-output fallback implementation.

## `sources/desktop/kwin/autotests/integration/security_context_test.cpp`
- **Purpose:** Exercises `security_context_manager_v1` lifecycle: listener creation, restricted-client connect, metadata propagation, and teardown via close-fd.
- **Important symbols/config:** `create_listener(listenFd, closeFd)`, `set_instance_id/app_id/sandbox_engine`, `Display::clientConnected`, `ClientConnection::securityContextAppId()`.
- **Dependencies:** Unix sockets (`socket/bind/listen`), `pipe()`, `QTemporaryDir`, threaded `KWayland::Client::ConnectionThread`, registry global enumeration.
- **Integration role:** Validates sandbox mediation behavior (Flatpak-like model) and security protocol exposure rules.
- **Risks:** Environment mutation (`WAYLAND_DISPLAY`) and async thread timing can race; fd validity check uses `listenFd != 0` (non-idiomatic vs `>= 0`).
- **Study notes:** Inspect server-side listener shutdown handling and when globals are filtered for restricted clients.

## `sources/desktop/kwin/autotests/integration/selection_test.cpp`
- **Purpose:** Comprehensive coverage of clipboard (`wl_data_device`) and primary selection (`wp_primary_selection_v1`) semantics across clients.
- **Important symbols/config:** Helpers `readMimeTypeData()`, `waitFuture()`, `plainText()/htmlText()`; parallel test sets for selection and primary selection: set/clear, invalid serial, source destruction, superseded unset, withdrawn offers, per-client dedup.
- **Dependencies:** Seat/keyboard serials, data-device/offer/source protocols, `workspace()->activateWindow()`, async pipe reads via `QtConcurrent`.
- **Integration role:** Protects compositor-side selection ownership rules, focus-gated offer delivery, and cross-client isolation.
- **Risks:** Many short waits (`100ms`) can flake; large duplication between clipboard and primary-selection tests can drift over time.
- **Study notes:** Compare behavior symmetry between normal and primary selection backends, especially serial validation and withdrawal paths.

## `sources/desktop/kwin/autotests/integration/showing_desktop_test.cpp`
- **Purpose:** Verifies “show desktop” mode transitions: focus restore, persistence with desktop/dock surfaces, and auto-exit triggers.
- **Important symbols/config:** `workspace()->slotToggleShowDesktop()`, layer-shell setup for desktop/dock (`layer_background`, anchors, exclusive zone).
- **Dependencies:** XDG toplevel + layer-shell test helpers, active window tracking in `Workspace`.
- **Integration role:** Ensures desktop mode UX consistency when normal windows, desktop surfaces, and docks interact.
- **Risks:** Classification depends on layer-shell metadata conventions; focus/order assumptions can change with policy updates.
- **Study notes:** Review workspace rules that decide whether activation/mapping should cancel showing-desktop mode.

## `sources/desktop/kwin/autotests/integration/slow_keys_test.cpp`
- **Purpose:** Tests accessibility Slow Keys filtering: key press acceptance only after configured hold delay.
- **Important symbols/config:** `kaccessrc` (`SlowKeys=true`, `SlowKeysDelay=500`), `Test::keyboardKeyPressed/Released`, `Test::WlKeyboard::key`.
- **Dependencies:** Wayland seat keyboard path, input filter plugin behavior, Linux keycodes (`KEY_A`).
- **Integration role:** Regression guard for accessibility input timing logic and release-event suppression for rejected presses.
- **Risks:** Wall-clock waits (`250ms`, `750ms`) are timing-sensitive under CI load.
- **Study notes:** Correlate with keyboard filter pipeline to confirm accepted/rejected state transitions.

## `sources/desktop/kwin/autotests/integration/stacking_order_test.cpp`
- **Purpose:** Large stacking-policy suite: transient hierarchy ordering, group transients (X11), keep-above/below layers, and toggle raise/lower behavior.
- **Important symbols/config:** `workspace()->stackingOrder()`, `activateWindow/raiseWindow/lowerWindow/raiseOrLowerWindow`, X11 helper `createGroupWindow()`, `StackingUpdatesBlocker`.
- **Dependencies:** Wayland windows plus optional X11 path (`KWIN_BUILD_X11`, `xcb`, ICCCM/EWMH atoms).
- **Integration role:** Core correctness net for compositor z-order invariants across mixed window types and protocols.
- **Risks:** Exact full-order assertions are brittle; known workarounds/FIXME behavior are codified (e.g., non-modal group transient handling).
- **Study notes:** Map each test to specific stacking rule in workspace/layering code to localize regressions faster.

## `sources/desktop/kwin/autotests/integration/sticky_keys_test.cpp`
- **Purpose:** Tests Sticky Keys states: latch, lock, auto-off via typing/mouse, and disabling after multi-key use.
- **Important symbols/config:** `kaccessrc` (`StickyKeys`, `StickyKeysAutoOff`, `StickyKeysLatch`), keyboard layout override (`altgr-intl`), key-state protocol (`KeyStateV1`), plugin reload via `pluginManager`.
- **Dependencies:** Seat keyboard + key-state interface, modifier/key events, pointer button events.
- **Integration role:** Accessibility behavior validation including compositor-exported modifier state transitions.
- **Risks:** Contains `QEXPECT_FAIL` for known mismatches in lock/unlock state; plugin reload may make test state coupling subtle.
- **Study notes:** Investigate expected vs actual locked-state semantics around modifier release.

## `sources/desktop/kwin/autotests/integration/tabbox_test.cpp`
- **Purpose:** Validates task switcher (Alt+Tab) navigation, modifier edge cases (CapsLock), input grab focus transfer, and model reset when active window is excluded.
- **Important symbols/config:** `TabBox::tabBoxAdded/tabBoxClosed`, config `TabBox/ShowTabBox=false`, `MultiScreenMode` transitions (`1` then `2`), keyboard modifier checks.
- **Dependencies:** Global shortcuts build option (`KWIN_BUILD_GLOBALSHORTCUTS`), input subsystem, workspace output/active-window handling.
- **Integration role:** Ensures window-switching UX and model indexing remain stable under multi-output filtering.
- **Risks:** Shortcut tests are conditionally skipped; MRU/output expectations are policy-sensitive and can regress with model logic tweaks.
- **Study notes:** Focus on `testActiveClientOutsideModel()` for reset/index correctness under filtered client lists.

## `sources/desktop/kwin/autotests/integration/test_colormanagement.cpp`
- **Purpose:** Protocol-level tests for `wp_color_management_v1` image descriptions, rendering intent, validation failures, and YUV representation mapping.
- **Important symbols/config:** Wrapper classes `ImageDescription`, `ColorManagementSurface`; `testSetImageDescription_data()` matrix; helper mappings for transfer function, YUV coefficients/range; `testRenderIntentOnly()` and inert-surface error path.
- **Dependencies:** Core color types (`ColorDescription`, `Colorimetry`, `TransferFunction`, `RenderingIntent`), Wayland color protocols, optional `memfd` path for YUV buffer creation.
- **Integration role:** Verifies compositor interpretation of client color metadata and protocol error handling.
- **Risks:** Tight async waits (`50ms`) can flake; YUV coverage gated by `HAVE_MEMFD`; floating-point-to-int conversions may expose boundary issues.
- **Study notes:** Compare expected normalization (e.g., PQ luminance handling) with server-side canonicalization code.

## `sources/desktop/kwin/autotests/integration/test_fifo.cpp`
- **Purpose:** Tests `wp_fifo_v1` commit barrier semantics, frame pacing, forward progress when hidden/unmapped, and subsurface interactions.
- **Important symbols/config:** `FifoV1Surface`, `set_barrier()/wait_barrier()`, presentation feedback (`presented/discarded`), explicit reset/unmap scenarios.
- **Dependencies:** FIFO + presentation-time protocols, output modeline refresh control, subsurface sync/desync modes.
- **Integration role:** Guards transaction scheduling guarantees and starvation avoidance in compositor commit pipeline.
- **Risks:** Timing-based assertions (100ms windows, refresh deltas) are CI-sensitive; behavior differs by mapping/subsurface state, increasing edge-case complexity.
- **Study notes:** Key distinction: fifo gating applies for desynchronized/top-level presentation flow, but should not deadlock on surfaces that cannot present.

