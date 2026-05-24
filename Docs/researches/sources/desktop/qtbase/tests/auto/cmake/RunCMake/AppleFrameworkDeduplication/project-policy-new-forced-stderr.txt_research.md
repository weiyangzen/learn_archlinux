# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/project-policy-new-forced-stderr.txt

Source group: `group-014902-02f89a9fa421`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/CMakeLists.txt`
- **Purpose:** Entry CMake project for this RunCMake test case; delegates real logic to a per-test include.
- **Important symbols/config:** `project(${RunCMake_TEST} LANGUAGES CXX OBJCXX)` ensures Objective-C++ is enabled (needed by `.mm` source), and `include(${RunCMake_TEST}.cmake)` loads scenario-specific script.
- **Dependencies:** Requires `RunCMake_TEST` to be set by test harness; depends on corresponding `*.cmake` file existing.
- **Integration role:** Thin shim connecting Qt’s RunCMake harness to scenario files (`project-policy-*`).
- **Risks:** If `RunCMake_TEST` is unset/mismatched, include fails or wrong scenario runs.
- **Study notes:** Language list is intentional: this test specifically exercises Apple/ObjC linker behavior.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/RunCMakeTest.cmake`
- **Purpose:** Defines three scenario runs validating CMP0156 behavior and Apple framework dedup outcomes.
- **Important symbols/config:** `cmake_opts`, `RunCMake_TEST_BINARY_DIR`, `RunCMake_TEST_NO_CLEAN`, `run_cmake_with_options`, `run_cmake_command`.
- **Dependencies:** `include(QtRunCMake)` harness helpers; `Qt6_DIR` must resolve Qt package; CMake build command availability.
- **Integration role:** Orchestrates configure/build passes for:
  - no explicit policy (`project-policy-none`) + explicit build step,
  - policy set OLD (`project-policy-old`, expecting warning),
  - force NEW (`project-policy-new-forced`, expecting no warning).
- **Risks:** Comment says “suceeds” typo only; functional risk is environment-sensitive behavior if Qt/CMake version differs from expected policy semantics.
- **Study notes:** Only the “none” case runs an explicit build command here, indicating that successful link/build is key assertion for default behavior.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/core_helper.mm`
- **Purpose:** Provide ObjC-containing static framework content that can trigger duplicate-load/link behavior under `-ObjC`.
- **Important symbols/config:** `SimpleClass` ObjC class, method `helloFunc`, C symbol `core_helper_func()`.
- **Dependencies:** `<Foundation/Foundation.h>` and Objective-C++ compilation.
- **Integration role:** Built into `core_helper` static framework; linked directly and transitively to provoke dedup/policy behavior.
- **Risks:** File-level comment notes Apple linker gotcha; duplicate symbols are expected failure mode when dedup policy is not NEW.
- **Study notes:** Presence of at least one ObjC class is deliberate to activate `-ObjC` archive loading behavior.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/gui_helper.cpp`
- **Purpose:** Secondary static framework member exposing a simple symbol.
- **Important symbols/config:** `gui_helper_func()`.
- **Dependencies:** Standard C++ only.
- **Integration role:** `gui_helper` links against `core_helper`, creating transitive linkage path used in duplication scenario.
- **Risks:** Minimal by itself; risk emerges from combined direct+transitive linkage in `app`.
- **Study notes:** Keeps non-ObjC side simple so linker-behavior signal is isolated to framework/link policy mechanics.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/main.cpp`
- **Purpose:** Test executable entry using Qt GUI and both helper symbols.
- **Important symbols/config:** Includes `<QtGui>`, constructs `QWindow`, calls `core_helper_func` and `gui_helper_func`.
- **Dependencies:** Qt6 Gui module; helper frameworks.
- **Integration role:** Final link target where duplicate framework linkage can surface as duplicate symbols.
- **Risks:** GUI window creation may be irrelevant to linker test but ensures `Qt6::Gui` linkage path is active.
- **Study notes:** Return expression combines both helper calls, guaranteeing symbol references are retained.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/project-common.cmake`
- **Purpose:** Shared scenario logic configuring policy toggles, Qt discovery, framework targets, and app linkage setup.
- **Important symbols/config:** `CMP0156-OLD`, `FORCE-CMP0156-NEW`, `QT_FORCE_CMP0156_TO_VALUE`, `find_package(Qt6 ... Gui)`, `FRAMEWORK TRUE`, `-ObjC`, direct+transitive `target_link_libraries`.
- **Dependencies:** Qt CMake API (`qt_add_library`, `qt_add_executable`), CMake policy CMP0156 support, Apple framework/linker behavior.
- **Integration role:** Core repro setup:
  - `core_helper` and `gui_helper` are static frameworks,
  - `gui_helper` depends on `core_helper`,
  - `app` links both `core_helper` and `gui_helper` with `-ObjC`,
  - this intentionally creates potential duplicate inclusion.
- **Risks:** Highly platform/toolchain specific; behavior depends on policy value and linker implementation.
- **Study notes:** Comment documents expected failure mode and why CMP0156 NEW is needed for dedup correctness.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/project-policy-new-forced-stderr.txt`
- **Purpose:** Golden stderr expectation for forced-NEW scenario.
- **Important symbols/config:** Empty file means “no warning/error text expected.”
- **Dependencies:** Harness compares captured stderr to this baseline.
- **Integration role:** Validates that forcing CMP0156 NEW suppresses warning output.
- **Risks:** Any benign extra stderr output (toolchain noise) could make test brittle.
- **Study notes:** Empty baselines are explicit assertions in RunCMake tests.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/project-policy-new-forced.cmake`
- **Purpose:** Scenario entry for forced-NEW policy case.
- **Important symbols/config:** `include(project-common.cmake)` only; behavior controlled via command-line `-DFORCE-CMP0156-NEW=TRUE`.
- **Dependencies:** `project-common.cmake`.
- **Integration role:** Reuses common repro while switching policy through cache variable in harness.
- **Risks:** Scenario semantics are externalized; incorrect test invocation flags would invalidate expectation.
- **Study notes:** Thin wrapper pattern keeps scenario files uniform and focused.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/project-policy-none.cmake`
- **Purpose:** Scenario entry where project does not explicitly set CMP0156.
- **Important symbols/config:** Includes only shared script.
- **Dependencies:** `project-common.cmake`; no override variables.
- **Integration role:** Baseline/default-policy behavior check.
- **Risks:** Depends on CMake default/policy stack in current version.
- **Study notes:** Paired with explicit build invocation in harness to verify practical success.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/project-policy-old-stderr.txt`
- **Purpose:** Golden stderr expectation for OLD-policy scenario.
- **Important symbols/config:** Contains `CMP0156 is set to 'OLD'`.
- **Dependencies:** Harness stderr comparison.
- **Integration role:** Asserts warning text presence when project sets CMP0156 OLD before `find_package`.
- **Risks:** Exact-string matching can break if warning text changes upstream.
- **Study notes:** Confirms test is checking diagnostics, not only build outcomes.

## `sources/desktop/qtbase/tests/auto/cmake/RunCMake/AppleFrameworkDeduplication/project-policy-old.cmake`
- **Purpose:** Scenario entry for OLD-policy case.
- **Important symbols/config:** Includes common script; OLD set via `-DCMP0156-OLD=TRUE`.
- **Dependencies:** `project-common.cmake`.
- **Integration role:** Activates path expected to emit policy warning and potentially expose duplicate-link risk.
- **Risks:** Relies on command-line cache var contract with harness.
- **Study notes:** Another thin wrapper enabling scenario differentiation through flags, not file divergence.

