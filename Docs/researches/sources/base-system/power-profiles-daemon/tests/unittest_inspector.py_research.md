# Research: sources/base-system/power-profiles-daemon/tests/unittest_inspector.py

Source group: `group-004364-542a432b4b88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/power-profiles-daemon/tests/integration_test.py`

**Purpose**
- End-to-end integration suite for `power-profiles-daemon` and `powerprofilesctl` using a fake system bus and fake sysfs/proc via `umockdev`.
- Verifies D-Bus API behavior, driver detection/selection, profile switching semantics, policy/authorization, and CLI UX/error handling.

**Important symbols / configuration**
- `Tests(dbusmock.DBusTestCase)`: primary test harness.
- D-Bus constants:
  - `PP`, `PP_PATH`, `PP_INTERFACE` for modern API (`org.freedesktop.UPower.PowerProfiles`).
  - `LegacyDBusNameTests` overrides these to legacy name/path/interface and re-runs inherited coverage.
- Lifecycle helpers:
  - `setUpClass()` picks daemon binary (build tree, jhbuild, or installed service `ExecStart=`), starts fake system bus, configures fatal GLib warnings.
  - `start_daemon()` launches daemon with env wiring (`UMOCKDEV_DIR`, `PPD_LD_PRELOAD`, optional wrappers/valgrind), async-connects D-Bus proxy, tracks `g-properties-changed`.
  - `stop_daemon()` terminates process and optional persisted profile file cleanup.
- Core assertion utilities:
  - `assert_eventually()`, `assert_condition_persists()`, plus file/sysfs/D-Bus-specific eventual assertions.
- Sysfs/proc fixture builders:
  - `create_platform_profile()`, `create_empty_platform_profile()`, `create_custom_platform_profile()`, `create_dytc_device()`, `create_amd_apu()`, etc.
- CLI coverage hook:
  - `python_coverage_commands()` / `powerprofilesctl_command()` use `PPD_PYTHON_COVERAGE`.

**Dependencies**
- Python: `dbus`, `gi` (`GLib`, `Gio`, `UMockdev`), `dbusmock`, `unittest`, stdlib process/fs modules.
- Runtime tools/env: `umockdev-wrapper`, optional `chattr`, optional valgrind wrapper, optional LD_PRELOAD libs from Meson.
- D-Bus mock templates: `polkitd`, `upower`, `logind` provided by `python-dbusmock`.

**Integration role**
- Main behavioral contract test for daemon and CLI:
  - Driver paths: Intel P-State, AMD P-State, ACPI platform profile, DYTC, placeholder behavior.
  - Dynamic states: degradation reasons, battery-aware transitions, suspend/resume reapply, late driver load.
  - Actions: `trickle_charge`, `amdgpu_dpm`, `amdgpu_panel_power`, blocklist/enablement.
  - Access control: polkit allow/deny for profile switching and holds.
  - Hold/release semantics and priority resolution.
  - CLI commands (`list/get/set/launch/configure-*`) and non-traceback failures.

**Risks / fragility**
- High async sensitivity: many polling/timeouts and GLib main-loop iterations can be flaky under slow CI.
- Log-string-coupled assertions (`have_text_in_log`) may fail on harmless message wording changes.
- Heavy environment dependence (`LD_PRELOAD`, wrappers, external mock/template availability).
- Extremely broad file with many scenarios; failures can be hard to localize quickly.
- Privilege/filesystem behavior differences (`chattr`, immutable toggling) can vary by platform/kernel.

**Study notes**
- Start by mapping helper methods to test families before reading individual tests.
- Group tests mentally into: startup/API basics, CPU drivers, platform drivers, battery/logind events, actions, holds/persistence, CLI.
- `LegacyDBusNameTests` is mostly compatibility verification by inheritance reuse; overridden tests document known legacy API differences.

---

## `sources/base-system/power-profiles-daemon/tests/meson.build`

**Purpose**
- Meson test orchestration for this directory: discovers test methods, wires environment, and registers one Meson test per unittest case.

**Important symbols / configuration**
- `envs` sets:
  - `PPD_TEST_VERBOSE=true`
  - `top_builddir`
  - later `PPD_LD_PRELOAD` and optional `PPD_PYTHON_COVERAGE`.
- Dynamic test discovery:
  - Runs `unittest_inspector.py integration_test.py` and splits stdout into `unit_tests`.
  - Iterates `unit_tests` and calls `test(ut, python3, args: [integration_tests, ut], env: envs)`.
- Optional valgrind setup:
  - `add_test_setup('valgrind', ...)` with suppression file and `PPD_TEST_WRAPPER=...`.
- Preload library resolution:
  - Currently supports `asan` via compiler `-print-file-name=libasan.so`, including linker-script handling.
- Optional lint test:
  - `pylint-integration-tests` with disabled warnings (`W0511`, `C0302`).

**Dependencies**
- Meson features (`environment`, `run_command`, `test`, `add_test_setup`), Python3, optional `valgrind`, optional `coverage`, optional `pylint`.
- Uses `glib_dep` variables for suppression path.

**Integration role**
- Converts monolithic unittest module into granular Meson tests, improving CI reporting and rerun targeting.
- Central place where integration runtime env is injected into test process.

**Risks / fragility**
- Discovery depends on script output format and newline splitting.
- Preload discovery via shell tools (`grep`, `cat`) and linker-script parsing is brittle.
- Mutating `tests = []` in preload failure branch appears suspicious/non-local (likely no effect on registered tests).

**Study notes**
- For CI/debug issues, inspect env vars and wrappers set here first.
- If a test appears missing, verify `unittest_inspector.py` output and `unit_tests` parsing.

---

## `sources/base-system/power-profiles-daemon/tests/unittest_inspector.py`

**Purpose**
- Lightweight test introspection utility: loads a unittest source file and prints fully qualified unittest method names.

**Important symbols / configuration**
- `list_tests(module)`:
  - Finds classes that subclass `unittest.TestCase`.
  - Uses `unittest.defaultTestLoader.getTestCaseNames(obj)` to enumerate methods.
  - Emits `ClassName.test_method` strings.
- Main flow:
  - Parses one positional arg (`unittest_source`).
  - Imports module from file path via `importlib.util.spec_from_file_location`.
  - Prints each discovered test name (one per line).

**Dependencies**
- Stdlib only: `argparse`, `importlib.util`, `inspect`, `os`, `unittest`.

**Integration role**
- Feeds Meson with the test-id list so Meson can register each unittest case separately.

**Risks / fragility**
- Import executes module top-level code; any side effects or hard failures in the test module break discovery.
- Includes all `TestCase` subclasses in module namespace; unexpected imports/classes could be picked up.

**Study notes**
- Output format is intentionally simple and stable for Meson parsing.
- Good place to extend if filtering or ordering semantics are needed later.

