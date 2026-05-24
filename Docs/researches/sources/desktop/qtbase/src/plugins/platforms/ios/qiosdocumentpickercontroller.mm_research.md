# Research: sources/desktop/qtbase/src/plugins/platforms/ios/qiosdocumentpickercontroller.mm

Source group: `group-014579-88f03631713a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/ios/CMakeLists.txt`
- **Purpose:** Defines build graph for the iOS QPA platform plugin (`QIOSIntegrationPlugin`), plus visionOS Swift companion target.
- **Important symbols/config:** `qt_internal_add_plugin(... OUTPUT_NAME qios ...)`, conditional `VISIONOS/TVOS`, feature gates (`QT_FEATURE_opengl`, `QT_FEATURE_clipboard`), `qt_disable_apple_app_extension_api_only`.
- **Dependencies:** Apple frameworks (UIKit, Foundation, Metal, QuartzCore, CoreGraphics, AudioToolbox, optionally UniformTypeIdentifiers/Photos) + `Qt::CorePrivate`, `Qt::GuiPrivate`, optional `Qt::OpenGLPrivate`.
- **Integration role / risks / study notes:** Central composition point for all iOS platform sources; conditional source inclusion is the main portability axis. Watch matrix interactions (`TVOS`, `VISIONOS`, feature flags) and `NO_PCH_SOURCES` legacy `QT_NO_FOREACH` exceptions.

### `sources/desktop/qtbase/src/plugins/platforms/ios/SwiftIntegration.cmake`
- **Purpose:** Builds visionOS Swift static lib and generates Swift→C++ bridging header for interop.
- **Important symbols/config:** `CMAKE_Swift_COMPILER_TARGET arm64-apple-xros[-simulator]`, `CMP0157`, `enable_language(Swift)`, hard gate `Swift >= 5.9`, `-cxx-interoperability-mode=default`.
- **Dependencies:** Qt include dirs from `Qt6::Core/Gui/CorePrivate/GuiPrivate`, Swift compiler frontend custom command emitting `qiosswiftintegration.h`.
- **Integration role / risks / study notes:** Enables visionOS SwiftUI/compositor path consumed by C++ plugin; header-generation command is brittle if include propagation or target triples drift.

### `sources/desktop/qtbase/src/plugins/platforms/ios/ios.json`
- **Purpose:** Plugin metadata key registration.
- **Important symbols/config:** `"Keys": ["ios"]`.
- **Dependencies:** Consumed by `Q_PLUGIN_METADATA` in `plugin.mm`.
- **Integration role / risks / study notes:** Minimal loader identity; ensure key alignment with platform selection logic.

### `sources/desktop/qtbase/src/plugins/platforms/ios/module.modulemap`
- **Purpose:** Declares Clang module `QIOSIntegrationPlugin` for selected headers.
- **Important symbols/config:** Exposes `qiosapplicationdelegate.h` and `qiosintegration.h`.
- **Dependencies:** Used by Swift import path (`import QIOSIntegrationPlugin`).
- **Integration role / risks / study notes:** Bridge surface for Swift interop; header list is intentionally narrow and must stay synchronized with interop needs.

### `sources/desktop/qtbase/src/plugins/platforms/ios/plugin.mm`
- **Purpose:** Qt plugin entrypoint that instantiates the platform integration.
- **Important symbols/config:** `QIOSIntegrationPlugin : QPlatformIntegrationPlugin`, `Q_PLUGIN_METADATA(... FILE "ios.json")`, `create(system, paramList)`.
- **Dependencies:** `qpa/qplatformintegrationplugin.h`, `qiosintegration.h`.
- **Integration role / risks / study notes:** Factory gate accepts `ios` and `tvos` strings; returns `nullptr` otherwise. Very small but critical load-time dispatch point.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosapplication.swift`
- **Purpose:** visionOS SwiftUI app wrapper and immersive-space compositor/event bridge into C++ `QIOSIntegration`.
- **Important symbols/config:** `QIOSSwiftApplication`, `ImmersiveSpace(id: "QIOSImmersiveSpace")`, `@_cdecl("runSwiftAppMain")`, `ImmersiveSpaceManager`.
- **Dependencies:** `SwiftUI`, `CompositorServices`, `RealityKit`, `QIOSIntegrationPlugin` module.
- **Integration role / risks / study notes:** Handles compositor config/render and encodes spatial events to JSON for C++; reflection fallback for pre-visionOS2 internal handles is fragile and should be tracked during SDK upgrades.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosapplicationdelegate.h`
- **Purpose:** Declares app delegate class for Qt-controlled iOS app lifecycle.
- **Important symbols/config:** `@interface QIOSApplicationDelegate : UIResponder <UIApplicationDelegate>`.
- **Dependencies:** UIKit + QtGui + `qiosviewcontroller.h`.
- **Integration role / risks / study notes:** Header-level contract only; implementation defines scene behavior and URL handling.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosapplicationdelegate.mm`
- **Purpose:** Implements UIApplication/UIScene delegates and scene/window lifecycle integration.
- **Important symbols/config:** `configurationForConnectingSceneSession`, `QIOSWindowSceneDelegate`, role-based handling (CarPlay, visionOS immersive role), URL/universal-link forwarding.
- **Dependencies:** `QIOSIntegration`, `QIOSServices`, `QUIWindow`, `QIOSViewController`, security-scoped URL utility.
- **Integration role / risks / study notes:** Creates Qt-backed window scenes and routes incoming URLs to Qt services. Role-string checks and scene-class assumptions are key maintenance risk areas.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosapplicationstate.h`
- **Purpose:** Declares app-state adapter between UIKit and Qt app state.
- **Important symbols/config:** `handleApplicationStateChanged`, `toQtApplicationState`, will/did change signals.
- **Dependencies:** QObject, `UIApplicationState`.
- **Integration role / risks / study notes:** Signal surface used by integration and GL safety logic.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosapplicationstate.mm`
- **Purpose:** Registers app/extension lifecycle notifications and updates Qt state.
- **Important symbols/config:** `Q_CONSTRUCTOR_FUNCTION(qRegisterApplicationStateNotifications)`, notification maps for app vs extension, direct fallback to `QGuiApplicationPrivate::applicationState`.
- **Dependencies:** NSNotificationCenter, Qt window system interface, `QIOSIntegration`.
- **Integration role / risks / study notes:** Ensures Qt state coherence before/after integration construction. Static-init ordering and notification mapping correctness are important.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosclipboard.h`
- **Purpose:** Declares iOS clipboard backend (`QPlatformClipboard`).
- **Important symbols/config:** `mimeData`, `setMimeData`, `supportsMode`, `ownsMode`, internal `QMap<QClipboard::Mode, QMimeData*>`.
- **Dependencies:** UIKit pasteboard path, Qt MIME abstractions.
- **Integration role / risks / study notes:** Clipboard-only mode; no selection/secondary modes on iOS.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosclipboard.mm`
- **Purpose:** Implements pasteboard sync and MIME↔UTI conversion.
- **Important symbols/config:** `QUIClipboard` observer object, `QIOSMimeData`, `QMacMimeRegistry` + `QUtiMimeConverter`.
- **Dependencies:** `UIPasteboard`, notifications, Qt MIME converters.
- **Integration role / risks / study notes:** Emits clipboard change events from pasteboard changeCount and lazily fetches data formats. Conversion coverage depends on converter registry; edge cases in rich/complex MIME payloads are a study point.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qioscolordialog.h`
- **Purpose:** Declares native color dialog helper for iOS.
- **Important symbols/config:** `QIOSColorDialog : QPlatformColorDialogHelper`, event loop + controller + current color state.
- **Dependencies:** Qt dialog helper API.
- **Integration role / risks / study notes:** Thin state holder; controller drives user interaction.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qioscolordialog.mm`
- **Purpose:** Implements `UIColorPickerViewController` bridge to Qt color dialog signals/state.
- **Important symbols/config:** delegate callbacks (`DidSelectColor`, `DidFinish`, `presentationControllerDidDismiss`), `supportsAlpha`, modal presentation behavior.
- **Dependencies:** UIKit color picker, `presentationWindow()` utility.
- **Integration role / risks / study notes:** Standard modal wrapper; limited by UIKit presentation constraints (cannot stack while another VC is presented).

### `sources/desktop/qtbase/src/plugins/platforms/ios/qioscontext.h`
- **Purpose:** Declares OpenGL ES platform context wrapper for iOS.
- **Important symbols/config:** `QIOSContext : QPlatformOpenGLContext`, `FramebufferObject` bookkeeping, shared-context handling.
- **Dependencies:** `QPlatformOpenGLContext`, EAGL/OpenGLES.
- **Integration role / risks / study notes:** Defines per-surface default FBO management and background-safety gates.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qioscontext.mm`
- **Purpose:** Implements EAGL context creation, default FBO lifecycle, swap/makeCurrent, and background-rendering safety.
- **Important symbols/config:** `verifyGraphicsHardwareAvailability()`, per-window FBO map in root shared context, renderbuffer resize checks, `glFinish` on suspend.
- **Dependencies:** OpenGLES/EAGL, `QIOSApplicationState`, `QIOSWindow`.
- **Integration role / risks / study notes:** Core GL path; relies on context-tree destruction assumptions and strict app-state sequencing, both worth regression-focused study.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosdocumentpickercontroller.h`
- **Purpose:** Declares document picker controller bridging to `QIOSFileDialog`.
- **Important symbols/config:** `UIDocumentPickerViewController` delegate conformance.
- **Dependencies:** UIKit + UniformTypeIdentifiers + file dialog helper.
- **Integration role / risks / study notes:** Interface shim used by native file picker path.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosdocumentpickercontroller.mm`
- **Purpose:** Implements open/save document picker setup and selected URL forwarding.
- **Important symbols/config:** name-filter→`UTType` conversion, `initForOpeningContentTypes` / `initForExportingURLs`, emits `filesSelected/accept/reject`.
- **Dependencies:** UIKit document picker, security-scoped URL conversion.
- **Integration role / risks / study notes:** Handles primary native file selection path; filter parsing and save-mode dummy-file workflow are key behavior points.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qioseventdispatcher.h`
- **Purpose:** Declares iOS-specific event dispatcher variants.
- **Important symbols/config:** `QIOSEventDispatcher`, `QIOSJumpingEventDispatcher`, `create()`, `processPostedEvents()`, runloop-exit hook.
- **Dependencies:** CF event dispatcher private Qt API.
- **Integration role / risks / study notes:** Controls Qt/system event interleaving and root-loop integration mode.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qioseventdispatcher.mm`
- **Purpose:** Implements dispatcher selection and runloop bridging into UIKit integration hooks.
- **Important symbols/config:** synchronous `QWindowSystemInterface` events, root-level processEvents jump path, termination re-exit handling.
- **Dependencies:** UIApplication categories (`qt_rootLevelRunLoopIntegration` etc.), Qt private runloop internals.
- **Integration role / risks / study notes:** Fundamental event loop glue; depends on non-public integration hooks and correct root-level detection.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosfiledialog.h`
- **Purpose:** Declares iOS file dialog helper choosing photo picker vs document picker.
- **Important symbols/config:** `showImagePickerDialog`, `showNativeDocumentPickerDialog`, selection state/event loop.
- **Dependencies:** QPlatformFileDialogHelper.
- **Integration role / risks / study notes:** Main native file dialog adapter API.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosfiledialog.mm`
- **Purpose:** Implements picker routing, optional photo plugin loading, and permission flow.
- **Important symbols/config:** assets-library scheme detection, optional plugin interface lookup, photo authorization async callback, dialog hide reset behavior.
- **Dependencies:** Photos framework, optional plugin loader, document picker controller.
- **Integration role / risks / study notes:** Combines multiple picker mechanisms; permissions and asynchronous parent/window lifetime are main fragility points.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosfontdialog.h`
- **Purpose:** Declares native font dialog helper.
- **Important symbols/config:** `QIOSFontDialog` with event loop/controller/current font state.
- **Dependencies:** Qt platform font dialog helper.
- **Integration role / risks / study notes:** Bridge contract; behavior lives in `.mm`.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosfontdialog.mm`
- **Purpose:** Implements `UIFontPickerViewController` integration and Qt signal mapping.
- **Important symbols/config:** monospaced filtering, descriptor<->QFont conversion, modal presentation/reject paths.
- **Dependencies:** UIKit font picker, Qt font database utilities.
- **Integration role / risks / study notes:** Native-font UX path; style inference from descriptor traits is heuristic and may not always map perfectly.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosglobal.h`
- **Purpose:** Shared iOS plugin globals/util declarations.
- **Important symbols/config:** logging categories, `isQtApplication`, `isRunningOnVisionOS`, orientation converters, `presentationWindow`, first-responder helpers.
- **Dependencies:** UIKit + Qt core/gui.
- **Integration role / risks / study notes:** Common utility surface used across most plugin modules.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosglobal.mm`
- **Purpose:** Implements logging categories and platform utility functions.
- **Important symbols/config:** scene/window resolution helpers, `rootViewForScreen`, `UIResponder(QtFirstResponder)` category, `FirstResponderCandidate`.
- **Dependencies:** UIApplication scene APIs, `QIOSEventDispatcher`.
- **Integration role / risks / study notes:** Foundational cross-cutting helper layer; fallback scene/window selection logic affects many dialog/menu/input paths.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosinputcontext.h`
- **Purpose:** Declares iOS input-context backend and keyboard/IME state structures.
- **Important symbols/config:** `KeyboardState`, `ImeState`, platform data keys (`inputView`, `inputAccessoryView`, etc.), focus/scroll/update APIs.
- **Dependencies:** UIKit + `QPlatformInputContext`.
- **Integration role / risks / study notes:** Central keyboard and text-input orchestration contract.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosinputcontext.mm`
- **Purpose:** Implements IME updates, responder management, keyboard notifications, hide-keyboard gesture, and cursor auto-scroll.
- **Important symbols/config:** `QIOSLocaleListener`, `QIOSKeyboardListener`, `ImeState::update`, `updateKeyboardState`, `scrollToCursor`, `reset/commit`.
- **Dependencies:** UIKit keyboard notifications, `QIOSTextResponder`, Qt IM query/event APIs.
- **Integration role / risks / study notes:** High-complexity behavior hub with many edge-case guards; gesture/animation/focus synchronization is primary regression risk area.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosintegration.h`
- **Purpose:** Declares main iOS platform integration class (`QPlatformIntegration` + native interface).
- **Important symbols/config:** factory overrides for windows/GL/input/services/theme, `applicationState` member, optional plugin loader, visionOS immersive APIs.
- **Dependencies:** Qt QPA interfaces; visionOS adds Swift bridging interfaces.
- **Integration role / risks / study notes:** Top-level runtime object that wires all platform subsystems.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosintegration.mm`
- **Purpose:** Implements platform initialization, capability declarations, backend factories, services, native-resource mapping, and visionOS immersive callbacks.
- **Important symbols/config:** `initialize()` (screens, input devices, optional plugins, delegate swap), `hasCapability`, `nativeResourceForWindow("uiview")`, `handleSpatialEvents`.
- **Dependencies:** almost all local iOS plugin components + Qt private GUI internals.
- **Integration role / risks / study notes:** Core orchestration point; lifecycle order (UIApplication presence, delegate replacement, teardown of screens/services/plugins) is critical.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosmenu.h`
- **Purpose:** Declares iOS platform menu/menuitem implementations.
- **Important symbols/config:** `QIOSMenuItem`, `QIOSMenu`, menu-type switching, popup/dismiss APIs, event filter for IM platform data.
- **Dependencies:** UIKit menu/picker mechanisms + Qt platform menu interfaces.
- **Integration role / risks / study notes:** Provides contextual/edit menu behavior in iOS-compatible forms.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosmenu.mm`
- **Purpose:** Implements menu presentation using `UIMenuController` (edit) or `UIPickerView` (fallback), plus action dispatch.
- **Important symbols/config:** dynamic selector forwarding (`_qtMenuItem_N:`), first-responder action filtering, singleton `m_currentMenu`, IM platform data injection.
- **Dependencies:** UIKit notifications/controllers, Qt input method and focus objects.
- **Integration role / risks / study notes:** Complex UI bridge with global state and focus coupling; selector/index mapping and lifetime of focused objects deserve careful testing.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosmessagedialog.h`
- **Purpose:** Declares native message dialog helper using alert controllers.
- **Important symbols/config:** `messageTextPlain`, overloaded `createAction(...)`, event loop + controller storage.
- **Dependencies:** QPlatformMessageDialogHelper + UIKit forward declarations.
- **Integration role / risks / study notes:** Modal dialog adapter interface.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosmessagedialog.mm`
- **Purpose:** Implements `UIAlertController`-based message dialogs and button mapping.
- **Important symbols/config:** HTML stripping/concatenation for message body, standard/custom action wiring to Qt signals, modal-only guardrails.
- **Dependencies:** UIKit alerts, Qt theme/button text, presentation window helper.
- **Integration role / risks / study notes:** Straightforward wrapper; limitations include no checkbox support and no non-modal mode.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosoptionalplugininterface.h`
- **Purpose:** Defines optional iOS plugin extension interface.
- **Important symbols/config:** IID `org.qt-project.Qt.QPA.ios.optional`, hooks `initPlugin()` and `createImagePickerController(...)`.
- **Dependencies:** Qt plugin macros/interfaces, file dialog types.
- **Integration role / risks / study notes:** Extensibility point used by file dialog for photos integration.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosplatformaccessibility.h`
- **Purpose:** Declares iOS accessibility backend implementation.
- **Important symbols/config:** `QIOSPlatformAccessibility`, focus observer/cache fields.
- **Dependencies:** `QPlatformAccessibility`, Apple accessibility element bridge type.
- **Integration role / risks / study notes:** Event translation contract for assistive technologies.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosplatformaccessibility.mm`
- **Purpose:** Converts Qt accessibility events into iOS accessibility notifications.
- **Important symbols/config:** focus tracking via `UIAccessibilityElementFocusedNotification`, event-type switch (announcement/focus/name/state/object lifecycle), cache invalidation helper.
- **Dependencies:** Qt accessibility APIs, `QIOSWindow` cache clearing, UIKit accessibility notifications.
- **Integration role / risks / study notes:** Key for VoiceOver behavior; broad cache invalidation strategy is simple but potentially heavy.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosscreen.h`
- **Purpose:** Declares platform screen abstraction and update-delivery hooks.
- **Important symbols/config:** geometry/orientation/refresh APIs, `initializeScreens`, `deliverUpdateRequests`, display-link pause control.
- **Dependencies:** UIKit screen/display link + QPlatformScreen.
- **Integration role / risks / study notes:** Screen lifecycle and frame scheduling interface for iOS/visionOS.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosscreen.mm`
- **Purpose:** Implements screen creation, property updates, display-link driven `requestUpdate` delivery, orientation/geometry reporting, screenshot grabbing.
- **Important symbols/config:** device-model heuristics for depth/DPI, external screen notifications, visionOS dummy screen defaults, inactive-state pause workaround (`QT_IOS_PAUSE_DISPLAY_LINK_WHEN_INACTIVE`).
- **Dependencies:** UIKit/Metal/sysctl, Qt window system interfaces and window handles.
- **Integration role / risks / study notes:** Performance and correctness-sensitive subsystem; heuristics and platform workarounds should be revisited as devices/OS evolve.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosservices.h`
- **Purpose:** Declares URL/document service backend.
- **Important symbols/config:** `openUrl`, `openDocument`, `handleUrl`, recursion guard `m_handlingUrl`.
- **Dependencies:** `QPlatformServices`.
- **Integration role / risks / study notes:** Entry for external URL/open handling in iOS plugin.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiosservices.mm`
- **Purpose:** Implements URL launching and incoming URL callback handling.
- **Important symbols/config:** extension guard, `canOpenURL` + dynamic `openURL:options:completionHandler:`, scoped recursion rollback in `handleUrl`.
- **Dependencies:** UIApplication, Qt desktop services.
- **Integration role / risks / study notes:** Outbound/inbound URL bridge; `openDocument` remains mostly uncustomized (`FIXME`).

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiostextinputoverlay.h`
- **Purpose:** Declares text selection/edit overlay manager for iOS-style gestures.
- **Important symbols/config:** recognizer pointers, static edit-menu singleton `s_editMenu`.
- **Dependencies:** QObject + ObjC gesture/menu classes.
- **Integration role / risks / study notes:** Overlay coordinator toggled by focus-object changes.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiostextinputoverlay.mm`
- **Purpose:** Implements rich text-edit overlay: loupe, selection handles, edit menu behavior, and gesture recognizers.
- **Important symbols/config:** `QIOSEditMenu`, `QIOSLoupeLayer`, `QIOSHandleLayer`, `QIOSCursorRecognizer`, `QIOSSelectionRecognizer`, `QIOSTapRecognizer`.
- **Dependencies:** UIKit gesture/layer stack, Qt input method query/update APIs, `QPlatformInputContext`.
- **Integration role / risks / study notes:** Feature-rich UX subsystem with many async UI transitions and state machines; high complexity makes it a likely hotspot for subtle input regressions.

### `sources/desktop/qtbase/src/plugins/platforms/ios/qiostextresponder.h`
- **Purpose:** Declares UIResponder bridge classes used by `QIOSInputContext` to drive UIKit keyboard/text input.
- **Important symbols/config:** base `QIOSTextResponder`, editable `QIOSTextInputResponder` implementing `UITextInputTraits`, `UIKeyInput`, `UITextInput`; trait properties and input delegate.
- **Dependencies:** UIKit text-input protocols + Qt IM query types.
- **Integration role / risks / study notes:** Critical contract boundary between Qt focus/IME state and UIKit responder system; implementation details are in other source(s), so behavior validation requires following those definitions.

