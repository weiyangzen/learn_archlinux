# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetmetatype/tst_qwidgetmetatype.cpp

Source group: `group-016772-0e36307e4eef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetmetatype/CMakeLists.txt`

**Purpose**
Defines and registers the `tst_qwidgetmetatype` auto-test target in Qt’s test build system.

**Important symbols/configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`:
  Enables standalone test-project bootstrap when not already inside a Qt superbuild.
- `find_package(Qt6BuildInternals ... STANDALONE_TEST)`:
  Pulls Qt test infrastructure for external/standalone execution.
- `qt_internal_add_test(tst_qwidgetmetatype ...)`:
  Declares the test and its source.
- Linked modules:
  - `Qt::Gui`
  - `Qt::Widgets`

**Dependencies**
- CMake >= 3.16 (in standalone path).
- Qt build internals package and Widgets/Gui libraries.

**Integration role**
Bridges this test into both:
- in-tree Qt CI/test runs, and
- standalone test builds used by developers or packaging systems.

**Risks**
- Relies on internal helper `qt_internal_add_test`; portability outside Qt’s expected build ecosystem is limited.
- If standalone guard logic changes globally, this test may stop being independently buildable.

**Study notes**
- This file is mostly boilerplate but confirms the test belongs to Widgets kernel coverage and is intentionally runnable in multiple build contexts.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetmetatype/tst_qwidgetmetatype.cpp`

**Purpose**
Validates QWidget-related metatype behavior:
1. correct `QMetaObject` association for pointer/value types, and  
2. save/load (`QMetaType::save/load`) behavior for built-in widget-adjacent metatypes.

**Important symbols/configuration**
- `tst_QWidgetMetaType` test class with slots:
  - `metaObject()`
  - `saveAndLoadBuiltin_data()`
  - `saveAndLoadBuiltin()`
- `CustomWidget : QWidget`:
  Local custom type used to verify custom widget pointer metatype metadata.
- Compile-time assertions:
  - `QSizePolicy` is built-in.
  - `QWidget*`, `QList<QSizePolicy>`, `QMap<QString,QSizePolicy>` are not built-in.
- `QMetaType::fromType<T>().metaObject()` checks expected static metaobjects.
- Data-driven test:
  - columns: `type` (`int` metatype id), `isStreamable` (`bool`)
  - rows generated via `QT_FOR_EACH_STATIC_WIDGETS_CLASS(...)`.
- Streaming path:
  - allocate via `QMetaType(type).create()`
  - serialize/deserialize via `QDataStream`
  - verify status and behavior match `isStreamable`
  - cleanup via `destroy()`.

**Dependencies**
- Qt Test (`QTest`), Qt Core metatype/streaming, Qt Widgets (`QWidget`, `QLabel`, `QSizePolicy`).
- Macro list `QT_FOR_EACH_STATIC_WIDGETS_CLASS` from Qt headers/build config.

**Integration role**
Acts as regression coverage for Qt metatype registry and stream operators tied to Widgets types, guarding ABI/runtime behavior used by QVariant, queued connections, and serialization flows.

**Risks**
- Test assumes “all widgets built-in types are streamable” via default `StreamingTraits`; if Qt changes streamability of any listed static widgets type, expectations may need explicit specialization updates.
- Double `load()` checks depend on stream position/status handling; subtle QDataStream behavior changes could cause brittle failures.
- Uses runtime metatype IDs (`int`), so failures may be less descriptive without extra diagnostics.

**Study notes**
- Good reference for:
  - distinguishing built-in vs registered metatypes,
  - retrieving metaobjects from metatypes,
  - generic create/save/load/destroy metatype lifecycle.
- The macro-driven row generation is key: coverage automatically tracks the framework’s static widgets type list rather than hardcoding type cases.

