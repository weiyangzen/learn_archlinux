# Research: sources/graphics/vulkan-validation-layers/tests/android/AndroidManifest.xml

Source group: `group-022093-602ad8cb6526`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/android/AndroidManifest.xml`

- **Purpose:** Defines an APK wrapper for native Vulkan validation tests using `android.app.NativeActivity` (no Java/Kotlin app code).
- **Important config/symbols:**  
  - Package: `com.example.VulkanLayerValidationTests`  
  - SDK bounds: `minSdkVersion=26`, `targetSdkVersion=33`  
  - App flags: `hasCode="false"`, `debuggable="false"`  
  - Native entry binding: `<meta-data android:name="android.app.lib_name" android:value="VulkanLayerValidationTests"/>`  
  - Launchable activity: `MAIN` + `LAUNCHER`, `android:exported="true"`
- **Dependencies:** Android framework `NativeActivity`; shared library named `libVulkanLayerValidationTests.so` must exist and export expected native symbol(s).
- **Integration role:** Connects Android app lifecycle/launcher to native test binary so WSI-related tests can run in an actual APK context.
- **Risks/notes:**  
  - `WRITE_EXTERNAL_STORAGE` is legacy on modern Android (target 33); behavior may be restricted/ignored.  
  - Permission tag is placed under `<application>` in this file; typically `uses-permission` is a top-level manifest child, so placement should be verified in build outputs.  
  - `exported="true"` is required for launcher entry but broadens app exposure.

---

## `sources/graphics/vulkan-validation-layers/tests/android/CMakeLists.txt`

- **Purpose:** Android-specific build/link setup for Vulkan validation layer tests and native app glue integration.
- **Important symbols/configuration:**  
  - `target_link_options(vvl PRIVATE -Wl,-z,nodelete)` keeps VVL loaded to avoid repeated `dlclose`/`thread_local` issues.  
  - `enable_language(C)` to compile `android_native_app_glue.c`.  
  - Builds `android_glue` OBJECT library from NDK `sources/android/native_app_glue`.  
  - Links `android_glue` into `vk_test_framework` and `vk_layer_validation_tests`.  
  - Uses linker version script: `LINKER:--version-script=.../android.map`.  
  - Renames output to `VulkanLayerValidationTests` to match manifest `lib_name`.  
  - Installs `libc++_shared.so` when `CMAKE_ANDROID_STL_TYPE` is shared.
- **Dependencies:** Android NDK layout (`android_native_app_glue`, `meta/abis.json`), CMake Android toolchain variables, `nm` for symbol-verification tests.
- **Integration role:** Produces installable native `.so` for APK loading, enforces exported symbol contract, and adds compatibility checks for older Android loaders.
- **Risks/notes:**  
  - Assumes specific NDK directory structure; upgrades can break paths.  
  - `-z,nodelete` can increase memory residency and mask unload-related issues.  
  - Directory-wide compile option reset may unintentionally suppress warnings beyond intended glue scope.  
  - Version script can accidentally hide needed symbols if contract changes.

---

## `sources/graphics/vulkan-validation-layers/tests/android/README.md`

- **Purpose:** Explains why Android tests are packaged as native-library-backed APKs and how `ANativeActivity_onCreate` ties into WSI needs.
- **Important concepts/symbols:**  
  - Native entrypoint pattern on Android: exported symbol loaded by Java-side framework.  
  - Chosen entry symbol: `ANativeActivity_onCreate` (from `android_native_app_glue.c`).  
  - WSI requirement: `vkCreateAndroidSurfaceKHR` needs `ANativeWindow`, acquired via lifecycle callbacks (`APP_CMD_INIT_WINDOW` path).
- **Dependencies:** Android app lifecycle + native app glue event dispatch; Vulkan Android surface extension flow.
- **Integration role:** Serves as rationale/design doc for build choices in manifest/CMake (shared lib, exported symbol, APK execution model).
- **Risks/notes:**  
  - Documents constraints but not exact runtime orchestration code here; implementation details live elsewhere.  
  - Highlights executable-vs-APK tradeoff: CLI binaries may run, but are unsuitable for Android WSI surface acquisition.

---

## `sources/graphics/vulkan-validation-layers/tests/android/android.map`

- **Purpose:** Linker version script controlling exported symbols for the Android test shared library.
- **Important symbols/configuration:**  
  - `global: ANativeActivity_onCreate;`  
  - `local: *;` (hide everything else by default)
- **Dependencies:** Consumed by linker via CMake `--version-script` option.
- **Integration role:** Enforces minimal ABI surface required for `NativeActivity` startup while reducing accidental symbol exposure.
- **Risks/notes:**  
  - Strict export list means any future required entrypoint must be explicitly added or app startup/integration can fail.

