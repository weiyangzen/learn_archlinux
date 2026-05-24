# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/AndroidManifest.xml

Source group: `group-023836-ca8371c4a900`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/.gitignore`
- **Purpose**: Keeps generated Android/NDK build artifacts and generated sources out of version control for tutorial 5.
- **Important entries**:
  - `.cxx/`, `.externalNativeBuild/`: CMake/NDK intermediate outputs.
  - `gst-android-build/`: likely GStreamer native build staging output.
  - `assets/`: runtime media/assets generated or copied during build/testing.
  - `src/org/`: generated Java package tree (likely from tooling/codegen).
- **Dependencies/Integration role**: Supports clean repo state for Gradle + external CMake/GStreamer workflow.
- **Risks**:
  - Ignoring `assets/` can hide required runtime files if they are expected to be committed.
  - Ignoring `src/org/` can hide accidental loss of generated-vs-handwritten source separation.
- **Study notes**: Verify which ignored paths are reproducible from build scripts versus manually prepared tutorial content.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/AndroidManifest.xml`
- **Purpose**: Declares tutorial app identity, permissions, launch activity, and media/file/URL intent handling for playback.
- **Important symbols/configuration**:
  - Permissions: `INTERNET`, `WAKE_LOCK`.
  - Feature: OpenGL ES 2.0 via `android:glEsVersion="0x00020000"`.
  - Main activity: `.Tutorial5`, `android:exported="true"`, launcher intent.
  - Multiple `VIEW` intent filters:
    - MIME-based local media (`audio/*`, `video/*`, `image/*`).
    - Local file scheme + extension-based matching for common containers.
    - Remote `http` scheme + extension-based matching.
  - Secondary activity: `com.lamerman.FileDialog` for file selection UI.
- **Dependencies/Integration role**:
  - Ties Android intent routing to tutorial playback pipeline.
  - Depends on resource IDs (`@drawable/gstreamer_logo_5`, `@string/...`) and Java activity classes.
- **Risks**:
  - Broad `BROWSABLE`/`VIEW` filters increase surface area and may capture unintended links/files.
  - Extension matching is incomplete and case-specific; behavior depends on URL/path formatting.
  - `http` is included, but no `https` filter is declared in this manifest.
- **Study notes**: Map each intent path to activity handling logic in `Tutorial5` to confirm robust URI parsing and permission handling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/build.gradle`
- **Purpose**: Configures Android app + native CMake build for GStreamer tutorial 5.
- **Important symbols/configuration**:
  - SDK levels: `compileSdkVersion 32`, `minSdkVersion 24`, `targetSdkVersion 32`.
  - App ID/namespace: `org.freedesktop.gstreamer.tutorials.tutorial_5`.
  - `externalNativeBuild.cmake`:
    - Resolves `GSTREAMER_ROOT_ANDROID` from Gradle property `gstAndroidRoot` or env var.
    - Throws explicit `GradleException` if missing.
    - Passes CMake args incl. `-DANDROID_STL=c++_shared`, `-DGSTREAMER_ROOT_ANDROID=...`, `-GNinja`.
    - Builds target `tutorial-5`.
    - ABI filters: `armeabi-v7a`, `arm64-v8a`, `x86`, `x86_64`.
  - NDK pin: `29.0.14206865`.
  - `afterEvaluate` hooks force Java compile tasks to depend on native builds.
  - Dependency set includes old support lib `com.android.support:appcompat-v7:23.1.1`.
- **Dependencies/Integration role**:
  - Central bridge between Gradle Android plugin and GStreamer native toolchain.
  - Requires unpacked GStreamer Android binaries available through property/env.
- **Risks**:
  - `appcompat-v7:23.1.1` is legacy and mismatched with SDK 32-era toolchains.
  - `sourceSets` placed under `buildTypes.release` is unusual; debug/source resolution may differ from intent.
  - `afterEvaluate` task-name checks are brittle across Android Gradle Plugin changes.
- **Study notes**:
  - Validate compatibility with current AGP version used in repo.
  - Check whether debug builds correctly pick manifest/src/res given `sourceSets` placement.
  - Confirm native target name `tutorial-5` matches `jni/CMakeLists.txt`.

