# Research: sources/desktop/gtk/testsuite/headless/run-headless-monitor-tests.sh

Source group: `group-010781-5b684aff2afd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/headless/headless-input-tests.py`

- **Purpose**: End-to-end headless input validation against Mutter RemoteDesktop + ScreenCast DBus APIs, asserting GTK4 receives expected keyboard, pointer, click, drag-and-drop, and text-entry behavior in a Wayland session.
- **Important symbols/config**:
  - `expected_change` + `wait()` + callback asserts form the core event oracle.
  - Event handlers: `key_pressed_cb`, `key_released_cb`, `motion_cb`, `enter_cb`, `pressed_cb`, `released_cb`, `drag_begin`, `do_drop`.
  - Test flows: `basic_keyboard_tests()`, `basic_pointer_tests()`, `dnd_tests()`, `quick_typing_test()`.
  - DBus setup in `mutter_appeared()`: creates RemoteDesktop session, ScreenCast session, stream (`RecordMonitor('Meta-0', {})`), then injects events via `Notify*`.
  - Assumes maximized window dimensions `1024x768`.
- **Dependencies**:
  - Python GI bindings (`Gdk 4.0`, `Gtk 4.0`, `GLib`, `GObject`), `pydbus`.
  - DBus services: `org.gnome.Mutter.RemoteDesktop`, `org.gnome.Mutter.ScreenCast`.
  - Wayland environment via `WAYLAND_DISPLAY`.
- **Integration role**: Consumer-side behavioral test executed by headless launcher script; validates the full compositor->remote input->GTK event path, not just unit-level GTK logic.
- **Risks/fragility**:
  - Heavy timing sensitivity (`sleep`/fixed waits, map animation waits, DND minimum-time assumption).
  - Global mutable state (`expected_change`, `loop`, windows) can couple tests and mask ordering bugs.
  - Strict coordinate and state equality may fail across compositor/animation/input timing variance.
  - `terminate()` exits immediately, limiting teardown robustness if mid-failure.
- **Study notes**:
  - Good reference for how GTK4 event controllers/gestures are wired in CAPTURE phase for deterministic observation.
  - Demonstrates required “kick” events workaround for initial devices before reliable injection.

---

### FILE: `sources/desktop/gtk/testsuite/headless/headless-monitor-tests.py`

- **Purpose**: Validates dynamic virtual monitor add/remove reporting in GTK/GDK monitor model when Mutter ScreenCast virtual outputs are created/stopped.
- **Important symbols/config**:
  - `add_monitor()`/`remove_monitor()` manage per-monitor ScreenCast sessions and streams.
  - `monitor_model = display.get_monitors()` with `items-changed` signal checked by `monitors_changed()`.
  - `expect_monitor()` asserts connector availability, geometry, scale, and refresh rate (`freq` converted to mHz: e.g., `60 -> 60000`).
  - `stream_added_closure()` launches external GStreamer pipeline per stream node.
- **Dependencies**:
  - Python GI (`Gdk`, `GLib`), `pydbus`.
  - Mutter ScreenCast DBus service.
  - External runtime tools: `gst-launch-1.0`, PipeWire/WirePlumber availability (provided by wrapper script).
- **Integration role**: End-to-end monitor hotplug behavior check for headless Wayland stack; ensures GTK’s monitor list tracks compositor virtual monitor lifecycle.
- **Risks/fragility**:
  - Uses `subprocess.Popen(..., shell=True)` with composed command string.
  - Hard-coded long removal timeout (`11s`) indicates compositor latency dependency.
  - `monitors[name] = None` after removal keeps key but invalid value; future access patterns must tolerate this.
  - Global `loop`/`expected_change` synchronization can race on unexpected signals.
- **Study notes**:
  - Useful example of translating compositor-side virtual output actions into observable GDK `items-changed` semantics.
  - Connector property may be delayed; code explicitly handles async connector population.

---

### FILE: `sources/desktop/gtk/testsuite/headless/meson.build`

- **Purpose**: Registers headless test targets and environment wiring in Meson.
- **Important symbols/config**:
  - Sets `GI_TYPELIB_PATH` and `LD_PRELOAD` to ensure tests use the just-built GTK artifacts.
  - Exposes source/build dirs via `MESON_CURRENT_SOURCE_DIR`, `MESON_CURRENT_BUILD_DIR`.
  - Defines tests: `monitor`, `input`, `waylandsocket` under suite `headless`.
  - Guard: skip all these tests when `b_sanitize == 'address'`.
- **Dependencies**:
  - Meson test harness.
  - Shell launcher scripts and `test_executables['waylandsocket']`.
- **Integration role**: Entry point connecting CI/build-system execution to runtime headless scripts.
- **Risks/fragility**:
  - `LD_PRELOAD` can interact badly with tooling/runtime; explicitly incompatible with ASan here.
  - Runtime dependency on external services/binaries is implicit, not validated in Meson layer.
- **Study notes**:
  - Clear pattern for integration tests that must run against in-tree shared libraries rather than system GTK.

---

### FILE: `sources/desktop/gtk/testsuite/headless/run-headless-input-tests.sh`

- **Purpose**: Bootstraps isolated DBus + PipeWire + WirePlumber + headless Mutter environment and runs `headless-input-tests.py`.
- **Important symbols/config**:
  - `dbus-run-session` encloses full stack.
  - Temporary `XDG_RUNTIME_DIR` via `mktemp`.
  - Mutter launched with `--headless --virtual-monitor 1024x768 --no-x11 --wayland-display gtk-test2`.
  - Exports `WAYLAND_DISPLAY=gtk-test2`, `GDK_BACKEND=wayland`, `GTK_A11Y=none`.
  - Logs redirected to `${builddir}/input/*.log`.
- **Dependencies**:
  - `dbus-run-session`, `pipewire`, `wireplumber`, `mutter`, `python3`.
- **Integration role**: Runtime harness used by Meson `input` test.
- **Risks/fragility**:
  - Fixed `sleep 2` startup delays are environment-sensitive.
  - Process cleanup uses plain `kill`; no trap/finally path if script aborts early.
  - No explicit verification that spawned services are healthy before running Python test.
- **Study notes**:
  - Good template for headless compositor integration testing in CI-like environments.

---

### FILE: `sources/desktop/gtk/testsuite/headless/run-headless-monitor-tests.sh`

- **Purpose**: Same harness pattern as input test, but tailored for monitor/ScreenCast test.
- **Important symbols/config**:
  - Sets `MUTTER_DEBUG=screen-cast`.
  - Mutter launched headless on `gtk-test` display (no preset virtual-monitor arg here).
  - Runs `headless-monitor-tests.py`, logs under `${builddir}/monitor`.
- **Dependencies**:
  - Same core runtime: DBus session, PipeWire, WirePlumber, Mutter, Python.
- **Integration role**: Runtime driver for Meson `monitor` target.
- **Risks/fragility**:
  - Same timing and cleanup concerns (`sleep`, direct `kill`).
  - Behavior depends on Mutter ScreenCast virtual monitor semantics and timing.
- **Study notes**:
  - Distinguishes monitor test setup from input test mainly via Mutter flags and script target.

---

### FILE: `sources/desktop/gtk/testsuite/headless/run-headless-wayland-tests.sh`

- **Purpose**: Runs generic Wayland socket test binary (`$1`) inside headless Mutter under DBus session.
- **Important symbols/config**:
  - Creates isolated runtime dir and logs to `${builddir}/wayland`.
  - Launch command: `mutter --headless --virtual-monitor 1024x768 --no-x11 --wayland-display test3 env GDK_BACKEND=wayland $1`.
  - `GTK_A11Y=none` exported.
- **Dependencies**:
  - `dbus-run-session`, `mutter`, provided executable argument.
- **Integration role**: Wrapper for Meson `waylandsocket` test target.
- **Risks/fragility**:
  - Script exits with `exit $status` but `status` is never assigned in this script; exit code handling appears inconsistent.
  - Command form embedding `env GDK_BACKEND=wayland $1` into Mutter invocation is unusual and may rely on Mutter command-forwarding behavior.
  - No explicit teardown needed since Mutter runs foreground here, but failure diagnostics rely on log inspection.
- **Study notes**:
  - Minimal harness compared to other two; likely intended for single-process compositor-run test execution path.

