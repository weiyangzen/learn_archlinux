# Research: sources/desktop/mutter/src/tests/monitor-custom-config-tests.c

Source group: `group-011653-52b75b79c485`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/monitor-config-tests.c`

- **Purpose:** Large baseline regression suite for Mutter’s automatic/default monitor layout logic under hotplug, tiling, HiDPI, lid events, limited CRTC resources, suggested positions, scaling persistence, and duplicate-serial edge cases.
- **Important symbols/config:**
  - `MonitorTestCase` (`setup` + `expect`) is the core test DSL.
  - Execution pattern: `meta_create_monitor_test_setup()` → `meta_emulate_hotplug()` → `meta_check_monitor_configuration()` → `meta_check_monitor_test_clients_state()`.
  - Uses flags like `MONITOR_TEST_FLAG_NO_STORED` vs `MONITOR_TEST_FLAG_NONE` to isolate fallback behavior from persisted custom config behavior.
  - Key manager actions: `meta_monitor_manager_switch_config()`, `meta_monitor_manager_reconfigure()`, lid events via `meta_monitor_manager_lid_is_closed_changed()`.
  - Scale-persistence helper: `create_config_with_scale()`.
- **Dependencies:** `meta-monitor-config-manager`, `meta-monitor-config-utils`, `meta-backend-test`, `monitor-tests-common`; GLib test/log APIs; backend monitor manager internals.
- **Integration role:** Validates monitor policy outcomes that higher layers depend on (Wayland/X11 client geometry updates, DBus-visible state consistency, switch-config UX behavior).
- **Risks/gaps:**
  - Very expectation-heavy; small policy changes can cause broad brittle failures.
  - Relies on synthetic setups; hardware quirks outside modeled fields may still regress.
  - Warning-string matching (`g_test_expect_message`) is sensitive to wording changes.
- **Study notes:** Best read by scenario clusters: linear defaults, tiled aggregation, suggested-position rejection/fallback, lid lifecycle, scale memory, and duplicate-identity handling (`issue 4736` regression coverage).

## `sources/desktop/mutter/src/tests/monitor-custom-config-tests.c`

- **Purpose:** Verifies parsing and application of stored custom monitor XML configs (layout, primary, scale/fractional scale, transforms, tiled configs, interlaced, one-off disable, for-lease behavior).
- **Important symbols/config:**
  - `meta_set_custom_monitor_config(test_context, "*.xml")` drives each scenario.
  - Uses same `MonitorTestCase` expected-state assertions as default-config tests.
  - For transform support variance, toggles `meta_monitor_manager_test_set_handles_transforms(..., TRUE/FALSE)`.
  - Lease coverage includes direct monitor-manager checks and DBus flow (`GetCurrentState` / `ApplyMonitorsConfig`) with explicit GVariant construction.
  - Validation failure test: `meta_test_monitor_custom_detached_groups()` asserts config-store rejects non-adjacent logical groups.
- **Dependencies:** `meta-monitor-config-store`, backend test harness, monitor common helpers, GLib DBus APIs.
- **Integration role:** Ensures persisted/user-authored display configs are correctly loaded, validated, applied, and exposed over DBus, including advanced leasing semantics.
- **Risks/gaps:**
  - Strong coupling to XML fixtures and exact monitor identity fields (`serial`, connector naming).
  - DBus variant signatures are complex and easy to break during API evolution.
  - Transform tests depend on backend capability toggles; behavior divergence is intentional but subtle.
- **Study notes:** Track XML fixture name ↔ expected topology mapping; for-lease tests are especially important for compositor/VR leasing workflows.

## `sources/desktop/mutter/src/tests/monitor-dbus-tests.c`

- **Purpose:** Focused DBus property regression test for `org.gnome.Mutter.DisplayConfig` `HasExternalMonitor`.
- **Important symbols/config:**
  - `wait_for_boolean_property()` polls cached DBus property until expected.
  - `meta_test_monitor_has_external_monitor()` sequences connect/disconnect/disable-external transitions and verifies monitor-manager internal state + DBus property state stay aligned.
  - Uses `meta_monitor_manager_switch_config(META_MONITOR_SWITCH_CONFIG_BUILTIN)` to test “physically connected but inactive external” semantics.
- **Dependencies:** `monitor-tests-common`, GLib DBus proxy APIs, backend monitor manager APIs.
- **Integration role:** Guards client-visible session behavior that shell/UI components consume to infer external display presence.
- **Risks/gaps:**
  - Poll loop via main-context iteration can hide timing/race issues in real async environments.
  - Only covers one DBus property; broader DBus schema/state is tested elsewhere.
- **Study notes:** Key semantic: `HasExternalMonitor` tracks active external monitor state in this flow, not just connector presence.

## `sources/desktop/mutter/src/tests/monitor-gdctl-tests.c`

- **Purpose:** End-to-end tests for the `gdctl` CLI against monitor DBus/config backend, including read commands and apply commands (verify-only, placement, transforms, mode/scale, mirror, for-lease).
- **Important symbols/config:**
  - Shared synthetic topology: `test_case_setup` + baseline `test_case_expect`.
  - `check_gdctl_output()` compares command output to golden files under `tests/gdctl/*` and writes diffs via `MUTTER_GDCTL_TEST_RESULT_DIR`.
  - `check_gdctl_result()` asserts command success for mutating operations.
  - Async process helpers: `read_all_cb`, `wait_check_cb`, `WaitCheckData`.
  - Main parses remaining arg as `gdctl_path`; test context runs headless (`META_CONTEXT_TEST_FLAG_NO_X11`).
- **Dependencies:** monitor config manager APIs, monitor test utils, GLib subprocess/IO async APIs, external `diff` tool, golden output fixtures.
- **Integration role:** Validates command-line UX correctness and that CLI-generated DBus monitor changes map to expected compositor configuration state.
- **Risks/gaps:**
  - Golden-text comparisons are brittle to formatting changes in CLI output.
  - Depends on external `diff` availability and env var for artifact output.
  - Floating-point scale literals can be precision-sensitive.
- **Study notes:** Separate “output contract” tests (`show*`) from “state mutation” tests (`set ...`) when debugging failures; verify-only path ensures no unintended config commit.

