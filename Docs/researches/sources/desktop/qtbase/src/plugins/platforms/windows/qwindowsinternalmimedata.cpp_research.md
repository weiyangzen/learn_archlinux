# Research: sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsinternalmimedata.cpp

Source group: `group-014630-56481444d779`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsglcontext.cpp`
- **Purpose:** Implements Windows WGL-backed OpenGL context lifecycle for Qt QPA, including DLL loading, pixel format selection (ARB/GDI), context creation/sharing, makeCurrent/swap, and proc resolution.
- **Important symbols/config:** `QWindowsOpengl32DLL::init()` (`QT_OPENGL_DLL`, `opengl32sw`), `QOpenGLStaticContext` (extension/proc cache), `QWindowsGLContext` (runtime context object), ARB/GDI namespaces for pixel format/context creation, `QWindowsIntegration::DisableArb` option gate.
- **Dependencies:** Win32/WGL (`HDC/HGLRC`, `ChoosePixelFormat`, `wgl*`), Qt GUI/QPA (`QSurfaceFormat`, `QPlatformSurface`, `QWindowsWindow`, `QWindowsIntegration`), optional sRGB/multisample/robustness extensions.
- **Integration role:** Core implementation behind `QWindowsStaticOpenGLContext::createContext()` and `QWindowsIntegration::createPlatformOpenGLContext()`, enabling both system GL and software GL DLL paths.
- **Risks:** Fragile fallback matrix (ARB→GDI), driver quirks (vsync + repeated `wglMakeCurrent` CPU issue), non-`opengl32.dll` behavior differences, context loss handling relies on `GL_ARB_robustness` availability, pixel format must be set once per HWND.
- **Study notes:** Track call path: `QOpenGLStaticContext::create()` → temporary context bootstrap → extension probing → `QWindowsGLContext` constructor path (dummy window probing first, real HWND later in `makeCurrent`).

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsglcontext.h`
- **Purpose:** Declares Windows OpenGL backend types and contracts used by QPA.
- **Important symbols/config:** `QWindowsGLFormatFlags`, `QWindowsOpenGLAdditionalFormat`, `QWindowsOpengl32DLL` wrappers (must use instead of direct WinAPI swap/pixelformat calls), `QOpenGLStaticContext`, `QWindowsGLContext`.
- **Dependencies:** `qwindowsopenglcontext.h` abstractions, Win32 handles/types, Qt OpenGL/QPA interfaces, `QNativeInterface::QWGLContext`.
- **Integration role:** Public internal interface consumed by `qwindowsintegration.cpp` and used to expose native HGLRC access.
- **Risks:** Function pointer table correctness is critical; mismatch in calling convention or null proc pointers causes runtime failures.
- **Study notes:** Read with `.cpp` to map ownership fields (`m_ownsContext`, `m_windowContexts`, lost-context flags) and extension capability semantics.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsiconengine.cpp`
- **Purpose:** Provides Windows-themed icon glyph mapping using Segoe icon fonts for `QIcon::fromTheme`-style names.
- **Important symbols/config:** `getGlyphs()` static map from freedesktop-like names to Unicode private-use glyphs; `iconFont()` switches `Segoe Fluent Icons` (Win11) vs `Segoe MDL2 Assets`; `QWindowsIconEngine::string()` returns glyph string.
- **Dependencies:** `QFontIconEngine` private API, OS version detection, Qt font/painter stack.
- **Integration role:** Windows platform icon engine implementation used by theme/icon resolution in Qt GUI.
- **Risks:** Hardcoded map has uncertain entries (`// unsure?`, commented missing icons), font glyph drift across Windows versions, private-use codepoints can regress with font changes.
- **Study notes:** Useful to diff against upstream icon naming coverage and audit missing/commented mappings.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsiconengine.h`
- **Purpose:** Declares `QWindowsIconEngine` subclass over `QFontIconEngine`.
- **Important symbols/config:** Overrides `key()`, `clone()`, `string()`, stores resolved glyphs in immutable `m_glyphs`.
- **Dependencies:** Qt private `qfonticonengine_p.h`.
- **Integration role:** Lightweight interface glue for Windows-specific glyph selection.
- **Risks:** Depends on private API stability (`QtGui/private`).
- **Study notes:** Minimal header; behavior is almost entirely data-driven in `.cpp`.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsinputcontext.cpp`
- **Purpose:** Implements Windows IME integration (composition lifecycle, candidate window positioning, reconversion, virtual keyboard visibility/caret handling).
- **Important symbols/config:** `QWindowsInputContext::startComposition/composition/endComposition/reset`, `handleIME_Request()` (`IMR_RECONVERTSTRING`), `handleInputLanguageChanged()`, hidden caret creation, locale tracking from keyboard layout.
- **Dependencies:** IMM32 APIs (`ImmGetContext`, `ImmGetCompositionString`, `ImmSetCandidateWindow`, `ImmAssociateContextEx`), Qt input method events, `QWindowsWindow`, high-DPI scaling.
- **Integration role:** Default `QPlatformInputContext` created by `QWindowsIntegration::initialize()` unless custom input context requested.
- **Risks:** IME sequencing/reentrancy (`m_endCompositionRecursionGuard`), buffer-size limits in local stack buffers for composition attributes/strings, locale/IME-specific quirks (Korean CTRL edge case, Japanese MSIME mouse message protocol).
- **Study notes:** Follow Windows message flow (`WM_IME_*`) and how it maps to `QInputMethodEvent` attributes/commit strings.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsinputcontext.h`
- **Purpose:** Declares Windows platform input context class and composition state container.
- **Important symbols/config:** `CompositionContext` struct, caret/bitmap members, IME lifecycle API (`startComposition`, `composition`, `endComposition`), IME request/language handlers.
- **Dependencies:** `QPlatformInputContext`, Win32 IME types (`RECONVERTSTRING`, `HWND`, `WPARAM/LPARAM`), Qt locale/object types.
- **Integration role:** Interface used by key/message handling path (`qwindowskeymapper`, window proc layer) to coordinate IME state.
- **Risks:** State correctness depends on strict message-order assumptions.
- **Study notes:** Keep in sync with `.cpp` for invariants around `m_compositionContext.hwnd/isComposing`.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsintegration.cpp`
- **Purpose:** Main Windows QPA integration object: parses plugin options, initializes platform subsystems, exposes capabilities, creates windows/GL contexts/themes/services, and handles app badge.
- **Important symbols/config:** `parseOptions()` (`fontengine=`, `dialogs=`, `gl=gdi`, `dpiawareness=`, `darkmode=` etc.), singleton `QWindowsIntegration::m_instance`, lazy static GL context with mutex, badge APIs with WinRT fallback.
- **Dependencies:** Broad: context/screen/theme/services/font DB/input context/keymapper/menu/clipboard/drag/accessibility/OpenGL tester/WinRT/COM.
- **Integration role:** Central orchestrator of Windows platform plugin behavior and factories (`createPlatformWindow`, `createPlatformOpenGLContext`, `createEventDispatcher`, `inputContext`, etc.).
- **Risks:** Option parsing silently toggles major runtime behavior; OpenGL renderer fallback complexity; DPI awareness one-time global side effects; badge path split across WinRT and Win32 may diverge visually/functionally.
- **Study notes:** Start from ctor + `initialize()`, then capability gates and lazy-subsystem getters for lifecycle understanding.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsintegration.h`
- **Purpose:** Declares `QWindowsIntegration` platform plugin class and exported options/capabilities API.
- **Important symbols/config:** `Options` enum bitmask (GL, dialogs, font backend, menus, AltGr, RTL), GL-native integration methods (`openGLModuleHandle`, context adoption), badge APIs.
- **Dependencies:** `QPlatformIntegration`, `QWindowsApplication`, optional OpenGL private interfaces.
- **Integration role:** Contract surface used by Qt GUI runtime to access Windows platform services.
- **Risks:** Option bit compatibility must match parser/consumers; includes private headers (`qopenglcontext_p.h`) in GL-enabled builds.
- **Study notes:** Pair with `.cpp` to map each virtual override to concrete subsystem and lifetime.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsinternalmimedata.cpp`
- **Purpose:** Implements lazy MIME access bridge from COM `IDataObject` to Qt `QInternalMimeData`.
- **Important symbols/config:** `hasFormat_sys`, `formats_sys`, `retrieveData_sys`; conversion delegated to `QWindowsMimeRegistry`.
- **Dependencies:** `QWindowsContext::mimeConverter()`, converter lookup (`converterToMime`), COM data object lifetime via virtual retrieval/release hooks.
- **Integration role:** Shared base behavior for clipboard and drag-and-drop MIME data providers.
- **Risks:** Correct COM object lifetime/release is subclass responsibility; conversion depends on registry coverage and preferred type mapping.
- **Study notes:** Read alongside `qwindowsclipboard.cpp`/DnD classes to see concrete `retrieveDataObject()` implementations.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsinternalmimedata.h`
- **Purpose:** Declares abstract Windows internal MIME adapter class.
- **Important symbols/config:** Pure virtual `retrieveDataObject()`, overridable `releaseDataObject()`, overrides for Qt MIME virtuals.
- **Dependencies:** Qt private `QInternalMimeData`, Win32 COM `IDataObject`.
- **Integration role:** Reusable abstraction layer for clipboard and drag/drop data retrieval.
- **Risks:** Subclasses must ensure thread/apartment-safe COM usage.
- **Study notes:** Small but central seam between Qt MIME API and native data objects.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowskeymapper.cpp`
- **Purpose:** Translates Win32 keyboard/appcommand messages into Qt key events, including layout-aware character mapping, modifiers, autorepeat tracking, dead key handling, AltGr/RTL/system-menu special cases.
- **Important symbols/config:** Huge `KeyTbl`/`CmdTbl`, `KeyboardLayoutItem` population via `ToUnicode`, `KeyRecorder` autorepeat logic, `translateKeyEvent(Internal)`, `possibleKeyCombinations()`, AltGr detection (`m_detectAltGrModifier`).
- **Dependencies:** Win32 input APIs/messages, `QWindowsInputContext` for IME composition checks, `QWindowSystemInterface` event dispatch.
- **Integration role:** Core keyboard path inside Windows event dispatch, feeding both text and shortcut/event layers.
- **Risks:** High complexity around dead keys/surrogates/IME interop; static global key recorder state; message peeking/removal can be fragile under hooks/filters; layout edge cases (Hebrew/RTL/AltGr) are easy regression points.
- **Study notes:** Follow control flow by message type (`WM_KEYDOWN/UP`, `WM_CHAR`, `WM_SYS*`, `WM_IME_*`, `WM_APPCOMMAND`) and track where events are consumed vs passed to DefWindowProc.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowskeymapper.h`
- **Purpose:** Declares Windows key mapping engine and native modifier bit schema.
- **Important symbols/config:** `KeyboardLayoutItem` with 9 Qt-key variants, `WindowsNativeModifiers` bitmask, toggles for RTL extensions and AltGr detection, key grabber support.
- **Dependencies:** `QPlatformKeyMapper`, Win32 `MSG/HWND`.
- **Integration role:** Interface used by Windows context/event loop to normalize native keys into Qt semantics.
- **Risks:** Layout cache validity (`dirty/exists`) and modifier bit conventions must stay aligned with `.cpp` logic.
- **Study notes:** Header documents the 8 modifier combinations model that drives map generation.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsmenu.cpp`
- **Purpose:** Implements native Win32 menu bar/menu/menu item wrappers for Qt platform menu APIs, including insertion/removal/visibility emulation, submenu wiring, popup tracking, and activation dispatch.
- **Important symbols/config:** `QWindowsMenuItem`, `QWindowsMenu`, `QWindowsPopupMenu`, `QWindowsMenuBar`; global `nextId`; traversal helpers (`findMenuItemById`, `findMenuByHandle`); dynamic property `_q_windowsNativeMenuBar`.
- **Dependencies:** Win32 menu APIs (`CreateMenu`, `InsertMenu`, `TrackPopupMenu`, `SetMenuItemInfo`), Qt platform menu abstractions, pixmap-to-HBITMAP conversion.
- **Integration role:** Bridges Qt menu model to native Windows menu UI and command routing (`WM_COMMAND` id lookup to `activated()` signals).
- **Risks:** Lifetime order is explicitly non-deterministic (Qt Quick vs Widgets), visibility emulation via remove/reinsert can reorder unexpectedly if indexes drift, icon DPI limitations (native menu bitmaps non-scaled).
- **Study notes:** Study destruction/removal paths and parent linkage (`m_parentMenuBar` vs `m_parentMenu`) to avoid dangling menu relationships.

---

### `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsmenu.h`
- **Purpose:** Declares native menu classes and their Qt platform-menu overrides.
- **Important symbols/config:** Ownership/navigation API (`parentMenu`, `subMenu`, `id`, `menuHandle`), popup notification statics, menu bar installation hooks.
- **Dependencies:** `qplatformmenu.h`, Win32 `HMENU/HBITMAP`, Qt object/signals.
- **Integration role:** Public internal contract used by window/context code to attach menus and dispatch commands.
- **Risks:** Mixed QObject/platform ownership across menus/items requires careful detach order.
- **Study notes:** Use with `.cpp` to map each setter to concrete Win32 mutation and side effects (`DrawMenuBar`, `forceNcCalcSize`).

