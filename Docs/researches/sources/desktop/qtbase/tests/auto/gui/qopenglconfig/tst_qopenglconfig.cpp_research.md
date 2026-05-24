# Research: sources/desktop/qtbase/tests/auto/gui/qopenglconfig/tst_qopenglconfig.cpp

Source group: `group-016261-2667df999e0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/qopenglconfig/CMakeLists.txt`

- **Purpose**
  - Defines the `tst_qopenglconfig` Qt auto test target and wires in test data (`buglist.json`).

- **Important symbols/configuration**
  - Conditional standalone setup:
    - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, creates project, and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qopenglconfig ...)`:
    - `SOURCES`: `tst_qopenglconfig.cpp`
    - `LIBRARIES`: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`
    - `TESTDATA`: includes `buglist.json`

- **Dependencies**
  - Qt internal test infra (`qt_internal_add_test`)
  - Private Qt modules (`CorePrivate`, `GuiPrivate`) indicate internal API usage.

- **Integration role**
  - Build-system entrypoint that ensures the runtime buglist fixture is shipped with the test and linked against GUI/OpenGL-capable internals.

- **Risks**
  - Reliance on private Qt libs can break with internal refactors.
  - Standalone/non-standalone branch behavior may diverge if Qt build internals change.

- **Study notes**
  - This file is minimal but critical: confirms `buglist.json` is intentional test input, not incidental data.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/qopenglconfig/buglist.json`

- **Purpose**
  - Fixture JSON for validating GPU buglist parsing/matching logic in `QOpenGLConfig::gpuFeatures(...)`.

- **Important symbols/configuration**
  - Top-level metadata: `"name"`, `"version": "0.9"`, `"entries"`.
  - Matching fields exercised:
    - `vendor_id`, `device_id`
    - `os.type`, `os.version` (with `op` and `value`), `os.release`
    - `driver_version` comparators
    - `driver_description` substring-like matching behavior (as implied by test data)
    - `gl_vendor`
    - `exceptions` (negation/exclusion)
    - `features` result set
  - Entries include intentionally non-applicable rules plus applicable rules (`feature1`, `feature2`, `win10_feature`, `cool_feature`).

- **Dependencies**
  - Consumed by `QOpenGLConfig::gpuFeatures` in test code via `QFINDTESTDATA`.

- **Integration role**
  - Encodes rule grammar coverage for OS/version/device/vendor/driver/gl-vendor branches in matching engine.

- **Risks**
  - Duplicate `"id": 4` appears twice (wrong vendor / wrong device); harmless for parsing unless IDs are expected unique by tooling.
  - Fixture semantics are tied to parser behavior; changes in comparison or string matching could silently invalidate expectations.

- **Study notes**
  - Good compact map of supported blacklist schema fields.
  - Includes both positive and negative cases, useful as a schema-learning artifact.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/qopenglconfig/tst_qopenglconfig.cpp`

- **Purpose**
  - Qt GUI/OpenGL diagnostic + verification test:
    - logs environment/graphics capabilities for CI visibility,
    - validates GL context creation,
    - validates `QOpenGLConfig` GPU feature matching against fixture and built-in Windows blacklist JSON parsing.

- **Important symbols/configuration**
  - Test class: `tst_QOpenGlConfig` with slots:
    - `initTestCase()` skips if platform lacks `QPlatformIntegration::OpenGL`.
    - `testConfiguration()` logs platform, screens, capabilities, optional native GPU info.
    - `testGlConfiguration()` creates `QWindow` + `QOpenGLContext`, dumps GL vendor/renderer/version/extensions, verifies `Gpu::fromContext().glVendor` non-empty.
    - `testBugList()` asserts expected feature sets for multiple synthetic GPUs/OS combos using `buglist.json`.
    - `testDefaultWindowsBlacklist()` (Windows-only) parses `:/qt-project.org/windows/openglblacklists/default.json`.
  - Helper functions/operators:
    - `dumpConfiguration`, `dumpGlConfiguration`
    - `QTextStream <<` overloads for `QSize`, `QRect`, `QSizeF`, `QSurfaceFormat`
    - `msgSetMismatch(...)` for detailed assertion text
  - Macro: `DUMP_CAPABILITY(...)` for capability logging.

- **Dependencies**
  - Qt GUI/OpenGL and private APIs:
    - `QGuiApplicationPrivate`, `QPlatformIntegration`, `QOpenGLConfig` private header (`qopengl_p.h`)
    - `QOpenGLContext`, `QOpenGLFunctions`, `QScreen`, `QWindow`
  - Qt Test framework (`QTest`, `QTEST_MAIN`)
  - JSON parsing (`QJsonDocument`) for built-in blacklist validation.

- **Integration role**
  - Acts as a regression and observability test in QtBase GUI stack, especially where full OpenGL tests may be marked insignificant; provides actionable CI diagnostics for platform/GPU failures.

- **Risks**
  - Platform-dependent behavior can create flaky diagnostics (driver/environment variance).
  - Uses private APIs; future internal changes may require test updates.
  - `testGlConfiguration()` assumes context creation/current binding succeeds on supported OpenGL platforms; headless/CI setups can still fail.
  - Windows blacklist test checks parseability only, not semantic correctness.

- **Study notes**
  - `testBugList()` is the core semantic verification for rule matching:
    - positive match by vendor/device/driver version (`feature1`)
    - match via driver description (`feature2`)
    - match via `os.release` (`win10_feature`)
    - GL vendor matching (`cool_feature`)
  - Useful reference for expected `QOpenGLConfig::Gpu` constructors:
    - `fromDevice(...)`, `fromGLVendor(...)`, `fromContext()`.

