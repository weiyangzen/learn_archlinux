# Research: sources/desktop/qtbase/src/corelib/doc/snippets/qmetaobject-invokable/CMakeLists.txt

Source group: `group-014165-55b7dbafcc34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/doc/snippets/qmetaobject-invokable/CMakeLists.txt`

- **Purpose**: Builds a documentation snippet as an `OBJECT` library for the `qmetaobject-invokable` example, only when Widgets support is enabled.
- **Important symbols/configuration**:
  - `if(NOT QT_FEATURE_widgets) return()` hard-gates the snippet.
  - `add_library(... OBJECT)` avoids producing a standalone executable/library artifact.
  - `COMPILE_OPTIONS "-w"` suppresses warnings for snippet code.
  - Links `Qt::Core` always; conditionally links `Qt::Widgets` and adds `main.cpp`, `window.cpp`.
- **Dependencies**: Qt CMake feature flags (`QT_FEATURE_widgets`), targets `Qt::Core` and `Qt::Widgets`.
- **Integration role**: Participates in Qt’s doc/snippet build pipeline; ensures snippet sources are compiled and validated with the rest of QtBase docs/examples infrastructure.
- **Risks**:
  - Warning suppression (`-w`) can hide regressions in snippet code.
  - Dual `QT_FEATURE_widgets` checks are redundant but harmless.
- **Study notes**: Good example of how Qt docs snippets are conditionally compiled to match module availability.

---

### `sources/desktop/qtbase/src/corelib/doc/snippets/qmetaobject-invokable/main.cpp`

- **Purpose**: Minimal GUI entry point demonstrating runtime meta-object introspection on `Window`.
- **Important symbols/configuration**:
  - `QApplication app(argc, argv);` requires Widgets-capable Qt app context.
  - `window.metaObject()->methodCount()` prints total meta-method count (inherited + declared).
  - `app.exec()` enters event loop.
- **Dependencies**: `<QApplication>`, `<QDebug>`, local `"window.h"`, transitively Qt meta-object system (`Q_OBJECT` in `Window`).
- **Integration role**: Executable behavior for snippet validation; confirms the class is moc-enabled and introspectable.
- **Risks**:
  - `methodCount()` alone does not isolate `invokableMethod`; it may be misleading without comparison to `methodOffset()`/method lookup.
- **Study notes**: Demonstrates that a `QWidget` subclass with `Q_OBJECT` exposes meta-information at runtime.

---

### `sources/desktop/qtbase/src/corelib/doc/snippets/qmetaobject-invokable/window.cpp`

- **Purpose**: Implements two methods to contrast ordinary member functions vs meta-object-invokable methods.
- **Important symbols/configuration**:
  - `normalMethod()` and `invokableMethod()` both call `show()`.
  - Behavioral difference is not in body, but declaration (`Q_INVOKABLE` in header).
- **Dependencies**: `"window.h"` and inherited `QWidget::show()`.
- **Integration role**: Supports the pedagogical point that meta-object accessibility is declaration-driven, not implementation-driven.
- **Risks**:
  - Runtime difference is implicit; without explicit `QMetaObject::invokeMethod` usage, readers may miss the practical effect.
- **Study notes**: Useful for teaching that `Q_INVOKABLE` affects moc metadata generation.

---

### `sources/desktop/qtbase/src/corelib/doc/snippets/qmetaobject-invokable/window.h`

- **Purpose**: Defines the snippet class showing `Q_INVOKABLE` usage in a `QWidget` subclass.
- **Important symbols/configuration**:
  - `class Window : public QWidget`
  - `Q_OBJECT` enables moc/meta-object data.
  - `Q_INVOKABLE void invokableMethod();` marks callable via meta-object system.
  - `void normalMethod();` remains non-invokable through `QMetaObject::invokeMethod` (unless exposed differently).
- **Dependencies**: `<QWidget>`, Qt moc toolchain, snippet markers `//! [...]` for doc extraction.
- **Integration role**: Core teaching artifact for Qt docs on invokable methods and reflection.
- **Risks**:
  - If moc is not run (misconfigured build), meta-object features fail silently at compile/link stages depending on setup.
- **Study notes**: This header is the key source of truth for the example’s concept: `Q_OBJECT` + `Q_INVOKABLE` controls meta-call visibility.

