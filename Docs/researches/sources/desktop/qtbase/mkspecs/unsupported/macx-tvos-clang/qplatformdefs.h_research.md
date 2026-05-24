# Research: sources/desktop/qtbase/mkspecs/unsupported/macx-tvos-clang/qplatformdefs.h

Source group: `group-013848-a887b5587f84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/unsupported/macx-tvos-clang/Info.plist.app`

- **Purpose**: Template app `Info.plist` for Qt/qmake tvOS app bundles (`APPL`) under an unsupported mkspec.
- **Important symbols/config**:
  - Uses build-time substitutions: `${PRODUCT_NAME}`, `${EXECUTABLE_NAME}`, `${PRODUCT_BUNDLE_IDENTIFIER}`, `${QMAKE_SHORT_VERSION}`, `${QMAKE_FULL_VERSION}`, `${TVOS_DEPLOYMENT_TARGET}`.
  - `CFBundleSupportedPlatforms = AppleTVOS` and `LSRequiresIPhoneOS = true` mark UIKit-family Apple embedded platform behavior.
  - `CFBundleIcons/CFBundlePrimaryIcon = "App Icon - Small"` implies expected asset catalog naming.
- **Dependencies**:
  - qmake/Xcode variable expansion pipeline.
  - tvOS SDK/runtime rules for required plist keys.
- **Integration role**:
  - Injected into generated app bundle metadata during Qt build/package for tvOS target.
- **Risks**:
  - Placeholder mismatch or missing variables can produce invalid bundle metadata/signing failures.
  - Hardcoded icon name may not match project assets.
  - Being under `unsupported/` suggests limited maintenance/compatibility guarantees.
- **Study notes**:
  - Compare with iOS/watchOS plist templates to see which keys are tvOS-specific vs shared.
  - Trace where qmake sets `QMAKE_SHORT_VERSION`/`QMAKE_FULL_VERSION` and `TVOS_DEPLOYMENT_TARGET`.

---

### `sources/desktop/qtbase/mkspecs/unsupported/macx-tvos-clang/Info.plist.lib`

- **Purpose**: Template `Info.plist` for tvOS framework/library bundles (`FMWK`) built via qmake.
- **Important symbols/config**:
  - Key substitutions: `${EXECUTABLE_NAME}`, `${PRODUCT_BUNDLE_IDENTIFIER}`, `${QMAKE_SHORT_VERSION}`, `${QMAKE_FULL_VERSION}`, `${QMAKE_PKGINFO_TYPEINFO}`.
  - `CFBundlePackageType = FMWK` distinguishes framework packaging.
- **Dependencies**:
  - qmake-generated bundle settings and Apple bundle metadata validation.
- **Integration role**:
  - Provides minimal required metadata for framework products on tvOS toolchains.
- **Risks**:
  - Minimal plist omits optional metadata; fine for build but may limit diagnostics/distribution metadata.
  - Version/signature variable inconsistencies can impact packaging/signing workflows.
- **Study notes**:
  - Check how this template is selected (shared Qt mkspec logic for `lib_bundle`/framework targets).
  - Confirm whether tvOS framework distribution paths still rely on this in modern Qt branches.

---

### `sources/desktop/qtbase/mkspecs/unsupported/macx-tvos-clang/qmake.conf`

- **Purpose**: Primary mkspec config for `macx-tvos-clang`; defines target families/architectures and imports common Apple/clang config stacks.
- **Important symbols/config**:
  - `QMAKE_TVOS_DEPLOYMENT_TARGET = 13.0` default minimum tvOS level.
  - `QMAKE_APPLE_TARGETED_DEVICE_FAMILY = 3` (Apple TV family).
  - `QMAKE_APPLE_DEVICE_ARCHS = arm64`, `QMAKE_APPLE_SIMULATOR_ARCHS = x86_64`.
  - Includes:
    - `../common/tvos.conf`
    - `../common/gcc-base-mac.conf`
    - `../common/clang.conf`
    - `../common/clang-mac.conf`
    - `../common/uikit/clang.conf`
    - `../common/uikit/qmake.conf`
  - `load(qt_config)` pulls Qt feature/config state.
- **Dependencies**:
  - Shared mkspec include hierarchy and Qt’s qmake feature system.
  - Apple SDK/toolchain availability for declared archs.
- **Integration role**:
  - Central composition point turning generic Apple/clang rules into a tvOS-targeting spec.
- **Risks**:
  - Simulator arch fixed to `x86_64` may be stale for Apple Silicon simulators (`arm64`), causing friction on modern hosts.
  - Default deployment target `13.0` may conflict with project/platform support requirements.
  - Unsupported directory indicates potential lag vs current Apple toolchain changes.
- **Study notes**:
  - Inspect `common/tvos.conf` for linker flags, SDK pathing, and bundle rules.
  - Verify whether newer Qt versions added `arm64` simulator support in related mkspecs.

---

### `sources/desktop/qtbase/mkspecs/unsupported/macx-tvos-clang/qplatformdefs.h`

- **Purpose**: Platform defs shim for this mkspec; reuses common mac platform definitions.
- **Important symbols/config**:
  - Single include: `../common/mac/qplatformdefs.h`.
- **Dependencies**:
  - Qt common mac platform abstraction headers for POSIX/macros/types.
- **Integration role**:
  - Avoids duplicating platform low-level definitions; keeps tvOS spec aligned with mac common baseline where compatible.
- **Risks**:
  - tvOS-specific divergences from mac behavior may be underrepresented if common header assumptions drift.
- **Study notes**:
  - Review `common/mac/qplatformdefs.h` for APIs/macros potentially restricted on tvOS and how Qt gates them elsewhere.

