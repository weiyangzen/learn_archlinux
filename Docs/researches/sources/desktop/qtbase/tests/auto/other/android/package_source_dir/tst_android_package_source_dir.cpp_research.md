# Research: sources/desktop/qtbase/tests/auto/other/android/package_source_dir/tst_android_package_source_dir.cpp

Source group: `group-016422-8ad442720bfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/package_source_dir/CMakeLists.txt`

### Purpose
Defines Android-focused Qt autotests that verify how app/package naming is derived from `QT_ANDROID_PACKAGE_SOURCE_DIR` inputs (or defaults), across legacy vs modern Android bundle paths.

### Important symbols / configuration
- `qt_internal_add_test(...)` creates three test targets (two unconditional, one modern-bundle-only):
  - `tst_package_source_dir_not_defined`
  - `tst_package_source_dir_custom_android_manifest`
  - `tst_package_source_dir_partial_template` (gated)
- `DEFINES EXPECTED_APP_NAME="..."` injects expected runtime app label into test binary.
- `QT_ANDROID_PACKAGE_SOURCE_DIR` target property points each test to fixture directories:
  - legacy: `custom_android_manifest`
  - modern bundle: `custom_android_manifest_bundle/app`
  - partial template: `partial_template/app` (modern bundle only)
- Build-context guard:
  - If not standalone Qt test build, it bootstraps with `cmake_minimum_required`, `project`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Feature gate: `if(QT_USE_ANDROID_MODERN_BUNDLE)` controls bundle-specific fixtures and partial Gradle template test.

### Dependencies
- Qt internal CMake APIs (`qt_internal_add_test`, Qt6BuildInternals).
- Android packaging pipeline behavior in Qt (manifest/Gradle template interpretation).
- Companion source `tst_android_package_source_dir.cpp`.

### Integration role
Acts as the matrix driver for packaging-source-dir behavior: each target compiles the same C++ test logic but with different expected labels and packaging fixture inputs.

### Risks / fragility
- Path-sensitive fixtures: incorrect directory layout breaks intended scenario coverage.
- Behavior split by `QT_USE_ANDROID_MODERN_BUNDLE` may leave gaps if only one mode is tested in CI.
- Hardcoded expected names couple test to packaging name-generation conventions; future naming rule changes may cause false failures.

### Study notes
- Key testing strategy: same runtime assertion logic + compile-time `EXPECTED_APP_NAME` variation.
- Useful to cross-check fixture contents (`AndroidManifest.xml`, `build.gradle.in`) when debugging mismatches.

---

## FILE: `sources/desktop/qtbase/tests/auto/other/android/package_source_dir/tst_android_package_source_dir.cpp`

### Purpose
Runtime Android test that validates the installed application label equals `EXPECTED_APP_NAME`, confirming packaging metadata resolution worked as configured.

### Important symbols / configuration
- JNI type declarations:
  - `Q_DECLARE_JNI_CLASS(ApplicationInfo, "android/content/pm/ApplicationInfo")`
  - `Q_DECLARE_JNI_CLASS(PackageManager, "android/content/pm/PackageManager")`
  - `Q_DECLARE_JNI_CLASS(CharSequence, "java/lang/CharSequence")`
- Core test method: `applicationName()`
  - Gets Android context via `QAndroidApplication::context()`
  - Calls Java methods:
    - `getApplicationInfo`
    - `getPackageManager`
    - `ApplicationInfo.loadLabel(PackageManager)`
    - `toString()`
  - Compares resulting label to `QString::fromLatin1(EXPECTED_APP_NAME)` with `QCOMPARE_EQ`.
- Harness: `QTEST_MAIN(tst_android_package_source_dir)`.

### Dependencies
- Qt modules/interfaces: `QCoreApplication`, `QJniObject`, `QTest`, `QNativeInterface::QAndroidApplication`.
- Android Java framework classes/method contracts (ApplicationInfo, PackageManager, CharSequence).
- Compile-time macro `EXPECTED_APP_NAME` supplied by CMake per target.

### Integration role
Single reusable assertion engine for multiple packaging scenarios configured in CMake; verifies end-to-end that manifest/Gradle source-dir choices surface as app label at runtime.

### Risks / fragility
- Android-only runtime assumptions; invalid context or JNI bridge issues fail early.
- Depends on Java API method availability/signatures and Qt JNI wrapper correctness.
- `EXPECTED_APP_NAME` must stay synchronized with fixture-derived labels; mismatch can indicate either regression or stale expectation.

### Study notes
- Good example of concise Qt JNI interop test pattern: validate each JNI object before use, then assert final semantic output.
- Debugging path: if compare fails, inspect generated/merged Android metadata first, then JNI retrieval chain.

