# Research: sources/desktop/qtbase/cmake/macos/test.entitlements.plist

Source group: `group-013357-7b7d05d91373`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/cmake/macos/Info.plist.app.in`

**Purpose**
- Template macOS app `Info.plist` used by CMake/Qt build logic to generate bundle metadata for GUI app targets.

**Important symbols / configuration**
- CMake-substituted variables:
  - `${MACOSX_BUNDLE_BUNDLE_NAME}`, `${MACOSX_BUNDLE_GUI_IDENTIFIER}`, `${MACOSX_BUNDLE_EXECUTABLE_NAME}`
  - `${MACOSX_BUNDLE_BUNDLE_VERSION}`, `${MACOSX_BUNDLE_SHORT_VERSION_STRING}`
  - `${CMAKE_OSX_DEPLOYMENT_TARGET}`
  - `${MACOSX_BUNDLE_COPYRIGHT}`, `${MACOSX_BUNDLE_ICON_FILE}`
- Fixed keys:
  - `CFBundlePackageType=APPL`, `NSPrincipalClass=NSApplication`
  - `CFBundleAllowMixedLocalizations=true`
  - `NSSupportsAutomaticGraphicsSwitching=true`

**Dependencies**
- CMake `MACOSX_BUNDLE*` target properties and `CMAKE_OSX_DEPLOYMENT_TARGET`.
- macOS bundle conventions and LaunchServices/AppKit key semantics.

**Integration role**
- Produced plist is embedded in `.app` bundle and consumed by macOS for launch, identity, versioning, icon, localization, and minimum OS gating.

**Risks**
- Missing/empty substituted variables can cause invalid bundle metadata or launch/signing/distribution issues.
- Incorrect `LSMinimumSystemVersion` can block installs or allow unsupported runtime.
- Identifier/version mismatches can break update/notarization/store workflows.

**Study notes**
- This is a generic template, not app-specific policy.
- Version keys split marketing (`CFBundleShortVersionString`) vs build (`CFBundleVersion`) should remain intentional.

---

## `sources/desktop/qtbase/cmake/macos/PrivacyInfo.xcprivacy`

**Purpose**
- Baseline Apple privacy manifest declaring no tracking and no collected data types/domains.

**Important symbols / configuration**
- `NSPrivacyTracking = false`
- `NSPrivacyCollectedDataTypes = []`
- `NSPrivacyTrackingDomains = []`

**Dependencies**
- Apple privacy manifest support (`.xcprivacy`) in modern Xcode/macOS/iOS tooling.
- Packaging/signing pipeline that includes this manifest in final app bundle.

**Integration role**
- Supplies compliance metadata for platform review/tooling when app is built from this Qt/CMake path.

**Risks**
- If app/plugins actually collect data or track, this manifest becomes inaccurate (compliance/review risk).
- Empty arrays are safe only if higher layers truly have no relevant behavior.

**Study notes**
- Appears to be a conservative default template.
- Should be overridden/augmented by downstream app owners as features change.

---

## `sources/desktop/qtbase/cmake/macos/test.entitlements.plist`

**Purpose**
- Test/development entitlements plist enabling debugger attachment to a signed binary.

**Important symbols / configuration**
- `com.apple.security.get-task-allow = true`

**Dependencies**
- Apple code-signing + entitlement injection during test/dev signing.
- Typically tied to debug/test build steps rather than release packaging.

**Integration role**
- Allows `task_for_pid`/debug tooling to work with signed test artifacts in macOS CI/dev environments.

**Risks**
- Shipping with this entitlement in production is a security/release-policy problem.
- Must be strictly scoped to test/debug targets and excluded from release notarization paths.

**Study notes**
- Minimal plist with a single high-impact entitlement.
- Good candidate for explicit build-type gating checks in CI.

