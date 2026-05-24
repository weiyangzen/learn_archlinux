# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/AndroidManifest.xml

Source group: `group-023825-c611c326a8e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/.gitignore`

**Purpose**
- Keeps generated/build artifacts and local generated source/assets out of version control for this Android NDK tutorial project.

**Important entries**
- `.cxx/`, `.externalNativeBuild/`: Android Gradle/CMake intermediate build directories.
- `assets/`, `gst-android-build/`: likely generated/copied runtime assets and GStreamer build outputs.
- `src/org/`: generated Java package tree (likely produced during tutorial setup or native binding generation).

**Dependencies / integration role**
- Supports clean repo state during Gradle + CMake + GStreamer Android workflows.
- Prevents noisy diffs from per-machine/per-build outputs.

**Risks**
- Ignoring `assets/` and `src/org/` can hide missing required runtime files/source in fresh clones if generation steps are undocumented.
- If tutorial instructions change, ignored directories may accidentally contain manually edited files that never get committed.

**Study notes**
- Verify bootstrap/build docs explicitly describe how `assets/` and `src/org/` are generated.
- Confirm no required static assets are expected to be tracked for this tutorial variant.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/AndroidManifest.xml`

**Purpose**
- Defines app identity, permissions, required GL capability, and launcher activity for Android Tutorial 4.

**Important symbols/configuration**
- `uses-permission android.permission.INTERNET`: network access for streaming/tutorial media scenarios.
- `uses-feature android:glEsVersion="0x00020000"`: requires OpenGL ES 2.0 support.
- `<application ... android:icon="@drawable/gstreamer_logo_4">`: tutorial-specific branding.
- `<activity android:name=".Tutorial4" android:exported="true">` with `MAIN/LAUNCHER`: entry point exposed for launcher.

**Dependencies**
- Resource references: `@string/app_name`, `@drawable/gstreamer_logo_4`.
- Activity class `.Tutorial4` must exist in configured source set/package.

**Integration role**
- Connects Android framework startup to tutorial Java activity that likely bridges into native GStreamer pipeline/rendering.

**Risks**
- `android:exported="true"` is required for launcher activities on newer SDKs, but still increases exposure if intent filters expand later.
- No explicit package attribute shown in manifest; modern builds rely on Gradle `namespace`/`applicationId`, so manifest-merging behavior must stay aligned.

**Study notes**
- Check `Tutorial4` activity implementation for native library load order and GL surface handling.
- Confirm manifest merge output to ensure final package/permissions/features are as intended.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/build.gradle`

**Purpose**
- Android application build configuration combining Java app code with native CMake target (`tutorial-4`) linked against GStreamer Android binaries.

**Important symbols/configuration**
- `compileSdkVersion 32`, `minSdkVersion 24`, `targetSdkVersion 32`.
- `applicationId` and `namespace`: `org.freedesktop.gstreamer.tutorials.tutorial_4`.
- `externalNativeBuild.cmake`:
  - Resolves GStreamer root from `gstAndroidRoot` project property or `GSTREAMER_ROOT_ANDROID` env var.
  - Hard-fails with `GradleException` if missing.
  - CMake args include `-DANDROID_STL=c++_shared`, `-DGSTREAMER_ROOT_ANDROID=...`, `-GNinja`.
  - Builds target `tutorial-4`.
  - ABI filters: `armeabi-v7a`, `arm64-v8a`, `x86`, `x86_64`.
- `ndkVersion '29.0.14206865'`: pins NDK toolchain.
- `afterEvaluate` hooks force Java compile tasks to depend on native build tasks.
- `buildFeatures { aidl true }`.
- Dependency set includes old support library: `com.android.support:appcompat-v7:23.1.1`.

**Dependencies**
- Requires Android Gradle plugin, CMake, Ninja, pinned NDK, and unpacked GStreamer Android binaries.
- Depends on `jni/CMakeLists.txt` and native source graph.
- Uses local `libs/*.jar` and JUnit 4.12 for tests.

**Integration role**
- Central bridge between Android app packaging and native GStreamer tutorial binary generation.
- Enforces build ordering so JNI/native artifacts exist before Java compilation/package phases.

**Risks**
- Version skew risk: `compile/targetSdk 32` with very old `appcompat-v7:23.1.1` may cause compatibility/tooling issues.
- `afterEvaluate` task-name checks are brittle across AGP versions.
- ABI coverage excludes MIPS (intentional) but still multiplies build/test matrix.
- Build is environment-sensitive due to required external `GSTREAMER_ROOT_ANDROID`.
- `sourceSets` nested inside `buildTypes.release` is unusual; could cause debug/release source layout inconsistency.

**Study notes**
- Inspect `jni/CMakeLists.txt` for how `GSTREAMER_ROOT_ANDROID` is consumed and libraries are packaged.
- Validate with current AGP/Gradle compatibility matrix; consider migration from support libs to AndroidX if modernizing.
- Confirm whether release-only `sourceSets` placement is intentional or legacy carryover.

