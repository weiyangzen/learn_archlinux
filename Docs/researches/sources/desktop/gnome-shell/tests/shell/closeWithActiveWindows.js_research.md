# Research: sources/desktop/gnome-shell/tests/shell/closeWithActiveWindows.js

Source group: `group-010346-e952d1a12916`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/tests/shell/basic.js`
- **Purpose**: End-to-end “basic shell functionality” perf smoke test covering top bar navigation, notification lifecycle, overview show/hide, and app grid toggle.
- **Important symbols/config**:
  - `run()` orchestrates scripted UI interactions with `Scripting.sleep()` / `Scripting.waitLeisure()`.
  - Script events: `topBarNav*`, `notification*`, `overviewShow*`, `applicationsShow*`.
  - Result flags: `topBarNav`, `notificationShown`, `notificationClosed`, `windowPickerShown`, `appPickerShown`; validated in `finish()`.
  - `METRICS` exported but empty (pass/fail behavior, not numeric metrics here).
- **Dependencies**:
  - GNOME Shell internals: `Main` (`overview`, `panel`, `statusArea`), `MessageTray` (`getSystemSource`, `Notification`), `St.DirectionType`.
  - Perf/test harness via `Scripting` script events and callback naming convention (`script_*`).
- **Integration role**: High-level regression gate ensuring core interactions are still reachable and emit expected completion signals.
- **Risks**:
  - Timing sensitivity from fixed sleeps (`400ms`, `1000ms`) can be flaky on slow/loaded CI.
  - Relies on specific UI structure (`quickSettings`, `dateMenu`, `showAppsButton`), so shell UI refactors can break test even if behavior is still valid.
- **Study notes**:
  - Good reference for GNOME Shell scripted event handshake (`defineScriptEvent` + `script_<event>` handlers).
  - Shows how tests convert async UI operations into deterministic boolean assertions in `finish()`.

---

### `sources/desktop/gnome-shell/tests/shell/closeWithActiveWindows.js`
- **Purpose**: Setup scenario for shell exit with active test windows (regression around shutdown/cleanup paths).
- **Important symbols/config**:
  - `Scripting.disableHelperAutoExit()` keeps helper-created windows alive during exit.
  - Creates one `textInput: true` test window after ensuring overview is hidden.
  - `virtualDevice_` keyboard virtual device is created but unused in this snippet (likely lifecycle side-effect or future hook).
- **Dependencies**:
  - `Clutter` input backend (`create_virtual_device`), `Main.overview`, `Scripting` window helpers.
- **Integration role**: Prepares state for external harness validation of shell close behavior rather than asserting locally.
- **Risks**:
  - No `finish()` assertions here; correctness depends on outer harness observing shutdown behavior.
  - Unused `virtualDevice_` may trigger lint/maintenance confusion if not intentionally required.
- **Study notes**:
  - Demonstrates minimal fixture-style test: arrange environment, create windows, then hand off to harness.

---

### `sources/desktop/gnome-shell/tests/shell/core.js`
- **Purpose**: Main shell performance benchmark script for overview/apps transitions, FPS under window-load variants, and memory usage/leak proxy.
- **Important symbols/config**:
  - `METRICS` defines latency/FPS/memory/application-switch metric schema.
  - `WINDOW_CONFIGS` drives test matrix (count/maximized/alpha) and metric mapping.
  - `run()` loops `2 * WINDOW_CONFIGS.length` to warm then measure each config.
  - Event handlers:
    - `script_overviewShowStart/Done` + `clutter_stagePaintDone()` -> frame counting and latency/FPS.
    - `malloc_usedSize()` + `script_afterShowHide()` -> memory used/leaked estimates.
    - `script_applicationsShowStart/Done()` -> app-grid switch timings.
- **Dependencies**:
  - `Main.overview`, `Scripting` helpers (`create/destroy/wait windows`, `collectStatistics`), `System.gc()`.
  - Clutter paint callback naming (`clutter_stagePaintDone`) consumed by harness.
- **Integration role**: Central quantitative benchmark consumed by perf infrastructure; likely compared across hardware/builds.
- **Risks**:
  - `haveSwapComplete` hardcoded `false`; latency is approximate without swap-complete events.
  - FPS/latency depend on event ordering and frame timestamp availability (`global.frame_timestamps = true`).
  - Uses sleeps and GC timing; can introduce measurement variance.
- **Study notes**:
  - Key pattern: separate **action orchestration** (`run`) from **metric extraction callbacks** (`script_*`, `clutter_*`, `malloc_*`).
  - Config-index logic (`overviewShowCount`) is critical; off-by-one changes can silently mis-assign metrics.

---

### `sources/desktop/gnome-shell/tests/shell/fittsy.js`
- **Purpose**: Verifies Fitts’s-law-friendly edge targeting for dash/top bar in vertical and horizontal (LTR/RTL) contexts.
- **Important symbols/config**:
  - Custom perf logging via `Shell.PerfLog` (`defineScriptEvent`, `scriptEvent`) rather than `Scripting.defineScriptEvent`.
  - `checkFittsiness()` samples edge coordinates with `global.stage.get_actor_at_pos(PickMode.REACTIVE, ...)`.
  - Edge offsets use `EPSILON = 0.1` to probe “near edge” without exact boundary ambiguity.
  - `finish()` asserts all four booleans: dash bottom edge, top bar top edge, top bar left (LTR), right (RTL).
- **Dependencies**:
  - `Clutter` (`Orientation`, `PickMode`, `TextDirection`), `Shell.PerfLog`, `Main.layoutManager` and panel actors.
- **Integration role**: UX correctness regression test for hit-target geometry and text-direction-sensitive layout behavior.
- **Risks**:
  - Pixel rounding and transformed coordinates can vary with scaling/compositor details.
  - Mutates `Main.panel.text_direction`; if not isolated by harness, could leak state across tests.
- **Study notes**:
  - Useful example of geometric pick-based assertions versus signal-based assertions.
  - Demonstrates explicitly testing RTL behavior, not just LTR defaults.

---

### `sources/desktop/gnome-shell/tests/shell/headlessStart.js`
- **Purpose**: Ensures shell started headless can handle monitor hotplug and still operate overview transitions.
- **Important symbols/config**:
  - `init()` asserts zero monitors, schedules delayed `MetaTest.TestMonitor.new(...)`, and listens for `monitors-changed`.
  - Emits script event `monitorsChanged`; enables perf logging via `Shell.PerfLog.get_default().set_enabled(true)`.
  - `run()` toggles overview and emits `overviewShowDone`/`overviewHideDone`.
  - `finish()` checks `monitorsChanged`, `overviewHidden`, `overviewShown`.
- **Dependencies**:
  - `GLib.timeout_add_seconds`, `MetaTest.TestMonitor`, `Main.overview`, `Scripting`, global backend/display objects.
- **Integration role**: Startup robustness test for dynamic display availability (important for virtualized/headless environments).
- **Risks**:
  - Time-based monitor connect (2s timeout) can race with slower environments.
  - Assumes initial headless state; environment misconfiguration causes assert failure early.
- **Study notes**:
  - Good pattern for cleanup on `global.shutdown` with optional chaining (`_testMonitor?.destroy()`).
  - Combines infra-state assertion (monitor count) with user-visible behavior (overview show/hide).

---

### `sources/desktop/gnome-shell/tests/shell/hwtest.js`
- **Purpose**: Hardware-oriented perf suite measuring boot-to-desktop, overview/apps transition time, redraw medians, and real app launch-to-first-frame (`gedit`).
- **Important symbols/config**:
  - `METRICS` includes `timeToDesktop`, `overviewShowTime`, `applicationsShowTime`, redraw medians, `geditStartTime`.
  - `extractBootTimestamp()` parses `journalctl -b ... graphical.target` monotonic timestamp.
  - `waitAndDraw()` forces redraw activity via `Clutter.Timeline`; `waitSignal()` promisifies signal waits.
  - Enables frame timing globals: `global.frame_timestamps`, `global.frame_finish_timestamp`.
  - Redraw timings accumulated from `clutter_stagePaintStart` + `clutter_paintCompletedTimestamp`, summarized in `script_collectTimings()` median.
- **Dependencies**:
  - `Clutter`, `Gio` (`Subprocess`, `Settings`), `Shell.AppSystem`, `Main`, `Scripting`.
  - External runtime assumptions: `journalctl` availability and `org.gnome.gedit.desktop` installed.
- **Integration role**: Broad, practical performance benchmark blending shell animation cost, redraw cost, and desktop app startup.
- **Risks**:
  - Contains likely bug: `Main.overview.show(); Scripting.waitLeisure();` missing `await`, risking race in overview redraw phase.
  - Environment coupling (systemd journal fields, gedit presence) may fail outside expected test image.
  - Temporarily disables animations; failure before reset could leave altered desktop setting.
- **Study notes**:
  - Strong example of combining shell-internal timing hooks with system-level event timestamps.
  - Median computation avoids outlier sensitivity; good baseline for perf CI.

---

### `sources/desktop/gnome-shell/tests/shell/minimal.js`
- **Purpose**: No-op baseline test skeleton with `init()`, `run()`, `finish()`.
- **Important symbols/config**:
  - Empty lifecycle exports define expected harness interface.
- **Dependencies**:
  - Implicit dependency on test harness loading these exported hooks.
- **Integration role**: Template/sanity placeholder to validate harness plumbing with minimal behavior.
- **Risks**:
  - No assertions or coverage; only useful for framework-level checks.
- **Study notes**:
  - Canonical minimal contract for writing new shell test scripts.

---

### `sources/desktop/gnome-shell/tests/shell/multiMonitor.js`
- **Purpose**: Verifies multi-monitor geometry/state propagation after adding a test monitor.
- **Important symbols/config**:
  - `run()` waits for `Main.layoutManager` `monitors-changed` promise, then creates `MetaTest.TestMonitor`.
  - `finish()` performs detailed consistency checks:
    - monitor count (`global.display.get_n_monitors() === 2`)
    - aggregated `global.screen_width/height`
    - stage dimensions vs screen dimensions
    - layout manager monitor list, primary monitor, background manager count
    - per-monitor geometry/index equality.
  - `expectEqual()` centralizes assertion formatting.
- **Dependencies**:
  - `MetaTest`, `Main.layoutManager`, global display/stage geometry APIs.
- **Integration role**: Structural correctness guard for monitor layout bookkeeping across display stack + shell layout manager.
- **Risks**:
  - Assumes exactly one existing monitor before test monitor injection.
  - Uses internal field `Main.layoutManager._bgManagers` (private-ish, brittle to refactors).
- **Study notes**:
  - Good model for post-event invariant validation across multiple related APIs, not just single signal success.

