# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/source-language-only-build-check.cmake

Source group: `group-014903-a1744e36710b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/CMakeLists.txt`
- **Purpose:** Entry point for this RunCMake test case; delegates behavior to a test-specific script.
- **Important symbols/config:** `project(${RunCMake_TEST} LANGUAGES CXX)` ties project name to harness-provided test id; `include(${RunCMake_TEST}.cmake)` loads scenario file dynamically.
- **Dependencies:** CMake `>=3.16`; expects `RunCMake_TEST` to be pre-set by Qt RunCMake infrastructure.
- **Integration role:** Thin adapter that lets one folder host multiple scenario scripts under common harness conventions.
- **Risks:** If `RunCMake_TEST` is unset/mismatched, include fails or wrong scenario runs.
- **Study notes:** Pattern is standard in Qt RunCMake tests: minimal `CMakeLists.txt`, logic in `*.cmake`.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/RunCMakeTest.cmake`
- **Purpose:** Orchestrates three scenario runs validating Apple `Info.plist` development region behavior.
- **Important symbols/config:** `cmake_opts` passes `Qt6_DIR`; `RunCMake_TEST_BINARY_DIR` isolates build dirs; `RunCMake_TEST_NO_CLEAN` controls cleanup between configure/build steps.
- **Dependencies:** `QtRunCMake` helper module (`run_cmake_with_options`, `run_cmake_command`); working Qt6 package.
- **Integration role:** Defines regression matrix:
  - `source-language-de` expects `de`
  - `source-language-only` expects `de` without translated languages
  - `default-language` expects default `en`
- **Risks:** Assumes naming convention linking each run label to corresponding `*-build-check.cmake`; breakage if harness contract changes.
- **Study notes:** Explicit separate build commands imply checks occur post-build against generated app bundle/plist.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/default-language-build-check.cmake`
- **Purpose:** Post-build assertion that `CFBundleDevelopmentRegion` equals `en`.
- **Important symbols/config:** `execute_process` invoking `/usr/libexec/PlistBuddy`; reads `${RunCMake_TEST_BINARY_DIR}/app.app/Contents/Info.plist`; sets `RunCMake_TEST_FAILED` on mismatch/error.
- **Dependencies:** macOS tool `PlistBuddy`; generated macOS bundle layout.
- **Integration role:** Verification hook for `default-language` scenario.
- **Risks:** Hardcoded plist path/tool location; non-macOS or bundle layout changes will fail.
- **Study notes:** Good example of RunCMake failure signaling via `RunCMake_TEST_FAILED`.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/default-language.cmake`
- **Purpose:** Scenario config with translated languages but no explicit source language.
- **Important symbols/config:** `qt_standard_project_setup(I18N_TRANSLATED_LANGUAGES pl)`; `qt_add_executable(app MACOSX_BUNDLE main.cpp)`.
- **Dependencies:** `find_package(Qt6 REQUIRED COMPONENTS Core)`; Qt CMake API.
- **Integration role:** Baseline case ensuring default source language (`en`) propagates to plist.
- **Risks:** Relies on Qt default remaining `en`; behavior change would require test update.
- **Study notes:** Translation list presence should not alter default development region.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/main.cpp`
- **Purpose:** Minimal executable source to allow bundle generation.
- **Important symbols/config:** Trivial `main` returning `0`.
- **Dependencies:** C++ compiler only; no Qt API usage despite linking to `Qt6::Core`.
- **Integration role:** Build artifact anchor; test focus is metadata generation, not runtime behavior.
- **Risks:** None significant; intentionally minimal.
- **Study notes:** Common test strategy: smallest possible binary for CMake/property validation.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/source-language-de-build-check.cmake`
- **Purpose:** Validates `CFBundleDevelopmentRegion` equals `de` when source language is set to German.
- **Important symbols/config:** Same plist extraction/failure pattern as other checks; expected value `"de"`.
- **Dependencies:** `PlistBuddy`, macOS bundle path.
- **Integration role:** Assertion hook for `source-language-de` scenario.
- **Risks:** Same platform/path sensitivity as other build-check scripts.
- **Study notes:** Confirms explicit `I18N_SOURCE_LANGUAGE` overrides default.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/source-language-de.cmake`
- **Purpose:** Scenario with both source language and translated languages set.
- **Important symbols/config:** `qt_standard_project_setup(I18N_SOURCE_LANGUAGE de I18N_TRANSLATED_LANGUAGES pl)`.
- **Dependencies:** Qt6 Core package and Qt CMake functions.
- **Integration role:** Primary positive case for source-language-to-plist mapping.
- **Risks:** If Qt changes plist generation logic for multilingual setups, this test will catch regression.
- **Study notes:** Helps distinguish source language semantics from translation target list semantics.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/source-language-only-build-check.cmake`
- **Purpose:** Verifies `CFBundleDevelopmentRegion` still becomes `de` when only source language is specified.
- **Important symbols/config:** Same `execute_process` pattern; expected `"de"`.
- **Dependencies:** macOS plist tooling/path assumptions.
- **Integration role:** Guards edge case explicitly called out in orchestrator comments.
- **Risks:** Duplicated check logic across files may drift if one script changes.
- **Study notes:** Confirms `I18N_TRANSLATED_LANGUAGES` is not required for source-language effect.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/ApplePlistI18n/source-language-only.cmake`
- **Purpose:** Scenario defining only `I18N_SOURCE_LANGUAGE de`.
- **Important symbols/config:** `qt_standard_project_setup(I18N_SOURCE_LANGUAGE de)` with macOS bundle target.
- **Dependencies:** Qt6 Core and Qt CMake APIs.
- **Integration role:** Minimal configuration proving source language alone drives plist development region.
- **Risks:** If Qt later requires translated languages for i18n metadata generation, this test fails by design.
- **Study notes:** Complements `source-language-de.cmake` to isolate variable interactions.

