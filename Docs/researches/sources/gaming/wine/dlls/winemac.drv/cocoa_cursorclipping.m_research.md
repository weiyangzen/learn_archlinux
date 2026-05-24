# Research: sources/gaming/wine/dlls/winemac.drv/cocoa_cursorclipping.m

Source group: `group-019746-9b257bed5488`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/winemac.drv/.gitattributes`
- **Purpose:** Configures Git diff driver for Objective-C sources in this directory.
- **Important symbols/configuration:** `*.m diff=objc`, `*.h diff=objc`.
- **Dependencies:** Relies on Git’s configured `objc` diff driver behavior.
- **Integration role:** Improves review/readability of Cocoa/ObjC changes in `winemac.drv`.
- **Risks:** None at runtime; only affects developer tooling.
- **Study notes:** Useful when auditing patches touching mixed C/ObjC headers and implementations.

## FILE: `sources/gaming/wine/dlls/winemac.drv/Makefile.in`
- **Purpose:** Build manifest for the macOS Wine driver module.
- **Important symbols/configuration:** `MODULE=winemac.drv`, `UNIXLIB=winemac.so`, `IMPORTS`, `DELAYIMPORTS`, `UNIX_LIBS` (AppKit/Carbon/CoreVideo/Foundation/IOKit/Metal/OpenGL/QuartzCore/Security), full `SOURCES` list.
- **Dependencies:** Wine core DLL imports plus macOS frameworks.
- **Integration role:** Defines linkage boundary between Win32-facing driver code and Cocoa/macOS backend.
- **Risks:** Framework/API compatibility drift across macOS SDKs; missing framework symbols can break build/runtime.
- **Study notes:** This file is the quickest map of subsystem coverage (clipboard, events, display, OpenGL, Vulkan, systray, etc.).

## FILE: `sources/gaming/wine/dlls/winemac.drv/clipboard.c`
- **Purpose:** Win32 clipboard manager for macOS pasteboard interoperability.
- **Important symbols/configuration:** `WINE_CLIPFORMAT`, `format_list`, `builtin_format_ids`, `builtin_format_names`, `registered_name_type_prefix`, `CLIPBOARD_UPDATE_DELAY`, `macdrv_ClipboardWindowProc`, `macdrv_UpdateClipboard`.
- **Dependencies:** Win32 clipboard APIs (`NtUser*`), Wine server helpers, CoreFoundation pasteboard bridge (`macdrv_copy_pasteboard_*`, `macdrv_set_pasteboard_data`), path conversion helpers.
- **Integration role:** Maps Win32 clipboard formats/types to macOS UTIs, synthesizes alternate formats (BMP↔DIB, UTF8/UTF16↔CF_UNICODETEXT, NSFilenames↔HDROP, HTML fragment handling), and synchronizes ownership across systems.
- **Risks:**  
  - Conversion edge cases can corrupt or drop data (HTML offsets, newline normalization, path conversion failures).  
  - Potential unsafe path in `get_format_entries()` if import fails but size/data assumptions are still used.  
  - Timer/ownership races between Win32 clipboard and macOS pasteboard.
- **Study notes:** Focus on ownership flow: `WM_CLIPBOARDUPDATE` -> `set_mac_pasteboard_types_from_win32_clipboard()` and reverse path `grab_win32_clipboard()`/`set_win32_clipboard_formats_from_mac_pasteboard()`.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_app.h`
- **Purpose:** Declares central Cocoa app/controller classes and shared app-level interfaces.
- **Important symbols/configuration:** `WineApplicationController`, `WineApplication`, `WineApplicationEventWakeQuery`, `ERR(...)`, thread helpers `OnMainThreadAsync`, error logging APIs.
- **Dependencies:** AppKit, `macdrv_cocoa.h`, `WineEventQueue`, `WineWindow`, cursor clipping protocol.
- **Integration role:** Defines API surface for app activation, event queue registration, cursor/window/display/input management used by the rest of the driver.
- **Risks:** Large cross-cutting state object; correctness depends on strict main-thread and lock discipline.
- **Study notes:** Treat this as the contract for `cocoa_app.m`; it exposes most coordination points with other modules.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_app.m`
- **Purpose:** Implements the main Cocoa controller and global app behavior for Wine windows/events/input/display state.
- **Important symbols/configuration:** `WineApplicationController` singleton, distributed activation notification keys, window-level management, fullscreen capture handling, mouse/cursor pipeline, IME/input-source tracking, app lifecycle delegate methods.
- **Dependencies:** AppKit, Carbon/TIS keyboard APIs, CoreGraphics display/cursor APIs, `WineEventQueue`, `WineWindow`, cursor clipping handlers, global driver flags (`retina_on`, `capture_displays_for_fullscreen`, etc.).
- **Integration role:** Central orchestrator: receives native Cocoa events, translates/postes `macdrv_event`s, coordinates activation/focus, display mode transitions, clipping, cursor, and high-level app lifecycle.
- **Risks:**  
  - Heavy OS-version conditional behavior (Sonoma activation APIs, deprecated APIs).  
  - Complex event ordering/state transitions can produce focus/input glitches.  
  - Display capture/mode restore paths are failure-sensitive and cross-process race-prone.
- **Study notes:** Trace from `WineApplication.sendEvent:` -> `handleEvent:` -> queue posting; then separately study activation/fullscreen branches for regressions.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_clipboard.m`
- **Purpose:** Cocoa-side pasteboard operations used by `clipboard.c`.
- **Important symbols/configuration:** `owned_change_count`, `change_count`, `BitmapOutputTypeMap`, `OwnershipSentinel`, functions `macdrv_copy_pasteboard_types/data`, `macdrv_clear_pasteboard`, `macdrv_set_pasteboard_data`.
- **Dependencies:** AppKit `NSPasteboard`, `NSBitmapImageRep`, main-thread dispatch via `OnMainThread`.
- **Integration role:** Thin bridge that performs safe main-thread pasteboard reads/writes and on-demand bitmap transcoding support.
- **Risks:**  
  - Change-count ownership heuristic can misclassify ownership during concurrent clipboard churn.  
  - Bitmap transcode path depends on macOS image rep support/availability.
- **Study notes:** Ownership sentinel strategy is key to avoiding feedback loops when Wine itself updates pasteboard.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_cursorclipping.h`
- **Purpose:** Declares cursor clipping abstraction and two implementations.
- **Important symbols/configuration:** `WineClipCursorHandler` protocol, `WineEventTapClipCursorHandler`, `WineConfinementClipCursorHandler`, optional `setCursorPosition:`.
- **Dependencies:** AppKit/CoreGraphics.
- **Integration role:** Allows runtime strategy switch between event-tap clipping and NSWindow confinement clipping.
- **Risks:** API differences across macOS versions; confinement approach has geometric limitations.
- **Study notes:** Protocol boundary keeps `cocoa_app.m` mostly implementation-agnostic.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_cursorclipping.m`
- **Purpose:** Implements cursor clipping behavior for games/apps requiring confined pointer semantics.
- **Important symbols/configuration:** `clip_cursor_location`, retina rect scaling, `WarpRecord`, event tap callback, undocumented `-setMouseConfinementRect:` path.
- **Dependencies:** Quartz event taps, cursor warping APIs, AppKit window APIs (including undocumented confinement API).
- **Integration role:** Enforces Win32-like clip rectangle and reconciles event deltas/positions after warps.
- **Risks:**  
  - Event-tap mode can require Accessibility permissions and may be disabled by system timeout/user input.  
  - Confinement mode is undocumented and window-bound; clipping may fail when region/window relationship is unfavorable.
- **Study notes:** Understand why warp delta compensation exists; without it, relative movement becomes incorrect.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_display.m`
- **Purpose:** Enumerates GPUs/adapters/monitors and provides monitor metadata (including EDID synthesis fallback).
- **Important symbols/configuration:** GPU discovery via Metal/IOKit, `integrated_gpu_id`/`dedicated_gpu_id`, adapter/monitor list builders, EDID fetch (`DCPAVServiceProxy`, `IODisplayEDID`) and `generate_edid`.
- **Dependencies:** AppKit screens, CoreGraphics display APIs, IOKit registry, optional Metal registry IDs, dynamic symbol lookup via `dlopen/dlsym`.
- **Integration role:** Supplies hardware topology and display geometry data to Wine’s display/adapter abstraction.
- **Risks:**  
  - Heuristic GPU hiding/primary selection may misrepresent hybrid systems.  
  - Private/underdocumented EDID paths may break with OS changes.  
  - Generated EDID is synthetic and may not perfectly match real monitor capabilities.
- **Study notes:** Primary path is Metal-first; IOKit fallback exists for older/32-bit scenarios.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_event.h`
- **Purpose:** Declares event queue abstractions and main-thread dispatch utilities.
- **Important symbols/configuration:** `WineEventQueue`, query flags (`WineQueryProcessEvents`, `WineQueryNoPreemptWait`), `OnMainThread`, event allocation/retain APIs.
- **Dependencies:** AppKit, `macdrv_cocoa.h`, Wine window/event structures.
- **Integration role:** Core contract for cross-thread event delivery between Cocoa main thread and Wine threads.
- **Risks:** Contract misuse can deadlock or starve event processing.
- **Study notes:** Pair this with `cocoa_event.m` to understand query/wakeup semantics.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_event.m`
- **Purpose:** Implements event queue, event/query lifetime management, and hotkey registration/dispatch.
- **Important symbols/configuration:** per-thread `WineEventQueue`, pipe + `kqueue` signaling, event coalescing for mouse moves, `deliver` countdown semantics, Carbon hotkey plumbing.
- **Dependencies:** POSIX (`pipe`, `fcntl`, `read/write`), BSD `kqueue`, AppKit, Carbon HotKey APIs, app controller wait loop.
- **Integration role:** Fundamental async plumbing used by nearly every Cocoa-side subsystem to post and consume `macdrv_event`s safely.
- **Risks:**  
  - Synchronization bugs can drop or reorder events.  
  - `OnMainThread` behavior differs depending on queue presence; misuse can deadlock.  
  - Hotkey registration collisions and lifecycle leaks are failure points.
- **Study notes:** The `deliver` field and query completion wake event (`WineApplicationEventWakeQuery`) are central for understanding event fan-out and blocking calls.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_main.m`
- **Purpose:** Bootstraps Cocoa application mode on Wine’s main thread.
- **Important symbols/configuration:** `macdrv_start_cocoa_app`, `run_cocoa_app`, startup lock states `COCOA_APP_NOT_RUNNING/COCOA_APP_RUNNING`, tickcount/uptime calibration.
- **Dependencies:** AppKit run loop, Mach time APIs, `WineApplicationController`.
- **Integration role:** One-time transition point that creates NSApp (if needed), attaches controller, and starts `[NSApp run]`.
- **Risks:** Startup handshake timeout/failure leaves driver partially initialized; function relies on main run loop responsiveness.
- **Study notes:** Time adjustment initialized here is later used to map Cocoa timestamps to Win32 tick time.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_opengl.h`
- **Purpose:** Declares custom `NSOpenGLContext` subclass for Wine-specific drawable lifecycle handling.
- **Important symbols/configuration:** `WineOpenGLContext`, `latentView`, `needsUpdate`, `needsReattach`, `backing_size`.
- **Dependencies:** AppKit OpenGL classes.
- **Integration role:** Encapsulates state needed to manage context/view transitions and backing-size-sensitive behavior.
- **Risks:** Depends on deprecated NSOpenGL APIs and subtle view/context ownership semantics.
- **Study notes:** Minimal header; key behavior is in implementation.

## FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_opengl.m`
- **Purpose:** Implements OpenGL context creation, current binding, update/flush, and drawable/view attachment strategy.
- **Important symbols/configuration:** dummy offscreen view workaround, `clearDrawableLeavingSurfaceOnScreen`, backing-size control via CGL surface parameters, `latentView` staging, `needsUpdate/needsReattach`.
- **Dependencies:** OpenGL/CGL, AppKit, main-thread helper and view/context tracking hooks (`macdrv_add/remove_view_opengl_context`).
- **Integration role:** Bridges Wine GL context lifecycle to Cocoa constraints while minimizing surface destruction/flicker and handling resize/retina backing changes.
- **Risks:**  
  - Relies on deprecated OpenGL stack and behavior quirks across macOS versions.  
  - Surface/backing-size mismatch paths are fragile and can produce rendering artifacts.
- **Study notes:** The latent-view + dummy-view pattern is a targeted workaround for NSOpenGL surface ordering side effects.

