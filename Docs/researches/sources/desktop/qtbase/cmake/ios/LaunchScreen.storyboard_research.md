# Research: sources/desktop/qtbase/cmake/ios/LaunchScreen.storyboard

Source group: `group-013356-f4e8f9b69fa7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/cmake/ios/Info.plist.app.in`

- **Purpose**: CMake template for generating an iOS app `Info.plist` in Qt’s default iOS packaging flow.
- **Important symbols/configuration**:
  - CMake-substituted bundle metadata: `${MACOSX_BUNDLE_BUNDLE_NAME}`, `${MACOSX_BUNDLE_GUI_IDENTIFIER}`, `${MACOSX_BUNDLE_EXECUTABLE_NAME}`, version fields, icon file.
  - `${QT_INTERNAL_DOLLAR_VAR}{PRODUCT_NAME}` is used to preserve an Xcode-style variable reference in output.
  - `LSRequiresIPhoneOS=true` marks as iOS app.
  - `UILaunchStoryboardName` is injected via `@qt_ios_launch_screen_plist_entry@`.
  - Full orientation set is enabled under `UISupportedInterfaceOrientations`.
  - Localization setup: `CFBundleDevelopmentRegion=$(DEVELOPMENT_LANGUAGE)` and mixed localizations allowed.
- **Dependencies**:
  - Qt/CMake iOS generation logic that replaces placeholders.
  - Xcode/iOS bundle rules for recognized plist keys.
  - Launch screen storyboard naming must match packaged resource.
- **Integration role**: Central metadata contract between Qt build output and iOS runtime/App Store tooling; ties app identity, executable mapping, launch screen, and UI orientation behavior together.
- **Risks**:
  - Missing/empty substituted values can cause signing, launch, or App Store validation failures.
  - Orientation defaults may conflict with app UX requirements if not overridden.
  - Launch storyboard token mismatch can lead to launch-screen warnings or fallback behavior.
- **Study notes**:
  - Verify where `@qt_ios_launch_screen_plist_entry@` is set in Qt CMake modules.
  - Compare with platform-specific overrides to see how projects customize generated plist content.

### `sources/desktop/qtbase/cmake/ios/LaunchScreen.storyboard`

- **Purpose**: Minimal default iOS launch screen storyboard shipped by Qt CMake support.
- **Important symbols/configuration**:
  - `launchScreen="YES"` with a single root `viewController`.
  - Root view uses `systemBackgroundColor`; no logo/text/image constraints.
  - Safe area support is enabled; autolayout enabled.
  - Declares Interface Builder plugin/tool versions for Xcode compatibility metadata.
- **Dependencies**:
  - Referenced from `UILaunchStoryboardName` in generated `Info.plist`.
  - Interpreted by UIKit at app launch before Qt UI initialization.
- **Integration role**: Provides a neutral launch visual that satisfies iOS launch-screen requirement without app-specific branding.
- **Risks**:
  - Very generic screen may not match product branding expectations.
  - Old tool metadata can produce benign Xcode migration prompts in newer Xcode versions.
  - If file is excluded/misnamed in bundle, launch configuration breaks.
- **Study notes**:
  - Confirm actual bundled storyboard filename and plist value alignment.
  - Check whether Qt offers a CMake option/path to replace this with project-specific launch assets.

### `sources/desktop/qtbase/cmake/ios/PrivacyInfo.xcprivacy`

- **Purpose**: Default Apple privacy manifest declaring no tracking, no collected data types, no tracking domains, and no accessed required-reason APIs.
- **Important symbols/configuration**:
  - `NSPrivacyTracking=false`
  - Empty arrays for `NSPrivacyCollectedDataTypes`, `NSPrivacyTrackingDomains`, `NSPrivacyAccessedAPITypes`.
- **Dependencies**:
  - Apple’s privacy manifest processing during build submission/runtime checks.
  - Must remain consistent with actual app/SDK behavior and linked frameworks.
- **Integration role**: Baseline compliance artifact included in iOS app packaging via Qt defaults; serves as initial declaration that projects are expected to extend if needed.
- **Risks**:
  - If app or included libraries use tracked data or required-reason APIs, this empty manifest becomes inaccurate and can trigger App Store compliance issues.
  - Teams may assume defaults are sufficient and miss per-feature/privacy updates.
- **Study notes**:
  - Audit iOS binary/framework usage against Apple required-reason API list before release.
  - Track where Qt build scripts include/merge this manifest and how projects override it.

