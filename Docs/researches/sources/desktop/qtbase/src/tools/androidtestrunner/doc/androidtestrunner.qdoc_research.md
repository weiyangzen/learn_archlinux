# Research: sources/desktop/qtbase/src/tools/androidtestrunner/doc/androidtestrunner.qdoc

Source group: `group-014716-c24764d3c651`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/tools/androidtestrunner/doc/androidtestrunner.qdoc`

**Purpose**
- QDoc page documenting `androidtestrunner`, a host-side helper to build/install/run Qt tests on Android devices/emulators and pull back results.
- Acts as user-facing contract for workflow, required inputs, and failure diagnostics behavior.

**Important symbols / configuration**
- QDoc structure: `\page android-test-runner.html`, `\title`, `\ingroup android-platform-extra-topics`.
- Mandatory CLI args:
  - `--path <build-path>`
  - `--make <build-command>` (explicitly must be quoted)
  - `--apk <apk-path>`
- Optional CLI args:
  - `--adb`, `--activity`, `--timeout`, `--skip-install-root`, `--show-logcat`,
    `--ndk-stack`, `--pre-test-adb-command`, `--verbose`, `--help`, and `-- [TESTARGS]`.
- Environment integration:
  - Device targeting via `ANDROID_SERIAL` / `ANDROID_DEVICE_SERIAL`.
  - Propagates host `QT*` / `QTEST*` env vars into app test process.
- Runtime behavior documented:
  - Build APK, install/start app, write results + exit code on device, pull artifacts, print/symbolize crash/ANR diagnostics.

**Dependencies**
- Android toolchain/runtime: `adb`, optionally `ndk-stack`, Android manifest activity metadata.
- Qt test project build systems: CMake or qmake.
- Qt Test framework output conventions (result files, test args).

**Integration role**
- Bridges CI/developer workflow between desktop test orchestration and Android execution.
- Defines how wrapper-style invocation (`./tst_android ...`) maps to underlying runner behavior and test arg passthrough.

**Risks / pitfalls**
- Documentation typo: “adb environment **varialbe**” may reduce polish/searchability.
- Quoting requirement on `--make` is easy to miss; bad quoting can break command parsing.
- `--show-logcat` can expose noisy/sensitive logs in CI output.
- Default `--timeout` (600s) may be too short for slow emulators, causing false negatives.
- `--pre-test-adb-command` is powerful but potentially flaky/device-specific.

**Study notes**
- Verify docs match current argument parser and defaults in tool source (especially timeout, env propagation, logcat/ANR handling).
- Cross-check wrapper invocation path (`./tst_*`) with actual generated launcher behavior.
- Confirm documented fallback for activity selection (“first activity in manifest”) is implemented exactly as described.

