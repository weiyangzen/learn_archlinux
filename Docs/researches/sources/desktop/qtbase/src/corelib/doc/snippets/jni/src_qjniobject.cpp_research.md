# Research: sources/desktop/qtbase/src/corelib/doc/snippets/jni/src_qjniobject.cpp

Source group: `group-014153-af25ec1f4354`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/jni/src_qjniobject.cpp`

**Purpose**
- Documentation snippet file for Qt Core JNI usage on Android (or QDoc builds), not production runtime logic.
- Demonstrates two patterns:
  1. `QJniObject` lifetime/scope behavior when converting between `QString` and `jstring`.
  2. Registering and invoking Java↔C++ native method callbacks.

**Important symbols / configuration**
- Compile guard: `#if defined(Q_QDOC) || defined(Q_OS_ANDROID)` limits inclusion to docs generation or Android.
- JNI/Qt bridge classes:
  - `QJniObject` for Java object wrapping and static Java method calls.
  - `QJniEnvironment` for JNI environment utilities and native registration.
- Snippet functions:
  - `functionScope()` shows invalid `jstring` use after `QJniObject` destruction.
  - `fromJavaOne`, `fromJavaTwo` are native callbacks (`JNINativeMethod` targets).
  - `foo()` registers native methods and calls Java static method `foo(int)`.
- Native registration metadata:
  - Class path: `"my/java/project/FooJavaClass"`.
  - Signatures: `"(I)V"` for `int -> void`.
- Java side is embedded under `#if 0` as illustrative pseudo-source.

**Dependencies**
- Qt headers: `qglobal.h`, `qdebug.h`, `qjniobject.h`, `qjnitypes.h`.
- JNI types/APIs: `JNIEnv`, `jobject`, `jint`, `jstring`, `JNINativeMethod`.
- Android/Java runtime presence implied for real execution.

**Integration role**
- Serves as canonical reference snippet for Qt docs/users integrating C++ with Java on Android.
- Teaches signature matching and method registration flow needed before Java calls into native methods.
- Clarifies object lifetime pitfalls when extracting raw JNI references from Qt wrappers.

**Risks / pitfalls highlighted**
- `jstring` obtained from `QJniObject::object<jstring>()` can become invalid after wrapper destruction (local ref lifetime issue).
- JNI signature/class-name mismatches in `registerNativeMethods` or `callStaticMethod` will fail at runtime.
- Registration timing matters (“ideally at app start”); delayed/missing registration breaks callbacks.
- Example uses hardcoded class path/signatures; easy to miscopy in real projects.

**Study notes**
- Treat this file as instructional snippets, not a complete safe pattern library.
- Cross-check with actual `QJniObject`/`QJniEnvironment` docs for best practices like global refs and exception checks.
- When adapting, verify:
  - Java package/class path string,
  - method names/signatures,
  - native function prototypes and calling conventions.

