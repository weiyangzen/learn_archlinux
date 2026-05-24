# Research: sources/desktop/kwin/autotests/integration/xdgshellwindow_rules_test.cpp

Source group: `group-010897-caee69de05c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/integration/xdgshellwindow_rules_test.cpp`

**Purpose**
- Integration test suite for KWin Wayland `xdg_toplevel` window rules.
- Verifies rule policy semantics (`DontAffect`, `Apply`, `Remember`, `Force`, `ApplyNow`, `ForceTemporarily`) across many window properties.
- Confirms both initial mapping behavior and post-map/live reconfiguration behavior (`workspace()->slotReconfigure()`, `m_window->evaluateWindowRules()`).

**Important symbols and configuration**
- `TestXdgShellWindowRules` (`QObject`) is the test fixture.
- Core helpers:
  - `setWindowRule(property, value, policy)`: writes into `kwinrulesrc` via `KSharedConfig`, sets match criteria (`wmclass=org.kde.foo`, exact match), then triggers `workspace()->slotReconfigure()`.
  - `createTestWindow(flags)`: builds Wayland surface + xdg toplevel (+ optional server-side decoration), waits for initial configure, optionally maps immediately.
  - `mapClientToSurface(size, flags)`: `ack_configure` then renders and waits for shown window.
  - `destroyTestWindow()`: destroys client objects and waits for compositor-side window close.
- Test setup:
  - Initializes Wayland server/test app, configures two outputs (`1280x1024` each), binds rulebook config.
  - Per-test cleanup wipes all rule groups, reconfigures, resets virtual desktop state.
- Key rule keys exercised: `position`, `size`, `maximizehoriz/vert`, `desktops`, `minimize`, `skiptaskbar`, `skippager`, `skipswitcher`, `above`, `below`, `shortcut`, `opacityactive`, `opacityinactive`, `noborder`, `screen`, `layer`, `closeable`, `Enabled`, `hastransientparent`.

**Dependencies**
- KWin internals: `Workspace`, `Window`, `RuleBook/Rules`, outputs/backends/config, virtual desktops, cursor/input, scene/window item.
- Wayland test infra: `kwin_wayland_test.h`, `KWayland::Client::Surface`, test xdg shell/decorations wrappers.
- Qt test tools: `QSignalSpy`, `QTest` data-driven tests.
- Linux input keycodes (`linux/input.h`) for shortcut behavior tests.

**Integration role**
- High-value regression harness for KWin rule engine under Wayland lifecycle:
  - pre-map configure hints,
  - runtime state transitions (move/resize/maximize/minimize),
  - reopening persistence (`Apply` vs `Remember` vs temporary force),
  - multi-output and per-output virtual desktop interactions,
  - rule matching updates after app id/name changes,
  - transient-parent conditional matching.
- Encodes expected compositor-client protocol behavior (configure/ack/render cycles) while validating user-action constraints under forced policies.

**Risks and known limitations in this file**
- Async/flakiness risk from timing-sensitive `QSignalSpy::wait()` and short waits (e.g., 100 ms negative waits).
- Known unresolved behavior explicitly marked:
  - `QEXPECT_FAIL` for screen-rule application on newly created Wayland clients.
  - `QSKIP` for desktop-file rules and shortcut force/remember cases due core limitations.
  - Shortcut tests gated by `KWIN_BUILD_GLOBALSHORTCUTS`.
- Test assumptions tightly couple to current defaults:
  - initial placement at `(0,0)`,
  - keyboard move step sizes (`8`/`32` px depending path),
  - exact output geometries/order.
- State leakage risk mitigated by cleanup, but failures before cleanup could contaminate rule config for subsequent tests.

**Study notes**
- The file is organized by property; each property repeats the same 6-policy matrix, making it ideal for understanding exact policy semantics.
- Start reading with:
  1. fixture lifecycle (`initTestCase/init/cleanup`),
  2. helper methods (`setWindowRule`, `createTestWindow`, `mapClientToSurface`),
  3. one complete property matrix (e.g., `position` or `size`),
  4. special/edge tests (`testDesktopsForceWithPerOutputDesktopsAndInteractiveMove`, `testMatchAfterNameChange`, `testMatchTransientParent`).
- This test file effectively documents expected rule behavior as executable specification for Wayland windows.

