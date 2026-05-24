# Research: sources/desktop/qtbase/src/corelib/doc/include/QtCoreDoc

Source group: `group-014142-005f7e6bc97d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/doc/include/QtCoreDoc`

### Purpose
Doc-facing umbrella include for QtCore-related documentation generation. It pulls in:
- public module header: `QtCore/QtCore`
- Android private extras: `qandroidextras_p.h`
- permissions API header: `qpermissions.h`

### Important symbols / configuration
- No symbols declared here directly; it is purely an include aggregator.
- Effective symbol surface comes from included headers.
- Relative includes (`../../...`) indicate this is tied to source-tree layout and doc tooling context.

### Dependencies
- Public QtCore module.
- Android private platform internals (`platform/android/..._p.h`).
- Kernel permissions support.

### Integration role
Likely used by QDoc to make both public QtCore and selected platform-specific/internal types visible during doc extraction, including Android/JNI-adjacent and permissions content.

### Risks
- Includes a private header (`*_p.h`), which is intentionally unstable across versions.
- Relative include paths can break if directory layout changes.
- Mixing public and private includes in doc scaffolding can accidentally expose internals or create doc coupling.

### Study notes
- Check where `QtCoreDoc` is referenced in QDoc config/templates.
- Inspect `qandroidextras_p.h` and `qpermissions.h` usage in generated docs to confirm intended visibility boundary.

---

## FILE: `sources/desktop/qtbase/src/corelib/doc/include/jni.h`

### Purpose
Internal doc-only compatibility shim for non-Android platforms so documentation generation can parse JNI-dependent signatures without real Android JNI headers.

### Important symbols / configuration
- Guarded behavior:
  - active only when `!Q_OS_ANDROID && Q_QDOC`
- Dummy type declarations:
  - `JNIEnv`, `JNINativeMethod`, `jclass`, `jobject`, `jint`, `jmethodID`, `jfieldID`, `JavaVM`
- Explicit warning block states this is not public API and may change/remove anytime.

### Dependencies
- Preprocessor macros from Qt build/doc environment (`Q_OS_ANDROID`, `Q_QDOC`).
- No runtime JNI dependency in this shim path.

### Integration role
Lets QDoc parse Android/JNI-related Qt APIs on host platforms that do not provide real `jni.h`, preventing doc build failures while keeping compilation/doc tooling portable.

### Risks
- Dummy typedefs are intentionally incomplete and may diverge from real JNI semantics; safe for docs, unsafe for real code.
- If misused outside QDoc/internal contexts, could mask integration errors.
- Internal-header status means downstream consumers should not rely on it.

### Study notes
- Verify inclusion paths to ensure this file is only used in doc-generation flows.
- Cross-check documented JNI signatures against actual Android builds to catch drift between stub and real headers.

