# Research: sources/desktop/qtbase/src/plugins/platforms/cocoa/qiosurfacegraphicsbuffer.mm

Source group: `group-014557-06134c8d3d81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `qcocoatheme.mm`
- **Purpose:** Implements macOS theme backend (`QCocoaTheme`) for Qt QPA: palettes, fonts, standard icons, dialog helpers, menu factories, platform hints, and appearance/contrast/motion preferences.
- **Important symbols/config:** `qt_mac_createSystemPalette()`, `qt_mac_createRolePalettes()`, `QCocoaTheme::palette/themeHint/requestColorScheme/updateColorScheme`, KVO/notification observers for `effectiveAppearance` and `NSSystemColorsDidChangeNotification`.
- **Dependencies:** AppKit `NSColor/NSAppearance`, CoreServices icon APIs (`IconRef`), Qt internals (`QCoreTextFontDatabase`, `QWindowSystemInterface`, `QAppleIconEngine`, dialog helper classes).
- **Integration role:** Central source of Cocoa-specific look-and-feel and behavior that higher Qt GUI layers query via `QPlatformTheme`.
- **Risks:** Mix of modern and deprecated icon APIs (`GetIconRef` path), appearance-dependent color resolution requiring `performAsCurrentDrawingAppearance`, palette cache invalidation correctness on theme change.
- **Study notes:** Track how `handleSystemThemeChange()` clears palettes/font caches then emits synchronous theme change; this is a key propagation path for dark/light mode transitions.

## `qcocoavulkaninstance.h`
- **Purpose:** Declares Cocoa Vulkan platform instance adapter (`QCocoaVulkanInstance`) on top of `QBasicPlatformVulkanInstance`.
- **Important symbols/config:** `createOrAdoptInstance()`, `surface(QWindow*)`, `createSurface(CALayer*)`, function pointers for `vkCreateMetalSurfaceEXT` and `vkCreateMacOSSurfaceMVK`.
- **Dependencies:** `MoltenVK/mvk_vulkan.h` include order is explicitly required; Qt Vulkan abstraction (`QVulkanInstance`, `QBasicPlatformVulkanInstance`).
- **Integration role:** Bridges Qt windowing/layer objects to Vulkan `VkSurfaceKHR` creation on macOS.
- **Risks:** Header comment/end-guard typo (`QXCBVULKANINSTANCE_H`) suggests copy/paste residue; surface creation depends on runtime function availability.

## `qcocoavulkaninstance.mm`
- **Purpose:** Implements Vulkan instance init and per-window surface creation for Cocoa.
- **Important symbols/config:** Requests both `VK_EXT_metal_surface` and `VK_MVK_macos_surface`; caches function pointers from `vkGetInstanceProcAddr`.
- **Dependencies:** `QCocoaWindow::contentLayer()`, AppKit/Quartz (`CALayer`, `CAMetalLayer`), Vulkan structs for EXT and MVK surfaces.
- **Integration role:** Lazily creates and stores window Vulkan surface in `QCocoaWindow::m_vulkanSurface`.
- **Risks:** Fallback behavior if Metal surface creation fails; relies on layer being suitable (`CAMetalLayer` cast); warning-only failure paths can defer hard failure to renderer stage.
- **Study notes:** Metal-surface path is preferred; MVK macOS surface path remains compatibility fallback.

## `qcocoawindow.h`
- **Purpose:** Declares Cocoa platform window implementation (`QCocoaWindow`) wrapping an `NSView` (optionally with `NSWindow`) for Qt QPA.
- **Important symbols/config:** Extensive overrides (`setGeometry`, `setVisible`, `setWindowState`, `requestUpdate`, `safeAreaMargins`, mapping helpers), notification handlers macro (`Q_NOTIFICATION_HANDLER`), Vulkan field `m_vulkanSurface`.
- **Dependencies:** QPA window APIs, Cocoa types (`NSView`, `NSWindow`, `NSVisualEffectView`), observers (`QMacKeyValueObserver`), optional OpenGL/Vulkan.
- **Integration role:** Primary bridge between Qt `QWindow` semantics and Cocoa view/window lifecycle, events, geometry, focus, exposure, and rendering timing.
- **Risks:** Large stateful class with many reentrancy flags (`m_inSetVisible`, `m_inSetGeometry`, `m_inSetStyleMask`, etc.); subtle embedding/foreign-window paths.
- **Study notes:** The “NSView-first” architecture is central: top-level behavior is conditional, enabling embedding in native view hierarchies.

## `qcocoawindow.mm`
- **Purpose:** Implements `QCocoaWindow` lifecycle, geometry/state sync, focus/expose/screen notifications, NSWindow creation/recreation, popup monitoring, and update scheduling.
- **Important symbols/config:** `qRegisterNotificationCallbacks()`, `recreateWindowIfNeeded()`, `windowStyleMask/windowLevel`, `applyWindowState`, `handleGeometryChange`, `handleExposeEvent`, `createNSWindow`.
- **Dependencies:** AppKit, Cocoa helpers, `QCocoaScreen`, `QWindowSystemInterface`, display-link coordination, optional Vulkan teardown.
- **Integration role:** Core event and state translation layer from Cocoa notifications/delegates to synchronous/asynchronous Qt window-system events.
- **Risks:** High complexity around transitions (fullscreen/minimize/modal/sheet), coordinate-system flipping, and deferred behavior; potential regressions from ordering assumptions.
- **Study notes:** Examine guarded flows around initialization and style-mask changes; many bug-workaround comments explain non-obvious constraints.

## `qcocoawindowmanager.h`
- **Purpose:** Declares `QCocoaWindowManager`, a lightweight observer-based manager for app/modal-session window-level behavior.
- **Important symbols/config:** Launch observer, modal-session KVO observer, `initialize()`, `modalSessionChanged()`.
- **Dependencies:** `QMacNotificationObserver`, `QMacKeyValueObserver`.
- **Integration role:** Global policy hook rather than per-window implementation.
- **Risks:** Implicit reliance on NSApp lifecycle timing.

## `qcocoawindowmanager.mm`
- **Purpose:** Implements modal-session-aware z-order corrections for top-level Qt windows and panel `worksWhenModal` refresh.
- **Important symbols/config:** Observes `NSApp.modalWindow`; lowers windows above `NSModalPanelWindowLevel` during modal sessions and restores afterward.
- **Dependencies:** `QGuiApplication::topLevelWindows`, `QCocoaWindow::windowLevel/nativeWindow`, `QNSPanel`.
- **Integration role:** Prevents high-level Qt windows (e.g., splash-like levels) from covering active modal dialogs.
- **Risks:** Global iteration across windows; assumptions about “natural” levels and modal behavior can conflict with app-specific native customization.
- **Study notes:** Useful reference for interplay between declarative `worksWhenModal` and AppKit internal window tags.

## `qiosurfacegraphicsbuffer.h`
- **Purpose:** Declares `QIOSurfaceGraphicsBuffer`, a `QPlatformGraphicsBuffer` backed by `IOSurface`.
- **Important symbols/config:** `setColorSpace`, `surface()`, `isInUse()`, lock/unlock overrides.
- **Dependencies:** CoreGraphics color space, IOSurface framework, Qt platform graphics buffer API.
- **Integration role:** Shared pixel storage for Cocoa backingstore/compositing pipelines.
- **Risks:** Correct lock discipline is required for CPU/GPU synchronization.

## `qiosurfacegraphicsbuffer.mm`
- **Purpose:** Implements IOSurface allocation, color-space tagging, data access, and lock strategy.
- **Important symbols/config:** BGRA format assumptions, aligned `bytesPerRow/allocSize`, `kIOSurfaceLockAvoidSync` optimistic lock then fallback.
- **Dependencies:** IOSurface APIs, CoreGraphics property-list conversion for color space.
- **Integration role:** Low-level memory substrate used by higher Cocoa rendering/backingstore code.
- **Risks:** Hard-coded 4-byte element (`BGRA`) limits format flexibility; lock failure/readback paths impact performance.
- **Study notes:** `TextureAccess/HWCompositor` currently unsupported (explicit FIXME), indicating an integration boundary.

## `qmacclipboard.h`
- **Purpose:** Declares `QMacPasteboard`, Qt wrapper around macOS Pasteboard with promise-based data provision.
- **Important symbols/config:** `Promise` struct, eager vs lazy request modes, `promiseKeeper`, format/retrieve/sync APIs.
- **Dependencies:** Carbon Pasteboard APIs, `QUtiMimeConverter`, `QMimeData`.
- **Integration role:** Clipboard and drag-and-drop data exchange layer between Qt MIME model and macOS UTIs.
- **Risks:** Lifetime-sensitive lazy data callbacks and converter-pointer validity concerns.

## `qmacclipboard.mm`
- **Purpose:** Implements pasteboard synchronization, MIME<->UTI conversion, lazy promise fulfillment, and string fast-path handling.
- **Important symbols/config:** `PasteboardGetItemCountSafe` workaround, `promiseKeeper` converter validation, hidden MIME marker `"com.trolltech.qt.MimeTypeName"`.
- **Dependencies:** AppKit `NSPasteboard`, Qt MIME registry/converters, Carbon Pasteboard APIs.
- **Integration role:** Central conversion engine for clipboard/DnD payload interoperability.
- **Risks:** Promise resolution during shutdown (and QPixmap requiring live `QGuiApplication`), potential dangling converter pointers mitigated by runtime list check.
- **Study notes:** Good example of bridging legacy Carbon APIs with modern Qt MIME abstractions.

## `qmultitouch_mac.mm`
- **Purpose:** Implements touch tracking/state conversion from `NSTouch` to Qt touch points/devices.
- **Important symbols/config:** Static touch maps (`_currentTouches`, `_touchDevices`), ID assignment, `getCurrentTouchPointList()`, `getTouchDevice()`.
- **Dependencies:** AppKit touch events, `QCocoaScreen` coordinate mapping, `QWindowSystemInterface::TouchPoint`.
- **Integration role:** Provides normalized/derived touch data for Qt input dispatch from trackpad/touchscreen sources.
- **Risks:** Complex state machine for single-touch suppression and recovery after system gestures; potential desync paths handled by full reset.
- **Study notes:** `_updateInternalStateOnly` logic is key for “ignore single touch unless allowed” behavior.

## `qmultitouch_mac_p.h`
- **Purpose:** Private declaration for `QCocoaTouch` helper.
- **Important symbols/config:** Static APIs `getCurrentTouchPointList`, `getTouchDevice`; static state fields for device/touch tracking.
- **Dependencies:** Qt private/core mac headers, pointing device and window system interfaces.
- **Integration role:** Internal contract used by Cocoa input handling categories.
- **Risks:** Private API; changes can ripple through touch/gesture code.

## `qnsview.h`
- **Purpose:** Declares Objective-C `QNSView` interface and categories used as Qt’s Cocoa view bridge.
- **Important symbols/config:** `initWithCocoaWindow`, cursor property, screen-to-window conversion helper, categories (`MouseAPI`, `ComplexTextAPI`, `DrawingAPI`), `QContainerLayer`.
- **Dependencies:** AppKit `NSView`, QuartzCore `CALayer`, Qt mac bridging macros.
- **Integration role:** Primary ObjC surface handling drawing/input/IME/dragging for `QCocoaWindow`.
- **Risks:** Category-heavy split requires consistent included implementation set.

## `qnsview.mm`
- **Purpose:** Base implementation of `QNSView` object lifecycle, reparenting hooks, responder behavior, coordinate conversion, and inclusion point for specialized categories.
- **Important symbols/config:** `m_platformWindow` weak pointer, view/window move callbacks forwarding to `QCocoaWindow`, `becomeFirstResponder/acceptsFirstResponder/hitTest`, `convertFromScreen`.
- **Dependencies:** Many Qt/Cocoa subsystems; includes per-domain `.mm` fragments (drawing/mouse/touch/gestures/tablet/dragging/keys/IME/menus/accessibility).
- **Integration role:** Orchestrator object tying all Cocoa-side event domains back into Qt window semantics.
- **Risks:** Lifetime races (`QNSView` may outlive platform window); responder/focus behavior tightly coupled to Qt activation expectations.
- **Study notes:** Reparenting flow (`viewDidMoveToSuperview` then `viewDidMoveToWindow`) is crucial for embedded/foreign window correctness.

## `qnsview_accessibility.mm`
- **Purpose:** Accessibility category that exposes Qt accessibility tree through Cocoa accessibility APIs.
- **Important symbols/config:** `activateQtAccessibility`, `childAccessibleElement`, overrides for ignored/container behavior and hit-test/focused element forwarding.
- **Dependencies:** `QCocoaIntegration::accessibility()`, `QMacAccessibilityElement`, AppKit `NSAccessibility`.
- **Integration role:** Connects system accessibility queries to Qt’s accessibility backend activation and object resolution.
- **Risks:** If root accessible object is absent, returns nil gracefully; activation timing matters for change notifications.

## `qnsview_complextext.mm`
- **Purpose:** Implements `NSTextInputClient`-style complex text input/IME handling, composition, replacement ranges, and services menu integration.
- **Important symbols/config:** `insertText`, `setMarkedText`, `unmarkText`, `cancelComposingText`, `doCommandBySelector`, `inputMethodRangeForRange`, `validRequestorForSendType`, pasteboard UTI conversion.
- **Dependencies:** Qt input method queries/events, platform palette/theme for selection styling, UTI/mime converters, AppKit text system.
- **Integration role:** Critical bridge between macOS IME semantics and `QInputMethodEvent` semantics in Qt.
- **Risks:** Semantic mismatch between Cocoa replacement ranges and Qt commit ranges; many edge-case warnings, fallback paths, and assumptions.
- **Study notes:** Range-sanitization helpers are core; this file captures many nuanced IME compatibility behaviors.

## `qnsview_dragging.mm`
- **Purpose:** Implements drag source/destination behavior for `QNSView` with Qt DnD dispatch.
- **Important symbols/config:** `registerDragTypes`, `handleDrag`, `performDragOperation`, `draggingSession...endedAtPoint`, cursor updates from accepted action.
- **Dependencies:** `QCocoaDrag`, `QWindowSystemInterface` drag/drop APIs, MIME registry, Cocoa drag protocols.
- **Integration role:** Converts Cocoa drag callbacks into Qt drag enter/move/leave/drop events and action negotiation.
- **Risks:** Cursor update workaround uses synthetic mouse move (disabled on Mojave+ due security warning); internal vs external drag paths diverge.
- **Study notes:** `findEventTargetWindow` skips transparent-for-input windows, preserving expected hit behavior.

## `qnsview_drawing.mm`
- **Purpose:** Implements drawing/layer plumbing (`QContainerLayer`, layer creation, backing-property propagation, `displayLayer` dispatch).
- **Important symbols/config:** Metal-layer selection (`QMetalLayer`/`CAMetalLayer`), container-layer opt-out env var `QT_MAC_NO_CONTAINER_LAYER`, transaction behavior `QT_MTL_NO_TRANSACTION`.
- **Dependencies:** AppKit/QuartzCore/MetalKit, `QCocoaWindow`, `QCocoaScreen`, Qt layer/backingstore internals.
- **Integration role:** Central rendering bridge from AppKit layer display cycle into Qt expose/update pipeline.
- **Risks:** Strict main-thread expectations; deferred redisplay on reentrancy/non-online screen; lock coordination around Metal presentation.
- **Study notes:** `displayLayer` contains critical anti-reentrancy and presentation ordering logic for resize/render stability.

## `qnsview_gestures.mm`
- **Purpose:** Maps Cocoa native gestures (magnify/rotate/swipe/smart zoom/begin/end) to Qt native gesture events.
- **Important symbols/config:** `handleGestureAsBeginEnd`, gesture value mapping (`magnification`, `rotation`, swipe-angle mapping), touch device lookup by `deviceID`.
- **Dependencies:** `QCocoaTouch::getTouchDevice`, `QWindowSystemInterface::handleGestureEvent*`.
- **Integration role:** Provides native gesture stream for Qt apps using trackpad gesture input.
- **Risks:** Swipe direction mapping is discrete and simplistic; relies on phase handling and current mouse position conversion.
- **Study notes:** Gesture events include timestamp/device linkage, useful for downstream gesture recognizers and multi-device behavior.

