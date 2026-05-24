# Research: sources/desktop/qtbase/src/widgets/platform/ios/PrivacyInfo.xcprivacy

Source group: `group-014848-de03c00280b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/widgets/platform/ios/PrivacyInfo.xcprivacy`

**Purpose**
- iOS privacy manifest (`PrivacyInfo.xcprivacy`) for Qt Widgets iOS platform code.
- Declares app/library privacy behavior for Apple’s required privacy reporting, especially “required reason APIs.”

**Important symbols / configuration**
- `NSPrivacyTracking = false`: declares no cross-app/site tracking.
- `NSPrivacyCollectedDataTypes = []`: declares no collected data types in this component.
- `NSPrivacyTrackingDomains = []`: no tracking domains listed.
- `NSPrivacyAccessedAPITypes` contains one entry:
  - `NSPrivacyAccessedAPIType = NSPrivacyAccessedAPICategoryFileTimestamp`
  - `NSPrivacyAccessedAPITypeReasons = ["DDA9.1", "C617.1", "3B52.1"]`
  - Inline comments map these reasons to `QFileDialog` usage.

**Dependencies**
- Apple Privacy Manifest schema keys and reason-code taxonomy (Xcode / App Store Connect validation).
- Qt iOS widgets path; comments indicate linkage to `QFileDialog` behavior touching file timestamp APIs.

**Integration role**
- Acts as compliance metadata bundled with the iOS-targeted Qt Widgets component.
- Supports App Store submission checks by pre-declaring sensitive API category access and reasons.
- Complements code-level behavior without changing runtime logic.

**Risks**
- Reason codes may become outdated if Apple changes accepted mappings.
- Manifest can drift from actual API usage (under-declaration risks rejection; over-declaration risks audit questions).
- Empty `NSPrivacyCollectedDataTypes` assumes this module itself does not collect/report data; upstream app behavior is out of scope here.

**Study notes**
- Verify where this manifest is packaged in Qt iOS builds and whether consumer apps must merge/override.
- Cross-check `QFileDialog` iOS implementation to confirm all file-timestamp accesses are covered by declared reasons.
- Track Apple privacy manifest updates and revalidate these specific reason codes periodically.

