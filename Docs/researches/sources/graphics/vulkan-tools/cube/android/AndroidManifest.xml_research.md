# Research: sources/graphics/vulkan-tools/cube/android/AndroidManifest.xml

Source group: `group-021961-de50ff093988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-tools/cube/android/AndroidManifest.xml`
- **Purpose:** Declares an Android APK shell for the native Vulkan cube app (`com.example.VkCube`) using `NativeActivity` (no Java app code).
- **Important symbols/config:** `package`, `versionCode=1`, `versionName=1.0`, `minSdkVersion=23`, `targetSdkVersion=23`, `android:hasCode="false"`, `android:debuggable="true"`, `meta-data android.app.lib_name="VkCube"`.
- **Dependencies:** Android framework `android.app.NativeActivity`; runtime depends on native shared library named `libVkCube.so`.
- **Integration role:** Connects Android launcher intent to the native entry path and ensures the platform loads the correct `.so`.
- **Risks:** `targetSdkVersion=23` is very old; `debuggable=true` is unsafe for release; broad storage permissions may be unnecessary under modern scoped storage behavior.
- **Study notes:** `android:exported="true"` is expected here because activity has a launcher intent filter.

## `sources/graphics/vulkan-tools/cube/android/CMakeLists.txt`
- **Purpose:** Adds Android-specific build wiring for `vkcube`, including native app glue and Android system libs.
- **Important symbols/config:** `target_sources(vkcube ...)`, `set_directory_properties(COMPILE_OPTIONS "")`, `native_app_glue_dir`, `add_library(android_glue OBJECT)`, `set_target_properties(... OUTPUT_NAME "VkCube")`, conditional install for `libc++_shared.so` when `CMAKE_ANDROID_STL_TYPE` is shared.
- **Dependencies:** Android NDK path (`CMAKE_ANDROID_NDK`), `android_native_app_glue.c/.h`, linker libs `log` and `android`, ABI metadata file `meta/abis.json`.
- **Integration role:** Ensures `vkcube` is packaged as the manifest-expected `VkCube` native library and includes NDK glue required by `NativeActivity`.
- **Risks:** Clearing directory compile options may suppress useful warnings more broadly than intended; hard failure if NDK glue layout changes; STL install logic depends on NDK JSON schema/paths.
- **Study notes:** Uses an OBJECT library workaround for `android_native_app_glue` and explicit shared-STL packaging for runtime compatibility.

## `sources/graphics/vulkan-tools/cube/android/android_util.cpp`
- **Purpose:** Converts Android Intent string extras into C-style `argc/argv`-like data for native code.
- **Important symbols/config:** `get_args(struct android_app*, const char* intent_extra_data_key, const char* appTag, int* count)`, JNI calls (`getIntent`, `getStringExtra`), space-delimited parsing via `std::getline`.
- **Dependencies:** `android_native_app_glue` (`android_app`), JNI (`JavaVM`, `JNIEnv`), C heap allocation (`malloc`/`strcpy`), STL (`vector`, `string`, `stringstream`).
- **Integration role:** Bridges Android activity intent data into argument-style inputs likely consumed by the Vulkan sample’s native startup/config path.
- **Risks:** Allocation bug: buffers use `malloc(strlen(...)*sizeof(char))` without `+1`, then `strcpy` writes terminator out of bounds; caller must free all allocated strings plus pointer array; no JNI exception checks; simple space split ignores quoting/escaping.
- **Study notes:** Thread attach/detach is explicit; function returns `nullptr` only on JNI thread attach failure.

## `sources/graphics/vulkan-tools/cube/android/android_util.h`
- **Purpose:** C-compatible declaration for `get_args` used by native Android integration points.
- **Important symbols/config:** Include guard `ANDROID_UTIL_H`; `extern "C"` block for C++ compatibility; exported signature of `get_args`.
- **Dependencies:** Opaque use of `struct android_app` from native app glue headers in consumers.
- **Integration role:** Stable boundary header allowing C/C++ callers to access intent-to-argv conversion.
- **Risks:** No ownership contract documented in header (freeing requirements are only implied by implementation comments).
- **Study notes:** Minimal API surface; good candidate to add explicit memory-management documentation.

