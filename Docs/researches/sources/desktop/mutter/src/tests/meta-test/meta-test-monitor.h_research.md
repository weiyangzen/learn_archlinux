# Research: sources/desktop/mutter/src/tests/meta-test/meta-test-monitor.h

Source group: `group-011675-fd43a6bc792c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/meta-test/meson.build`
- **Purpose**
  - Defines install-time exposure of `meta-test` public test headers under a package include subdir.
- **Important symbols/configuration**
  - `mutter_test_includesubdir = pkgname / 'meta-test'`: install include path fragment.
  - `mutter_test_public_headers`: exports `meta-context-test.h` and `meta-test-monitor.h`.
  - `install_headers(..., subdir: mutter_test_includesubdir)`: makes these headers consumable by external/internal test utilities.
- **Dependencies**
  - Relies on Meson variables/functions from surrounding build context (`pkgname`, `files`, `install_headers`).
- **Integration role**
  - Build-system bridge that turns the test API headers into installable interface artifacts.
- **Risks**
  - If `pkgname` or install layout changes upstream, include paths for consumers can silently break.
  - Exporting headers without matching ABI expectations can create version-coupling issues for test tooling.
- **Study notes**
  - Check parent `meson.build` for where `pkgname` is defined and whether this is always installed or gated by test options.

### `sources/desktop/mutter/src/tests/meta-test/meta-context-test.h`
- **Purpose**
  - Declares a test-specific `MetaContext` subclass API for constructing test contexts and running test flows.
- **Important symbols/configuration**
  - `MetaContextTestType`: backend modes (`HEADLESS`, `VKMS`, `TEST`).
  - `MetaContextTestFlag`: bitflags for behavior toggles (`TEST_CLIENT`, `NO_X11`, `NO_ANIMATIONS`).
  - `MetaTestRunFlags`: currently `CAN_SKIP` support for test execution policy.
  - `G_DECLARE_DERIVABLE_TYPE (MetaContextTest, ..., MetaContext)`: derivable GObject type based on `MetaContext`.
  - API surface:
    - `meta_create_test_context(type, flags)`
    - `meta_context_test_run_tests(context_test, flags)`
    - `meta_context_test_wait_for_x11_display(...)`
    - `meta_context_test_set_background_color(..., CoglColor color)`
- **Dependencies**
  - `meta/common.h`, `meta/meta-context.h`, GLib type system macros via included Mutter headers.
  - Uses `CoglColor` in API, implying Cogl dependency visibility for callers.
- **Integration role**
  - Central control interface for configuring/display backend behavior in Mutter test harnesses.
- **Risks**
  - Flag combinations may be invalid/untested (not described here).
  - `wait_for_x11_display` can introduce hangs/timeouts if environment assumptions fail.
  - Public dependency on `CoglColor` ties callers to graphics stack headers/types.
- **Study notes**
  - Locate implementation to map each enum value/flag to runtime behavior and skip semantics.
  - Verify whether default context type/flags differ by test environment (CI vs local).

### `sources/desktop/mutter/src/tests/meta-test/meta-test-monitor.h`
- **Purpose**
  - Declares a small GObject API to create/destroy synthetic test monitors tied to a `MetaContext`.
- **Important symbols/configuration**
  - `G_DECLARE_FINAL_TYPE (MetaTestMonitor, ..., GObject)`: non-derivable monitor helper object.
  - `meta_test_monitor_new(context, width, height, refresh_rate, error)`: constructor with explicit geometry/timing.
  - `meta_test_monitor_destroy(test_monitor)`: teardown entrypoint.
- **Dependencies**
  - GLib/GObject (`glib.h`, `glib-object.h`), Mutter core headers (`meta/common.h`, `meta/meta-context.h`).
  - Error reporting through `GError**`.
- **Integration role**
  - Test utility for display-topology simulation; likely used by compositor/display-manager tests requiring controlled monitor parameters.
- **Risks**
  - Constructor parameter validation boundaries (size/rate) are not visible in header; misuse could fail late.
  - Manual destroy API on a GObject type may require strict lifecycle discipline to avoid leaks/double-destroy patterns.
- **Study notes**
  - Inspect implementation to confirm ownership/refcount contract (`new` + `destroy` vs `g_object_unref` expectations).
  - Check how monitor instances interact with context teardown ordering in tests.

