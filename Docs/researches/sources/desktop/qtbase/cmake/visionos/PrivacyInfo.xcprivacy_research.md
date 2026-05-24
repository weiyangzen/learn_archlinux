# Research: sources/desktop/qtbase/cmake/visionos/PrivacyInfo.xcprivacy

Source group: `group-013364-d4f4e21fb0d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/cmake/visionos/Info.plist.app.in`

**Purpose**
- CMake template for generating a visionOS app `Info.plist` in Qt’s Apple-platform build flow.
- Defines required bundle metadata and platform/runtime declarations for `XROS` packaging.

**Important symbols / configuration**
- Uses CMake-substituted bundle variables:
  - `${MACOSX_BUNDLE_BUNDLE_NAME}`
  - `${MACOSX_BUNDLE_GUI_IDENTIFIER}`
  - `${MACOSX_BUNDLE_EXECUTABLE_NAME}`
  - `${MACOSX_BUNDLE_BUNDLE_VERSION}`
  - `${MACOSX_BUNDLE_SHORT_VERSION_STRING}`
  - `${MACOSX_BUNDLE_ICON_FILE}`
- `CFBundleDisplayName` uses `${QT_INTERNAL_DOLLAR_VAR}{PRODUCT_NAME}` to preserve a literal Xcode-style `${PRODUCT_NAME}` token.
- `CFBundleSupportedPlatforms` is explicitly `XROS`.
- Includes `UIApplicationSceneManifest` with multiple scenes enabled and empty `UISceneConfigurations`.

**Dependencies**
- Depends on Qt/CMake Apple bundle generation logic supplying all `MACOSX_BUNDLE_*` values.
- Depends on Apple bundle key conventions and visionOS platform identifier.

**Integration role**
- Acts as the app-level plist input in Qt’s visionOS CMake path, bridging Qt target metadata into Apple-required bundle metadata.

**Risks**
- Missing/empty substituted bundle variables can produce invalid or rejected app metadata.
- Scene manifest has no explicit scene configurations; if app/runtime expectations change, launch behavior could break.
- `XROS` platform declaration must stay aligned with Apple toolchain expectations.

**Study notes**
- Compare with Qt templates for iOS/macOS to understand shared vs visionOS-specific keys.
- Trace where `${QT_INTERNAL_DOLLAR_VAR}` is defined to confirm escaping behavior in final plist output.

---

### FILE: `sources/desktop/qtbase/cmake/visionos/PrivacyInfo.xcprivacy`

**Purpose**
- Static privacy manifest template for visionOS packaging, declaring a minimal/no-collection baseline.

**Important symbols / configuration**
- `NSPrivacyTracking = false`
- Empty arrays for:
  - `NSPrivacyCollectedDataTypes`
  - `NSPrivacyTrackingDomains`
  - `NSPrivacyAccessedAPITypes`

**Dependencies**
- Depends on Apple privacy manifest schema (`.xcprivacy`) and tooling validation during build/submission.

**Integration role**
- Provides default privacy declarations for Qt-built visionOS apps/framework artifacts in this CMake path.

**Risks**
- If app code or linked SDKs actually collect data, track, or use declared-required APIs, this manifest becomes inaccurate and can cause compliance/review issues.
- Empty `NSPrivacyAccessedAPITypes` may need updates as Apple expands required-reason API enforcement.

**Study notes**
- Verify whether this file is copied as-is or merged/augmented per target.
- Audit downstream app capabilities before relying on this default manifest in production.

