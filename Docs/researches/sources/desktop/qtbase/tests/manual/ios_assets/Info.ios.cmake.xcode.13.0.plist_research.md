# Research: sources/desktop/qtbase/tests/manual/ios_assets/Info.ios.cmake.xcode.13.0.plist

Source group: `group-017203-80d60a247ac2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/CMakeLists.txt`
- **Purpose:** CMake build recipe for a manual Qt test app (`tst_manual_ios_assets`) that validates iOS/macOS bundle assets (text files, icons, asset-catalog images, launch screen).
- **Important symbols/configuration:** `qt_add_executable`, `MACOSX_BUNDLE`, `MACOSX_BUNDLE_INFO_PLIST`, `MACOSX_PACKAGE_LOCATION`, `XCODE_ATTRIBUTE_ASSETCATALOG_COMPILER_APPICON_NAME=AppIcon`, `QT_IOS_LAUNCH_SCREEN`, conditional `XCODE_VERSION` split at `< 14`.
- **Dependencies:** Qt6 `Core`, `Gui`, `Test`; ObjC++ (`enable_language(OBJCXX)`) and `utils.mm` on iOS; Xcode asset catalog toolchain.
- **Integration role:** CMake counterpart to `ios_assets.pro`; wires platform-specific plist/xcassets behavior to reproduce/test packaging differences across Xcode generations.
- **Risks:** `file(GLOB_RECURSE "*.txt")` can pull unintended text files; hardcoded Xcode version branching (`13.x` vs `14.3`) may age; app-icon compiler attr can fail if asset catalog lacks `AppIcon`.
- **Study notes:** Key behavior under test is bundle path/layout differences (iOS shallow bundle vs macOS `Contents/Resources`) and whether Qt+CMake preserves Apple packaging expectations.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/CustomLaunchScreen.storyboard`
- **Purpose:** Custom iOS launch storyboard bundled into the app and referenced by plist.
- **Important symbols/configuration:** `launchScreen="YES"`, initial view controller, safe-area layout guide, centered title label text `"Pretty launch screen"`.
- **Dependencies:** Interface Builder/Xcode storyboard format, UIKit launch-screen loading.
- **Integration role:** Target of `QT_IOS_LAUNCH_SCREEN` and `UILaunchStoryboardName=CustomLaunchScreen`.
- **Risks:** Tool/version metadata is old (`toolsVersion="13142"`); launch-screen restrictions (static UI only) mean future edits must avoid runtime/dynamic content assumptions.
- **Study notes:** This file tests that custom storyboard packaging and plist linkage are honored when Qt does not auto-generate plist content.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/Info.ios.cmake.xcode.13.0.plist`
- **Purpose:** Custom CMake/iOS plist template for Xcode 13-era icon handling.
- **Important symbols/configuration:** Standard bundle keys; `UILaunchStoryboardName=CustomLaunchScreen`; explicit `CFBundleIcons` and `CFBundleIcons~ipad` entries with concrete PNG names.
- **Dependencies:** Xcode build variable substitution (`$(...)`), matching icon files generated/copied from asset catalog.
- **Integration role:** Selected in CMake when `XCODE_VERSION < 14`; ensures legacy icon declaration path is covered.
- **Risks:** Hardcoded icon filenames can drift from generated outputs; stale icon metadata can cause App Store/runtime validation issues.
- **Study notes:** Contrast with 14.3 plist shows migration from explicit icon lists to newer asset-catalog-driven behavior.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/Info.ios.cmake.xcode.14.3.plist`
- **Purpose:** Custom CMake/iOS plist template for Xcode 14+ flow.
- **Important symbols/configuration:** Keeps core bundle keys, orientations, and `UILaunchStoryboardName`; removes explicit `CFBundleIcons` blocks.
- **Dependencies:** Xcode 14+ asset catalog processing/generation for icon artifacts.
- **Integration role:** Selected in CMake for newer Xcode to validate modern icon pipeline.
- **Risks:** Reliance on toolchain defaults; if Xcode behavior changes again, icons may disappear without plist fallback.
- **Study notes:** This file embodies the “lean plist + asset catalog authority” strategy.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/Info.ios.qmake.xcode.13.0.plist`
- **Purpose:** qmake equivalent of legacy plist path for Xcode 13.
- **Important symbols/configuration:** qmake variable placeholders (`${...}`), `MinimumOSVersion`, `UILaunchStoryboardName`, explicit `CFBundleIcons`/iPad icon lists.
- **Dependencies:** qmake plist substitution and Xcode icon file availability.
- **Integration role:** Used by `ios_assets.pro` when `QMAKE_XCODE_VERSION < 14`.
- **Risks:** Same filename coupling risk as CMake variant; dual build-system maintenance can diverge.
- **Study notes:** Useful for comparing CMake vs qmake key naming/substitution differences while preserving same runtime intent.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/Info.ios.qmake.xcode.14.3.plist`
- **Purpose:** qmake plist for Xcode 14+.
- **Important symbols/configuration:** Core bundle fields and launch storyboard key; no explicit icon dictionaries.
- **Dependencies:** qmake substitution plus modern Xcode asset-catalog icon handling.
- **Integration role:** Selected by qmake branch for newer Xcode, mirroring CMake strategy.
- **Risks:** Silent regressions if asset catalog setup changes and plist no longer provides backup icon declarations.
- **Study notes:** Keeps parity with CMake 14.3 plist, helping compare behavior across build systems.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/foo.txt`
- **Purpose:** Minimal bundled resource fixture.
- **Important symbols/configuration:** Content `"hello"`; expected bundle location under `textFiles/foo.txt`.
- **Dependencies:** Resource inclusion rules in CMake/qmake (`MACOSX_PACKAGE_LOCATION` / `QMAKE_BUNDLE_DATA`).
- **Integration role:** Verified by `main.cpp` via `QStandardPaths::locate`.
- **Risks:** If removed/renamed, text-file test fails immediately.
- **Study notes:** Acts as canary for bundle resource path correctness across iOS/macOS.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/ios_assets.pro`
- **Purpose:** qmake build recipe equivalent to CMake test setup.
- **Important symbols/configuration:** `CONFIG += app_bundle`; conditional `QMAKE_INFO_PLIST`; `QMAKE_BUNDLE_DATA` for `*.txt`; platform-specific `textFiles.path`; conditional `QMAKE_ASSET_CATALOGS`; `QMAKE_IOS_LAUNCH_SCREEN`; `SOURCES += utils.mm`; `LIBS += -framework UIKit`.
- **Dependencies:** qmake, Xcode version detection (`versionAtLeast(QMAKE_XCODE_VERSION, 14.0)`), UIKit for ObjC++ helper.
- **Integration role:** Ensures same manual asset test can run in qmake-based Qt workflows.
- **Risks:** Comment notes code-signing errors if iOS path includes `Resources` prefix; fragile behavior tied to Apple bundle conventions and qmake packaging internals.
- **Study notes:** Good reference for historical qmake iOS packaging quirks and parity checks against CMake implementation.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/main.cpp`
- **Purpose:** QtTest test executable validating packaged assets at runtime.
- **Important symbols/configuration:** `AssetsIos` test object with slots `bundledTextFiles`, `bundledAppIcons`, `bundledImageInAssetCatalog`; uses `QStandardPaths::locate`; optional `DEBUG_APP_DATA_LOCATION` diagnostics; `QTEST_MAIN`.
- **Dependencies:** QtCore (`QStandardPaths`, `QDir`), QtTest; external symbol `imageExistsInAssetCatalog(QString)` from `utils.mm`.
- **Integration role:** Runtime assertion layer that proves build scripts/plists/asset catalogs produced accessible app assets.
- **Risks:** App-icon filename assertion (`AppIcon40x40@2x.png`) is toolchain-convention-sensitive; passing logic depends on platform-specific search paths.
- **Study notes:** Embedded comments document expected `AppDataLocation` search-order behavior on iOS vs macOS, which is central to interpreting failures.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/utils.mm`
- **Purpose:** ObjC++ bridge helper to check asset-catalog image availability by name.
- **Important symbols/configuration:** `imageExistsInAssetCatalog(QString)`; on iOS uses `[UIImage imageNamed:]`; non-iOS returns `true`.
- **Dependencies:** UIKit (`UIImage`) under `Q_OS_IOS`; Qt `QString` with `toNSString()` bridge.
- **Integration role:** Supports `main.cpp` image-catalog test that cannot be validated by filesystem path.
- **Risks:** Non-iOS unconditional `true` can mask issues when tests are run off-device/simulator; relies on Qt NSString bridging API availability.
- **Study notes:** Demonstrates correct access pattern for asset-catalog images (name lookup, not direct file path).

