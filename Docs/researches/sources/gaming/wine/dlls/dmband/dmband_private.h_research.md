# Research: sources/gaming/wine/dlls/dmband/dmband_private.h

Source group: `group-018752-7560f6733d8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dmband/Makefile.in`
- **Purpose:** Build recipe for `dmband.dll` (Wine DirectMusic Band module).
- **Important config/symbols:** `MODULE`, `IMPORTS`, `PARENTSRC`, version metadata, and `SOURCES` (`band.c`, `bandtrack.c`, `dmband.idl`, `dmband_main.c`, `dmobject.c`).
- **Dependencies:** Links against `dxguid`, `uuid`, `ole32`, `advapi32`; inherits shared DirectMusic build context via `PARENTSRC = ../dmusic`.
- **Integration role:** Defines this DLL as a COM-style DirectMusic component and binds in class/object implementation files.
- **Risks:** Build/link behavior depends on shared parent infrastructure (`../dmusic`); missing/changed shared helpers can break this module.
- **Study notes:** Use this file first to map code ownership and external link surface before reading implementations.

### `sources/gaming/wine/dlls/dmband/bandtrack.c`
- **Purpose:** Implements `IDirectMusicTrack8` behavior for DirectMusic band tracks plus `IPersistStream` loading of band-track RIFF chunks.
- **Important symbols/configuration:**  
  `struct band_track`, `struct band_entry`, `band_track_vtbl`, `band_track_persist_stream_vtbl`, `create_dmbandtrack`, parsers (`parse_dmbt_chunk`, `parse_lbdl_list`, `parse_lbnd_list`), runtime methods (`Play`, `InitPlay`, `EndPlay`, `GetParam`, `SetParam`).
- **Dependencies:**  
  Internal helpers from `dmobject.h` and likely `dmusic_band.h` (`band_send_messages`, `band_connect_to_collection`, stream chunk helpers). COM interfaces: `IDirectMusicTrack8`, `IDirectMusicBand`, `IDirectMusicPerformance`, `IDirectMusicGraph`, `IPersistStream`.
- **Integration role:**  
  Core scheduler/parameter bridge for band events: loads band entries from persisted data, optionally auto-downloads instruments, sends band messages during playback windows, exposes band params to other DirectMusic components.
- **Risks:**  
  Many methods are stub/semi-stub (`Init`, `PlayEx`, `GetParamEx`, `SetParamEx`, `Clone`, `Join`, notifications, compose), so behavior is incomplete versus native.  
  `band_entry_destroy` calls `IDirectMusicTrack_Release(entry->band)` instead of `IDirectMusicBand_Release` (likely works only by COM layout coincidence; fragile and misleading).  
  `parse_lbnd_list` can use `header2`/`band` without clear initialization guarantees if expected chunks are absent.  
  `parse_lbdl_list` always returns `S_OK`, which can mask failures from nested parse calls.
- **Study notes:**  
  Focus on GUID-driven `SetParam` branches and RIFF chunk flow; those are the functional center.  
  Verify list ordering logic for `lBandTimeLogical` and how `Play` handles `-1` logical time + `DMUS_TRACKF_START`.

### `sources/gaming/wine/dlls/dmband/dmband.idl`
- **Purpose:** COM class registration metadata for DirectMusic Band and BandTrack coclasses.
- **Important symbols/configuration:**  
  `DirectMusicBand` CLSID `79ba9e00-b6ee-11d1-86be-00c04fbf8fef`; `DirectMusicBandTrack` CLSID `d2ac2894-b39b-11d1-8704-00600893b1bd`; `threading(both)`, `progid`, `vi_progid`.
- **Dependencies:** Interface types `IDirectMusicBand` and `IDirectMusicBandTrack` come from DirectMusic headers/type libraries.
- **Integration role:** Supplies class identity and registration info consumed by class factory/export path.
- **Risks:** Any CLSID/progid mismatch with factory dispatch breaks COM activation compatibility.
- **Study notes:** Cross-check CLSIDs here against `DllGetClassObject` dispatch in `dmband_main.c`.

### `sources/gaming/wine/dlls/dmband/dmband.spec`
- **Purpose:** Declares DLL export table for COM server entry points.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Requires corresponding implementations in module sources/shared Wine COM plumbing.
- **Integration role:** Entry bridge used by COM loader/registration tools.
- **Risks:** If declared exports are missing or signatures drift, module load/registration fails.
- **Study notes:** Validate export implementations exist across this DLL sources (not all shown in this snippet set).

### `sources/gaming/wine/dlls/dmband/dmband_main.c`
- **Purpose:** Implements class-factory plumbing and `DllGetClassObject` routing for Band and BandTrack classes.
- **Important symbols/configuration:**  
  `IClassFactoryImpl`, `classfactory_vtbl`, static factories `Band_CF`/`BandTrack_CF`, `DllGetClassObject`.
- **Dependencies:**  
  `create_dmband` and `create_dmbandtrack` constructor functions; COM/GUID helpers from Wine/Win32 headers.
- **Integration role:** Central activation path: maps CLSID to factory, factory to object creator.
- **Risks:**  
  Only two CLSIDs are routable; unknown CLSIDs return `CLASS_E_CLASSNOTAVAILABLE` (expected but strict).  
  `AddRef/Release` are constant-return static-factory semantics; acceptable pattern, but easy to misread during debugging.
- **Study notes:** This file is thin by design; most behavior sits in object constructors/implementations.

### `sources/gaming/wine/dlls/dmband/dmband_private.h`
- **Purpose:** Private shared header for this DLL’s internal C files.
- **Important symbols/configuration:** `COBJMACROS`, Wine/Win32/DirectMusic includes, `create_dmbandtrack` prototype.
- **Dependencies:** `wine/list.h`, `wine/debug.h`, COM/DirectMusic headers (`dmusici.h`, `dmusicf.h`, `dmusics.h`).
- **Integration role:** Common compile-time contract for internal implementation units.
- **Risks:** Minimal declarations here mean additional cross-file APIs come from other headers; missing prototypes can hide coupling.
- **Study notes:** Treat as include root; follow into `dmusic_band.h` and `dmobject.h` for most internal helper behavior.

