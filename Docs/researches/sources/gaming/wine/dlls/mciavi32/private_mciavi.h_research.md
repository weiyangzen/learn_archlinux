# Research: sources/gaming/wine/dlls/mciavi32/private_mciavi.h

Source group: `group-018993-cdda1084b0d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mciavi32/Makefile.in`
- **Purpose:** Build definition for `mciavi32.dll` (Wine MCI AVI driver module).
- **Important symbols/configuration:** `MODULE = mciavi32.dll`; `IMPORTS = msvfw32 winmm user32 gdi32`; source set is `info.c`, `mciavi.c`, `mciavi_res.rc`, `mmoutput.c`, `wnd.c`.
- **Dependencies:** Video for Windows (`msvfw32`), multimedia/MCI/audio (`winmm`), windowing (`user32`), rendering (`gdi32`).
- **Integration role:** Connects command handling, playback backend, window management, and command-table resources into one DLL.
- **Risks:** Import list indicates tight coupling to legacy WinMM/VfW behavior; regressions likely if ABI expectations drift.
- **Study notes:** Use this file first to map subsystem boundaries and which compilation units own each concern.

## FILE: `sources/gaming/wine/dlls/mciavi32/info.c`
- **Purpose:** Implements MCI metadata/control queries: time conversions, `GETDEVCAPS`, `INFO`, `SET`, `STATUS`.
- **Important symbols/configuration:** `MCIAVI_ConvertFrameToTimeFormat`, `MCIAVI_ConvertTimeFormatToFrame`, `MCIAVI_mciGetDevCaps`, `MCIAVI_mciInfo`, `MCIAVI_mciSet`, `MCIAVI_mciStatus`; shared state in `WINE_MCIAVI`; lock via `wma->cs`.
- **Dependencies:** MCI constants from `digitalv.h`/`mciavi.h`; uses Win32 window state APIs (`IsWindowVisible`, `IsIconic`, `IsZoomed`); callback notification via `mciDriverNotify`.
- **Integration role:** Core query/command surface used by dispatcher in `mciavi.c`; exposes driver capabilities and runtime state to external MCI clients.
- **Risks:** Many capability/status paths are partial (`FIXME`, unsupported/default branches); resource-return semantics (`MCI_RESOURCE_RETURNED`, driver string table) must stay consistent; potential division sensitivity in time conversion if frame timing is invalid.
- **Study notes:** Track `dwSet` bit usage (`audio L/R + video`) and how `SET` affects `STATUS_AUDIO/VIDEO`; inspect unsupported statuses against resource table in `mciavi_res.rc`.

## FILE: `sources/gaming/wine/dlls/mciavi32/mciavi.c`
- **Purpose:** Driver lifecycle, command dispatch, open/close/playback control, sync/async play orchestration.
- **Important symbols/configuration:** `DllMain`, `MCIAVI_DriverProc`, `MCIAVI_drvOpen/Close/Configure`, `MCIAVI_mciOpen/Close/Play/Stop/Pause/Resume/Seek/...`; async playback via `MCIAVI_mciPlay_async` and thread worker; stop signaling with `hStopEvent`.
- **Dependencies:** MCI driver APIs (`mciGetDriverData`, `mciSetDriverData`, `mciLoadCommandResource`), file parsing and decode helpers from `mmoutput.c`, window helpers from `wnd.c`, WinMM wave APIs.
- **Integration role:** Central state machine (`dwStatus`) and message router from generic driver messages and MCI opcodes to implementation functions.
- **Risks:** Concurrency complexity around async play/stop/pause and shared lock; busy waits (`Sleep`) and stop/event races are explicitly acknowledged; fullscreen path creates a replacement paint window that may affect window-handle expectations.
- **Study notes:** Follow transitions of `dwStatus`, `dwCurrVideoFrame`, `dwToVideoFrame`; verify lock release/reacquire patterns around `waveOut*` and waits.

## FILE: `sources/gaming/wine/dlls/mciavi32/mciavi32.spec`
- **Purpose:** Export spec for DLL entrypoints.
- **Important symbols/configuration:** Single private stdcall export maps `DriverProc(...)` to `MCIAVI_DriverProc`.
- **Dependencies:** Wine spec/loader export mechanism.
- **Integration role:** Makes the MCI driver callable by the multimedia driver framework.
- **Risks:** Entry signature mismatch would break all dispatch.
- **Study notes:** Keep aligned with `MCIAVI_DriverProc` prototype in `mciavi.c`.

## FILE: `sources/gaming/wine/dlls/mciavi32/mciavi_res.rc`
- **Purpose:** Defines MCI command table resource (`MCIAVI RCDATA`) and resource strings (`"on"/"off"`).
- **Important symbols/configuration:** Command grammar/flags for `play`, `status`, `set`, `window`, etc.; maps textual command tokens to numeric flags/items; defines `MCI_DWORD_PTR` alias.
- **Dependencies:** MCI parser infrastructure (`mciLoadCommandResource` in `mciavi.c`), constants from `digitalv.h`/`mmddk.h`.
- **Integration role:** Enables textual MCI command parsing and resource-based return values used by capability/status responses.
- **Risks:** Resource table advertises many commands/items that implementation only partially supports, causing runtime `UNSUPPORTED_FUNCTION`/`UNRECOGNIZED_COMMAND` gaps.
- **Study notes:** Compare supported switch cases in `info.c`, `mciavi.c`, `wnd.c` against this table to identify compatibility gaps.

## FILE: `sources/gaming/wine/dlls/mciavi32/mmoutput.c`
- **Purpose:** AVI file parsing, stream metadata extraction, index building, audio output setup/queueing, frame decode and render.
- **Important symbols/configuration:** `MCIAVI_GetInfo`, `MCIAVI_GetInfoAudio`, `MCIAVI_GetInfoVideo`, `MCIAVI_AddFrame`, `MCIAVI_OpenVideo`, `MCIAVI_OpenAudio`, `MCIAVI_PlayAudioBlocks`, `MCIAVI_PaintFrame`; uses `MMIOPos` indexes and suggested buffer sizes.
- **Dependencies:** MMIO RIFF/AVI chunk APIs, VfW codec APIs (`ICLocate`, `ICDecompress`), DrawDib, waveOut callbacks/events.
- **Integration role:** Backend engine supplying parsed media state and per-frame/per-block playback services used by play/status/window paths.
- **Risks:** Assumes/chooses first audio/video streams; partial handling of unusual chunk naming; manual index rebuild may diverge from file index; heavy reliance on buffer sizing and correct chunk offsets; audio queue synchronization uses shared counters/events and can race under stop/pause pressure.
- **Study notes:** Validate stream-number parsing and TWOCC logic; inspect how `dwPlayableVideoFrames` is reduced when header count mismatches observed frames.

## FILE: `sources/gaming/wine/dlls/mciavi32/private_mciavi.h`
- **Purpose:** Internal contract and shared state definition for all module units.
- **Important symbols/configuration:** `WINE_MCIAVI` struct (device identity, open/share flags, media headers, indexes, decode buffers, audio handles, window handles, playback cursors, break settings, critical section, stop event, DrawDib handle); internal function prototypes.
- **Dependencies:** Win32 multimedia/video/window headers (`digitalv.h`, `vfw.h`, `mmddk.h`, etc.).
- **Integration role:** Single source of truth for state layout and cross-file function linkage.
- **Risks:** Large mutable struct touched across threads; bitfield-like `dwSet` semantics are implicit and easy to misuse; lifecycle correctness depends on consistent cleanup of many nullable handles/pointers.
- **Study notes:** Build a field lifecycle map (init/open/play/close/cleanup) to reason about race and leak risks.

## FILE: `sources/gaming/wine/dlls/mciavi32/wnd.c`
- **Purpose:** Window class/proc and MCI window geometry commands (`put`, `where`, `window`).
- **Important symbols/configuration:** `MCIAVI_WindowProc`, `MCIAVI_RegisterClass`, `MCIAVI_UnregisterClass`, `MCIAVI_CreateWindow`, `MCIAVI_mciPut`, `MCIAVI_mciWhere`, `MCIAVI_mciWindow`.
- **Dependencies:** User32 window lifecycle APIs, painting callbacks into `MCIAVI_PaintFrame`, driver data lookup via `mciGetDriverData`.
- **Integration role:** Presentation layer; bridges playback state to WM_PAINT/WM_SIZE and external MCI window control commands.
- **Risks:** `WM_DESTROY` triggers `MCIAVI_mciClose`, so window destruction has device-lifecycle side effects; some MCI `PUT/WHERE` variants are unsupported; coordinate conversion between MCI RECT semantics and Win32 RECT is easy regression surface.
- **Study notes:** Verify behavior when `hWndPaint` is swapped (`MCI_WINDOW`) and when fullscreen temporary windows are created in `mciavi.c`.

