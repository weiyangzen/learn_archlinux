# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/AndroidManifest.xml

Source group: `group-023803-73919834b909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/.gitignore`

- **Purpose**: Excludes generated Android/GStreamer build artifacts and one generated Java binding file from version control.
- **Important entries**:
  - `.cxx/`, `.externalNativeBuild/`: Android Gradle/CMake intermediate outputs.
  - `gst-android-build/`: likely native build output staging directory for GStreamer Android integration.
  - `assets/`: runtime assets generated or copied during build/tutorial setup.
  - `src/org/freedesktop/gstreamer/GStreamer.java`: generated wrapper/helper class from GStreamer Android tooling.
- **Dependencies / coupling**: Closely tied to Gradle externalNativeBuild + GStreamer Android SDK workflows.
- **Integration role**: Keeps repo clean and reproducible by treating local/native-generated artifacts as ephemeral.
- **Risks**:
  - Ignoring `assets/` can hide required runtime files if they are expected to be source-controlled in some environments.
  - Ignoring generated `GStreamer.java` assumes deterministic regeneration; build bootstrap must guarantee this.
- **Study notes**:
  - Verify whether `assets/` are fully generated or partially hand-maintained in this tutorial variant.
  - Confirm generation path/mechanism for `GStreamer.java` in the GStreamer Android setup docs/scripts.

---

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/AndroidManifest.xml`

- **Purpose**: Defines app package metadata and launcher activity for tutorial app.
- **Important symbols/configuration**:
  - `<activity android:name=".Tutorial2" ... android:exported="true">` with `MAIN` + `LAUNCHER` intent filter: entry point activity.
  - App label/icon from resources: `@string/app_name`, `@drawable/gstreamer_logo_2`.
  - Manifest sets `versionCode="1"` / `versionName="1.0"` directly.
- **Dependencies**:
  - Depends on resource files (`string`, `drawable`) and Java/Kotlin activity class `Tutorial2`.
  - Build config also declares namespace/applicationId in Gradle; this manifest omits explicit package attribute.
- **Integration role**: Connects Android framework launch flow to tutorial-specific activity/UI that likely interfaces with native GStreamer layer.
- **Risks**:
  - Version fields are duplicated conceptually with Gradle `defaultConfig`; drift risk if edited in one place only.
  - `android:exported="true"` is required for launcher activity on modern Android, but broad export should stay limited to intentional entry points.
- **Study notes**:
  - Check merged manifest output to confirm final package/namespace behavior under current Android Gradle Plugin.
  - Validate activity class location and naming alignment with `android:name=".Tutorial2"`.

---

### `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/build.gradle`

- **Purpose**: Configures Android app build with native CMake target linked against external GStreamer Android binaries.
- **Important symbols/configuration**:
  - `compileSdkVersion 32`, `minSdkVersion 24`, `targetSdkVersion 32`.
  - `applicationId` / `namespace`: `org.freedesktop.gstreamer.tutorials.tutorial_2`.
  - `externalNativeBuild.cmake`:
    - Resolves `gstRoot` from `project.gstAndroidRoot` or `GSTREAMER_ROOT_ANDROID`.
    - Throws explicit `GradleException` when missing.
    - Passes CMake args: `-DANDROID_STL=c++_shared`, `-DGSTREAMER_ROOT_ANDROID=...`, `-GNinja`.
    - Builds target `tutorial-2`.
    - ABI filters: `armeabi-v7a`, `arm64-v8a`, `x86`, `x86_64`.
  - `ndkVersion '29.0.14206865'`.
  - `externalNativeBuild.path 'jni/CMakeLists.txt'`.
  - `afterEvaluate` hooks force Java compile tasks to depend on native build tasks.
  - `buildFeatures { aidl true }`.
- **Dependencies**:
  - Native: external GStreamer Android universal binaries and NDK/CMake toolchain.
  - Java: `com.android.support:appcompat-v7:23.1.1` (legacy support library), `junit:4.12`.
  - Local jars via `libs/*.jar`.
- **Integration role**:
  - Primary bridge between Java Android app and native GStreamer pipeline code.
  - Enforces build ordering so generated/native outputs exist before Java compilation.
- **Risks**:
  - Mixed-era dependencies/config: modern SDK/NDK with old support library (`appcompat-v7:23.1.1`) may cause compatibility or migration friction.
  - Manual `afterEvaluate` task wiring is brittle across Android Gradle Plugin changes.
  - ABI set excludes newer/less common targets; acceptable by comment, but limits portability.
  - Native root path dependency (`GSTREAMER_ROOT_ANDROID`) is an onboarding failure point.
- **Study notes**:
  - Confirm AGP version compatibility with this legacy DSL style (`compileSdkVersion`, support library usage).
  - Inspect `jni/CMakeLists.txt` for how `tutorial-2` target links GStreamer components.
  - Check whether Gradle-managed manifest/sourceSets duplication (inside `release`) is intentional or legacy carryover.

