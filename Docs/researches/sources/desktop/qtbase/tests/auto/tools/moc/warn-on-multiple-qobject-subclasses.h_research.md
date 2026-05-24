# Research: sources/desktop/qtbase/tests/auto/tools/moc/warn-on-multiple-qobject-subclasses.h

Source group: `group-016569-594287f624fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/auto/tools/moc/tst_moc.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/moc/tst_moc.cpp)
- **Purpose:** Central regression/compatibility test suite for Qt `moc` parsing and generated metaobject behavior across language features, macros, properties, enums/flags, namespaces, warnings/errors, and tool CLI options.
- **Important symbols/configuration:** `tst_Moc` test class; `VERIFY_NO_ERRORS(proc)` helper; many fixture classes (`TestClass`, `PrivatePropertyTest`, `AutoRegistrationObject`, `VersionTest`, `WithInvokableCtor`, etc.); compile guards like `MOC_CROSS_COMPILED`, `QT_CONFIG(process)`, `Q_OS_UNIX`, `Q_CC_GNU`, and `MSVC_ENUM_BUG`; extensive `Q_OBJECT`/`Q_GADGET`/`Q_NAMESPACE` macro coverage.
- **Dependencies:** Qt Test (`QTest`, `QSignalSpy`), Qt metaobject/type system (`QMetaObject`, `QMetaProperty`, `QMetaEnum`, `QMetaType`, `QProperty`, `QBindable`), process/file/json utilities (`QProcess`, `QFile`, `QJsonDocument`), plus many local headers that each target a parser edge case.
- **Integration role:** Validates both parser output correctness and runtime reflection semantics; several tests spawn `moc` and compile generated output with `gcc`, so this is a bridge between parser correctness and C++ compiler acceptance.
- **Risks:** Highly platform/compiler-sensitive expected diagnostics and line formatting; brittle string-exact warning comparisons; many conditional skips can leave coverage gaps on non-Linux/non-GNU/non-process builds; typo-prone long baseline/error strings and large inline fixtures are maintenance-heavy.
- **Study notes:** Read in layers: `initTestCase()` setup, then grouped test themes (warnings/errors, properties/bindables, enums/namespaces, preprocessor/macro parsing, generated-code compile checks). This file doubles as a catalog of historical `moc` bug regressions (`QTBUG-*`).

### [sources/desktop/qtbase/tests/auto/tools/moc/unterminated-function-macro.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/moc/unterminated-function-macro.h)
- **Purpose:** Negative input fixture to ensure `moc -E` reports an unterminated function-like macro invocation.
- **Important symbols/configuration:** `Dummy` with `Q_OBJECT`; `#define MACRO(arg) ...`; intentionally broken use `MACRO(foo` (missing `)`).
- **Dependencies:** `QObject`/`Q_OBJECT` context (implicitly via surrounding test include environment).
- **Integration role:** Used by `tst_Moc::unterminatedFunctionMacro()` to assert non-zero exit and expected error text (`missing ')' in macro usage`).
- **Risks:** Intentionally non-compilable by design; not a normal header.
- **Study notes:** Keep syntax broken exactly as-is; changing whitespace/content may alter diagnostic text matching.

### [sources/desktop/qtbase/tests/auto/tools/moc/using-namespaces.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/moc/using-namespaces.h)
- **Purpose:** Parser fixture verifying `using namespace` directives (including global-qualified namespace) do not confuse `moc`.
- **Important symbols/configuration:** Namespaces `Foo`, `Bar::Huh`, `Top`; directives `using namespace Foo;`, `using namespace Bar::Huh;`, `using namespace ::Top;`.
- **Dependencies:** None beyond standard C++ namespace syntax.
- **Integration role:** Included by `tst_moc.cpp` as a passive parse-coverage header.
- **Risks:** Low; mainly parser grammar coverage.
- **Study notes:** Good minimal example of namespace-import syntax variants tested in the suite.

### [sources/desktop/qtbase/tests/auto/tools/moc/virtualAndOverride.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/moc/virtualAndOverride.h)
- **Purpose:** Fixture for property attribute semantics around `VIRTUAL` and `OVERRIDE` in inheritance.
- **Important symbols/configuration:** `WithVirtual` defines `Q_PROPERTY(int p MEMBER p VIRTUAL)`; `WithOverride` derives and defines `Q_PROPERTY(QString p MEMBER p OVERRIDE)`.
- **Dependencies:** `<qobject.h>`, Qt property parser rules.
- **Integration role:** Supports warning/error path tests (paired with cases in `warnings_data()` that validate invalid/redundant property attribute combinations).
- **Risks:** Behavior depends on strict parser interpretation of property override compatibility; type/name shadowing is intentional.
- **Study notes:** Useful for understanding new/strict property attribute validation added in modern `moc`.

### [sources/desktop/qtbase/tests/auto/tools/moc/warn-on-multiple-qobject-subclasses.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/moc/warn-on-multiple-qobject-subclasses.h)
- **Purpose:** Fixture that should trigger warning for unsupported multiple inheritance from two `QObject` subclasses.
- **Important symbols/configuration:** `Foo : QObject`, `Bar : QObject`, `Baz : Foo, Bar` with `Q_OBJECT`.
- **Dependencies:** `<QtCore/qobject.h>`.
- **Integration role:** Used by `tst_Moc::warnOnMultipleInheritance()` to assert exact warning text.
- **Risks:** Diagnostic text/line numbers are compiler/platform-format sensitive; test is currently gated to Linux/GNU path.
- **Study notes:** Demonstrates a key Qt object model constraint: single `QObject` lineage expected.

### [sources/desktop/qtbase/tests/auto/tools/moc/warn-on-property-without-read.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/moc/warn-on-property-without-read.h)
- **Purpose:** Fixture for warning on invalid `Q_PROPERTY` lacking `READ`, `MEMBER`, or `QProperty<>` linkage.
- **Important symbols/configuration:** `ClassWithPropertyWithoutREAD`; `Q_PROPERTY(int foo)` (invalid) vs `Q_PROPERTY(int bar READ bar)` (valid form).
- **Dependencies:** `<QObject>`.
- **Integration role:** Consumed by `tst_Moc::warnOnPropertyWithoutREAD()` and also mirrored in generic warning test vectors.
- **Risks:** Depends on exact warning wording.
- **Study notes:** Minimal repro for a common metaobject declaration mistake.

### [sources/desktop/qtbase/tests/auto/tools/moc/win-newlines.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/tools/moc/win-newlines.h)
- **Purpose:** Newline-format fixture (CRLF) ensuring `moc` handles Windows line endings correctly.
- **Important symbols/configuration:** `WinNewlines` class with `Q_OBJECT` and slot `testSlot()`.
- **Dependencies:** `<QObject>`.
- **Integration role:** Used by `tst_Moc::winNewline()` to validate both parse result and actual CRLF byte pattern in the source file.
- **Risks:** File EOL normalization by editors/SCM can silently break this test.
- **Study notes:** Treat as binary-sensitive test asset; avoid automatic line-ending conversion.

