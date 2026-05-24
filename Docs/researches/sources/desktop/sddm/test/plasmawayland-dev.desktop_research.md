# Research: sources/desktop/sddm/test/plasmawayland-dev.desktop

Source group: `group-017542-1e07604f5ffe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/test/CMakeLists.txt`
- **Purpose:** Defines three test executables (`ConfigurationTest`, `QMLThemeConfigTest`, `SessionTest`) and registers them with CTest.
- **Important symbols/configuration:** `QT_USE_QTTEST`, `add_test(...)`, Qt major-versioned targets (`Qt${QT_MAJOR_VERSION}::...`), QML test run args (`-platform offscreen`, `-input ...QMLThemeConfigTest.qml`).
- **Dependencies:** Links against `Qt::Core`, `Qt::Test`, `Qt::Quick`, `Qt::QuickTest`; compiles shared source files from `../src/common` (e.g., `ConfigReader.cpp`, `ThemeConfig.cpp`, `Configuration.cpp`, `Session.cpp`).
- **Integration role:** Test harness bridge between common library code and CI/CTest; ensures QML tests can run headless.
- **Risks:** Relative include/source paths are brittle to tree moves; `QT_USE_QTTEST` is legacy-style and may be less relevant in modern CMake/Qt patterns.
- **Study notes:** Compare with top-level test enablement to confirm these tests are always built/run in CI.

---

### `sources/desktop/sddm/test/ConfigurationTest.cpp`
- **Purpose:** Validates config parsing, defaults, persistence behavior, section handling, unknown-key preservation, enum serialization, layered config dirs, and reload-on-file-change behavior.
- **Important symbols/configuration:** Test cases `Basic`, `Sections`, `Unused`, `LineChanges`, `CustomEnum`, `RightOnInit`, `RightOnInitDir`, `FileChanged`; file constants from header (`CONF_FILE`, `CONF_DIR`, `SYS_CONF_DIR`).
- **Dependencies:** `TestConfig` generated via macros in `ConfigurationTest.h`; Qt test framework (`QTEST_MAIN`, `QVERIFY`), file APIs (`QFile`, `QDir`), timing (`QTest::qWait`).
- **Integration role:** Regression suite for `ConfigReader`/`Configuration` semantics used by runtime SDDM config logic.
- **Risks:** `qWait(2000)`-based mtime tests can be slow/flaky on unusual filesystems/time resolution; tests touch real local files/directories in working dir and assume cleanup succeeds.
- **Study notes:** `Unused` specifically asserts unknown lines/sections survive rewrite; that is a key compatibility contract.

---

### `sources/desktop/sddm/test/ConfigurationTest.h`
- **Purpose:** Declares `ConfigurationTest` fixture and defines `TestConfig` schema used by parser tests.
- **Important symbols/configuration:** `Config(...)`, `Entry(...)`, `Section(...)` macro-based schema; enum `CustomType {FOO,BAR,BAZ}`; stream operators `operator>>` / `operator<<` mapping enum to `foo|bar|baz`.
- **Dependencies:** `ConfigReader.h` macro system, Qt types (`QString`, `QStringList`, `QTextStream`, `QObject`).
- **Integration role:** Encodes expected config metadata/defaults that tests exercise against parser/save/load implementation.
- **Risks:** Macro-generated API can hide behavior and complicate refactoring/debugging; preprocessor constants define test file names globally.
- **Study notes:** Unknown enum input falls back to `BAZ` by design (`operator>>` default branch).

---

### `sources/desktop/sddm/test/QMLThemeConfigTest.cpp`
- **Purpose:** Bootstraps a Qt Quick Test environment for theme config access from QML.
- **Important symbols/configuration:** `Setup::qmlEngineAvailable`, context property name `"config"`, `SDDM::ThemeConfig("theme.conf", this)`, `QUICK_TEST_MAIN_WITH_SETUP`.
- **Dependencies:** `QQmlEngine`, `QQmlContext`, `QtQuickTest`, `ThemeConfig.h`.
- **Integration role:** Connects C++ theme config object to QML test script, validating QML-facing API contract.
- **Risks:** Hardcoded `"theme.conf"` relies on test data location/working directory assumptions.
- **Study notes:** Lifetime is parented to `Setup`, so context object survives for test execution.

---

### `sources/desktop/sddm/test/QMLThemeConfigTest.qml`
- **Purpose:** Verifies dynamic and typed QML APIs of `ThemeConfig`.
- **Important symbols/configuration:** `test_keys`, `test_propertyAPI`, `test_typedAPI`; uses both `Object.keys(config)` and `config.keys()`, plus typed accessors (`boolValue`, `intValue`, `realValue`, `stringValue`).
- **Dependencies:** `QtQuick 2.3`, `QtTest 1.0`, injected `config` context property.
- **Integration role:** Defines expected QML behavior: raw property values remain strings, typed getters perform conversion.
- **Risks:** JavaScript truthiness can mislead (`"false"` is truthy), which this test intentionally documents.
- **Study notes:** Conversion-failure behavior is asserted as `0` for numeric typed getters.

---

### `sources/desktop/sddm/test/SessionTest.cpp`
- **Purpose:** Tests `.desktop` session parsing, locale-aware display fields, and validity handling.
- **Important symbols/configuration:** `testCLocale`, `testKOLocale`, `testAlmostInvalid`; `SDDM::Session` types (`WaylandSession`, `X11Session`); `QFINDTESTDATA`.
- **Dependencies:** `Session.h`, `Configuration.cpp`/`ConfigReader.cpp`/`Session.cpp` (from CMake), Qt locale/test APIs.
- **Integration role:** Protects user-visible session metadata parsing and localization behavior in login/session chooser.
- **Risks:** Locale expectations depend on translation selection behavior; environment/Qt locale differences could affect edge cases.
- **Study notes:** “Almost invalid” file still expected valid if required fields are present; parser is intentionally tolerant.

---

### `sources/desktop/sddm/test/almostinvalid.desktop`
- **Purpose:** Minimal/roughly formatted desktop entry fixture used to test tolerant parsing.
- **Important symbols/configuration:** Required-ish keys present: `Type`, `Exec`, `TryExec`, `DesktopNames`, `Name`, `Comment`.
- **Dependencies:** Consumed by `SessionTest::testAlmostInvalid`.
- **Integration role:** Ensures session parser accepts non-ideal but usable desktop files.
- **Risks:** Trailing spaces/format quirks may hide parser normalization assumptions.
- **Study notes:** Lacks many optional fields; useful as a lower-bound validity sample.

---

### `sources/desktop/sddm/test/plasmawayland-dev.desktop`
- **Purpose:** Rich Wayland desktop entry fixture with many localized `Name`/`Comment` translations.
- **Important symbols/configuration:** `Exec`, `DesktopNames=KDE`, base `Name`/`Comment`, `Name[ko]`, `Comment[ko]`, `X-KDE-PluginInfo-Version`.
- **Dependencies:** Used by `SessionTest` for locale resolution checks.
- **Integration role:** Validates that `Session` chooses locale-specific strings (`ko_KO`) and stable base metadata.
- **Risks:** Contains translation data that could drift from expected assertions; one Turkish line appears template-corrupted (`$ {CMAKE_INSTALL_FULL_BINDIR}`), signaling fixture quality issues.
- **Study notes:** Useful for testing fallback from locale-specific to default values when translation missing.

---

### `sources/desktop/sddm/test/theme.conf`
- **Purpose:** Input fixture for QML theme config tests.
- **Important symbols/configuration:** `[General]` keys: `someTrueBool=yes`, `someFalseBool=false`, `someInteger=042`, `someRealNumber=01.5`, `someString="Pie/180"`.
- **Dependencies:** Loaded by `SDDM::ThemeConfig` in QML test setup.
- **Integration role:** Exercises string storage plus typed conversion pathways from same raw values.
- **Risks:** Quoted string and leading-zero numerics rely on parser normalization rules; behavior changes here can break API assumptions.
- **Study notes:** Fixture intentionally includes values that differ in raw-string vs typed interpretations.

