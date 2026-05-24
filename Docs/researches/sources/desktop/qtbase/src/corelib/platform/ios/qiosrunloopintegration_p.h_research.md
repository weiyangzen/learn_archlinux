# Research: sources/desktop/qtbase/src/corelib/platform/ios/qiosrunloopintegration_p.h

Source group: `group-014231-42fed43259f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/platform/ios/PrivacyInfo.xcprivacy`

### Purpose
Apple privacy manifest (`.xcprivacy`) for Qt Core on iOS, declaring tracking/data collection posture and required-reason API usage categories to satisfy App Store privacy compliance checks.

### Important Symbols / Configuration
- `NSPrivacyTracking = false`: declares no cross-app/site tracking.
- `NSPrivacyCollectedDataTypes = []`: declares no collected data types in this component.
- `NSPrivacyTrackingDomains = []`: no tracking domains listed.
- `NSPrivacyAccessedAPITypes` contains two required-reason API declarations:
  - `NSPrivacyAccessedAPICategoryFileTimestamp` with reason code `0A2A.1` (comment: `QFileInfo`).
  - `NSPrivacyAccessedAPICategoryDiskSpace` with reason code `85F4.1` (comment: `QStorageInfo`).

### Dependencies
- Apple Property List format (`plist` DTD).
- Apple privacy manifest schema keys/reason-code taxonomy.
- Qt classes referenced in comments (`QFileInfo`, `QStorageInfo`) that motivate required-reason declarations.

### Integration Role
- Build/package-time metadata included in iOS artifacts for this module.
- Acts as compliance documentation bridging Qt API behavior to Apple’s privacy-required API categories.

### Risks
- Reason codes can become outdated if Apple revises allowed reasons/categories.
- Manifest may drift from real runtime behavior if new sensitive APIs are introduced without updates.
- Empty collected-data arrays are valid only if this module truly does not collect/report those data types.

### Study Notes
- Track Apple’s “required reason APIs” updates against this file during Qt upgrades.
- Verify code paths using filesystem metadata and disk-space APIs remain aligned with declared reasons.
- Treat this as policy/config, not runtime logic: failures surface at App Store validation/review time.

---

## FILE: `sources/desktop/qtbase/src/corelib/platform/ios/qiosrunloopintegration_p.h`

### Purpose
Private iOS/Qt integration header declaring a `UIApplication` category used to coordinate Qt event-dispatch/run-loop behavior with the native iOS application lifecycle.

### Important Symbols / Configuration
Category: `UIApplication (QtRunLoopIntegration)` with class methods:
- `+qt_rootLevelRunLoopIntegration`
- `+qt_eventDispatcherEnteredProcessEvents`
- `+qt_eventDispatcherInterruptEventLoopExec`
- `+qt_applicationAboutToTerminate`
- `+qt_applicationWillTerminateExitCode`

Other notable metadata:
- Marked **not part of public Qt API** (“may change or be removed” warning).
- Includes `#import <UIKit/UIApplication.h>`.
- Guard macro: `QIOSRUNLOOPINTEGRATION_P_H`.

### Dependencies
- Objective-C runtime category mechanism.
- UIKit (`UIApplication`).
- Qt iOS event dispatcher/termination handling implementation (not shown here) expected to provide behavior behind these selectors.

### Integration Role
- Provides a private interface between Qt Core event-loop internals and iOS app run-loop/lifecycle state.
- Likely used by Qt’s iOS platform layer to query dispatcher state and trigger loop interruption/termination flow.

### Risks
- Private header instability across Qt versions can break out-of-tree users that include it directly.
- Category method naming collisions are possible in Obj-C if not carefully namespaced (prefix helps but not absolute).
- Lifecycle/termination signaling is sensitive; misuse could cause stuck loops, premature exits, or inconsistent exit codes.

### Study Notes
- Locate matching `.mm/.m` implementation to confirm exact semantics and threading assumptions.
- Trace callers in Qt event dispatcher code to map when each state probe/interruption method is invoked.
- Treat as internal-only; avoid external dependencies on this header in application code.

