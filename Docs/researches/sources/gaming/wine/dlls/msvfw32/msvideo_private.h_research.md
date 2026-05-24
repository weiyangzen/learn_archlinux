# Research: sources/gaming/wine/dlls/msvfw32/msvideo_private.h

Source group: `group-019190-b5e8a097a6f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvfw32/Makefile.in`
- **Purpose**: Build definition for `msvfw32.dll` (Video for Windows compatibility DLL in Wine).
- **Important symbols/configuration**:
  - `MODULE = msvfw32.dll`
  - `IMPORTLIB = msvfw32`
  - `IMPORTS = winmm version comctl32 user32 gdi32 advapi32`
  - `SOURCES = drawdib.c mciwnd.c msvfw32.rc msvideo_main.c`
- **Dependencies**: Pulls multimedia (`winmm`), UI/controls (`user32`, `comctl32`), drawing (`gdi32`), versioning, registry/security APIs (`advapi32`).
- **Integration role**: Declares compilation and link surface for all exported VFW/MCI functionality in this module.
- **Risks**: Missing source in list or wrong import set would silently break runtime API coverage or loader resolution.
- **Study notes**: Good map for code ownership boundaries: DrawDib path, MCI window path, compressor core, resources.

## `sources/gaming/wine/dlls/msvfw32/drawdib.c`
- **Purpose**: Implements DrawDib APIs (`DrawDibOpen/Begin/Draw/End/...`) for frame decompression and blitting.
- **Important symbols/configuration**:
  - `WINE_HDD` state object tracks HDC, source/dest sizes, codec handle (`HIC`), output format, DIB section, palette.
  - Global handle table via linked list: `HDD_FirstHdd`, `HDD_HandleRef`, `MSVIDEO_GetHddPtr()`.
  - Reopen logic in `DrawDibDraw()` when draw context/format changes.
  - Uses `ICOpen`/`ICDecompress*` for compressed input and direct memcpy path for `BI_RGB`.
- **Dependencies**: `vfw.h` codec APIs, GDI (`CreateDIBSection`, `StretchBlt`, palettes), user/window DC behavior.
- **Integration role**: Runtime draw pipeline bridge between encoded frame buffers and on-screen GDI output.
- **Risks**:
  - Explicit FIXME/stub coverage: flags ignored, palette handling incomplete, several APIs stubbed (`Start/Stop/GetBuffer/Time/...`).
  - Not handling inverted DIBs (`biHeight <= 0`) in uncompressed path.
  - Global linked-list handle storage is not synchronized (thread-safety concern).
- **Study notes**: Key behavior to validate is “auto-rebegin on parameter drift” and codec fallback path correctness.

## `sources/gaming/wine/dlls/msvfw32/mciwnd.c`
- **Purpose**: Implements MCIWnd class creation and message handling (`MCIWndCreate*`, `MCIWndRegisterClass`, large `MCIWndProc`).
- **Important symbols/configuration**:
  - `MCIWndInfo` holds window style, MCI device ID, alias, mode/position, timers, name, owner HWND, zoom.
  - Registers global class `MCIWndClass` with `CS_GLOBALCLASS`.
  - UI controls: play/stop button, menu button, trackbar (`CTL_*` IDs).
  - Handles many `MCIWNDM_*` messages (open/play/status/time format/style/timers/zoom/etc.) and selected `MCI_*` commands.
- **Dependencies**: MCI command APIs (`mciSendCommandW`, `mciSendString*`), common controls trackbar, driver APIs, User/GDI windowing.
- **Integration role**: High-level embeddable media-player control wrapper on top of MCI devices.
- **Risks**:
  - Large unimplemented surface (`FIXME` for many `MCIWNDM_` and `MCI_` commands).
  - Heavy ANSI/Unicode conversions and ownership-sensitive allocations/freeing in message paths.
  - Timer/state synchronization complexity can cause stale UI state or reentrancy edge cases.
- **Study notes**: Focus on `MCIWNDM_OPENW` flow; it drives alias setup, device open fallback, window binding, trackbar range, notifications.

## `sources/gaming/wine/dlls/msvfw32/msvfw32.rc`
- **Purpose**: Resource script for VFW UI strings and compressor-selection dialog.
- **Important symbols/configuration**:
  - `STRINGTABLE`: `IDS_FULLFRAMES`.
  - Dialog `ICM_CHOOSE_COMPRESSOR` with controls for compressor list, configure/about, quality, keyframe, data rate.
  - Includes `msvideo_private.h` for control/resource IDs.
- **Dependencies**: Consumed by `ICCompressorChoose()` dialog logic in `msvideo_main.c`.
- **Integration role**: Supplies UI assets for codec selection workflow.
- **Risks**: Dialog exposes controls that code partially disables/does not fully implement (`FIXME` around quality/keyframe/datarate behavior).
- **Study notes**: Map IDs to runtime handlers in dialog proc to understand functional vs placeholder controls.

## `sources/gaming/wine/dlls/msvfw32/msvfw32.spec`
- **Purpose**: Export table/ABI contract for `msvfw32.dll`.
- **Important symbols/configuration**:
  - Mix of `stdcall` and `cdecl` (`VFWAPI` vs `VFWAPIV`) explicitly documented.
  - Exports DrawDib, IC*, MCIWnd* functions; includes stubs (`ICMThunk`, `StretchDIB`).
  - Entry ordinal `2` for `VideoForWindowsVersion`.
- **Dependencies**: Must match C implementations and calling conventions exactly.
- **Integration role**: Defines binary compatibility surface expected by Windows applications.
- **Risks**: Calling convention mismatch or wrong prototype here can cause stack corruption at runtime.
- **Study notes**: Use this as authoritative checklist for implemented vs stubbed API coverage.

## `sources/gaming/wine/dlls/msvfw32/msvideo_main.c`
- **Purpose**: Core VFW codec management and compressor/decompressor helper implementation.
- **Important symbols/configuration**:
  - Driver registry path: `HKLM\Software\Microsoft\Windows NT\CurrentVersion\Drivers32`.
  - Global HIC tracking: `MSVIDEO_FirstHic`, `IC_HandleRef`, `MSVIDEO_GetHicPtr()`.
  - Dynamic driver registration list: `reg_driver_list` with `ICInstall/ICRemove`.
  - Core APIs: `ICOpen`, `ICOpenFunction`, `ICClose`, `ICSendMessage`, `ICInfo`, `ICLocate`, `ICGetDisplayFormat`, `ICCompress/Decompress`.
  - UI/API helpers: `ICCompressorChoose`, `ICCompressorFree`, `ICSeqCompressFrame*`, `Get*FileNamePreview*`.
- **Dependencies**: Registry APIs, MCI/driver message APIs (`OpenDriver`, `SendDriverMessage`), VFW structs/protocols, dialog resources, COMDLG32 dynamic loading.
- **Integration role**: Main compatibility layer mapping VFW client calls to installed codec drivers/function handlers.
- **Risks**:
  - File-level TODO notes no thread safety; multiple global mutable lists/handle allocators.
  - Several semi-stub/stub paths (`ICImageCompress`, preview hooks, partial chooser behavior).
  - Sensitive memory ownership in frame-sequence compression state and fallback allocations.
- **Study notes**: Critical path is `ICOpen -> ICSendMessage` driver dispatch; second critical path is `ICSeqCompressFrameStart/Frame` lifecycle correctness.

## `sources/gaming/wine/dlls/msvfw32/msvideo_private.h`
- **Purpose**: Private shared definitions for this DLL (resource IDs and `WINE_HIC` layout).
- **Important symbols/configuration**:
  - `WINE_HIC` struct emulates Win95-like layout and adds Wine bookkeeping (`hic`, `driverId`, `next`).
  - Resource/control IDs (`ICM_CHOOSE_COMPRESSOR`, `IDC_COMP_LIST`, `IDC_CONFIGURE`, etc.).
  - `extern HMODULE MSVFW32_hModule`.
- **Dependencies**: Included by C sources and `.rc`; must stay layout-consistent with runtime assumptions in `msvideo_main.c`.
- **Integration role**: ABI-internal contract for handle tracking and resource wiring.
- **Risks**: Changing `WINE_HIC` layout or IDs without synchronized updates can break driver dispatch or dialog behavior.
- **Study notes**: Treat as authoritative ID/header glue; cross-check every control/message handler against these constants.

