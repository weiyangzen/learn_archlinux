# Research: sources/desktop/qtbase/tests/auto/gui/util/qintvalidator/tst_qintvalidator.cpp

Source group: `group-016312-be6744f97b5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/util/qintvalidator/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qintvalidator` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qintvalidator`.
- **Dependencies**: None (Git ignore metadata only).
- **Integration role**: Keeps build artifacts out of version control for this specific auto-test target.
- **Risks**: If build output name changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms expected test binary name matches CMake target.

---

### `sources/desktop/qtbase/tests/auto/gui/util/qintvalidator/CMakeLists.txt`

- **Purpose**: Defines build wiring for the `tst_qintvalidator` Qt auto-test.
- **Important symbols/config**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target:
    - `qt_internal_add_test(tst_qintvalidator ...)`
    - Source: `tst_qintvalidator.cpp`
    - Link: `Qt::Gui`
- **Dependencies**:
  - Qt test infrastructure (`qt_internal_add_test`)
  - `Qt::Gui` (for `QIntValidator`, `QLocale`, `QValidator`)
- **Integration role**: Registers this validator test into QtBase’s automated GUI/util test suite and supports both in-tree and standalone execution modes.
- **Risks**:
  - Relies on Qt internal CMake APIs; portability outside Qt build ecosystem is limited.
  - Missing/incorrect build internals package would break standalone test configuration.
- **Study notes**: Minimal test wiring; all behavioral coverage lives in `tst_qintvalidator.cpp`.

---

### `sources/desktop/qtbase/tests/auto/gui/util/qintvalidator/tst_qintvalidator.cpp`

- **Purpose**: Comprehensive behavioral test suite for `QIntValidator`, covering range logic, locale-aware parsing, signal emission, and `fixup()` normalization.
- **Important symbols/config**:
  - Test class: `tst_QIntValidator` with slots:
    - `validate_data()/validate()`
    - `validateArabic()`
    - `validateFrench()`
    - `notifySignals()`
    - `fixup_data()/fixup()`
  - Macros for readability: `INV`, `INT`, `ACC` mapping to `QValidator::State`.
  - `Q_DECLARE_METATYPE(QValidator::State)` for data-driven tests.
  - `QTEST_APPLESS_MAIN(tst_QIntValidator)`.
- **Dependencies**:
  - `QTest` data-driven test framework.
  - `QSignalSpy` for signal-count assertions.
  - `QIntValidator`/`QValidator` from `qvalidator.h`.
  - `QLocale` behaviors, including locale-specific grouping and decimal separators.
  - `qScopeGuard` used to restore default locale in `notifySignals()`.
- **Integration role**:
  - Guards core validator semantics used broadly in Qt widgets/input handling.
  - Prevents regressions in parsing across signs, boundaries, overflow-length strings, whitespace/format noise, and localization.
  - Verifies notification contract (`topChanged`, `bottomChanged`, `changed`) for reactive UI code.
- **Risks / subtle points**:
  - Heavy dependence on locale rules; runtime locale behavior changes could affect expectations.
  - `Intermediate` vs `Invalid` distinctions are nuanced and easy to regress when adjusting validation heuristics.
  - `fixup()` tests include floating-looking strings even for `QIntValidator`; behavior is normalization-focused, not strict integer acceptance.
  - `validateFrench()` explicitly checks no accidental fallback to C locale (`"1,000"` invalid in French, valid in C).
- **Study notes**:
  - `validate_data()` is the main spec surface: sign handling (`+`, `-`), boundary inclusivity, prefix states, very long numbers, leading zeros, and mixed-range edge cases.
  - Locale cases worth special attention:
    - Arabic numerals accepted with Arabic locale.
    - French grouping via space handling and separator-position validity.
    - `fixup_data()` captures grouping policies for `C`, `en`, `de`, `hi`, `es` (including Indian grouping and Spanish leftmost-group rules).

