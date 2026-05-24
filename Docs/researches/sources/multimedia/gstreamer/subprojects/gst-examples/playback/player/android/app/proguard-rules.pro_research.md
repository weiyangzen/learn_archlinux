# Research: sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/proguard-rules.pro

Source group: `group-024017-43a15e2d4ffa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/.gitignore`

**Purpose**
- Excludes generated Android/GStreamer build artifacts and generated Java bindings from version control.

**Important symbols/configuration**
- `.cxx/`, `.externalNativeBuild/`: Android Gradle/CMake intermediate build dirs.
- `assets/`, `gst-android-build/`: likely generated/packaged native runtime assets from GStreamer Android tooling.
- `src/main/java/org/freedesktop/gstreamer/GStreamer.java`
- `src/main/java/org/freedesktop/gstreamer/Gst*.java`
- `src/main/java/org/freedesktop/gstreamer/androidmedia/`
  - Indicates Java API wrappers are generated rather than hand-maintained.

**Dependencies**
- Tied to Android Gradle external native build flow and GStreamer Java binding/codegen outputs.

**Integration role**
- Keeps repo clean during repeated native+Java generation cycles in the Android player example.

**Risks**
- Ignoring `assets/` broadly can hide accidental/manual files if developers place custom assets there.
- Generated Java classes being ignored means local builds may work while CI/review misses generation mismatches unless build regenerates consistently.

**Study notes**
- Confirm where/when GStreamer Java sources are generated (likely via CMake args in `build.gradle`).
- Verify CI reproduces these generated outputs deterministically.

---

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/build.gradle`

**Purpose**
- Defines Android app module build for GStreamer playback example, including native CMake integration and GStreamer SDK wiring.

**Important symbols/configuration**
- `compileSdkVersion 32`, `minSdkVersion 24`, `targetSdkVersion 32`.
- `applicationId "org.freedesktop.gstreamer.play"`, `namespace 'org.freedesktop.gstreamer.play'`.
- `externalNativeBuild.cmake` in `defaultConfig`:
  - Resolves `gstRoot` from Gradle property `gstAndroidRoot` or env `GSTREAMER_ROOT_ANDROID`.
  - Hard-fails with `GradleException` if unset.
  - Passes CMake arguments:
    - `-DANDROID_STL=c++_shared`
    - `-DGStreamer_JAVA_SRC_DIR=java`
    - `-DGSTREAMER_ROOT_ANDROID=$gstRoot`
    - `-DGStreamer_ASSETS_DIR=assets`
    - `-GNinja`
  - Builds native target `gstplayer`.
  - `abiFilters`: `armeabi-v7a`, `arm64-v8a`, `x86`, `x86_64`.
- Native entry CMake file: `src/main/jni/CMakeLists.txt`.
- `ndkVersion '29.0.14206865'`.
- `afterEvaluate` hooks force Java compilation tasks to depend on `externalNativeBuildDebug/Release`.

**Dependencies**
- Android Gradle plugin (`com.android.application`).
- Android NDK + CMake/Ninja toolchain.
- External GStreamer Android universal binaries via env/property.
- Java deps:
  - `com.android.support:appcompat-v7:23.1.1`
  - `junit:junit:4.12`

**Integration role**
- Central bridge between Android app packaging and GStreamer native/runtime assets.
- Ensures native artifacts and generated Java pieces exist before Java compile phase.

**Risks**
- Version skew risk: old `appcompat-v7:23.1.1` with modern SDK 32/NDK 29 may cause maintenance/build friction.
- Build is environment-sensitive (`GSTREAMER_ROOT_ANDROID` required); onboarding/CI can fail without explicit setup.
- `afterEvaluate` task-name checks are brittle across AGP upgrades (task model changes).
- ABI matrix excludes uncommon architectures by design; acceptable but should be explicit in release expectations.

**Study notes**
- Inspect `src/main/jni/CMakeLists.txt` to map how `GStreamer_*` CMake vars trigger codegen/assets.
- Check top-level Gradle setup for AGP/Gradle version compatibility with this module syntax.
- Consider migration path from support library to AndroidX if modernizing.

---

## `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/proguard-rules.pro`

**Purpose**
- Placeholder ProGuard/R8 custom rules file for the app module.

**Important symbols/configuration**
- No active keep/obfuscation rules; file is template comments only.
- Referenced from `build.gradle` release `proguardFiles ... 'proguard-rules.pro'`.
- Release config currently has `minifyEnabled false`, so rules are effectively inactive unless minification is enabled later.

**Dependencies**
- Android build shrinker pipeline (ProGuard/R8) when enabled.

**Integration role**
- Reserved extension point for future shrinking/obfuscation tuning, especially if reflective/native/JNI-accessed classes need keep rules.

**Risks**
- If `minifyEnabled` becomes `true` later, missing keep rules may break JNI/reflection-heavy GStreamer integration.
- Comment references an old SDK path and legacy ProGuard docs; may mislead maintainers.

**Study notes**
- If enabling minification, audit JNI entry points and generated GStreamer Java classes for required `-keep` rules.
- Prefer validating with release build + runtime smoke test before shipping shrink-enabled APK.

