# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qjniobject/testdata/src/org/qtproject/qt/android/testdata/QtJniObjectTestClass.java

Source group: `group-015279-8944d169d458`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qjniobject/testdata/src/org/qtproject/qt/android/testdata/QtJniObjectTestClass.java`

**Purpose**
- Java-side fixture class for Qt `QJniObject` tests, providing deterministic methods/fields for JNI calls in both directions (Qt/C++ -> Java and Java -> native callbacks).
- Covers broad JNI surface: primitives, boxed/reference-like objects, strings/classes/throwables, arrays, static vs instance members, void and returning methods, and exception paths.

**Important Symbols / Configuration**
- Constants used as canonical expected values: `A_*_VALUE`, `A_STRING_OBJECT`, `A_CLASS_OBJECT`, `A_OBJECT_OBJECT`, `A_THROWABLE_OBJECT`.
- Instance/static mutable fields (`*_VAR`, `S_*_VAR`) plus immutable fields (`INT_FIELD`, `BOOL_FIELD`) to validate field read/write behavior.
- Notable literals: `A_INT_VALUE` and `A_LONG_VALUE` use `060701` (octal literal in Java), useful for numeric-conversion correctness tests.
- Array test helpers:
  - Factories: `static<Type>ArrayMethod()`.
  - In-place mutation: `staticReverse<Type>Array(...)`.
  - Static char array lifecycle: `getStaticCharArray`, `mutateStaticCharArray`, `replaceStaticCharArray`.
- Exception probes:
  - Throwing methods: `staticThrowingMethod`, `throwingMethod`.
  - Checked-exception call targets: `callMethodThrowsException`, `callStaticMethodThrowsException`.
- JNI callback entrypoints:
  - `native` methods `callbackWith*` and wrappers `callMeBackWith*` for object, primitives, arrays, lists, null, and multi-arg signatures.

**Dependencies**
- Java standard runtime only (`String`, `Class`, `Object`, `Throwable`, primitive arrays).
- Native implementation required for all `native` methods (presumably provided by Qt test binary via JNI registration).

**Integration Role**
- Acts as test data contract between Java class signatures and Qt JNI binding logic.
- Enables validation of:
  - Method lookup/invocation (static + instance).
  - Argument marshalling/unmarshalling across JNI types.
  - Array handling semantics and mutation visibility.
  - Exception propagation across language boundary.
  - Callback routing from Java wrappers to native handlers.

**Risks / Edge Cases**
- Package/path mismatch risk to watch: package declared as `org.qtproject.qt.android.testdatapackage` while directory path includes `.../testdata/...`; test harness must load by declared package name, not folder assumption.
- `mutateStaticCharArray` copies without bounds checks; assumes caller provides length <= current `S_CHAR_ARRAY`.
- Reverse methods mutate input arrays in place; callers must not assume non-mutating behavior.
- Native callbacks are hard dependency; missing JNI registration will fail at runtime with `UnsatisfiedLinkError`.

**Study Notes**
- This class is intentionally repetitive to give one stable test target per JNI signature pattern.
- Wrappers (`callMeBackWith*`) make callback tests explicit and avoid direct native invocation from external tests.
- If debugging JNI regressions, this file is the authoritative Java-side signature map for expected Qt-side bindings.

