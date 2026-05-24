# Research: sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoafontdialoghelper.mm

Source group: `group-014556-60bbd53a9576`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoafontdialoghelper.mm`
- **Purpose:** Bridges `QFontDialog` to macOS `NSFontPanel`, including modal/modeless behavior and optional OK/Cancel button wrapping.
- **Important symbols/config:** `qfontForCocoaFont`, `QNSFontPanelDelegate`, `QCocoaFontPanel` singleton (`Q_GLOBAL_STATIC`), `QNSPanelContentsWrapper`, `QFontDialogOptions::NoButtons`, `Qt::ApplicationModal` remap to window-modal show path.
- **Dependencies:** AppKit (`NSFontPanel`, `NSFontManager`), CoreText font descriptors, Qt font stack (`QFontDatabase`, `QFontInfo`), Cocoa event dispatcher interrupt handling.
- **Integration role:** Emits Qt-side signals (`currentFontChanged`, `accept`, `reject`) while preserving Cocoa panel lifecycle and Qt dialog loop semantics.
- **Risks:** Shared global panel state across dialogs, manual retain/release ownership complexity, reentrancy guard via `mResultSet`, subtle modal loop ordering constraints.
- **Study notes:** Pay attention to async `makeKeyAndOrderFront` workaround and `finishOffWithCode` ordering (stop Cocoa modal before Qt dialog loop completion).

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaglcontext.h`
- **Purpose:** Declares Cocoa OpenGL platform context implementation (`QCocoaGLContext`) for Qt.
- **Important symbols/config:** Inherits `QPlatformOpenGLContext` + `QNativeInterface::QCocoaGLContext`; owns `NSOpenGLContext`, share context pointer, `m_updateObservers`, `m_needsUpdate`, `m_isSoftwareContext`.
- **Dependencies:** Qt OpenGL abstractions, Objective-C forward decls (`NSOpenGLContext`, `NSOpenGLPixelFormat`), macOS notification observer helper types.
- **Integration role:** Core OpenGL backend object created by Cocoa platform integration; used by `QOpenGLContext` via platform handle.
- **Risks:** Drawable-update synchronization and thread interactions are implied by atomic/update observer fields.
- **Study notes:** Header indicates explicit drawable management/update pipeline (`setDrawable`, `updateSurfaceFormat`), which is where most platform mismatch bugs tend to land.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaglcontext.mm`
- **Purpose:** Implements OpenGL context creation, drawable binding, swap/update behavior, and runtime format introspection on macOS.
- **Important symbols/config:** `pixelFormatForSurfaceFormat`, `updateSurfaceFormat`, `setDrawable`, `s_reentrancyMutex`, Tahoe (macOS 26.0–26.4) software-GL workaround using `QNoopDisplayDelegate`, env/property options (`QT_MAC_OPENGL_SURFACE_ORDER`, `QT_MAC_WANTS_BEST_RESOLUTION_OPENGL_SURFACE`, `QT_MAC_PRO_WEBENGINE_WORKAROUND`).
- **Dependencies:** AppKit/NSOpenGL APIs, Qt surface/context classes, `QCocoaWindow`, `QCocoaScreen`, notification observers, GL state queries.
- **Integration role:** Actual rendering context engine behind Qt OpenGL windows/offscreen surfaces; handles platform quirks before/after each frame/swap.
- **Risks:** NSOpenGL non-reentrancy/deadlock risk, deprecated view-based drawable API usage, profile/version/share mismatch behavior, OS-version-specific crash workarounds.
- **Study notes:** Critical path is `makeCurrent -> setDrawable -> update(if needed) -> swapBuffers`; many visual artifact protections are in size/exposed-rect checks.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoahelpers.h`
- **Purpose:** Internal Cocoa utility API surface for conversions, event mapping, option resolution, panel wrappers, and shared logging categories.
- **Important symbols/config:** Logging categories (`lcQpa*`), DnD mapping helpers, coordinate flip helpers, `qt_mac_resolveOption` templates (env/window property precedence), `QNSPanelContentsWrapper`, `KeyEvent`, `queryInputMethod`.
- **Dependencies:** Qt private GUI internals, AppKit/ObjC runtime, platform dialog/theme interfaces.
- **Integration role:** Shared low-level glue used across most Cocoa plugin modules.
- **Risks:** Broad internal coupling to private APIs; helper behavior changes can ripple widely.
- **Study notes:** `qt_mac_resolveOption` establishes a recurring configuration pattern: environment variables override per-window properties override fallback.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoahelpers.mm`
- **Purpose:** Implements helper conversions and shared Cocoa utility behavior, plus the reusable panel wrapper view with OK/Cancel buttons.
- **Important symbols/config:** DnD enum translation table, `qnsview_cast`, app foreground transform logic (`LSUIElement`/`LSBackgroundOnly`), mouse/button/event mapping, `QNSPanelContentsWrapper::layout`, `queryInputMethod`.
- **Dependencies:** AppKit/CoreFoundation, Qt platform theme and GUI internals.
- **Integration role:** Common implementation backing dialogs, menus, input, DnD, coordinate mapping, and diagnostics.
- **Risks:** Layout constants and legacy assumptions may drift from modern AppKit; process transform behavior sensitive to plist values.
- **Study notes:** Wrapper view is central for retrofitting native panels (`NSColorPanel`/`NSFontPanel`) with explicit buttons in Qt workflows.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoainputcontext.h`
- **Purpose:** Declares Cocoa input-method bridge (`QCocoaInputContext`) for composed text/IME behavior.
- **Important symbols/config:** `commit`, `reset`, `setFocusObject`, `updateLocale`, fields `m_focusWindow`, `m_locale`, `m_inputSourceObserver`.
- **Dependencies:** `QPlatformInputContext`, locale/window pointer tracking, mac notification observer.
- **Integration role:** Platform IME component returned by integration as default input context.
- **Risks:** Focus window pointer validity and IME-context sync are central correctness points.
- **Study notes:** Locale emission logic is deferred until after first update to avoid spurious startup notification.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoainputcontext.mm`
- **Purpose:** Implements IME commit/reset/focus transitions and keyboard input-source locale tracking.
- **Important symbols/config:** Uses `NSTextInputContextKeyboardSelectionDidChangeNotification`, `TISCopyCurrentKeyboardInputSource`, view methods `unmarkText`, `cancelComposingText`, `discardMarkedText`.
- **Dependencies:** AppKit + Carbon Text Input Source APIs, `QNSView`, `QCocoaWindow`.
- **Integration role:** Keeps Qt text input state aligned with Cocoa composition sessions and system input source.
- **Risks:** Focus-change branch logic is subtle; mismatched active input context requires explicit re-activation to avoid inconsistent TSM state.
- **Study notes:** `commit()` includes an explicit workaround for non-current `NSTextInputContext` side effects.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaintegration.h`
- **Purpose:** Main Cocoa QPA integration class declaration.
- **Important symbols/config:** Factory overrides for windows, backing stores, event dispatcher, OpenGL, Vulkan, themes, services, clipboard/drag/accessibility/input; option flag `UseFreeTypeFontEngine`; singleton `mInstance`.
- **Dependencies:** Nearly all Cocoa plugin subsystems (`QCocoaWindow`, `QCocoaNativeInterface`, `QCocoaInputContext`, etc.) and Qt platform interfaces.
- **Integration role:** Entry point implementing Qt platform plugin contract for macOS.
- **Risks:** High fan-in/fan-out object with lifecycle ownership of most platform services.
- **Study notes:** `focusWindowChanged` slot indicates dynamic app icon/menu behavior based on active window.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaintegration.mm`
- **Purpose:** Implements Cocoa platform plugin bootstrap, capability matrix, and subsystem creation/lifecycle.
- **Important symbols/config:** `logVersionInformation`, option parsing (`fontengine=freetype`), NSApplication delegate/menu setup, screen/mime init, capability gating (notably `ThreadedOpenGL=false`), Tahoe software-GL guard, backing store selection (`QCALayerBackingStore` vs `QRhiBackingStore`).
- **Dependencies:** AppKit, multiple Cocoa plugin modules, Qt private platform internals.
- **Integration role:** Orchestrates startup/shutdown and hands Qt all platform-specific implementations.
- **Risks:** Startup ordering is sensitive (delegate/menu/screen/mime); capability gates are OS/arch/env dependent; teardown order matters (clipboard vs mime converters).
- **Study notes:** OpenGL capability path contains runtime probe for broken software backend on newer macOS versions.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaintrospection.h`
- **Purpose:** Declares Objective-C method swizzling helpers.
- **Important symbols/config:** `qt_cocoa_change_implementation`, `qt_cocoa_change_back_implementation`.
- **Dependencies:** ObjC runtime class/selector types.
- **Integration role:** Utility for runtime patching/hooking Cocoa method implementations when needed.
- **Risks:** Swizzling can destabilize behavior if signatures/selectors mismatch.
- **Study notes:** API exposes optional backup selector pattern to preserve original IMP.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaintrospection.mm`
- **Purpose:** Implements method swizzling and restoration.
- **Important symbols/config:** Uses `class_getInstanceMethod`, `method_setImplementation`, `class_addMethod`.
- **Dependencies:** ObjC runtime.
- **Integration role:** Low-level hook mechanism reusable by platform plugin internals.
- **Risks:** No explicit null/method existence checks; assumes valid selectors/classes.
- **Study notes:** Backup method is copied from proxy method signature but uses original IMP, enabling “call original” patterns.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamenu.h`
- **Purpose:** Declares Qt platform menu wrapper around `NSMenu`.
- **Important symbols/config:** Item insertion/removal/sync, popup/dismiss, separator collapsing, attached menu item linkage, open/aboutToShow state flags, deferred update timer.
- **Dependencies:** QPA menu interfaces, `QCocoaMenuItem`, `QCocoaNSMenu`.
- **Integration role:** Core menu node used both in menu bars and popup/context menus.
- **Risks:** State flags (`m_isOpen`, `m_isAboutToShow`) and merged-item handling can desync if misused.
- **Study notes:** Has explicit helper path for menubar-triggered sync (`syncMenuItem_helper(..., menubarUpdate)`).

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamenu.mm`
- **Purpose:** Implements menu lifecycle, native insertion, popup positioning logic, and enabled/visibility propagation.
- **Important symbols/config:** `insertNative`, `scheduleUpdate`/`timerEvent` for NSMenuValidation, complex `showPopup` branches (specific item via `NSPopUpButtonCell` vs context popup), separator collapsing, submenu attachment semantics.
- **Dependencies:** AppKit menu APIs, `QCocoaWindow`, `QCocoaMenuBar`, helper conversions.
- **Integration role:** Runtime behavior layer for all platform menu interactions.
- **Risks:** Popup positioning is heuristic-heavy; modal/focus interactions can be fragile; relies on app/window/screen availability assumptions.
- **Study notes:** `showPopup` blocks synchronously; code compensates by resetting mouse button state afterward on Qt views.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamenubar.h`
- **Purpose:** Declares Cocoa menubar manager (`QPlatformMenuBar` implementation).
- **Important symbols/config:** Menu insert/remove/sync/reparent, global update helpers (`updateMenuBarImmediately`, `insertWindowMenu`), parent window tracking, modal-disable logic.
- **Dependencies:** `QCocoaMenu`, `QCocoaWindow`, QPA menu bar interfaces.
- **Integration role:** Selects and applies effective menubar for active/global window context.
- **Risks:** Global/static coordination across multiple menubars and windows.
- **Study notes:** API hints at dual mode: window-bound menubar vs global menubar.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamenubar.mm`
- **Purpose:** Implements menubar selection, immediate updates, app-menu integration, modal enable/disable policy, and Window menu insertion workaround.
- **Important symbols/config:** `static_menubars`, `needsImmediateUpdate`, `updateMenuBarImmediately`, `shouldDisable`, merge-item synchronization with `QCocoaMenuLoader`, temporary `NSApp.mainMenu=nil` reset trick.
- **Dependencies:** AppKit, app delegate/menu loader, window/menu classes, Qt app/window internals.
- **Integration role:** Central router that binds Qt menu models to macOS global menu bar behavior.
- **Risks:** Relies on AppKit heuristics/localization-sensitive menu titles; startup-specific branches for popup/tool windows; potential hidden state complexity.
- **Study notes:** `insertWindowMenu` includes explicit workaround for AppKit bug when assigning empty windows menu.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamenuitem.h`
- **Purpose:** Declares platform menu item abstraction and role/merge behavior.
- **Important symbols/config:** `MenuRole` handling, native item sync, merged-item state, shortcut/icon/checked/enabled visibility, target/action resolution.
- **Dependencies:** QPA menu item interface, Cocoa item forward decls, menu/menubar wrappers.
- **Integration role:** Leaf-level action/item representation mapped to `NSMenuItem`.
- **Risks:** Role detection/merging affects ownership and visibility of shared app-menu items.
- **Study notes:** `QCocoaMenuObject` parent pointer abstraction is used for menu-tree traversal and role heuristics.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamenuitem.mm`
- **Purpose:** Implements native `NSMenuItem` synchronization, role detection/merging with standard macOS app menu items, shortcut translation, icon handling.
- **Important symbols/config:** `detectMenuRole` heuristic map, `sync`, `mergeText`, `mergeAccel`, `resolveTargetAction` (`cut:/copy:/paste:/selectAll:` or `submenuAction:`/`qt_itemFired:`), app menu translation strings.
- **Dependencies:** AppKit, `QCocoaMenuLoader`, `QCocoaMenuBar`, `QAppleKeyMapper`, platform theme/icon helpers.
- **Integration role:** Converts Qt menu semantics into concrete native items while preserving macOS conventions.
- **Risks:** Text heuristics are localization-sensitive; merged/shared native item ownership is delicate; submenu validation workaround depends on attach timing.
- **Study notes:** Handles multiple shortcuts by appending textual shortcut list to title when native single-equivalent model is insufficient.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamenuloader.h`
- **Purpose:** Declares singleton Objective-C loader for default application menu and mergeable canonical items.
- **Important symbols/config:** Accessors for app menu items (`quit`, `preferences`, `about`, etc.), `ensureAppMenuInMenu`, translation hook, mergeable list provider.
- **Dependencies:** AppKit `NSMenu`, core mac helper header, `QCocoaMenuItem`.
- **Integration role:** Source of canonical macOS app-menu nodes reused/merged by Qt menus.
- **Risks:** Internal/private API; assumptions about menu structure ordering.
- **Study notes:** Used by both menubar and menu item sync paths.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamenuloader.mm`
- **Purpose:** Builds and maintains the shared macOS application menu and related special items.
- **Important symbols/config:** `sharedMenuLoader`, initial menu construction (About/Preferences/Services/Hide/Quit), `ensureAppMenuInMenu`, app-specific item insertion point logic, `qtTranslateApplicationMenu`, `mergeable`.
- **Dependencies:** AppKit menus, Qt app name helper, Qt translation infrastructure, custom NSMenu item classes.
- **Integration role:** Provides persistent app menu across main-menu swaps and enables merging Qt actions into native slots.
- **Risks:** Manual memory management; strong coupling to fixed menu structure indexes; localization/title consistency requirements.
- **Study notes:** Keeps Quit functional even without mapped QAction by defaulting action to `terminate:` until synchronized.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamessagedialog.h`
- **Purpose:** Declares native message dialog helper implemented with `NSAlert`.
- **Important symbols/config:** `show/exec/hide`, internal `runModal`/`processResponse`, modality inference from alert window, event-loop pointer for window-modal sheets.
- **Dependencies:** QPA dialog helper API, AppKit forward decls.
- **Integration role:** Native message box backend chosen by Cocoa theme/integration.
- **Risks:** Dual async/sync control flow between `show` and `exec`.
- **Study notes:** `hide()` needs to terminate modal loops, not only close UI.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamessagedialog.mm`
- **Purpose:** Implements `NSAlert`-based message dialog creation, button mapping/layout, modality handling, and response-to-Qt signal translation.
- **Important symbols/config:** Rich-text fallback rejection, Tahoe window-modal fallback disable, button ordering via `buttonLayout(...MacLayout)`, explicit default/escape assignment, custom hidden return code `kModalResponseDialogHidden`, suppression checkbox mapping.
- **Dependencies:** AppKit alert/button APIs, Qt dialog options/theme/text conversion, cocoa event dispatcher interrupt flag handling.
- **Integration role:** Native dialog bridge with careful compatibility fallbacks to Qt non-native dialog when unsupported content/modality is detected.
- **Risks:** Complex modal state transitions; reliance on `NSModalResponse` ranges and tag conventions; async deferred `runModal` path can race with lifecycle events.
- **Study notes:** `runModal()` loops around unexpected `NSModalResponseContinue` (documented bug scenario mitigation).

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamimetypes.h`
- **Purpose:** Declares Cocoa-specific MIME/UTI converter initializer.
- **Important symbols/config:** `QCocoaMimeTypes::initializeMimeTypes()`.
- **Dependencies:** QtCore.
- **Integration role:** Hook called during integration startup to register custom converters.
- **Risks:** Minimal in header; behavior lives in implementation.
- **Study notes:** Acts as registration entry point only.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoamimetypes.mm`
- **Purpose:** Registers converter for traditional Mac plain text UTI.
- **Important symbols/config:** `QMacMimeTraditionalMacPlainText` (`utiForMime`, `mimeForUti`, `convertToMime`, `convertFromMime`), UTI `com.apple.traditional-mac-plain-text`.
- **Dependencies:** AppKit, `QUtiMimeConverter`, CoreFoundation string conversion.
- **Integration role:** Extends drag/clipboard MIME interoperability for legacy mac text format.
- **Risks:** Assumes single payload member in `convertToMime`; uses system CF string encoding.
- **Study notes:** Registration is side-effect-based (`new QMacMimeTraditionalMacPlainText;`).

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoanativeinterface.h`
- **Purpose:** Declares native-resource access and integration-level native hooks for Cocoa backend.
- **Important symbols/config:** `nativeResourceForWindow`, `nativeResourceFunctionForIntegration`, slot `onAppFocusWindowChanged`, invokable dispatcher interrupt-clear helper, static resource functions (`registerDraggedTypes`, `registerTouchWindow`).
- **Dependencies:** QPA native interface, ApplicationServices, Qt window/pixmap types.
- **Integration role:** Exposes native handles/services to higher Qt layers and users of native interface APIs.
- **Risks:** String-keyed resource lookups are brittle (`"nsview"`, `"nswindow"`, etc.).
- **Study notes:** Includes touch registration API with ref-counted semantics in comments.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoanativeinterface.mm`
- **Purpose:** Implements native resource retrieval and integration callbacks.
- **Important symbols/config:** Window resources (`nsview`, `nswindow`, optional `vkSurface`), integration resources (`registerdraggedtypes`, `registertouchwindow`), menu bar update on focus change.
- **Dependencies:** Cocoa window/menu classes, event dispatcher, mime registry, optional Vulkan.
- **Integration role:** Thin adapter between generic Qt native interface calls and Cocoa plugin internals.
- **Risks:** Requires valid `window->handle()`; static casts assume Cocoa backend objects.
- **Study notes:** `clearCurrentThreadCocoaEventDispatcherInterruptFlag` is exposed via meta-object invocation path.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoansmenu.h`
- **Purpose:** Declares Objective-C menu classes bridging native menu objects to Qt platform menu/menuitem objects.
- **Important symbols/config:** `QCocoaNSMenuDelegate`, `QCocoaNSMenu` with `platformMenu`, `QCocoaNSMenuItem` with `platformMenuItem`.
- **Dependencies:** AppKit `NSMenu`, Qt Core mac private macros.
- **Integration role:** Native object layer used by `QCocoaMenu`/`QCocoaMenuItem`.
- **Risks:** Relies on runtime class identity in delegate checks.
- **Study notes:** Dedicated subclasses allow attaching back-pointers to Qt objects safely.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoansmenu.mm`
- **Purpose:** Implements native menu/menuitem subclasses and shared delegate behavior (open/close/highlight/update/shortcut override).
- **Important symbols/config:** `qt_mac_removePrivateUnicode`, delegate `menuHasKeyEquivalent` shortcut-override dispatch to focused Qt object, submenu attachment during update, `aboutToShow/aboutToHide` emissions.
- **Dependencies:** AppKit menus/events, Qt event system, key mapper, `QNSView`.
- **Integration role:** Runtime event bridge so native menus cooperate with Qt shortcut and hover/signaling semantics.
- **Risks:** Shortcut override path is intricate; incorrect target/action handling could steal or drop native commands.
- **Study notes:** Delegate intentionally avoids recursive submenu scanning in key-equivalent lookup.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoascreen.h`
- **Purpose:** Declares Cocoa screen backend (`QPlatformScreen`) with display-link-driven update request support and coordinate mapping helpers.
- **Important symbols/config:** Screen properties, static screen lifecycle (`initializeScreens/updateScreens/cleanupScreens`), `requestUpdate/deliverUpdateRequests`, display IDs/UUID mapping, native/Qt coordinate map functions.
- **Dependencies:** CoreGraphics/CoreVideo, AppKit `NSScreen`, Qt platform integration/cursor infrastructure.
- **Integration role:** Represents monitors, geometry, DPR, orientation, grab support, and per-screen frame pacing hooks.
- **Risks:** Multi-display hotplug and mirror handling complexity; atomic counters for update scheduling.
- **Study notes:** `updateHdrWindows` and display link fields indicate HDR and rendering cadence concerns are centralized here.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoascreen.mm`
- **Purpose:** Implements screen discovery/reconfiguration, geometry/color/refresh updates, window grabbing, and display-link-based update delivery.
- **Important symbols/config:** `CGDisplayRegisterReconfigurationCallback`, `NSApplicationDidChangeScreenParametersNotification`, UUID-based display continuity, event-tap workaround during live resize, screen capture via `ScreenCaptureKit`, fallback capability gating for CI/OS combinations.
- **Dependencies:** AppKit/CoreGraphics/CoreVideo/ScreenCaptureKit/IOKit, Qt window system interface and high-DPI internals.
- **Integration role:** Backbone for dynamic monitor state and synchronized update requests used by Cocoa windows.
- **Risks:** High complexity + multi-thread/GCD interaction; AppKit/WindowServer edge cases; timeouts/permissions in screen capture path.
- **Study notes:** Update loop explicitly guards against re-entrant `updateScreens()` from window/screen-change side effects.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaservices.h`
- **Purpose:** Declares Cocoa implementation of `QPlatformServices` (URL/doc opening, URL handling callback, color picker capability).
- **Important symbols/config:** `openUrl`, `openDocument`, `handleUrl`, `colorPicker`, recursion guard field `m_handlingUrl`.
- **Dependencies:** Qt URL/platform services interfaces.
- **Integration role:** Provides desktop-services behavior for macOS backend.
- **Risks:** URL handler recursion if guard fails.
- **Study notes:** `handleUrl` is callback entry from OS into app-level URL handling.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoaservices.mm`
- **Purpose:** Implements service dispatch via `NSWorkspace` and native color sampling service.
- **Important symbols/config:** `QCocoaColorPicker` wrapping `NSColorSampler`, recursion avoidance in `openUrl`, `QDesktopServices::openUrl` handoff in `handleUrl`.
- **Dependencies:** AppKit/Foundation, Qt desktop services and core graphics conversion helpers.
- **Integration role:** Connects macOS shell/services features into Qt APIs.
- **Risks:** URL handler assumes external plist/url-scheme setup (not enforced here).
- **Study notes:** Capability advertisement currently only exposes `ColorPicking`.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoasessionmanager.cpp`
- **Purpose:** Implements Cocoa platform session manager minimal behavior.
- **Important symbols/config:** `allowsInteraction=false`, cancel/reset/wasCanceled, static `instance()` lookup through Qt private session manager internals.
- **Dependencies:** Qt private session manager/application private classes.
- **Integration role:** macOS session management adapter for Qt session APIs.
- **Risks:** Heavy use of private internals for singleton retrieval.
- **Study notes:** Interaction is intentionally disabled (no interactive shutdown negotiation here).

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoasessionmanager.h`
- **Purpose:** Declares Cocoa session manager class and cancellation state API.
- **Important symbols/config:** `cancel/resetCancellation/wasCanceled`, static `instance`, `Q_DISABLE_COPY`.
- **Dependencies:** `QPlatformSessionManager`.
- **Integration role:** Header counterpart for session manager implementation.
- **Risks:** Guarded by `QT_NO_SESSIONMANAGER`; consumers must account for optional availability.
- **Study notes:** Part of QPA API surface, not app-level stable API.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoasystemtrayicon.h`
- **Purpose:** Declares macOS system tray/status bar icon backend.
- **Important symbols/config:** `QStatusItemDelegate`, tray lifecycle (`init/cleanup`), icon/menu/tooltip updates, geometry, notifications/messages, activation emission.
- **Dependencies:** `QPlatformSystemTrayIcon`, Cocoa menu integration classes.
- **Integration role:** Implements Qt system tray abstraction via `NSStatusItem`.
- **Risks:** Notification API deprecation and platform differences across macOS versions.
- **Study notes:** Delegate bridges both click activation and notification callbacks to Qt signals.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoasystemtrayicon.mm`
- **Purpose:** Implements status item creation, icon rendering strategy, menu tracking integration, and user notifications.
- **Important symbols/config:** `NSStatusItem` setup with button action fallback, icon sizing logic by menu bar thickness, template image handling, deprecated `NSUserNotificationCenter` usage, message timeout removal, activation reason mapping.
- **Dependencies:** AppKit notifications/status bar APIs, Qt icon/image/painter, Cocoa menu classes, screen mapping.
- **Integration role:** User-facing tray icon + balloon/message behavior for Qt apps on macOS.
- **Risks:** Uses deprecated notification framework; icon scaling heuristics can vary by DPI/screen; behavior differs if menu attached vs no menu.
- **Study notes:** If menu is attached, activation is detected via `NSMenuDidBeginTrackingNotification` because button action is intercepted.

### `sources/desktop/qtbase/src/plugins/platforms/cocoa/qcocoatheme.h`
- **Purpose:** Declares Cocoa platform theme implementation (menus/dialogs/system palette/font/icons/hints/preferences).
- **Important symbols/config:** Factory methods for menu/menubar/menuitem/system tray/dialogs, theme hints, color scheme/contrast/motion preferences, observers (`m_systemColorObserver`, `m_appearanceObserver`), `requestColorScheme`.
- **Dependencies:** `QPlatformTheme`, mac observer helpers, many Cocoa platform components.
- **Integration role:** Theme/policy hub controlling native dialog usage and macOS look-and-feel adaptation.
- **Risks:** Observer-driven palette/appearance updates can impact broad UI behavior; implementation (not shown) likely sensitive to OS appearance APIs.
- **Study notes:** Header indicates explicit support for modern preference surfaces (`colorScheme`, `contrastPreference`, `motionPreference`) rather than only static palettes.

