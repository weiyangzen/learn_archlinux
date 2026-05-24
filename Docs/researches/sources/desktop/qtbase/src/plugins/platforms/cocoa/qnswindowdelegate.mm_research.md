# Research: sources/desktop/qtbase/src/plugins/platforms/cocoa/qnswindowdelegate.mm

Source group: `group-014558-24f5a29aedb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnsview_keys.mm`
- **Purpose:** Cocoa `NSEvent` keyboard path for `QNSView`; translates key/shortcut/modifier behavior into Qt window-system events.
- **Important symbols/config:** `isSpecialKey()`, `sendAsShortcut()`, `QNSView(Keys)` methods (`performKeyEquivalent`, `handleKeyEvent`, `keyDown`, `keyUp`, `flagsChanged`, `cancelOperation`, `contextMenuKeyDown`), `KeyEvent` ctor and `sendWindowSystemEvent()`.
- **Dependencies:** AppKit (`NSEvent`, responder methods), Qt input/event stack (`QWindowSystemInterface`, `QAppleKeyMapper`, IM query APIs, `QCoreApplication` attributes).
- **Integration role:** Central bridge from macOS keyboard semantics (dead keys, IM composition, command routing, context-menu key, modifier deltas) to Qt `KeyPress/KeyRelease/Shortcut`.
- **Risks:** Multiple `FIXME`s indicate known ambiguity (`topLevelWindow` vs `m_platformWindow`, modifier swapping path, `flagsChanged` modifier math, async flush expectations). Static state (`m_lastKnownModifiers`) and accepted-key tracking can desync in edge flows.
- **Study notes:** Private-use Unicode filtering (`0xF700–0xF8FF`) avoids leaking Apple special-key glyph codes as text. IM path intentionally suppresses normal key events unless IM declines consumption.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnsview_menus.mm`
- **Purpose:** Menu action targeting/validation shim so Cocoa menu actions from Qt-owned menu items resolve correctly through a view-bound helper.
- **Important symbols/config:** `supplementalTargetForAction`, `showContextMenuForSelection` (SDK>=15), `QNSViewMenuHelper` (`validateMenuItem`, `respondsToSelector`, `methodSignatureForSelector`, `forwardInvocation`).
- **Dependencies:** `QCocoaNSMenuItem`, `QCocoaMenuItem`, `QCocoaMenuBar`, `QCocoaWindow`, `QCocoaApplicationDelegate`, `QWindowSystemInterface::handleContextMenuEvent`.
- **Integration role:** Preserves Cocoa responder-chain behavior while allowing Qt menu item activation (`qt_itemFired:`) and modal-aware enable/disable decisions.
- **Risks:** Dynamic selector forwarding is fragile if cached responder state diverges. Modal filtering depends on menu-parent traversal correctness; non-Qt senders are intentionally ignored.
- **Study notes:** Copy/cut/paste/selectAll availability is intentionally constrained to key-window/first-responder state, mirroring Cocoa expectations.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnsview_mouse.mm`
- **Purpose:** Full mouse pipeline for QNSView: button/move/enter/leave/wheel/frame-strut translation to Qt events, plus device registration.
- **Important symbols/config:** `pointingDeviceFor()`, `QNSViewMouseMoveHelper`, `QNSView(MouseAPI)` (`handleMouseEvent`, `handleFrameStrutMouseEvent`), `QNSView(Mouse)` methods, wheel phase handling, env/option toggles like `_q_platform_MacDontOverrideCtrlLMB`.
- **Dependencies:** `QWindowSystemInterface` mouse/wheel/enter-leave APIs, `QPointingDevicePrivate`, `QCocoaWindow`, `QCocoaIntegration::drag()`, `QHighDpi`, `NSApp` activity state.
- **Integration role:** Converts Cocoa coordinates/buttons/modifiers/scroll phases and view-tracking callbacks into Qt’s unified pointer model across client and non-client areas.
- **Risks:** Known sync issues (`m_buttons` desync workaround), heavy always-on tracking (`NSTrackingMouseMoved`) for tooltips, many edge-case guards around active/inactive app and embedded windows. Several documented workarounds imply behavioral debt.
- **Study notes:** Scroll logic is nuanced: momentum detection via queue peek, modifier freezing during stream, delta sanitization on cancelled phases, runtime device capability upgrade for precise scrolling.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnsview_tablet.mm`
- **Purpose:** Tablet/stylus event handling and tablet device discovery/registration for Cocoa backend.
- **Important symbols/config:** `devicesInProximity` global map, `handleTabletEvent`, `tabletToolInstance`, `tabletProximity`, env var `QT_MAC_TABLET_IGNORE_BUTTON_MAPPING`.
- **Dependencies:** `QPointingDevice`/private APIs, `QFlatMap`, `QWindowSystemInterface::handleTabletEvent` and proximity API, Cocoa tablet fields (`uniqueID`, `vendorPointingDeviceType`, capability/tilt/rotation).
- **Integration role:** Maps Cocoa tablet point/proximity streams to Qt tablet events with synthesized tool type/capabilities and per-device lifecycle.
- **Risks:** `deviceID` often zero; relies on proximity map and fallback creation. Vendor-specific bit parsing (Wacom-oriented) can misclassify unknown devices. TODOs indicate incomplete naming/master-device modeling.
- **Study notes:** Rotation normalization and tangential pressure remap are explicit. Pointer type and capability mask are used to refine device semantics beyond vendor bits.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnsview_touch.mm`
- **Purpose:** Touchpad touch event forwarding (`began/moved/ended/cancelled`) from `QNSView` to Qt.
- **Important symbols/config:** `shouldSendSingleTouch`, four touch callbacks, `lcQpaTouch`.
- **Dependencies:** `QCocoaTouch::getCurrentTouchPointList`, `QCocoaTouch::getTouchDevice`, `QWindowSystemInterface::handleTouchEvent`, `QCocoaIntegration::drag()`.
- **Integration role:** Adapts Cocoa multi-touch streams into Qt touch events and applies compatibility mode for `QWidgetWindow` single-touch expectation.
- **Risks:** Heuristic based on window class (`inherits("QWidgetWindow")`) is acknowledged stopgap; behavior can differ between Widgets and Qt Quick paths.
- **Study notes:** Uses synchronous delivery; moved/ended/cancelled update drag subsystem’s last input event.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnswindow.h`
- **Purpose:** Objective-C++ interface contract for Qt-managed `NSWindow`/`NSPanel` wrappers and fullscreen property category.
- **Important symbols/config:** `QNSWindowProtocol` (`init...platformWindow`, `closeAndRelease`, `platformWindow`), `NSWindow(FullScreenProperty)` with `qt_fullScreen`, `qnswindow_cast`, `QT_DECLARE_NAMESPACED_OBJC_INTERFACE`.
- **Dependencies:** AppKit window classes, `QCocoaWindow`, Qt Objective-C namespacing macros.
- **Integration role:** Defines the typed bridge enabling Qt platform window access from native window objects safely across ObjC/C++ boundary.
- **Risks:** Relies on protocol conformance checks and namespaced alias macros; mismatch in protocol implementation breaks `qnswindow_cast` callers.
- **Study notes:** Header separates ObjC and C++ visibility cleanly; protocol makes shared behavior reusable by both `QNSWindow` and `QNSPanel`.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnswindow.mm`
- **Purpose:** Implementation of `QNSWindow`/`QNSPanel` behavior, including lifecycle, event dispatch interception, fullscreen tracking, modality/window-level handling.
- **Important symbols/config:** `isMouseEvent`, `NSWindow(FullScreenProperty)+load`, `qnswindow_cast`, `applicationActivationChanged`, protocol mix-in block (`m_platformWindow`, `m_isMinimizing`, overridden AppKit methods).
- **Dependencies:** `QCocoaWindow`, `QWindowSystemInterface`, `QGuiApplicationPrivate`, `QHighDpi`, `qcocoaeventdispatcher/integration/helpers`, AppKit notifications and event routing.
- **Integration role:** Core native-window shim that keeps Qt window state mirrored in AppKit, forwards native events into Qt, and applies Qt-specific policy around popups, frame-strut input, minimize behavior, modal operation.
- **Risks:** Complex lifecycle ordering (`m_platformWindow` can vanish mid-event), manual retain/autorelease safety, window-level reordering workaround may be brittle versus AppKit behavior changes. Conditional redirection of blocked-window mouse events is subtle.
- **Study notes:** File self-includes under macro guard to share protocol implementation between `QNSWindow` and `QNSPanel`; unusual but deliberate code-structure pattern.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnswindowdelegate.h`
- **Purpose:** Declares namespaced Objective-C `NSWindowDelegate` wrapper type.
- **Important symbols/config:** `QT_DECLARE_NAMESPACED_OBJC_INTERFACE(QNSWindowDelegate, NSObject <NSWindowDelegate>)`.
- **Dependencies:** AppKit `NSWindowDelegate`, Qt ObjC namespacing support.
- **Integration role:** Public delegate type declaration consumed by Cocoa platform plugin implementation files.
- **Risks:** Minimal in header itself; correctness depends on `qnswindow_cast`/platform-window assumptions in implementation.
- **Study notes:** Lightweight boundary file; no logic.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qnswindowdelegate.mm`
- **Purpose:** Implements delegate callbacks for close/zoom/document-menu/drag behavior with Qt-aware policies.
- **Important symbols/config:** `isWhiteSpace`, `toPlatformWindow`, delegate methods `windowShouldClose`, `windowWillUseStandardFrame`, `windowShouldZoom`, path-menu and document-drag gating.
- **Dependencies:** `qnswindow_cast`, `QCocoaWindow`, `QCocoaScreen`, `QWindowSystemInterface` ecosystem, AppKit delegate callbacks.
- **Integration role:** Ensures AppKit window management actions (zoom/maximize, document proxy behavior) remain consistent with Qt window constraints and state.
- **Risks:** `Q_ASSERT(platformWindow)` in multiple callbacks assumes all delegated windows are Qt-backed; mixed ownership contexts could crash in debug builds if violated.
- **Study notes:** Maximization logic intentionally uses Qt max size + frame margins and clamps to current screen geometry to avoid AppKit misplacement for borderless windows.

## `sources/desktop/qtbase/src/plugins/platforms/cocoa/qt_attribution.json`
- **Purpose:** Attribution metadata for Cocoa platform plugin third-party licensing.
- **Important symbols/config:** `Id` (`cocoa-platform-plugin`), `LicenseId` (`BSD-3-Clause`), `LicenseFile` (`LICENSE.COCOA.txt`), `Files` list, `QtUsage`.
- **Dependencies:** Qt attribution tooling/packaging pipeline that reads this JSON.
- **Integration role:** Compliance artifact linking Cocoa integration code to Apple copyright/license terms.
- **Risks:** `Files` list appears selective (not exhaustive of all cocoa plugin files in this work item), so compliance tooling depends on upstream conventions for scope.
- **Study notes:** Explicitly marks no relevant CPE/PURL; this is metadata-only, no runtime behavior.

