# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/AndroidManifest.xml

Source group: `group-023792-b48a490ea038`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/.gitignore`

**Purpose**
- Keeps Android/GStreamer generated artifacts and vendored/generated sources out of version control for this tutorial app.

**Important entries**
- `.cxx/`, `.externalNativeBuild/`: Android Gradle/CMake intermediate build directories.
- `gst-android-build/`: likely local native build output from GStreamer Android tooling.
- `assets/`: runtime assets generated/populated during build/setup.
- `src/org/freedesktop/gstreamer/GStreamer.java`: generated Java binding/helper class from GStreamer Android package.

**Dependencies / integration role**
- Supports reproducible tutorial source tree by excluding machine-local/generated outputs while keeping hand-written app code tracked.

**Risks**
- Ignoring `assets/` can hide required runtime files if they are expected to be committed in some workflows.
- Ignoring generated `GStreamer.java` assumes deterministic regeneration; build can fail if generation step is missing.

**Study notes**
- Confirm where `GStreamer.java` and `assets/` are generated (Gradle task, script, or GStreamer unpacked bundle step).
- Check whether CI/bootstrap docs explicitly recreate ignored directories/files.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/AndroidManifest.xml`

**Purpose**
- Declares app package metadata and launcher activity for tutorial 1.

**Important symbols/configuration**
- `<application android:label="@string/app_name" android:icon="@drawable/gstreamer_logo_1">`
- `<activity android:name=".Tutorial1" android:exported="true">` with `MAIN` + `LAUNCHER` intent filter.
- `versionCode="1"`, `versionName="1.0"` at manifest level.

**Dependencies / integration role**
- Integrates with Gradle namespace/application ID setup to produce an installable launcher app.
- Activity `.Tutorial1` must exist in source and be compatible with exported launcher requirements.

**Risks**
- No explicit `<uses-sdk>` here; SDK constraints come from Gradle, so mismatch/debug confusion is possible if manifest expectations differ.
- `android:exported="true"` is required for launcher on newer Android, but broad export should remain limited to launcher-only intent filter (as here).

**Study notes**
- Verify `Tutorial1` class path/package alignment with `namespace` and source directory layout.
- Check whether additional permissions/services are intentionally absent for this minimal tutorial.

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/build.gradle`

**Purpose**
- Configures Android app build plus native CMake/Ninja build of GStreamer tutorial target.

**Important symbols/configuration**
- Android SDK levels: `compileSdkVersion 32`, `minSdkVersion 24`, `targetSdkVersion 32`.
- App identity: `applicationId` and `namespace` both `org.freedesktop.gstreamer.tutorials.tutorial_1`.
- Native build:
  - Resolves GStreamer root from `project.gstAndroidRoot` or env `GSTREAMER_ROOT_ANDROID`.
  - Throws `GradleException` if unset.
  - CMake args include `-DANDROID_STL=c++_shared`, `-DGSTREAMER_ROOT_ANDROID=...`, `-GNinja`.
  - Native target `tutorial-1`.
  - ABI filters: `armeabi-v7a`, `arm64-v8a`, `x86`, `x86_64`.
  - `externalNativeBuild.cmake.path 'jni/CMakeLists.txt'`.
- Toolchain pin: `ndkVersion '29.0.14206865'`.
- `afterEvaluate` hooks force Java compile tasks to depend on native build tasks.
- Dependencies: local jars, `junit:4.12`, `com.android.support:appcompat-v7:23.1.1`.
- `buildFeatures { aidl true }`; source sets are customized under `buildTypes.release`.

**Dependencies**
- Requires Android Gradle plugin/app plugin support.
- Requires GStreamer Android universal binaries unpacked and discoverable via env/property.
- Requires CMake + Ninja + specified NDK version.

**Integration role**
- Central bridge between Java Android app layer and native GStreamer pipeline build.
- Ensures native library is built before Java compilation, reducing missing-symbol/runtime-load issues.

**Risks**
- `appcompat-v7:23.1.1` is very old relative to `compileSdkVersion 32`; potential compatibility/tooling friction.
- Source set customization only inside `release` block is unusual; may create debug/release behavior divergence.
- Legacy `afterEvaluate` task wiring can be fragile across AGP upgrades.
- Hard requirement on external `GSTREAMER_ROOT_ANDROID` path can block onboarding/CI if not documented.

**Study notes**
- Validate whether debug sourceSets are intentionally default while release is overridden.
- Check `jni/CMakeLists.txt` for `tutorial-1` target naming consistency.
- Confirm expected AGP/Gradle versions for this script style (legacy support libs + modern SDK/NDK pin).

