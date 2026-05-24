# Research: sources/graphics/xserver/hw/xwin/winclipboard/winclipboard.h

Source group: `group-022501-9b71e87db469`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `debug.c`
- **Purpose**: Minimal logging shim for `xwinclip`; provides formatted debug/error output to `stderr`.
- **Important symbols/config**:
  - `winDebug(const char *format, ...)`: prefixes logs with `xwinclip: `.
  - `ErrorF(const char *format, ...)`: compatibility-style error logger without prefix.
- **Dependencies**: `stdarg.h`, `stdio.h`, declarations in `internal.h`.
- **Integration role**: Central sink used throughout clipboard bridge code (`thread.c`, `wndproc.c`, `xevents.c`) for diagnostics.
- **Risks**:
  - No log level control or thread-safe serialization; output interleaving possible.
  - `winDebug` formatting cost always paid (no compile-time gating visible here).
- **Study notes**: `ErrorF` likely exists to match historical X server logging call sites and ease code sharing.

## `internal.h`
- **Purpose**: Private coordination header for the winclipboard subsystem.
- **Important symbols/config**:
  - Event result constants: `WIN_XEVENTS_SUCCESS/FAILED/NOTIFY_DATA/NOTIFY_TARGETS`.
  - Custom message: `WM_WM_QUIT`.
  - Utility: `ARRAY_SIZE`.
  - Shared structs:
    - `ClipboardAtoms` (cached X atoms).
    - `ClipboardWindowCreationParams` (Win window init payload).
    - `ClipboardConversionData` (target list + INCR accumulation).
  - Prototypes for text conversion, Win message pump, X event pump, selection-tracking helpers.
- **Dependencies**: XCB (`xproto`), X11 helper macros (`_X_ATTRIBUTE_PRINTF`, `BOOL`), Win32 headers via `Xwindows.h`.
- **Integration role**: Defines internal ABI between `thread.c`, `wndproc.c`, `xevents.c`, and text conversion/logging modules.
- **Risks**:
  - Tight coupling via shared mutable structs and global-style behaviors.
  - Uses Win and X types together, so portability is intentionally narrow.
- **Study notes**: Good map for subsystem entry points and data flow; start here when tracing call graph.

## `meson.build`
- **Purpose**: Build definition for static library `XWinclipboard` and executable `xwinclip`.
- **Important symbols/config**:
  - Library sources: `winclipboard.h`, `textconv.c`, `thread.c`, `wndproc.c`, `xevents.c`.
  - Executable sources: `xwinclip.c`, `debug.c`; links with `XWinclipboard`.
  - `c_args: '-DHAVE_XWIN_CONFIG_H'`.
  - Link args include `-lgdi32` and `-lpthread`.
  - Dependencies: `xcb`, `xcb-aux`, `xcb-icccm`, `xcb-xfixes`, `socket_dep`.
  - Manpage generation/install: `xwinclip.man -> xwinclip.1`.
- **Integration role**: Encodes module boundaries (library vs CLI wrapper) and required XCB/Win interop deps.
- **Risks**:
  - Platform/link assumptions (explicit `gdi32`, pthread) may need careful toolchain setup.
- **Study notes**: Build graph confirms `debug.c` is only in executable target, while core clipboard logic is in static lib.

## `textconv.c`
- **Purpose**: Normalize line endings during clipboard transfers between Unix/X11 and Windows formats.
- **Important symbols/config**:
  - `winClipboardDOStoUNIX(char *pszSrc, int iLength)`: in-place `\r\n -> \n`.
  - `winClipboardUNIXtoDOS(char **ppszData, int iLength)`: allocates new buffer when naked `\n` exists, converts to `\r\n`, frees old buffer.
- **Dependencies**: `stdlib.h`, `internal.h` (`winDebug`).
- **Integration role**:
  - Used before serving data to X clients and before posting to Win clipboard to preserve expected newline semantics.
- **Risks**:
  - `winClipboardUNIXtoDOS` does not check `malloc` result before use.
  - In-place DOS->UNIX logic dereferences `*pszSrc` after increment near end; behavior relies on trailing data/null assumptions.
- **Study notes**: Critical correctness detail for text fidelity; interacts with encoding conversion logic in `xevents.c`.

## `thread.c`
- **Purpose**: Main runtime loop creating X/Win message endpoints and multiplexing both event systems.
- **Important symbols/config**:
  - Constants: `WIN_CONNECT_RETRIES`, `WIN_CONNECT_DELAY` (defined but not used in shown code), window class/title names.
  - Globals: `g_hwndClipboard`, `xfixes_event_base`, `xfixes_error_base`.
  - `winClipboardProc(...)`: primary orchestrator.
  - `intern_atom(...)`: X atom helper.
  - `winClipboardCreateMessagingWindow(...)`: registers Win class and creates hidden message window.
  - `winClipboardWindowDestroy()`: sends `WM_WM_QUIT` to stop loop.
- **Dependencies**:
  - XCB core + aux + icccm + xfixes.
  - Win32 windowing/clipboard APIs.
  - `select()` + fd integration (`/dev/windows` path under `HAS_DEVWINDOWS`).
- **Integration role**:
  - Connects to X server, creates input-only X window, selects XFixes selection notifications, initializes selection tracking, runs alternating X/Win queue pumping.
- **Risks**:
  - `conn` cleanup path assumes initialized; failure-path robustness depends on `xcb_connect...` behavior.
  - Event loop uses very short timeout when not `HAS_DEVWINDOWS`; potential busy-wake overhead.
  - Some xcb calls unchecked (or checked only partially), so latent protocol errors may surface later.
- **Study notes**: This file defines lifecycle and shutdown semantics; start here for threading/event ownership model.

## `winclipboard.h`
- **Purpose**: Public interface for the clipboard bridge library used by CLI and potentially other XWin components.
- **Important symbols/config**:
  - `BOOL winClipboardProc(char *szDisplay, xcb_auth_info_t *auth_info);`
  - `void winFixClipboardChain(void);` (declared, implementation not in provided files).
  - `void winClipboardWindowDestroy(void);`
  - `extern BOOL fPrimarySelection;` toggle for PRIMARY monitoring.
- **Dependencies**: XCB and X11 `BOOL`.
- **Integration role**: Minimal API surface exposing runner + lifecycle hooks + runtime flag.
- **Risks**:
  - Declared `winFixClipboardChain` without local implementation suggests cross-file dependency not shown; easy to miss in partial research.
- **Study notes**: CLI (`xwinclip.c`) only uses `winClipboardProc` and `fPrimarySelection`.

## `wndproc.c`
- **Purpose**: Win32 message handler and synchronous bridge logic for clipboard render/update events.
- **Important symbols/config**:
  - `WIN_POLL_TIMEOUT` = 1 second.
  - `winProcessXEventsTimeout(...)`: pumps X events with bounded wait for notify data/targets.
  - `winClipboardWindowProc(...)`: handles `WM_CREATE`, `WM_CLIPBOARDUPDATE`, `WM_RENDERFORMAT`, shutdown, etc.
  - `winClipboardFlushWindowsMessageQueue(...)`: drains thread message queue, catches `WM_QUIT`.
- **Dependencies**: Win32 messaging/clipboard APIs, XCB selection APIs, internal event conversion helpers.
- **Integration role**:
  - On Win clipboard changes: reasserts X selection ownership (PRIMARY + CLIPBOARD), or releases when non-text formats.
  - On delayed rendering (`WM_RENDERFORMAT`): requests X selection targets/data, selects best target (`UTF8_STRING` > `STRING`), then relies on `xevents.c` to populate Win clipboard.
- **Risks**:
  - Fixed 1s timeout can fail under slow/blocked X clients; may force fake paste.
  - Static state (`conn`, `iWindow`, `atoms`, `fRunning`) assumes single messaging window/thread model.
  - `remainingTime` in timeout helper is reset each loop; timeout behavior is effectively per-iteration, not cumulative.
- **Study notes**: Key policy logic lives here (ownership transitions and render strategy), while byte conversion lives in `xevents.c`.

## `xevents.c`
- **Purpose**: X event processing engine for both directions of clipboard data transfer.
- **Important symbols/config**:
  - Selection ownership tracking:
    - `s_iOwners[]`, `lastOwnedSelectionIndex`, `MonitorSelection(...)`,
    - `winClipboardGetLastOwnedSelectionAtom(...)`,
    - `winClipboardInitMonitoredSelections()`.
  - Transfer handlers:
    - `winClipboardSelectionNotifyTargets(...)`
    - `winClipboardSelectionNotifyData(...)` (includes INCR receive path and Windows clipboard write)
    - `winClipboardFlushXEvents(...)` main dispatcher.
  - `fPrimarySelection` global toggle.
- **Dependencies**:
  - XCB core + xfixes event types.
  - Win32 clipboard and Unicode conversion APIs (`MultiByteToWideChar`, `WideCharToMultiByte`, `GlobalAlloc`, `SetClipboardData`, etc.).
  - `textconv.c` newline conversion helpers.
- **Integration role**:
  - Handles X `SelectionRequest` when xwinclip owns selection (serves Win clipboard data to X clients).
  - Handles X `SelectionNotify` after xwinclip requests data from external X owner (writes into Win clipboard).
  - Handles XFixes owner-change notifications to claim/advertise Windows clipboard formats.
- **Risks**:
  - INCR support is asymmetric: receives INCR for X->Windows, but does not send INCR for Windows->X (also documented in man page).
  - Multiple places note incomplete/unsupported encoding (`COMPOUND_TEXT`).
  - Some memory/error paths are best-effort and can leak/partially fail under allocation or clipboard API errors.
  - Uses synchronous clipboard open/close patterns that can fail under contention.
- **Study notes**: Most protocol complexity and edge-case handling is here; this is the core correctness hotspot.

## `xwinclip.c`
- **Purpose**: CLI entrypoint for standalone `xwinclip` process.
- **Important symbols/config**:
  - Parses `-display` / `--display`.
  - Parses `-noprimary` to set global `fPrimarySelection = 0`.
  - Calls `winClipboardProc(pszDisplay, NULL)`.
- **Dependencies**: Standard C libs and `winclipboard.h`.
- **Integration role**: Thin wrapper around library; controls runtime behavior via arguments.
- **Risks**:
  - Unknown args cause immediate exit.
  - No explicit error propagation from `winClipboardProc` to exit status in shown code.
- **Study notes**: Useful for reproductions/tests: primary-selection monitoring can be disabled at startup.

## `xwinclip.man`
- **Purpose**: User-facing behavior and limitations documentation.
- **Important symbols/config**:
  - Requires running XWin with `-noclipboard`; warns not to run concurrently with built-in clipboard integration.
  - Documents options: `-display`, `-noprimary`.
  - States text-only support.
  - Explicitly documents INCR limitation (only X -> Windows).
  - Describes synchronous `WM_RENDER*FORMAT` + 1s timeout compromise.
- **Dependencies/Integration role**: Operational contract between tool and XWin runtime configuration.
- **Risks (documented)**:
  - Tcl/Tk PRIMARY ownership/timestamp behavior may break change detection.
  - Missing automatic detection of XWin internal clipboard integration.
- **Study notes**: Man page aligns with code-observed constraints; good checklist for known behavioral edge cases.

