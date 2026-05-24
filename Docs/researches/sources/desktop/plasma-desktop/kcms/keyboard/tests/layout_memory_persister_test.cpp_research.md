# Research: sources/desktop/plasma-desktop/kcms/keyboard/tests/layout_memory_persister_test.cpp

Source group: `group-011879-8e1a9fe53bb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/CMakeLists.txt`

- **Purpose:** Defines the keyboard KCM test executables, registration with CTest, and test-time fixture/config file staging.
- **Important symbols/configuration:**
  - `macro(KEYBOARD_DAEMON_UNIT_TESTS _testname)` standardizes creation of `_testname_test` binaries from test file + production sources.
  - Invocations: `keyboard_daemon_unit_tests(xkb_rules)` and `keyboard_daemon_unit_tests(iso_codes)`.
  - Explicit tests: `flags_test`, `layout_memory_persister_test`, conditional `keyboard_daemon_test`.
  - `configure_file(... COPYONLY)` copies `base*.xml` into build tree for tests that expect config fixtures.
  - `if(X11_XTest_FOUND)` gates integration-style daemon test; optional `if(HAVE_XINPUT)` adds `X11::Xi`.
- **Dependencies:** Heavy Qt/KF/X11/XCB surface (`Qt::Test`, `Qt::Xml`, `Qt::Concurrent`, `Qt::GuiPrivate`, `KF6::*`, `Plasma::Plasma`, `X11::*`, `XCB::*`, `PkgConfig::XKBREGISTRY`), plus `kcm_keyboard_static` and `kded_keyboard`.
- **Integration role:** Connects unit/integration tests to the same low-level keyboard stack used by the module, including real XKB/X11 parsing paths and daemon-linked behavior.
- **Risks:**
  - Reliance on private API `Qt::GuiPrivate` can break across Qt upgrades.
  - Conditional X11/XTest/XInput gates can silently reduce coverage on some CI environments.
  - Some tests compile production `.cpp` directly into test binaries, increasing coupling and potential ODR/maintenance complexity.
- **Study notes:** Treat this as a map of “what behavior is validated where”; follow each `add_executable` source list to understand test scope versus pure unit vs environment-bound integration.

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/flags_test.cpp`

- **Purpose:** Verifies `Flags` behavior for icon resolution and layout label generation (short/long text).
- **Important symbols/configuration:**
  - `FlagsTest` with `initTestCase/cleanupTestCase` lifecycle.
  - `testRules()` checks:
    - `getIcon("us")` non-null; empty key returns null icon.
    - `getShortText()` selection logic with `LayoutUnit` variants and display name override.
    - `getLongText()` expected human-readable mapping for known/unknown variants.
  - `QTEST_MAIN(FlagsTest)` indicates GUI-capable Qt test harness.
- **Dependencies:** `Flags`, `KeyboardConfig`, `KeyboardSettings`, `x11_helper`, `xkb_rules`; Qt `QIcon`, `QTest`.
- **Integration role:** Covers user-visible keyboard indicator text/icon formatting logic, tied to layout metadata/rules resolution.
- **Risks:**
  - Hardcoded expectations like `"English (US)"` can fail if upstream rule text/localization changes.
  - Test uses real rules/context indirectly; failures may reflect environment/data drift rather than logic regressions.
- **Study notes:** Good entry point for understanding naming precedence: explicit display name > layout code fallback; and long-name lookup behavior for missing variants.

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/iso_codes_test.cpp`

- **Purpose:** Validates ISO language code dataset loading/lookup and basic performance path.
- **Important symbols/configuration:**
  - Constructs `IsoCodes(IsoCodes::iso_639_3)` in `initTestCase`.
  - `testIsoCodes()` asserts list non-empty and verifies `"eng"` resolves to `"English"`.
  - `testIso639_3_Codes()` validates another code (`"ant"`) maps to `"Antakarinya"` (not raw code echo).
  - `loadIsoCodesBenchmark()` measures construction cost via `QBENCHMARK`.
- **Dependencies:** `../iso_codes.h`, Qt `QTest`.
- **Integration role:** Ensures language metadata backing keyboard rules/display is populated and queryable.
- **Risks:**
  - Exact-name assertions depend on external iso-codes data version/packaging consistency.
  - Benchmark in test suite can add runtime variance across CI hosts.
- **Study notes:** The commented `iso_639`/other attrs hint historical schema changes; current active path is ISO 639-3 IDs.

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/keyboard_daemon_test.cpp`

- **Purpose:** Minimal smoke test for constructing `KeyboardDaemon` in a Qt test process.
- **Important symbols/configuration:**
  - `keyboardDaemon = new KeyboardDaemon(this, QList<QVariant>())` in `initTestCase`.
  - `testDaemon()` currently only asserts non-null daemon instance.
  - Large block of richer assertions is commented out (icons/layouts/rules scenarios).
- **Dependencies:** `keyboard_daemon`, plus includes for `flags`, `keyboard_config`, `xkb_rules`; Qt `QTest`.
- **Integration role:** Primarily a boot/sanity check ensuring daemon object can initialize under test environment; deeper behavior is delegated elsewhere or currently untested here.
- **Risks:**
  - Very low assertion density; may miss functional regressions in daemon runtime behavior.
  - Potential false confidence: passing test mostly means constructor didn’t crash.
- **Study notes:** Combined with CMake gating (`X11_XTest_FOUND`), this is likely meant for environment-sensitive integration smoke coverage rather than logic completeness.

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/layout_memory_persister_test.cpp`

- **Purpose:** Exercises persistence/restore semantics of keyboard layout memory across switching policies.
- **Important symbols/configuration:**
  - `TestLayoutMemory` exposes internal `layoutMap` for assertions.
  - Uses `QTemporaryFile` as persistence target.
  - Scenarios:
    - `testSaveNA()`: window policy should not persist/restore.
    - `testSaveGlobal()`: global layout persisted, restore validity depends on configured available layouts.
    - `testSaveByApp()`: per-application layout sets persisted; restore filters invalid entries until required layouts are present.
- **Dependencies:** `KeyboardConfig`, `KeyboardSettings`, `LayoutMemory`, `LayoutMemoryPersister`; Qt `QApplication`, `QTemporaryFile`, `QTest`.
- **Integration role:** Validates policy-aware state durability and compatibility filtering between saved data and current layout config.
- **Risks:**
  - Tests directly mutate internals via subclass exposure; can couple tightly to implementation details.
  - `Q_ASSERT(file.open())` depends on debug/assert behavior and may be less explicit than runtime failure checks in release-like modes.
- **Study notes:** Strongest behavioral test in this set; useful for understanding how invalid/missing layouts are dropped during restore.

### `sources/desktop/plasma-desktop/kcms/keyboard/tests/xkb_rules_test.cpp`

- **Purpose:** Validates parsed XKB rules content and round-trip-ish XML emission from in-memory rule structures.
- **Important symbols/configuration:**
  - Uses singleton `Rules::self()` and checks non-empty `modelInfos`, `layoutInfos`, `optionGroupInfos`.
  - Iterative integrity tests for required fields on models/layouts/variants/languages/options.
  - `testWriteNewXml()` builds a `QDomDocument` (`xkbConfigRegistry` v2.0 style) and writes `base2.xml`.
- **Dependencies:** `xkb_rules.h`, Qt XML stack (`QDomDocument`, `QFile`, `QTextStream`), `QTest`.
- **Integration role:** Guards parsing completeness of keyboard rules and verifies data can be materialized into expected XML structure.
- **Risks:**
  - Writes to fixed filename `base2.xml` in working directory; can cause artifact leakage/collision in parallel test runs.
  - Structural assertions are mostly non-empty checks, so semantic correctness can still regress undetected.
- **Study notes:** This is both validator and ad-hoc serializer test; useful for inspecting the effective schema the module expects from XKB registry data.

