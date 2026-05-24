# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/AndroidManifest.xml

Source group: `group-023814-dbe8ddec3d6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/.gitignore`

**Purpose**
- Excludes generated Android/NDK build artifacts and generated Java bindings from version control for tutorial 3.

**Important symbols / configuration**
- `.cxx/`, `.externalNativeBuild/`: Android Gradle Plugin + CMake intermediate outputs.
- `assets/`: likely generated/copied runtime assets (often includes GStreamer plugin/data payloads in this tutorial flow).
- `gst-android-build/`: local GStreamer Android build output directory.
- `src/org/freedesktop/gstreamer/GStreamer.java`: generated Java helper/binding file, not treated as hand-authored source.

**Dependencies**
- Tied to Gradle external native build workflow and GStreamer Android SDK generation scripts.

**Integration role**
- Keeps repo clean/reproducible by ensuring machine-specific and generated files are rebuilt, not committed.

**Risks**
- Ignoring `assets/` can hide required runtime payload differences if generation steps are inconsistent.
- Ignoring generated `GStreamer.java` means build reproducibility depends on tooling/version parity.

**Study notes**
- Verify where `assets/` and `GStreamer.java` are generated in this tutorial chain before modifying build steps.


### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/AndroidManifest.xml`

**Purpose**
- Declares app metadata and launcher activity for Android tutorial 3.

**Important symbols / configuration**
- `<uses-feature android:glEsVersion="0x00020000"/>`: requires OpenGL ES 2.0 capability.
- `<application android:icon="@drawable/gstreamer_logo_3" android:label="@string/app_name">`.
- Main activity: `.Tutorial3`, `android:exported="true"`, with `MAIN` + `LAUNCHER` intent filter.

**Dependencies**
- Resource dependencies on `@string/app_name` and `@drawable/gstreamer_logo_3`.
- Activity class dependency on `Tutorial3` implementation in project Java/Kotlin sources.
- Rendering/runtime behavior depends on GLES 2.0 availability.

**Integration role**
- Entry point contract between Android OS launcher and this tutorial app.
- Couples UI launch flow to tutorial-specific activity and resources.

**Risks**
- No explicit permissions declared here; if media/network features are needed later, runtime failures may occur unless declared elsewhere.
- `exported="true"` is required for launcher activity on newer Android, but broad exposure should stay limited to launcher-only intent filters (as currently configured).

**Study notes**
- Confirm whether GLES requirement is strict or should be downgraded/feature-gated for broader device compatibility.


### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/build.gradle`

**Purpose**
- Configures Android app build plus native CMake build for GStreamer tutorial target `tutorial-3`.

**Important symbols / configuration**
- SDK levels: `compileSdkVersion 32`, `minSdkVersion 24`, `targetSdkVersion 32`.
- App ID/namespace: `org.freedesktop.gstreamer.tutorials.tutorial_3`.
- Native setup:
  - Resolves GStreamer root from `gstAndroidRoot` project property or `GSTREAMER_ROOT_ANDROID` env var.
  - Throws explicit `GradleException` if not set.
  - CMake args include `-DANDROID_STL=c++_shared`, `-DGSTREAMER_ROOT_ANDROID=...`, `-GNinja`.
  - Builds only target `"tutorial-3"`.
  - ABI filters: `armeabi-v7a`, `arm64-v8a`, `x86`, `x86_64`.
  - `externalNativeBuild.cmake.path 'jni/CMakeLists.txt'`.
- NDK pinned: `29.0.14206865`.
- `afterEvaluate` forces Java compile tasks to depend on native build tasks.
- Dependencies:
  - `com.android.support:appcompat-v7:23.1.1`
  - `junit:junit:4.12`
  - local `libs/*.jar`

**Dependencies**
- Hard dependency on external GStreamer Android binary package location.
- Depends on CMake + Ninja + NDK toolchain availability.
- Legacy support library dependency (`appcompat-v7`) with modern compile/target SDK.

**Integration role**
- Bridge layer between Android app module and native GStreamer tutorial code.
- Ensures native artifacts are ready before Java compilation, preventing missing JNI/lib issues.

**Risks**
- Potential compatibility drift: very old `appcompat-v7:23.1.1` vs SDK 32 toolchain.
- `sourceSets` are defined inside `buildTypes.release`, which is unusual and may not affect debug as intended.
- `afterEvaluate` uses `hasProperty('compileDebugJavaWithJavac')` checks that can be brittle across AGP versions.
- ABI list excludes MIPS/MIPS64 intentionally; acceptable but limits historical emulator/device coverage.

**Study notes**
- Validate current AGP behavior for task names and `afterEvaluate` wiring.
- Review whether source set placement should be module-level instead of nested under `release`.
- If modernizing, migrate from support library to AndroidX and re-test JNI packaging/runtime loading.

