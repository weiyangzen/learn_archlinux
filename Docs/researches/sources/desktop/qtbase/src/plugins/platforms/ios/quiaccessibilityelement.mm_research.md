# Research: sources/desktop/qtbase/src/plugins/platforms/ios/quiaccessibilityelement.mm

Source group: `group-014580-d9b468af60c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/qiostextresponder.mm`
- **Purpose:** Implements Qt’s iOS text responder bridge (`QIOSTextResponder`/`QIOSTextInputResponder`) and `UITextInput` behavior so UIKit IME, selection, edit actions, and hardware-key shortcuts map to Qt input events.
- **Important symbols/configuration:** `QUITextPosition`, `QUITextRange`, `WrapperView`; IME-state snapshot `m_configuredImeState`; reentrancy guards `m_inSendEventToFocusObject`/`m_inSelectionChange`; keyboard config from `Qt::ImHints`, `Qt::ImEnterKeyType`, and `Qt::ImPlatformData`.
- **Dependencies:** `QIOSInputContext`, `QGuiApplication` focus object/window, `QInputMethodEvent`, `QWindowSystemInterface`, `QPlatformInputContext::cursorRectangle()`, UIKit responder/undo/shortcut APIs.
- **Integration role:** Core text-input adapter for Qt on iOS, including responder transfer logic, key-command forwarding, marked text/preedit lifecycle, selection syncing, and custom input/accessory view wrapping.
- **Risks:** Heavy reliance on UIKit behavior quirks (manual undo stack workaround, delegate notification suppression, temporary selection mutation in `firstRectForRange`), many fallback/no-op paths for unsupported Qt IM queries, and strict responder-chain timing assumptions.
- **Study notes:** Trace lifecycle in order: `becomeFirstResponder`/`resignFirstResponder` -> `sendEventToFocusObject` -> `notifyInputDelegate`; pay attention to separation between read-only responder (`QIOSTextResponder`) and editable responder (`QIOSTextInputResponder`).

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/qiostheme.h`
- **Purpose:** Declares iOS platform theme implementation (`QIOSTheme`) for palette, fonts, icons, native dialogs, color/motion/contrast preferences, and menu creation.
- **Important symbols/configuration:** static palette `s_systemPalette`, color override `s_colorSchemeOverride`, observer members `m_contentSizeCategoryObserver` and `m_motionPreferenceObserver`, `applyTheme(UIWindow*)`.
- **Dependencies:** `QPlatformTheme`, UIKit, Core/mac helpers (`qcore_mac_p.h`), Qt palette/font/icon abstractions.
- **Integration role:** Theme entry-point used by Qt platform integration to expose iOS look-and-feel capabilities and runtime appearance changes.
- **Risks:** Global static theme state can affect all windows; override behavior must stay consistent with runtime trait updates.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/qiostheme.mm`
- **Purpose:** Implements iOS theme behavior: palette construction from `UIColor`, native dialog/menu factories, theme hints, and runtime color-scheme application.
- **Important symbols/configuration:** `initializeSystemPalette()`, `colorScheme()`, `requestColorScheme()`, `applyTheme()`, `contrastPreference()`, `motionPreference()`, `themeHint(StyleNames="Fusion", MacKeyboardScheme)`.
- **Dependencies:** UIKit trait APIs, `QUIWindow`, platform font DB (`QCoreTextFontDatabase`), Apple icon engines, `QWindowSystemInterface::handleThemeChange`.
- **Integration role:** Converts iOS system/UI accessibility settings into Qt theme signals and resources; propagates explicit app color-scheme requests to owned `QUIWindow`s.
- **Risks:** App-extension restrictions around native dialogs; platform behavior divergence for visionOS (forced dark semantics); appearance sourced from current scene/window may differ before windows exist.
- **Study notes:** Read together with `QUIWindow::traitCollectionDidChange` to understand palette refresh + theme-change trigger path.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/qiosviewcontroller.h`
- **Purpose:** Declares `QIOSViewController`, the root controller managing Qt window hosting, status bar behavior, keyboard shortcut bridging, and screen updates.
- **Important symbols/configuration:** `initWithWindow:`, `updateStatusBarProperties`, `updatePlatformScreen`, `keyCommands`/`handleShortcut`; tvOS-gated status bar properties.
- **Dependencies:** UIKit `UIViewController`; forward-declared `QIOSScreen`.
- **Integration role:** Public Objective-C interface used by window/screen glue code to keep UIKit container state aligned with Qt windowing state.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/qiosviewcontroller.mm`
- **Purpose:** Implements root view/controller behavior for hosting Qt windows per scene/screen, status bar synchronization, rotation/status notifications, and Qt shortcut forwarding.
- **Important symbols/configuration:** `QIOSDesktopManagerView` (root host view), debug grid via `QT_IOS_DEBUG_WINDOW_MANAGEMENT`, `platformScreen` tracking, `changingOrientation`, focus/app-state Qt signal connections.
- **Dependencies:** `QIOSIntegration`, `QIOSScreen`, `QIOSWindow`, `QUIView`, `QWindowSystemInterface`, UIKit scene/status notifications.
- **Integration role:** Central coordinator between UIKit window scene lifecycle and Qt top-level window placement/screen assignment; also handles suspended-state layout suppression/recovery.
- **Risks:** Complex scene/screen reassignment logic (especially multi-scene/external displays), timing-sensitive status bar/layout updates, and legacy orientation/status callbacks that depend on UIKit behavior.
- **Study notes:** Follow `updatePlatformScreen()` carefully; it is the critical path for moving existing Qt windows when scene/screen identity changes.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/qioswindow.h`
- **Purpose:** Declares `QIOSWindow` (`QPlatformWindow` + `QObject`) as the Qt-to-`UIView` platform window implementation.
- **Important symbols/configuration:** geometry/state/visibility/parenting APIs, `safeAreaMargins`, `requestActivateWindow`, `requestUpdate`, mask/layer accessors, `isForeignWindow`, `winId()` as `UIView*`.
- **Dependencies:** Qt QPA (`QPlatformWindow`, `QWindowSystemInterface`), UIKit `UIView`.
- **Integration role:** Per-window abstraction used by higher-level Qt windowing and input systems to control native iOS view behavior.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/qioswindow.mm`
- **Purpose:** Implements view creation/ownership (Qt-owned vs foreign), geometry/state application, z-ordering, activation/focus behavior, safe-area/masking, and expose/update integration.
- **Important symbols/configuration:** `applyGeometry`, `setWindowState`, `raiseOrLower`, `windowLevel`, `blockedByModal`, `devicePixelRatio`, `quiview_cast`.
- **Dependencies:** `QUIView`/`QUIMetalView`, `QIOSScreen`, `QIOSViewController`, `QIOSInputContext`, `QWindowSystemInterface`, UIKit layers (`CAShapeLayer`, optional `CAEAGLLayer`/`CAMetalLayer`).
- **Integration role:** Main native window backend for Qt iOS; applies Qt window semantics (fullscreen/maximized/modal/popup/tool levels) to UIKit hierarchy.
- **Risks:** Many platform-conditional geometry paths (iOS-on-Mac, visionOS, safe-area handling), async lifecycle events around startup/scene connection, and special handling for hidden active windows/focus fallback.
- **Study notes:** Validate geometry behavior by state (`NoState`, `Minimized`, `Maximized`, `FullScreen`) and by environment (standard iOS vs iOS-on-Mac vs visionOS).

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/quiaccessibilityelement.h`
- **Purpose:** Declares `QMacAccessibilityElement` (`UIAccessibilityElement` subclass) keyed by Qt accessibility id.
- **Important symbols/configuration:** readonly `axid`, factory `+elementWithId:`.
- **Dependencies:** UIKit accessibility + Qt accessibility IDs (`QAccessible::Id`).
- **Integration role:** Native accessibility node wrapper for Qt accessible interfaces on iOS.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/quiaccessibilityelement.mm`
- **Purpose:** Implements mapping from Qt accessibility interfaces/actions/states to iOS accessibility properties, traits, values, geometry, and actions.
- **Important symbols/configuration:** cache-backed factory via `QAccessibleCache`, action routing (`press`, `showMenu`, increment/decrement/scroll), value/text/locale mapping, frame adjustment with root-layer transform.
- **Dependencies:** Qt accessibility interfaces (`QAccessibleInterface`, action/value/text/attributes interfaces), `QIOSWindow` for container view.
- **Integration role:** Core bridge enabling VoiceOver and iOS accessibility interaction on Qt-rendered UI elements.
- **Risks:** Frequent runtime invalid-interface checks indicate lifecycle fragility; container/window lookup failure can prevent element creation; trait/value mapping is role-dependent and partial.
- **Study notes:** Track how `QAccessible::Id` lifecycle interacts with cache invalidation (currently `invalidate` is empty), especially across window teardown.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/quiview.h`
- **Purpose:** Declares `QUIView` (Qt’s `UIView` subclass), accessibility category hooks, helper category on `UIView`, and optional `QUIMetalView`.
- **Important symbols/configuration:** `platformWindow` pointer, `sendUpdatedExposeEvent`, `isActiveWindow`, `handlePresses`.
- **Dependencies:** UIKit and Qt window/QPA types.
- **Integration role:** Native view surface receiving UIKit input/layout/display callbacks and forwarding them into Qt window system events.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/quiview.mm`
- **Purpose:** Implements Qt-backed view behavior: rendering invalidation/expose signaling, focus-responder logic, touch/mouse/scroll/tablet input conversion, key press mapping, menu action forwarding, and helper utilities.
- **Important symbols/configuration:** active touch map `m_activeTouches`, pencil tracking `m_activePencilTouch`, timestamp workaround for simulator, gesture recognizers (pan hover/pencil hover), input-action filtering for IM/menu/edit interactions.
- **Dependencies:** `QIOSIntegration`, `QIOSWindow`, `QIOSInputContext`, `QIOSViewController`, `QAppleKeyMapper`, `QWindowSystemInterface`, UIKit gesture/touch/key APIs.
- **Integration role:** Primary event bridge from UIKit input model to Qt event system (touch/tablet/mouse/wheel/keyboard), plus expose and safe-area notifications.
- **Risks:** Complex multi-input state handling (coalesced pencil touches, cancellation edge cases, asynchronous dispatch assumptions), responder deactivation heuristics, and potential duplicate super-calls in press handlers.
- **Study notes:** For debugging input bugs, start with `touches*` + `handleTouches`, then `handlePresses`, then responder transitions (`becomeFirstResponder`/`resignFirstResponder`).

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/quiview_accessibility.mm`
- **Purpose:** Implements `QUIView (Accessibility)` container behavior and lazy construction of iOS accessibility elements from Qt accessibility tree.
- **Important symbols/configuration:** `createAccessibleContainer`, `createAccessibleElement`, `initAccessibility`, `clearAccessibleCache`, container APIs (`accessibilityElementCount`, `accessibilityElementAtIndex`, etc.).
- **Dependencies:** `QIOSPlatformAccessibility`, `QMacAccessibilityElement`, `QGuiApplicationPrivate::platformIntegration()->accessibility()`.
- **Integration role:** Builds/serves accessibility element list for each Qt-backed view, enabling UIKit accessibility traversal.
- **Risks:** Lazy init + static one-time activation can hide ordering/lifecycle issues; element list can stale without explicit cache clearing.
- **Study notes:** Relationship with `QIOSWindow::clearAccessibleCache` is important for teardown correctness.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/quiwindow.h`
- **Purpose:** Declares `QUIWindow` (`UIWindow` subclass) with `sendingEvent` state flag.
- **Important symbols/configuration:** readonly `sendingEvent`.
- **Dependencies:** UIKit.
- **Integration role:** Small window subclass used to track event-dispatch context and apply theme behavior on scene-based construction.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/quiwindow.mm`
- **Purpose:** Implements `QUIWindow` initialization, scoped `sendingEvent` guard during UIKit event dispatch, theme application, and trait-change-triggered theme updates.
- **Important symbols/configuration:** `QScopedValueRollback` in `sendEvent:`, `QIOSTheme::applyTheme`, trait-change check for style/contrast and palette refresh.
- **Dependencies:** `QIOSTheme`, `QGuiApplicationPrivate::platformTheme`, `QWindowSystemInterface`.
- **Integration role:** Connects UIKit window-level trait changes to Qt theme system; exposes `sendingEvent` used by input delivery code paths.
- **Risks:** Theme refresh is limited to main screen path; if trait change ordering is unusual, palette/theme sync can lag.
- **Study notes:** This file is key to understanding why `QIOSTheme::initializeSystemPalette()` is re-run at runtime.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/uistrings.cpp`
- **Purpose:** Defines translatable accessibility strings/constants in a `.cpp` so Qt translation extraction (`lupdate`) sees them.
- **Important symbols/configuration:** `ACCESSIBILITY_ELEMENT`, `AE_CHECKED`, `AE_UNCHECKED`.
- **Dependencies:** `uistrings_p.h`, Qt translation macros.
- **Integration role:** Provides localized text used by accessibility value mapping in `quiaccessibilityelement.mm`.
- **Risks:** Minimal; mainly translation key consistency risk.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/ios/uistrings_p.h`
- **Purpose:** Private header exporting accessibility translation keys/constants.
- **Important symbols/configuration:** `extern const char ...` declarations and private-header warning banner.
- **Dependencies:** `QCoreApplication`, `QString`.
- **Integration role:** Shared declaration point for accessibility-related translation tokens across iOS platform plugin files.
- **Risks:** Private API header; downstream code should not rely on stability across Qt versions.

