# Research: sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsnativeinterface.cpp

Source group: `group-014631-ad128fac8d67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsmimeregistry.cpp`
- **Purpose:** Core Windows clipboard/drag-drop MIME bridge. Implements multiple `QWindowsMimeConverter` subclasses and COM `FORMATETC/STGMEDIUM` data marshaling.
- **Important symbols/config:** `QWindowsMimeText`, `QWindowsMimeURI`, `QWindowsMimeHtml`, `QWindowsMimeImage` (`#if QT_CONFIG(imageformat_bmp)`), `QBuiltInMimes`, `QLastResortMimes`; helpers `setData/getData/canGetData`; custom MIME prefix `application/x-qt-windows-mime;value="..."`.
- **Dependencies:** Win32/OLE (`IDataObject`, `HGLOBAL`, `IStream`, clipboard formats like `CF_DIB`, `CF_HDROP`), Qt GUI/Core MIME APIs, `QInternalMimeData`.
- **Integration role:** Used by `QWindowsMimeRegistry` to select converters both directions (Qt `QMimeData` <-> Windows clipboard/drag payload).
- **Risks:** Untrusted clipboard payload parsing (HTML header offsets, DIB/image decoding); complex `tymed` branching (`HGLOBAL` vs `ISTREAM`) can regress compatibility; many format-specific edge cases (Office/Explorer workarounds).
- **Study notes:** Initialization order in `ensureInitialized()` matters (later converters win due reverse iteration). Image path prioritizes alpha-safe formats (`CF_PNG`, `CF_DIBV5`) with bug-specific handling.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsmimeregistry.h`
- **Purpose:** Registry facade managing converter list and dispatch.
- **Important symbols:** `converterToMime`, `converterFromMime`, `allMimesForFormats`, `allFormatsForMime`, `registerMimeType`, `clipboardFormatName`.
- **Dependencies:** `QWindowsMimeConverter`, Win32 `FORMATETC`/`IDataObject`, Qt `QMimeData`.
- **Integration role:** Central service used by clipboard/OLE code (`QWindowsOleDataObject`) and platform integration.
- **Risks:** Mutable global-like state (`m_mimes`, lazy init) plus ownership split (`m_internalMimeCount`) is easy to misuse in extensions.
- **Study notes:** Only internal converters are deleted in destructor; externally registered converters must be managed by caller.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsnativeinterface.cpp`
- **Purpose:** Exposes selected native handles/resources via `QPlatformNativeInterface`.
- **Important symbols:** `resourceType()` key map (`handle`, `getdc`, `releasedc`, `vkSurface`, etc.); `nativeResourceForWindow/Screen/Cursor/Integration`.
- **Dependencies:** `QWindowsWindow`, `QWindowsScreen`, `QWindowsIntegration`, optional OpenGL/Vulkan paths.
- **Integration role:** Supports app/native interop APIs querying HWND/HDC/module handles.
- **Risks:** String-key API is brittle; wrong keys only warn at runtime. `vkSurface` returns pointer-to-handle storage (subtle API expectation).
- **Study notes:** Context-level native resources are currently mostly unimplemented (`nativeResourceForContext` warns).

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsnativeinterface.h`
- **Purpose:** Declaration of Windows native resource provider.
- **Important symbols:** Overrides for integration/window/screen/cursor/context resources.
- **Dependencies:** `QPlatformNativeInterface`.
- **Integration role:** Plugin entry point for `QGuiApplication::platformNativeInterface()`.
- **Risks:** Contract is key-string driven; caller must know exact keys and lifetimes.
- **Study notes:** Header docs list only core keys; implementation has additional ones (e.g., `vkSurface`, `glhandle`).

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsole.cpp`
- **Purpose:** COM `IDataObject` and `IEnumFORMATETC` implementation for Qt drag/drop and clipboard.
- **Important symbols:** `QWindowsOleDataObject`, `QWindowsOleEnumFmtEtc`, `CF_PERFORMEDDROPEFFECT` capture.
- **Dependencies:** OLE COM interfaces, `QWindowsMimeRegistry`, `QMimeData`, `QComObject`.
- **Integration role:** Windows shell/target apps call this object to enumerate/request exported formats; Qt reads performed drop effect back.
- **Risks:** COM memory ownership and format-copy logic are sensitive; potential bug in `copyFormatEtc()` (`Alloc` result not assigned before memcpy/free path) deserves audit.
- **Study notes:** Most advisory and canonical-format COM methods intentionally unsupported (`E_NOTIMPL`/`OLE_E_ADVISENOTSUPPORTED`).

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsole.h`
- **Purpose:** Declarations for OLE data object/enumerator wrappers.
- **Important symbols:** `releaseQt()`, `reportedPerformedEffect()`, `copyFormatEtc`.
- **Dependencies:** `qt_windows.h`, `objidl.h`, `QComObject`.
- **Integration role:** Bridges Qt-side `QMimeData` with COM transport interfaces.
- **Risks:** Lifetime split (`QPointer<QMimeData>`) means COM calls after Qt release must handle null safely.
- **Study notes:** `QWindowsOleEnumFmtEtc` stores heap-allocated `FORMATETC` copies.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsopenglcontext.h`
- **Purpose:** Abstract interfaces for Windows GL backend factories/contexts.
- **Important symbols:** `QWindowsStaticOpenGLContext::create()`, `createContext(...)`, `moduleHandle()`, `supportsThreadedOpenGL()`, optional surface hooks.
- **Dependencies:** Qt OpenGL abstractions, Win32 `HGLRC/HWND`.
- **Integration role:** Enables backend-specific implementations (WGL/EGL/etc.) behind common plugin contract.
- **Risks:** Backend implementers must honor native handle semantics and threading constraints.
- **Study notes:** `QWindowsOpenGLContext` exposes optional `nativeDisplay/nativeConfig` for backends that need them.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsopengltester.cpp`
- **Purpose:** Detects GPU/driver capabilities and chooses renderer policy (desktop GL vs software) with blacklist features.
- **Important symbols/config:** `GpuDescription::detect/detectAll`, `QWindowsOpenGLTester::requestedRenderer/supportedRenderers/testDesktopGL`; env vars `QT_OPENGL`, `QT_OPENGL_BUGLIST`, `QT_NO_OPENGL_BUGLIST`; app attributes `AA_UseDesktopOpenGL`, `AA_UseSoftwareOpenGL`.
- **Dependencies:** Direct3D9 adapter queries, Win32 display APIs, `QOpenGLConfig` feature blacklist JSON.
- **Integration role:** Startup-time renderer decision for Windows platform plugin.
- **Risks:** Hardware probing can fail on unusual drivers/VMs; blacklist file resolution affects behavior; `testDesktopGL()` does real context creation (startup cost).
- **Study notes:** Cache keyed by `QOpenGLConfig::Gpu` avoids repeated probing; special AMD multi-GPU workaround sets `gpuSuitableScreen`.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsopengltester.h`
- **Purpose:** Public declarations for GPU description and renderer decision flags.
- **Important symbols:** `Renderer` bitmask (`DesktopGl`, `SoftwareRasterizer`, `DisableRotationFlag`, `DisableProgramCacheFlag`).
- **Dependencies:** Qt core types (`QVersionNumber`, `QFlags`).
- **Integration role:** Consumed by Windows integration during graphics backend selection.
- **Risks:** Flag combination semantics must be preserved by callers.
- **Study notes:** `supportedRenderers()` takes requested preference and returns effective allowed set.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowspointerhandler.cpp`
- **Purpose:** Central translation layer from Win32 pointer/mouse/pen/touch messages into Qt input events.
- **Important symbols/config:** `translatePointerEvent`, `translateMouseEvent`, `translateTouchEvent`, `translatePenEvent`; capture/enter/leave state trackers; uses `Qt::AA_CompressHighFrequencyEvents` and `Qt::AA_CompressTabletEvents`.
- **Dependencies:** Pointer APIs (`GetPointer*`), `QWindowSystemInterface`, `QWindowsWindow/QWindowsScreen/QWindowsContext`.
- **Integration role:** Feeds Qt event system with normalized mouse, touch, wheel, non-client, and pen/tablet events.
- **Risks:** Large state machine (capture, hover, synthesis filtering) can cause missed/duplicate transitions if modified carelessly; synthesized mouse-from-touch/pen filtering is platform-sensitive.
- **Study notes:** Handles historical frames when compression disabled; explicitly patches title-bar press/release mismatch and activation edge cases.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowspointerhandler.h`
- **Purpose:** Pointer handler state/entry-point declaration.
- **Important symbols:** touch device lifecycle, `windowUnderMouse`, `clearEvents`, `queryMouseButtons`.
- **Dependencies:** `QWindowSystemInterface`, Win32 message types.
- **Integration role:** Owned by platform context/window proc dispatch.
- **Risks:** Stateful members (`m_windowUnderPointer`, `m_previousCaptureWindow`, touch maps) require strict single-threaded GUI usage.
- **Study notes:** Conditional tablet-device tracking is compiled under `QT_CONFIG(tabletevent)`.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsscreen.cpp`
- **Purpose:** Monitor discovery, metadata/color-space extraction, screen-change synchronization, and screenshot support.
- **Important symbols/config:** `QWindowsScreenData`, `monitorData()`, `resolveColorSpace()`, `QWindowsScreenManager::handleScreenChanges`; observer window for `WM_DISPLAYCHANGE`; registry notifiers for ICM profile changes.
- **Dependencies:** Win32 monitor/displayconfig/setupapi/ICM APIs, optional WinRT advanced color path, `QWindowSystemInterface`, `QWindowsTheme`.
- **Integration role:** Maintains Qt screen list and emits geometry/DPI/orientation/refresh/color updates to Qt GUI.
- **Risks:** Complex OS API interactions and dynamic topology changes (dock/undock/lock screen) are race-prone; fallback logic for DPI/color profiles may diverge from compositor reality.
- **Study notes:** Handles cloned displays with concatenated EDID metadata; preserves lock-screen behavior to avoid unnecessary window churn.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsscreen.h`
- **Purpose:** Definitions for screen data, per-screen platform object, and screen manager.
- **Important symbols:** `QWindowsScreenData::Flags`, `QWindowsScreen` getters/`handleChanges`, `QWindowsScreenManager` add/remove/change pipeline.
- **Dependencies:** `QPlatformScreen`, Windows handles, `QWinRegistryNotifier`.
- **Integration role:** Primary screen abstraction layer used throughout the Windows QPA plugin.
- **Risks:** `deviceIndex` and name composition affect user-visible identifiers; manager must keep ordering/primary-screen invariants.
- **Study notes:** `baseDpi` static default is 96.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsservices.cpp`
- **Purpose:** Implements URL/document opening via Windows shell and mail client invocation.
- **Important symbols/config:** `openUrl`, `openDocument`, `openWebBrowser`, `shellExecute`, `mailCommand`, `launchMail`; uses registry for `mailto` handler and browser executable.
- **Dependencies:** `ShellExecute`, `AssocQueryString`, `CreateProcess`, registry helpers, COM init helper.
- **Integration role:** Backend for `QDesktopServices` platform actions on Windows.
- **Risks:** Explicit external process execution (security-sensitive by nature); command-template handling for mail clients can fail on malformed registry command lines.
- **Study notes:** Shell calls run in worker thread to avoid event-loop reentrancy issues; local files with fragments route via browser workaround.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowsservices.h`
- **Purpose:** Windows `QPlatformServices` subclass declaration.
- **Important symbols:** `openUrl`, `openDocument`.
- **Dependencies:** QPA services interface.
- **Integration role:** Injected into platform integration for desktop service requests.
- **Risks:** None beyond implementation behavior in `.cpp`.
- **Study notes:** Minimal facade header.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowssessionmanager.cpp`
- **Purpose:** Windows session manager behavior for shutdown/session-save interactions.
- **Important symbols:** `allowsInteraction`, `allowsErrorInteraction`, `release`, `cancel`.
- **Dependencies:** `QPlatformSessionManager`.
- **Integration role:** Controls app interaction blocking/cancel flags during session handling.
- **Risks:** Very lightweight; correctness depends on callers honoring `isActive`/block flags.
- **Study notes:** `allows*()` always returns true and clears block state.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowssessionmanager.h`
- **Purpose:** Declaration of Windows-specific session manager state.
- **Important symbols:** `blocksInteraction`, `isInteractionBlocked`, `wasCanceled`, `setActive`.
- **Dependencies:** QPA session manager base.
- **Integration role:** State holder used by Windows event/session lifecycle code.
- **Risks:** Mutable booleans, no synchronization; intended for main-thread lifecycle use.
- **Study notes:** Marked internal/unstable QPA API.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowssystemtrayicon.cpp`
- **Purpose:** Native system tray icon implementation (icon lifecycle, messages, menus, balloon notifications).
- **Important symbols/config:** hidden message window + wndproc, `sendTrayMessage`, `winEvent`, `MYWM_TASKBARCREATED`, `Shell_NotifyIconGetRect`.
- **Dependencies:** Shell API, Win32 window class registry, `QWindowsPopupMenu`, `QWindowSystemInterface`.
- **Integration role:** Backend for `QSystemTrayIcon` on Windows.
- **Risks:** Explorer restarts/taskbar state changes require robust re-add path; static HWND->instance map assumes GUI-thread discipline.
- **Study notes:** Handles Windows 10/11 geometry quirks for hidden icons; context menu path updates `lastCursorPosition` explicitly.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowssystemtrayicon.h`
- **Purpose:** Declaration of tray icon platform class.
- **Important symbols:** `init/cleanup/updateIcon/updateToolTip/showMessage`, `winEvent`.
- **Dependencies:** `QPlatformSystemTrayIcon`, Win32 icon/window handles.
- **Integration role:** Exposed to higher Qt GUI layer for tray operations.
- **Risks:** Resource handle lifecycle (`HICON`, `HWND`) is implementation-critical.
- **Study notes:** `updateMenu()` no-op; menu object is created lazily and externally owned.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowstabletsupport.cpp`
- **Purpose:** Legacy WinTab-based tablet support (separate from WM_POINTER path), including proximity/packet translation.
- **Important symbols/config:** `QWindowsWinTab32DLL` dynamic function table, `QWindowsTabletSupport::create`, packet queue sizing, mode/state (`PenMode/MouseMode`, `PenUp/Proximity/Down`), coordinate/pressure/tilt conversions.
- **Dependencies:** `wintab32.dll`, WinTab structs (`PACKET`, `LOGCONTEXT`), `QWindowSystemInterface`, `QWindowsCursor`.
- **Integration role:** Provides stylus/airbrush/puck event stream for devices/drivers using WinTab.
- **Risks:** Dynamic driver behavior and device-specific mappings are fragile; heuristic pen-vs-mouse mode detection (`absoluteRange`) can misclassify; button-map quirks are driver-dependent.
- **Study notes:** Per-physical-device data shared across pointer variants; enters/leaves proximity explicitly and may clone device instances by pointer type.

## `sources/desktop/qtbase/src/plugins/platforms/windows/qwindowstabletsupport.h`
- **Purpose:** WinTab tablet support declarations and shared device-data model.
- **Important symbols:** `QWindowsWinTab32DLL` function pointers, `QWindowsTabletDeviceData`, `QWinTabPointingDevice`, `QWindowsTabletSupport` lifecycle and translation APIs.
- **Dependencies:** `wintab.h`, Qt pointing device APIs.
- **Integration role:** Defines the abstraction used by Windows context to process WinTab messages.
- **Risks:** Function-pointer initialization and capability inference must stay aligned with driver/runtime behavior.
- **Study notes:** Compiled only when `QT_REQUIRE_CONFIG(tabletevent)` is enabled.

