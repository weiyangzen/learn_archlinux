# Research: sources/desktop/qtbase/src/gui/platform/ios/qiosnativeinterface.cpp

Source group: `group-014384-8366380594ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/platform/ios/PrivacyInfo.xcprivacy`

**Purpose**
Declares QtGui iOS platform privacy manifest metadata (Apple `PrivacyInfo.xcprivacy` plist format) for the shipped binary.

**Important symbols / configuration**
- `NSPrivacyTracking = false`: states no cross-app/site tracking.
- `NSPrivacyCollectedDataTypes = []`: declares no collected data types.
- `NSPrivacyTrackingDomains = []`: declares no tracking domains.
- `NSPrivacyAccessedAPITypes` includes one entry:
  - `NSPrivacyAccessedAPIType = NSPrivacyAccessedAPICategorySystemBootTime`
  - reason code `35F9.1` with comment `<!-- QUIView event handling -->`.

**Dependencies**
- Apple privacy manifest schema/keys and accepted reason-code taxonomy.
- iOS app packaging pipeline that embeds this plist into final app artifacts.

**Integration role**
Serves as compliance metadata for Qt’s iOS GUI platform layer, aligning runtime API usage claims with App Store privacy checks.

**Risks**
- Reason code drift: if Apple changes allowed reasons/categories, submissions can fail.
- Runtime/manifest mismatch: if Qt accesses additional restricted APIs without declaration, compliance risk.
- Empty collected-data arrays assume no data collection in this layer; upstream app behavior must still declare its own data use.

**Study notes**
- Verify `35F9.1` remains valid for current SDK/App Store policy.
- Cross-check any iOS event-timing/uptime code paths against declared `SystemBootTime` usage.

---

### `sources/desktop/qtbase/src/gui/platform/ios/qiosnativeinterface.cpp`

**Purpose**
Registers the VisionOS-specific native interface type for `QGuiApplication` within QtGui’s native interface system.

**Important symbols / configuration**
- `#if defined(Q_OS_VISIONOS)`: compile-time gate; code exists only for VisionOS builds.
- `using namespace QNativeInterface::Private;`
- `QT_DEFINE_NATIVE_INTERFACE(QVisionOSApplication);`: macro-based interface registration/definition hook.
- Includes private GUI application header: `<QtGui/private/qguiapplication_p.h>`.

**Dependencies**
- Qt native-interface macro infrastructure.
- `QNativeInterface::QVisionOSApplication` declaration (elsewhere).
- VisionOS build target macro (`Q_OS_VISIONOS`).

**Integration role**
Connects platform integration/native-interface lookup machinery so platform code can expose VisionOS-specific application hooks through Qt’s native interface API.

**Risks**
- Internal/preliminary API (`\internal`, `\preliminary`): higher change risk across Qt versions.
- Guarded compilation can hide breakage until VisionOS CI/builds run.
- Private header dependency increases maintenance sensitivity.

**Study notes**
- Inspect corresponding header/declaration for actual methods exposed by `QVisionOSApplication`.
- Trace where `QPlatformIntegration` retrieves this interface to understand real call sites and lifecycle.

