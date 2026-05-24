# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguimetatype/tst_qguimetatype.cpp

Source group: `group-016201-f9c36e80ad65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguimetatype/CMakeLists.txt`

- **Purpose:** Defines the `tst_qguimetatype` auto test target for Qt GUI metatype behavior.
- **Key configuration:**
  - Conditional standalone setup:
    - If not building inside full Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, creates project `tst_qguimetatype`, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qguimetatype ...)` registers the test.
  - Test source: `tst_qguimetatype.cpp`.
  - Linked module: `Qt::Gui`.
- **Dependencies:** CMake + Qt internal test macros + Qt GUI module.
- **Integration role:** Build-system entrypoint that makes this test runnable in both in-tree Qt builds and standalone test contexts.
- **Risks/notes:** Relies on Qt internal CMake API (`qt_internal_add_test`), so it is coupled to Qt’s own build infrastructure and conventions.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguimetatype/tst_qguimetatype.cpp`

- **Purpose:** Validates `QMetaType` support for built-in GUI types (creation, copy creation, size, flags/traits, in-place construction, and stream save/load).
- **Important symbols/configuration:**
  - `Q_DECLARE_METATYPE(QMetaType::Type)` enables test-data transport for enum values.
  - GUI type list macros:
    - `FOR_EACH_GUI_METATYPE_BASE`
    - `FOR_EACH_GUI_METATYPE` (adds `QCursor` unless `QT_NO_CURSOR`).
  - Compile-time checks:
    - `static_assert` that listed GUI types are built-in (`QMetaTypeId2<T>::IsBuiltIn`).
    - Negative asserts for containers like `QList<QPen>` / `QMap<QString, QPen>`.
  - `MetaEnumToType<ID>` maps `QMetaType::ID` to C++ type.
  - `TypeComparator` with specializations (`QPixmap`, `QBitmap`, optional `QCursor`) to handle types without robust `operator==`.
  - `DefaultValueFactory` and `TestValueFactory` provide default/custom instances for comparisons.
  - Data-driven QTest slots: `create`, `createCopy`, `sizeOf`, `flags`, `flags2`, `construct`, `constructCopy`, `saveAndLoadBuiltin`.
  - Trait helpers: `QTypeInfo`, standard type traits, `QTypeTraits`, `QT_FOR_EACH_STATIC_GUI_CLASS`.
- **Dependencies:** `QtCore`, `QtGui`, `QTest`, Qt metatype internals/macros, conditional features (`QT_NO_CURSOR`, `QT_CONFIG(shortcut)`).
- **Integration role:** Regression coverage for GUI-side metatype contracts that Qt runtime, QVariant transport, reflection, and serialization depend on.
- **Risks:**
  - Macro-maintained type lists can drift from actual static GUI metatype set.
  - Equality checks for some types are intentionally shallow (e.g., pixmap/bitmap size only), so semantic differences may be missed.
  - Conditional compilation (`QT_NO_CURSOR`, shortcut config) means coverage differs by build configuration.
  - Comments indicate near-duplication with core metatype tests; parallel logic can diverge over time.
- **Study notes:**
  - Compare with `tst_qmetatype`/`tst_qwidgetmetatype` for shared patterns and divergence.
  - Track how `QMetaType::create/construct/destruct/save/load` are expected to behave with aligned storage and stream status handling.
  - Review `QT_FOR_EACH_STATIC_GUI_CLASS` definition to understand full tested type surface.

