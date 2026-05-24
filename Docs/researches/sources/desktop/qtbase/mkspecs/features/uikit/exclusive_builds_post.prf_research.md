# Research: sources/desktop/qtbase/mkspecs/features/uikit/exclusive_builds_post.prf

Source group: `group-013796-a1b890be0b32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/features/uikit/bitcode.prf`
- **Purpose:** Applies Apple bitcode compiler/linker flags for UIKit targets based on build type and generator.
- **Important symbols/config:**
  - `versionAtLeast(QMAKE_XCODE_VERSION, 7.0)` gate.
  - `release { ... -fembed-bitcode } else { ... -fembed-bitcode-marker }`.
  - Avoids applying flags for `macx-xcode` generator.
- **Dependencies:** qmake scopes/vars (`QMAKE_CFLAGS`, `QMAKE_CXXFLAGS`, `QMAKE_OBJECTIVE_CFLAGS`, `QMAKE_LFLAGS`, `QMAKE_XCODE_VERSION`).
- **Integration role:** Ensures non-Xcode Makefile builds still embed bitcode/markers; relies on Xcode project setting when using Xcode generator.
- **Risks:** Comment notes known `-Xarch` incompatibility; simulator/debug may get suboptimal flag behavior in Makefile generator path.
- **Study notes:** Check where `bitcode` config is enabled and how this interacts with multi-arch (`simulator_and_device`) builds.

### `sources/desktop/qtbase/mkspecs/features/uikit/default_post.prf`
- **Purpose:** Post-default UIKit adjustments for app bundling, Xcode wrapper mode, Xcode settings, launch screen handling, platform targeting, and conditional plugin linking.
- **Important symbols/config:**
  - `equals(TEMPLATE, app):qt { CONFIG *= app_bundle ... CONFIG = xcodebuild $$CONFIG }`.
  - `load(default_post)`.
  - Xcode settings: `TARGETED_DEVICE_FAMILY`, `SUPPORTED_PLATFORMS`.
  - Launch screen fallback: copies `LaunchScreen.storyboard` into `.xcodeproj`.
  - Forces `QMAKE_MAC_SDK = $$device.sdk` under `macx-xcode`.
  - Conditional plugin: adds `qiosnsphotolibrarysupport` only if plist has `NSPhotoLibraryUsageDescription`.
- **Dependencies:** `default_post` feature, Xcode generator vars, `PlistBuddy`, `QMAKE_INFO_PLIST`, iOS/tvOS/watchOS config vars.
- **Integration role:** Central post-pass that aligns qmake outputs with Apple/Xcode packaging and App Store constraints.
- **Risks:** Shelling out to `PlistBuddy` and plist path assumptions can fail silently; deprecated `QMAKE_IOS_TARGETED_DEVICE_FAMILY` migration may hide legacy config issues.
- **Study notes:** Verify generated wrapper/Xcode flow in subdirs projects and whether launch screen copy logic covers custom storyboard locations.

### `sources/desktop/qtbase/mkspecs/features/uikit/default_pre.prf`
- **Purpose:** Pre-default setup for simulator/device config selection and minimum Xcode version enforcement.
- **Important symbols/config:**
  - `sim_and_dev` computed from `qtConfig(simulator_and_device)`.
  - Adds `CONFIG += device ...` / `CONFIG += simulator ...` based on `QMAKE_MAC_SDK`.
  - `CONFIG += entrypoint`.
  - `load(default_pre)`.
  - Hard error for `QMAKE_XCODE_VERSION < 4.3`.
- **Dependencies:** `default_pre` feature, `device.sdk` / `simulator.sdk` variables, Qt config query.
- **Integration role:** Establishes early build-mode identity before generic default preprocessing runs.
- **Risks:** Regex-based SDK matching could misclassify nonstandard SDK names.
- **Study notes:** Track where `entrypoint` config is consumed (likely in UIKit entrypoint/private handling).

### `sources/desktop/qtbase/mkspecs/features/uikit/device_destinations.sh`
- **Purpose:** Enumerates Xcode test destinations and emits makefile-variable assignments for device/simulator routing.
- **Important symbols/config:**
  - Calls `devices.py --state booted` to identify booted simulator.
  - Parses `xcodebuild test ... -destination 'id=0'` stderr/stdout for destination records.
  - Emits `DESTINATION_*`, `HARDWARE_DEVICES`, `SIMULATOR_DEVICES`.
- **Dependencies:** Bash tools (`sed`, `tr`, `cut`), `xcodebuild`, sibling `devices.py`.
- **Integration role:** Feeds `/tmp/device_destinations.mk` consumed by `xcodebuild.mk` check targets.
- **Risks:** Text parsing of `xcodebuild` output is brittle across Xcode output format changes; unquoted variable expansions may break on unexpected spaces.
- **Study notes:** Confirm compatibility with modern Xcode destination formatting and placeholder handling.

### `sources/desktop/qtbase/mkspecs/features/uikit/devices.py`
- **Purpose:** Lists simulator UDIDs filtered by platform, runtime availability, minimum deployment target, and optional state.
- **Important symbols/config:**
  - `is_available()` handles Xcode 11+ `isAvailable` and legacy `availability`.
  - `is_suitable_runtime()` checks runtime identifier prefix and `StrictVersion(runtime["version"])`.
  - CLI args: `--platform`, `--minimum-deployment-target`, `--state`.
  - Uses `xcrun simctl list runtimes/devices --json`.
- **Dependencies:** Python3 stdlib (`argparse`, `json`, `subprocess`, `distutils.version.StrictVersion`), Xcode CLI.
- **Integration role:** Upstream data source for simulator selection in shell/make test orchestration.
- **Risks:** `distutils.version.StrictVersion` is legacy/deprecated in newer Python; strict version parsing may reject Apple version string variants.
- **Study notes:** Candidate modernization: replace `StrictVersion` with `packaging.version` or robust parser if Python environment allows.

### `sources/desktop/qtbase/mkspecs/features/uikit/exclusive_builds_post.prf`
- **Purpose:** Adjusts exclusive-build post-processing for xcodebuild wrapper mode.
- **Important symbols/config:**
  - In `xcodebuild` scope: `QMAKE_DIR_REPLACE =` to suppress empty dir generation.
  - `load(exclusive_builds_post)`.
- **Dependencies:** `exclusive_builds_post` feature.
- **Integration role:** Prevents qmake-generated directory artifacts that conflict with Xcode’s own output structure.
- **Risks:** Clearing `QMAKE_DIR_REPLACE` could affect assumptions in downstream rules if reused outside intended scope.
- **Study notes:** Verify behavior only in wrapper mode and no regression in non-Xcode exclusive builds.

### `sources/desktop/qtbase/mkspecs/features/uikit/gc_binaries.prf`
- **Purpose:** Conditionally disables section-splitting dead-code strategy when incompatible with bitcode release flow.
- **Important symbols/config:**
  - `!bitcode|if(!macx-xcode:!release): load(gc_binaries)`.
- **Dependencies:** `gc_binaries` feature, `bitcode`, `macx-xcode`, `release` config scopes.
- **Integration role:** Guards linker/code stripping behavior to avoid bitcode incompatibility.
- **Risks:** Complex condition is easy to misread; subtle behavior differences between Xcode and Makefile generators.
- **Study notes:** Map truth table for (`bitcode`, `macx-xcode`, `release`) to confirm intended load paths.

### `sources/desktop/qtbase/mkspecs/features/uikit/qt.prf`
- **Purpose:** Extends base Qt feature for Xcode projects by forcing a custom linker entry point when needed.
- **Important symbols/config:**
  - `load(qt)`.
  - Under `macx-xcode` and `contains(QT_PRIVATE, entrypoint_private)`: sets `LD_ENTRY_POINT = _qt_main_wrapper`.
- **Dependencies:** `qt` feature, `QT_PRIVATE` flag, Xcode settings mapping.
- **Integration role:** Preserves Qt startup wrapper even if Swift sources alter Xcode entry-point behavior.
- **Risks:** Depends on presence/meaning of `entrypoint_private`; wrong entry point could cause startup failures.
- **Study notes:** Trace where `_qt_main_wrapper` is defined and when Swift file inclusion triggers need.

### `sources/desktop/qtbase/mkspecs/features/uikit/resolve_config.prf`
- **Purpose:** Resolves build configuration behavior for xcodebuild wrapper, including debug/release and simulator/device duality.
- **Important symbols/config:**
  - In `xcodebuild`: `CONFIG += debug_and_release simulator_and_device`.
  - `load(resolve_config)`.
  - Non-`macx-xcode` xcodebuild path calls `addExclusiveBuildsProper(...)` with order based on active SDK.
- **Dependencies:** `resolve_config` feature, `addExclusiveBuildsProper`, SDK vars, `qtConfig(simulator_and_device)`.
- **Integration role:** Aligns wrapper makefile targets with Xcode’s multi-configuration project model.
- **Risks:** Build-order manipulation affects first default target; mistakes could route builds/tests to wrong SDK first.
- **Study notes:** Inspect generated Makefile target ordering in both simulator-first and device-first cases.

### `sources/desktop/qtbase/mkspecs/features/uikit/sdk.prf`
- **Purpose:** Publishes SDK path/platform path settings into Xcode project metadata for both device and simulator SDK families.
- **Important symbols/config:**
  - `load(sdk)`.
  - Sets `QMAKE_MAC_SDK_PATH[...]` and `QMAKE_MAC_SDK_PLATFORM_PATH[...]` keyed by `device.sdk`/`simulator.sdk`.
  - Assigns runtime indirection: `QMAKE_MAC_SDK_PATH = "$(QMAKE_MAC_SDK_PATH)"` and platform analog.
- **Dependencies:** `sdk` feature, `xcodeSDKInfo(...)`, Xcode setting injection (`QMAKE_MAC_XCODE_SETTINGS`).
- **Integration role:** Ensures Xcode project knows per-SDK resolution paths while preserving dynamic selection.
- **Risks:** Reliance on exact Xcode variable expansion syntax; incorrect key patterns could miss SDK matches.
- **Study notes:** Check how wildcard keying (`sdk=$${device.sdk}*`) resolves across SDK version bumps.

### `sources/desktop/qtbase/mkspecs/features/uikit/testcase.prf`
- **Purpose:** Adapts testcase behavior for xcodebuild wrapper projects (which use `TEMPLATE=aux`).
- **Important symbols/config:**
  - Adds `CONFIG += have_target` in `xcodebuild`.
  - `load(testcase)`.
  - Overrides check target wiring: clears `check.depends`, `check.commands`, re-adds via `QMAKE_EXTRA_TARGETS`.
- **Dependencies:** `testcase` feature, wrapper makefile logic.
- **Integration role:** Prevents default testcase check logic from conflicting with custom xcodebuild test execution.
- **Risks:** If custom `check` target is incomplete elsewhere, tests may silently not run.
- **Study notes:** Validate interaction with `xcodebuild.mk` `check-%` targets.

### `sources/desktop/qtbase/mkspecs/features/uikit/testcase_targets.prf`
- **Purpose:** Skips standard testcase target loading when using xcodebuild wrapper mode.
- **Important symbols/config:**
  - `!xcodebuild: load(testcase_targets)`.
- **Dependencies:** `testcase_targets` feature.
- **Integration role:** Prevents duplicate/incorrect test targets in wrapper-generated makefiles.
- **Risks:** Wrapper path fully depends on alternate test target definitions being present (`xcodebuild.mk`).
- **Study notes:** Confirm no missing aliases for developer-expected test commands.

### `sources/desktop/qtbase/mkspecs/features/uikit/watchos_coretext.prf`
- **Purpose:** Workaround for missing `CoreText` headers in watchOS Simulator SDK by adding device framework search path for simulator arch builds.
- **Important symbols/config:**
  - Detects missing `CoreText.h` under simulator SDK frameworks.
  - Adds per-arch `-Xarch_<arch> -F<simulator_frameworks> -F<device_frameworks>` to `QMAKE_CXXFLAGS`.
  - Scope: `watchos:simulator`.
- **Dependencies:** `xcodeSDKInfo`, `QMAKE_APPLE_SIMULATOR_ARCHS`, filesystem check `exists(...)`.
- **Integration role:** Keeps watchOS simulator C++ builds functional despite SDK header packaging inconsistency.
- **Risks:** Could mask SDK/toolchain issues; framework path injection may influence framework resolution precedence.
- **Study notes:** Verify whether modern SDKs still require this workaround; consider conditional retirement if obsolete.

### `sources/desktop/qtbase/mkspecs/features/uikit/xcodebuild.mk`
- **Purpose:** Wrapper Makefile driving `xcodebuild` actions (`build`, `clean`, `install`, `check`) across configs and device/simulator targets.
- **Important symbols/config:**
  - `.NOTPARALLEL`, default goal `first`.
  - Pattern targets for action/config/sdk dimensions.
  - Dynamic device enumeration for checks via generated `/tmp/device_destinations.mk`.
  - Destination logic with `DESTINATION_ID` override and generic destinations.
  - Xcode version gates for `-quiet` and `-allowProvisioningUpdates`.
  - Special `check-%` target using `.SECONDEXPANSION` and per-device invocations.
- **Dependencies:** GNU make features, `device_destinations.sh`, environment exports (`TARGET`, SDK vars, destination filters), `xcodebuild`.
- **Integration role:** Operational core of qmake “xcodebuild wrapper” strategy; bridges qmake-generated metadata to concrete Xcode CLI actions.
- **Risks:** Heavy string/shell parsing, temp include in `/tmp`, and Xcode CLI behavior drift can break test destination discovery or flags.
- **Study notes:** High-value file for debugging CI/device-test failures; trace `MAKECMDGOALS`, `DEVICES`, and generated destination variables first.

### `sources/desktop/qtbase/mkspecs/features/uikit/xcodebuild.prf`
- **Purpose:** Implements qmake-side wrapper mode that generates an Xcode project in a child qmake pass, then exposes make targets backed by `xcodebuild.mk`.
- **Important symbols/config:**
  - Forces `TEMPLATE = aux` and clears normal compile/install source lists.
  - Rebuilds qmake arg list excluding existing `-spec` then runs child: `-spec macx-xcode`.
  - Exports variables (`DEVICE_SDK`, `SIMULATOR_SDK`, `DEVICE_FILTER`, generic destinations) via `QMAKE_EXTRA_VARIABLES`.
  - Includes wrapper makefile: `QMAKE_EXTRA_INCLUDES += .../xcodebuild.mk`.
  - Custom `distclean` removes `.xcodeproj` and build subtargets.
  - Clears `BUILDS` after manual setup.
- **Dependencies:** qmake runtime (`QMAKE_QMAKE`, `QMAKE_ARGS`, `QMAKE_EXTRA_*` hooks), platform scopes (`ios`, `tvos`, `watchos`), wrapper makefile.
- **Integration role:** Entry point of the two-step generation architecture described in comments (top-level Makefile + child Xcode project).
- **Risks:** Child qmake invocation failure handling is minimal (`system(...)` call not explicitly checked here); argument filtering around `-spec` must stay correct.
- **Study notes:** This file plus `xcodebuild.mk` defines the full wrapper contract; inspect both when adding new targets or exported vars.

