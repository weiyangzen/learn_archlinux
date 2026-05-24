# Research: sources/gaming/wine/dlls/wmvcore/wmvcore_private.h

Source group: `group-019825-c081e39d583d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wmvcore/Makefile.in`
- **Purpose:** Build config for `wmvcore.dll` in Wine.
- **Important symbols/config:** `MODULE=wmvcore.dll`, `IMPORTLIB=wmvcore`, `IMPORTS=kernel32 combase`, `DELAYIMPORTS=winegstreamer`, version metadata (`12,0,7601,17514`), sources: `async_reader.c`, `wmvcore_main.c`, `writer.c`.
- **Dependencies:** Hard link-time dependency on base Win32/COM libs; runtime-delayed dependency on `winegstreamer` for sync reader backend.
- **Integration role:** Defines this DLL as a thin WMV/WMSDK compatibility layer whose heavy media read path is delegated to winegstreamer.
- **Risks:** If `winegstreamer` missing or incompatible at runtime, reader creation paths fail despite successful module load.
- **Study notes:** This file confirms architectural split: COM surface in `wmvcore`, media engine in delayed backend.

## FILE: `sources/gaming/wine/dlls/wmvcore/async_reader.c`
- **Purpose:** Implements asynchronous `IWMReader` facade (plus related interfaces) on top of `IWMSyncReader2`.
- **Important symbols/config:** `struct async_reader`, op queue (`ASYNC_OP_START/STOP/CLOSE`), callback thread (`async_reader_callback_thread`), timing helpers (`get_current_time`, `async_reader_wait_pts`), exported constructors `WMCreateReader` / `WMCreateReaderPriv`.
- **Dependencies:** COM (`IUnknown`, many `IWM*` interfaces), Win32 threading/sync (`CreateThread`, `CRITICAL_SECTION`, `CONDITION_VARIABLE`), backend `winegstreamer_create_wm_sync_reader()`.
- **Integration role:** Core playback-reader bridge: opens URL/stream via sync reader, schedules async state transitions, forwards samples/status to app callbacks, supports optional user-provided clock.
- **Risks:** Large surface is stubbed (`E_NOTIMPL`) across `IWMReaderAdvanced*`, network config, stream clock, reference clock, accelerator; potential app compatibility gaps are high. Concurrency is non-trivial (two critical sections plus callback unlock/relock), so close/start/stop timing paths are sensitive.
- **Study notes:** Implemented “real” path is mostly `Open/OpenStream`, `Start/Stop/Close`, stream/output props, allocation hooks, stream selection, and sample delivery. Most advanced networking/timing/control APIs are placeholders.

## FILE: `sources/gaming/wine/dlls/wmvcore/wmvcore.spec`
- **Purpose:** Export table mapping DLL entry points and calling conventions.
- **Important symbols/config:** Exports reader/sync-reader/writer/profile/editor/URL helpers; several entries are explicit `stub`; `WMCreateBackupRestorerPrivate` aliases `WMCreateBackupRestorer`; `DllRegisterServer` marked private.
- **Dependencies:** Must stay aligned with implemented C symbols and COM expectations from Windows apps.
- **Integration role:** ABI contract for loader/app compatibility.
- **Risks:** Exported-but-stubbed APIs can satisfy import resolution while failing at runtime (`E_NOTIMPL`), causing deferred functional failures.
- **Study notes:** Useful checklist for implementation coverage; compare with `FIXME` density in C files.

## FILE: `sources/gaming/wine/dlls/wmvcore/wmvcore_main.c`
- **Purpose:** Implements top-level utility constructors/helpers and profile manager COM object.
- **Important symbols/config:** `WMCreateSyncReader`, `WMCreateSyncReaderPriv` delegate to winegstreamer; `WMCheckURLExtension`/`WMCheckURLScheme` mostly stub responses; `WMIsContentProtected` returns `S_FALSE` with `*protected=FALSE`; `WMCreateProfileManager` builds `WMProfileManager` (`IWMProfileManager2` vtable).
- **Dependencies:** `wmsdk.h`, private backend hook from `wmvcore_private.h`.
- **Integration role:** Entry-point layer for common WMSDK creation APIs; provides minimal object construction for profile manager and editor/license APIs (mostly stubs).
- **Risks:** Profile manager methods are largely `E_NOTIMPL`; URL validation helpers intentionally non-functional; apps expecting richer metadata/profile handling may break.
- **Study notes:** Practical functionality here is constructor plumbing and argument validation; behavior fidelity is intentionally shallow in many methods.

## FILE: `sources/gaming/wine/dlls/wmvcore/wmvcore_private.h`
- **Purpose:** Internal shared declarations for `wmvcore` sources.
- **Important symbols/config:** `winegstreamer_create_wm_sync_reader(IUnknown *outer, void **out)` declaration; `debugstr_time()` helper formats 100-ns time values for logs.
- **Dependencies:** Win32/COM base headers and Wine debug formatting utilities.
- **Integration role:** Connects module code to delayed backend and standardizes debug output for media timestamps.
- **Risks:** `debugstr_time()` is debug-only utility but easy to misuse if assumptions about units/sign are unclear.
- **Study notes:** Confirms that sync-reader creation is intentionally externalized; this header is the seam between API façade and media backend.

## FILE: `sources/gaming/wine/dlls/wmvcore/writer.c`
- **Purpose:** Skeleton COM implementation of `IWMWriter` and `IWMWriterAdvanced3`.
- **Important symbols/config:** `WMWriter` struct with dual interfaces; `WMCreateWriter` / `WMCreateWriterPriv`; `QueryInterface` supports `IUnknown`, `IWMWriter`, `IWMWriterAdvanced[1-3]`.
- **Dependencies:** `wmsdkidl.h` interface definitions, Wine debug/logging, base COM refcounting.
- **Integration role:** Provides object creation and interface exposure so apps can instantiate writer objects, but not perform real encoding/writing.
- **Risks:** Nearly all functional methods return `E_NOTIMPL` (profile, outputs, inputs, writing lifecycle, sink/statistics/settings), so writer workflows are effectively unsupported.
- **Study notes:** Current value is API-shape compatibility and basic COM lifetime behavior; functional backend is absent.

