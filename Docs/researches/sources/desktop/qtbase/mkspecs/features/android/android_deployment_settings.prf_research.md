# Research: sources/desktop/qtbase/mkspecs/features/android/android_deployment_settings.prf

Source group: `group-013791-c33ca61e0722`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/features/android/android.prf`
- **Purpose:** Defines Android packaging/build targets (`apk_install_target`, `apk`, `aab`), and applies ABI-specific target/link/install adjustments for app/lib outputs.
- **Important symbols/configuration:** `APK_PATH`, `TARGET_FOR_ANDROID_DEPLOYMENT_SETTINGS`, `ANDROIDDEPLOYQT`, `ANDROID_DEPLOYMENT_SETTINGS_FILE`, `QMAKE_EXTRA_TARGETS`, `build_pass`, `single_android_abi`, `single_arch`, `ANDROID_TARGET_ARCH`, `QT_ARCH`, `android_install`.
- **Dependencies:** Uses `qtPrepareTool(androiddeployqt)`, qmake recursive target helpers (`prepareRecursiveTarget`), linker flags (`QMAKE_LFLAGS`), and install rules (`INSTALLS`).
- **Integration role:** Bridges qmake build artifacts into Android deploy artifacts by invoking `androiddeployqt` with generated deployment JSON and outputting APK/AAB in `android-build/`.
- **Risks:** Target renaming/prefixing (`lib...so`, arch suffixes) can break downstream assumptions; ABI-conditional logic is complex; `android-build-distclean` cleanup may remove expected intermediates; 16KB page flag is only applied for selected ABIs/config.
- **Study notes:** Trace behavior in four modes: app vs lib template, single vs multi ABI, build pass vs non-build pass, and `android_install` enabled/disabled.

### `sources/desktop/qtbase/mkspecs/features/android/android_deployment_settings.prf`
- **Purpose:** Generates `android-<target>-deployment-settings.json` consumed by `androiddeployqt`.
- **Important symbols/configuration:** `emitString()`, `FILE_CONTENT`, `ANDROID_DEPLOYMENT_SETTINGS_FILE`, `ANDROID_ABIS` loop to `architectures`, `ANDROID_*` package/version/sdk fields, `QML_IMPORT_PATH`, `QML_ROOT_PATH`, `qrcFiles`, `TARGET_FOR_ANDROID_DEPLOYMENT_SETTINGS`.
- **Dependencies:** Relies on qmake install vars (`QT_INSTALL_*`, `QT_HOST_LIBEXECS`), env vars (`ANDROID_NDK_ROOT`, `ANDROID_NDK_HOST`, `QML2_IMPORT_PATH`), module list (`QT_MODULES`), and `resources_functions`/`qtFlattenResources`.
- **Integration role:** Central metadata handoff from qmake to deploy tool, including tool paths, ABI map, resource list, QML scanning inputs, and app binary name.
- **Risks:** JSON content is manually assembled as strings (quoting/escaping sensitivity); empty/incorrect `ANDROID_ABIS` leads to bad `architectures`; resource path handling differs in multi-ABI builds; environment-derived paths can silently drift.
- **Study notes:** Validate generated JSON for both QML and non-QML apps, and for multi-ABI resource expansion (`qmake_qmake_immediate.qrc` branch).

### `sources/desktop/qtbase/mkspecs/features/android/default_pre.prf`
- **Purpose:** Establishes Android compiler/linker defaults, arch selection, and per-ABI toolchain flags before main spec resolution.
- **Important symbols/configuration:** `QT_ARCH`, `DEFAULT_ANDROID_TARGET_ARCH`, `ANDROID_TARGET_ARCH`, `QMAKE_CFLAGS` `-target ...`, `QMAKE_LINK`, `ANDROID_STDCPP_PATH`, `QMAKE_CXXFLAGS*` mirrors, `CROSS_COMPILE`, `QMAKE_LIBS_PRIVATE`.
- **Dependencies:** Loads `default_pre`; depends on `ALL_ANDROID_ABIS`, `ANDROID_PLATFORM`, `NDK_LLVM_PATH`, and host/build-pass ABI markers.
- **Integration role:** Normalizes ABI/toolchain state so later features (`android.prf`, deployment settings) can apply consistent target naming, install locations, and packaging.
- **Risks:** Defaulting to `arm64-v8a` may hide misconfiguration; `ANDROID_PLATFORM` string replacement assumes `android-<api>` format; flag composition is ABI-sensitive (e.g., `-mthumb`, `-mstackrealign`) and easy to regress.
- **Study notes:** Compare `QT_ARCH` vs `ANDROID_TARGET_ARCH` flows; check how single-ABI config adds `CONFIG += single_android_abi <abi>`.

### `sources/desktop/qtbase/mkspecs/features/android/resolve_config.prf`
- **Purpose:** Resolves whether build is multi-ABI or single-ABI and populates `ANDROID_ABIS`/`CONFIG` accordingly.
- **Important symbols/configuration:** Guards excluding `aux`, `host_build`, `single_arch`, `java`; `ANDROID_ABIS`, `ALL_ANDROID_ABIS`, `multi_android_abi`, `single_android_abi`, `build_all`, `addExclusiveBuildsProper`.
- **Dependencies:** Loads base `resolve_config`; depends on qmake config/test markers and Android feature flags.
- **Integration role:** Drives downstream behavior in naming, deployment JSON architectures, and recursive build matrix setup.
- **Risks:** Subtle condition matrix can leave `ANDROID_ABIS` empty in config tests by design; misunderstanding `single_arch` semantics can produce wrong artifact naming behavior.
- **Study notes:** Read comments carefully; they explain why config.tests intentionally avoid ABI filename mutations and why fallback assignment exists.

### `sources/desktop/qtbase/mkspecs/features/android/resolve_target.prf`
- **Purpose:** Composes target resolution by loading config resolution, Android feature logic, and base target resolver.
- **Important symbols/configuration:** `load(resolve_config)`, `load(android)`, `load(resolve_target)`.
- **Dependencies:** Pure orchestration file; depends entirely on loaded feature scripts.
- **Integration role:** Ensures Android-specific rules are in the target-resolution pipeline without duplicating logic.
- **Risks:** Ordering is significant; changing load order could alter variable/target finalization.
- **Study notes:** Treat as a sequencing hook, not a logic source; inspect loaded files for behavior.

### `sources/desktop/qtbase/mkspecs/features/android/sdk.prf`
- **Purpose:** Selects a usable Android platform `android.jar` for Java compilation, with fallback to highest installed API >= requested baseline.
- **Important symbols/configuration:** `ANDROID_API_USED_FOR_JAVA`, `API_VERSION`, default `android-36`, `ANDROID_JAR_FILE`, `ANDROID_API_VERSIONS`, `JAVACLASSPATH`.
- **Dependencies:** Uses `ANDROID_SDK_ROOT/platforms/*` filesystem inspection and env var `ANDROID_API_VERSION`.
- **Integration role:** Guarantees Java compile classpath contains a valid SDK platform jar.
- **Risks:** Baseline default (`android-36`) may not exist locally; fallback picks greatest discovered platform, which may differ from intended target; missing platforms hard-fails build.
- **Study notes:** Verify local SDK contents and how numeric extraction from `android-XY` interacts with nonstandard directory names.

### `sources/desktop/qtbase/mkspecs/features/android/spec_post.prf`
- **Purpose:** Post-spec Windows workaround for Android NDK `make` behavior around `move`.
- **Important symbols/configuration:** Conditional rewrite of `QMAKE_MOVE` to `cmd /c move` when host is Windows and `QMAKE_MOVE` equals `move`.
- **Dependencies:** Loads `spec_post`; applies only for Windows host builds.
- **Integration role:** Stabilizes file move operations in generated make steps on Windows+NDK.
- **Risks:** Shell-command coupling is platform-specific; if `QMAKE_MOVE` is customized differently, workaround won’t apply.
- **Study notes:** Keep in mind for Windows-only build failures involving move/rename steps.

