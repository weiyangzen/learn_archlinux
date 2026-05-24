# Research: sources/desktop/qtbase/src/tools/androidtestrunner/CMakeLists.txt

Source group: `group-014715-b6ffc6cf8079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/tools/androidtestrunner/CMakeLists.txt`

**Purpose**
Builds the `androidtestrunner` Qt host tool as part of Qt tools, with `main.cpp` as the only source.

**Important symbols/config**
- `qt_get_tool_target_name(target_name androidtestrunner)`: resolves canonical target name.
- `qt_internal_add_tool(...)`: defines the executable, description, and dependency on `Qt::Core`.
- `DEFINES`: disables several implicit Qt string/container conversions (`QT_NO_CAST_*`, `QT_NO_FOREACH`) for stricter code.
- `qt_internal_return_unless_building_tools()`: excludes this target when tools are not being built.
- `WIN32_EXECUTABLE FALSE`: forces console-style binary on Windows.
- Windows-only compile option `-U__STRICT_ANSI__`: relaxes strict ANSI macro constraints for this tool build path.

**Dependencies**
- Qt internal CMake API/macros.
- `Qt::Core` runtime/link dependency.

**Integration role**
- Part of QtBase tooling pipeline, intended to run Android Qt tests from host CI/dev machines via ADB.

**Risks**
- Uses internal Qt CMake helpers (`qt_internal_*`), so external reuse outside Qt’s superbuild is limited.
- Windows-specific `-U__STRICT_ANSI__` can hide portability issues if behavior diverges from other platforms.

**Study notes**
- This file is intentionally minimal; behavior is almost entirely in `main.cpp`.
- Build toggles (`building_tools`, Windows scope) are key for packaging/debugging tool availability issues.


## `sources/desktop/qtbase/src/tools/androidtestrunner/main.cpp`

**Purpose**
Implements a CLI orchestrator for Qt Android test execution: build package, install APK/AAB, launch activity with test args, stream stdout, collect results/logcat/crash info, uninstall, and return meaningful exit codes.

**Important symbols/config**
- Exit code contract:
  - Normal QTest results: `0..127`.
  - Tool-level errors: `254` (`EXIT_ERROR`), `253` (`EXIT_NOEXITCODE`), `252` (`EXIT_ANR`), `251` (`EXIT_NORESULTS`).
- Global state:
  - `Options g_options`: parsed CLI/env/runtime configuration.
  - `TestInfo g_testInfo`: runtime device/process status and interruption/package-install flags.
- Core flow helpers:
  - Command execution: `execCommand(...)`, `execAdbCommand(...)`, `execBundletoolCommand(...)`.
  - Setup/parsing: `parseOptions()`, `processAndroidManifest()`, `parseTestArgs()`.
  - Device/runtime: `runningDevices()`, `obtainSdkVersion()`, `userId()`, `waitForStarted()`, `waitForFinished()`.
  - Result/logging: `setupStdoutLogger()`, `stopStdoutLogger()`, `pullResults()`, `testExitCode()`, `analyseLogcat()`, `printLogcatCrash()`.
- Concurrency/safety:
  - `TestRunnerSystemSemaphore` serializes install/run across processes.
  - `sigHandler()` attempts cleanup on SIGINT/SIGTERM and marks interruption.
- Inputs/options of note:
  - `--apk` or `--aab` (mutually exclusive), `--make`, `--path`, optional `--manifest`, `--bundletool`, `--show-logcat`, `--ndk-stack`, `--pre-test-adb-command`.
  - Environment usage: `ANDROID_SERIAL`/`ANDROID_DEVICE_SERIAL`, `ANDROID_NDK_ROOT`, and forwarding of `QTEST_*/QT_*` vars to app args.

**Dependencies**
- QtCore-heavy: `QCoreApplication`, `QProcess`, `QDeadlineTimer`, `QXmlStreamReader`, `QSystemSemaphore`, `QTemporaryFile`, etc.
- External tools/protocols:
  - `adb`
  - `java -jar <bundletool>` for `.aab`
  - Optional `ndk-stack`
  - Build command from `--make` (e.g., CMake/Ninja invocation)
- Android shell commands: `am start`, `dumpsys`, `logcat`, `pm grant`, `run-as`, `cat`, `ps`, `date`.

**Integration role**
- Bridges Qt test binaries (running on device) with host-side CI expectations:
  - Preserves QTest failure counts when possible.
  - Converts infra/device failures into distinct non-test exit codes.
  - Pulls device-generated result artifacts back to host files.

**Risks**
- `getAbiLibsPath()` appears to overwrite detected ABI with host-arch mapping unconditionally, which can mis-symbolize crash stacks.
- Signal handler performs non-async-signal-safe operations; code comments acknowledge this.
- Process detection via `adb shell ps | grep ...` and regex/log parsing is fragile across Android/vendor/tooling output variations.
- `parseOptions()` appends `INSTALL_ROOT` to make command unless skipped; malformed/missing `--make` usage can produce confusing build invocation.
- Result retrieval relies on `run-as` and app-private `files/`; permission/profile differences may break pulls.
- Log parsing/ANR detection may miss edge cases due to format assumptions.

**Study notes**
- Read `main()` as the authoritative lifecycle; helper functions map almost 1:1 to each stage.
- Two package paths (`.apk` install vs `.aab` bundletool flow) are a key branch for debugging failures.
- Exit code handling is deliberate: preserve true test counts when available, only remap on infra-specific failures.
- The Gradle property probe (`android.namespace`) can override manifest-derived package resolution, which affects launch/uninstall commands.

