# Research: sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/AndroidManifest.xml

Source group: `group-024037-fffec5749b07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/.gitignore`
- **Purpose:** Keeps Android/Gradle build artifacts, IDE metadata, generated GStreamer Java bindings, and local machine config out of VCS.
- **Important patterns/symbols:**
  - Build/IDE dirs: `.cxx/`, `.externalNativeBuild/`, `.gradle/`, `.idea/`, `build/`, `*.iml`
  - Generated/native assets: `assets/`, `gst-android-build/`
  - Local config: `local.properties`
  - Generated Java wrappers: `src/org/freedesktop/gstreamer/Gst*.java`, `GStreamer.java`
  - Exception: `!src/org/freedesktop/gstreamer/vulkan` keeps Vulkan-specific Java sources tracked.
- **Integration role:** Supports a workflow where GStreamer Android bindings are generated during build, while project-owned Vulkan Java code remains versioned.
- **Risks:** Ignoring `assets/` can hide required runtime assets if they are meant to be committed; generated vs hand-written Java boundaries must stay clear.
- **Study notes:** The negate rule strongly implies codegen for base GStreamer bindings plus manual Vulkan app layer.

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/AndroidManifest.xml`
- **Purpose:** Declares app entry point and hard Vulkan hardware requirement.
- **Important symbols/config:**
  - `uses-feature android.hardware.vulkan.version` with `android:version="0x400003"` and `required="true"` (device must support declared Vulkan level).
  - Launcher activity: `org.freedesktop.gstreamer.vulkan.Vulkan1`, exported and MAIN/LAUNCHER.
- **Dependencies:** Requires Android Vulkan-capable device; activity class must exist in Java sources.
- **Integration role:** Binds Android app lifecycle to the Vulkan sample activity that likely bridges to native GStreamer/Vulkan pipeline code.
- **Risks:** `required="true"` blocks install on non-Vulkan devices; Vulkan version constant may be stricter than necessary for sample compatibility.
- **Study notes:** Manifest is minimal; no permissions/services, so most behavior is likely in native + activity code.

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/build.gradle`
- **Purpose:** Main Android app build definition with CMake-based native build for GStreamer Vulkan sample.
- **Important symbols/config:**
  - SDK config: `compileSdkVersion 32`, `minSdkVersion 24`, `targetSdkVersion 32`
  - App id/namespace: `org.freedesktop.gstreamer.vulkan.vulkan_1`
  - Native build:
    - Requires `gstAndroidRoot` property or `GSTREAMER_ROOT_ANDROID` env var
    - CMake args include `-DGSTREAMER_ROOT_ANDROID=...`, `-DANDROID_STL=c++_shared`, `-GNinja`
    - Native target: `vulkan-1`
    - ABI filters: `armeabi-v7a`, `arm64-v8a`, `x86`, `x86_64`
  - NDK pinned: `29.0.14206865`
  - `afterEvaluate` forces Java compile tasks to depend on corresponding native build tasks.
  - Dependencies include very old `com.android.support:appcompat-v7:23.1.1`.
  - Repositories include `jcenter()` and `google()`.
- **Dependencies:** Android Gradle Plugin `8.10.1`, CMake (`jni/CMakeLists.txt`), NDK, GStreamer Android universal binaries.
- **Integration role:** Central glue between Android packaging and native GStreamer/Vulkan compilation.
- **Risks:**
  - `jcenter()` is sunset; dependency resolution may fail in clean environments.
  - Old support library may conflict with newer AGP/toolchains.
  - Legacy DSL (`compileSdkVersion` style) with AGP 8.x can require migration in stricter setups.
  - Hard fail if `GSTREAMER_ROOT_ANDROID` not configured.
- **Study notes:** This is a hybrid legacy-modern build file: modern AGP/NDK pin with legacy repositories/support libs.

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/gradle.properties`
- **Purpose:** Project-wide Gradle runtime tuning and documentation for GStreamer path configuration.
- **Important symbols/config:**
  - JVM args: `-Xmx2048m`, metaspace cap, OOM heap dump, UTF-8 encoding.
  - Commented guidance for `gstAndroidRoot` override.
- **Dependencies:** Effective only when Gradle daemon uses these settings; IDE-level overrides may supersede.
- **Integration role:** Stabilizes build memory and documents expected external GStreamer SDK location handling.
- **Risks:** 2GB heap may be insufficient on heavier builds; comments reference old Gradle docs URLs.
- **Study notes:** No functional toggles beyond daemon memory; mostly operational guidance.

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/gradlew`
- **Purpose:** POSIX Gradle Wrapper launcher script for reproducible builds without globally installed Gradle.
- **Important symbols/config:**
  - Resolves `APP_HOME`, validates `JAVA_HOME`/`java` availability.
  - Uses wrapper JAR: `gradle/wrapper/gradle-wrapper.jar`.
  - Applies default JVM opts (`-Xmx64m -Xms64m`) plus `JAVA_OPTS`/`GRADLE_OPTS`.
  - Handles Cygwin/MSYS path conversion.
- **Dependencies:** Requires shell with POSIX features, Java runtime, wrapper JAR present.
- **Integration role:** Standard entrypoint for CI/dev builds (`./gradlew assemble...`) matching repo-pinned Gradle distribution.
- **Risks:** Missing/corrupt wrapper JAR breaks all wrapper invocations; very low default JVM heap can be tight if users rely only on wrapper defaults (though Gradle daemon settings can mitigate).
- **Study notes:** Stock generated wrapper script; usually not hand-edited.

### `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/gradlew.bat`
- **Purpose:** Windows CMD equivalent of Gradle Wrapper launcher.
- **Important symbols/config:**
  - Resolves `APP_HOME`, checks `JAVA_HOME` or `java.exe` on `PATH`.
  - Uses `gradle\wrapper\gradle-wrapper.jar`.
  - Sets default JVM opts (`-Xmx64m -Xms64m`), passes through `%JAVA_OPTS%` and `%GRADLE_OPTS%`.
- **Dependencies:** Windows command shell, Java runtime, wrapper JAR.
- **Integration role:** Enables consistent Windows builds for the same Gradle wrapper-managed toolchain.
- **Risks:** Same wrapper JAR single point of failure; JAVA_HOME path issues common on Windows setups.
- **Study notes:** Also stock generated wrapper; maintain by regenerating wrapper, not manual edits.

