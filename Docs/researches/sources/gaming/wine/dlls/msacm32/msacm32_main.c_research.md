# Research: sources/gaming/wine/dlls/msacm32/msacm32_main.c

Source group: `group-019045-916dbd772c79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msacm32/Makefile.in`
- **Purpose:** Build recipe for `msacm32.dll` and its import library.
- **Key configuration:** `MODULE=msacm32.dll`, `IMPORTLIB=msacm32`, imports `winmm`, `user32`, `advapi32`.
- **Source composition:** Core split across driver management, filter/format APIs, internals, stream APIs, built-in PCM converter, resources, and DLL entry.
- **Integration role:** Defines the compilation unit boundary for Wine’s ACM implementation.
- **Risk/study notes:** Useful as a map of subsystem ownership before deep-diving call paths.

### `sources/gaming/wine/dlls/msacm32/driver.c`
- **Purpose:** Public ACM driver lifecycle/API layer (`acmDriver*`) including add/open/close/enum/remove/priority/message.
- **Important symbols:** `acmDriverAddA/W`, `acmDriverOpen/Close`, `acmDriverDetailsA/W`, `acmDriverEnum`, `acmDriverPriority`, `acmDriverMessage`.
- **Dependencies:** Heavy use of `internal.c` services (`MSACM_Register*`, `MSACM_Message`, global driver lists), WinMM `OpenDriver/CloseDriver`, NLS A/W conversions.
- **Integration role:** Bridge from exported Win32 ACM APIs to Wine-internal driver objects and dispatch.
- **Risks:** Mixed support completeness (`FIXME`s), nontrivial special-case behavior in `acmDriverMessage` for `DRV_CONFIGURE`, priority semantics differ from full system-wide locking model.
- **Study notes:** Follow handle types carefully (`HACMDRIVER` vs `HACMDRIVERID`); this file is central for object lifetime correctness.

### `sources/gaming/wine/dlls/msacm32/filter.c`
- **Purpose:** ACM filter/tag query and enumeration APIs (`acmFilter*`, `acmFilterTag*`).
- **Important symbols:** `acmFilterDetailsW`, `acmFilterEnumW`, `acmFilterTagDetailsW`, `acmFilterTagEnumW`; A-variants are wrappers.
- **Dependencies:** Driver iteration via `MSACM_pFirstACMDriverID`, open/close via `acmDriverOpen/Close`, driver messages via `MSACM_Message`.
- **Integration role:** Provides filter capability discovery across loaded ACM drivers.
- **Risks:** `acmFilterChooseA/W` are stubs; several paths note “should check for codec only”; partial flag handling (`FIXME` for unsupported enum flags).
- **Study notes:** Pattern matches format APIs: when `had==NULL`, iterate drivers and query first capable responder.

### `sources/gaming/wine/dlls/msacm32/format.c`
- **Purpose:** Format/tag discovery, enumeration, suggestion, and format chooser UI (`acmFormat*`, `acmFormatTag*`).
- **Important symbols:** `acmFormatChooseA/W`, `FormatChooseDlgProc`, `acmFormatDetailsW`, `acmFormatEnumW`, `acmFormatSuggest`, `acmFormatTagEnumW`.
- **Dependencies:** Dialog resources (`msacm32.rc` / `msacmdlg.h`), driver messaging (`ACMDM_*`), metrics (`acmMetrics`), internal driver list/cache hints.
- **Integration role:** User-facing selection UI plus programmatic format negotiation pipeline.
- **Risks:** Hook procs unsupported in `acmFormatChooseA`; many unsupported enum flags logged; “best suggestion” is effectively first successful driver.
- **Study notes:** Good file for understanding A/W wrappers and canonical fallback behavior (synthesizing `"PCM"`/human-readable format strings).

### `sources/gaming/wine/dlls/msacm32/internal.c`
- **Purpose:** Internal runtime state and core services: driver registration, cache IO, priority persistence/reordering, notifications, local-driver instance management.
- **Important symbols:** `MSACM_RegisterAllDrivers`, `MSACM_RegisterDriver`, `MSACM_UnregisterAllDrivers`, `MSACM_Message`, `MSACM_RePositionDriver`, `MSACM_WriteCurrentPriorities`, local-driver open/close helpers.
- **Dependencies:** Registry keys under `Drivers32`, ACM driver cache, priority key under HKCU, WinMM driver messaging lifecycle (`DRV_LOAD/OPEN/...`).
- **Integration role:** Backbone for every public ACM API file.
- **Risks:** `MSACM_RegisterDriverFromRegistry()` appears to return `NULL` unconditionally (local `padid` never assigned), object validation uses `IsBadReadPtr`, and list/priority manipulation is pointer-sensitive.
- **Study notes:** Track three linked-list domains separately: driver IDs, open driver instances per ID, notify windows; plus local-driver module/session reference model.

### `sources/gaming/wine/dlls/msacm32/msacm32.rc`
- **Purpose:** Resource script containing the built-in “Sound Selection” dialog template.
- **Important symbols/config:** `DLG_ACMFORMATCHOOSE_ID`, control IDs for format tag/attributes/help buttons.
- **Dependencies:** `wineacm.h`/`msacmdlg.h` IDs; consumed by `acmFormatChooseW`.
- **Integration role:** UI backing for format chooser APIs.
- **Risks:** English-only resource in this file; behavior relies on code-side feature support (some controls/styles unsupported).
- **Study notes:** Useful to map control IDs to `FormatChooseDlgProc` message handling.

### `sources/gaming/wine/dlls/msacm32/msacm32.spec`
- **Purpose:** Export table and calling conventions for `msacm32.dll`.
- **Important symbols:** Full ACM export surface (`acmDriver*`, `acmFilter*`, `acmFormat*`, `acmStream*`, `acmMetrics`, `acmGetVersion`), plus private `DriverProc -> PCM_DriverProc`.
- **Dependencies:** Must align with implemented function signatures in C sources.
- **Integration role:** ABI contract between Wine DLL and Windows apps.
- **Risks:** `acmMessage32` remains a stub export; private PCM driver export is a Wine-internal workaround.
- **Study notes:** First place to confirm whether behavior gaps are “not exported” vs “exported but stubbed”.

### `sources/gaming/wine/dlls/msacm32/msacm32_main.c`
- **Purpose:** DLL entrypoint setup/teardown, version reporting, and ACM metrics API.
- **Important symbols:** `DllMain`, global `MSACM_hInstance32`, `acmGetVersion`, `acmMetrics`.
- **Dependencies:** `internal.c` initialization (`MSACM_RegisterAllDrivers`, cleanup), private heap `MSACM_hHeap`.
- **Integration role:** Process lifetime bootstrap for the entire ACM subsystem.
- **Risks:** `acmMetrics` has partial coverage (several metrics `FIXME`/`NOTSUPPORTED`), version behavior emulates legacy platform branches.
- **Study notes:** `ACM_METRIC_MAX_SIZE_FORMAT` depends on cached per-driver format-tag sizes from internals.

### `sources/gaming/wine/dlls/msacm32/pcmconverter.c`
- **Purpose:** Built-in PCM ACM driver implementation (format metadata + stream conversion engine).
- **Important symbols:** `PCM_DriverProc`, `PCM_FormatTagDetails`, `PCM_FormatDetails`, `PCM_FormatSuggest`, `PCM_StreamOpen/Convert/Size/Close`, conversion tables.
- **Dependencies:** Exposed via private spec export; invoked through generic ACM driver messaging path.
- **Integration role:** Fallback/native Wine converter, especially PCM-to-PCM transformations and resampling.
- **Risks:** Conversion matrix incomplete (`NULL` entries for several 8/16/24-bit combinations), simple resampling algorithm (quality limitations), explicit packed-24-bit requirement.
- **Study notes:** Conversion dispatch is index-table driven; inspect `idx` construction in `PCM_StreamOpen` to reason about supported routes.

### `sources/gaming/wine/dlls/msacm32/stream.c`
- **Purpose:** Stream API wrapper (`acmStream*`) around driver-level `ACMDM_STREAM_*` messages.
- **Important symbols:** `acmStreamOpen`, `acmStreamPrepareHeader`, `acmStreamConvert`, `acmStreamSize`, `acmStreamReset`, `acmStreamClose`.
- **Dependencies:** `MSACM_Message`, driver selection via internal driver list/cache, `WINE_ACMSTREAM` object model.
- **Integration role:** Runtime data-path for actual audio conversion sessions.
- **Risks:** Async/callback path mostly unimplemented (`TODO`, `acmStreamMessage` stub), strict pointer-integrity checks can reject mutated headers, query-mode compatibility hacks.
- **Study notes:** `acmStreamOpen` performs auto-driver probing when `had==NULL`; this is key for app compatibility behavior.

### `sources/gaming/wine/dlls/msacm32/wineacm.h`
- **Purpose:** Internal header defining Wine ACM object types, structs, globals, and cross-file APIs.
- **Important symbols:** `WINE_ACMOBJ*` type tags, `WINE_ACMDRIVERID/DRIVER/STREAM/NOTIFYWND`, local-driver structs, internal function declarations.
- **Dependencies:** Shared by all `msacm32` source files; couples internals to Win32/Wine headers.
- **Integration role:** Single source of truth for subsystem internal ABI and object graph layout.
- **Risks:** Handle/object model uses raw pointer casts; any struct drift or misuse can break validation/lifetime logic broadly.
- **Study notes:** Start here to understand ownership and linkage before auditing any specific API path.

