# Research: sources/gaming/wine/dlls/gameux/gamestatistics.c

Source group: `group-018838-af48ffb56b54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/gameux/Makefile.in`
- **Purpose:** Build definition for `gameux.dll` (Wine’s Game Explorer/Game Statistics COM server).
- **Important symbols/config:** `MODULE=gameux.dll`; `IMPORTS=uuid shell32 oleaut32 ole32 user32 advapi32 shlwapi`; version metadata (`VER_*`); source list (`factory.c`, `gameexplorer.c`, `gamestatistics.c`, `gameux_tlb.idl`).
- **Dependencies:** OLE/COM stack, shell APIs, registry/security helpers via imported DLLs.
- **Integration role:** Declares the compilation/link boundary for the whole `gameux` implementation.
- **Risks:** Import list and source list are tightly coupled to COM/XML/registry codepaths; missing/incorrect import can fail runtime class activation.
- **Study notes:** `VER_OLESELFREGISTER = 1` implies self-registration behavior expected by COM registration flow.

## `sources/gaming/wine/dlls/gameux/factory.c`
- **Purpose:** Implements COM class factory plumbing and `DllGetClassObject`.
- **Important symbols/config:** `gameuxcf` struct; `gameuxcf_vtbl`; static factories `gameexplorercf` and `gamestatisticscf`; `DllGetClassObject()` routing by CLSID.
- **Dependencies:** COM interfaces (`IClassFactory`, `IUnknown`), CLSIDs from `gameux.h`, constructors from `gameux_private.h`.
- **Integration role:** Entry point used by COM runtime to instantiate `GameExplorer` / `GameStatisticsMgr`.
- **Risks:** `AddRef/Release` are hardcoded (`2`/`1`) for static singleton factories; `LockServer` is stubbed (`FIXME`, returns `S_OK`) so server lifetime locking semantics are incomplete.
- **Study notes:** Aggregation is explicitly rejected in `CreateInstance` (`CLASS_E_NOAGGREGATION`).

## `sources/gaming/wine/dlls/gameux/gameexplorer.c`
- **Purpose:** Core `IGameExplorer` and `IGameExplorer2` implementation plus registry/GDF parsing helpers.
- **Important symbols/config:** `GAMEUX_GAME_DATA` lifecycle (`GAMEUX_initGameData`/`_uninit`), registry path builder `GAMEUX_buildGameRegistryPath`, registry writers/removers (`GAMEUX_WriteRegistryRecord`, `GAMEUX_RemoveRegistryRecord`), lookup/update (`GAMEUX_FindGameInstanceId`, `GAMEUX_UpdateGame`), GDF parsing (`GAMEUX_ParseGDFBinary`, `GAMEUX_ParseGameDefinition`), COM objects `GameExplorerImpl`.
- **Dependencies:** MSXML (`IXMLDOM*` via `CLSID_DOMDocument`), registry APIs, SID/token APIs (`OpenProcessToken`, `ConvertSidToStringSidW`), threading (`CreateThread`, `WaitForSingleObject`), COM GUID helpers.
- **Integration role:** Implements game registration/update/uninstall logic used by Game Explorer APIs; shares helper exports used by statistics module.
- **Risks:**  
  - Uses unchecked `lstrcatW`/fixed buffers (`sRegistryPath[8192]`, `sResourcePath[MAX_PATH]`) -> potential overflow paths.  
  - `GIS_CURRENT_USER` data is still written under `HKLM` (SID-scoped path), which can fail under limited privileges.  
  - GDF parsing support is partial (`Name`/`Description`; other elements logged as `FIXME`).  
  - Access-check methods are incomplete (`VerifyAccess` always true, `IGameExplorer2::CheckAccess` returns `E_NOTIMPL`).
- **Study notes:** Registry schema written here: `ConfigApplicationPath`, `ConfigGDFBinaryPath`, `ApplicationId`, `Title`, `Description`; failed writes trigger key cleanup.

## `sources/gaming/wine/dlls/gameux/gamestatistics.c`
- **Purpose:** Implements `IGameStatisticsMgr` and `IGameStatistics`, with XML-backed persistence of per-game stats.
- **Important symbols/config:** hard limits (`MAX_CATEGORIES=10`, `MAX_STATS_PER_CATEGORY=10`, name/value length caps); structs `GAMEUX_STATS_*`; file helpers (`GAMEUX_buildStatisticsFilePath`, `GAMEUX_loadStatisticsFromFile`, `GAMEUX_updateStatisticsFile`); manager entrypoints `GetGameStatistics`/`RemoveGameStatistics`.
- **Dependencies:** MSXML DOM (`CLSID_DOMDocument`/`DOMDocument30`), shell path/directory APIs (`SHGetFolderPathW`, `SHCreateDirectoryExW`), registry + game lookup helpers from `gameexplorer.c`.
- **Integration role:** Secondary COM class exposed by factory; depends on game registration metadata (`ApplicationId`) to locate stats files.
- **Risks:**  
  - XML-derived category/stat indices are not range-checked before indexing arrays (`i`,`j`) -> out-of-bounds corruption risk on malformed files.  
  - Multiple fixed-size path/name buffers and concatenation can truncate/overflow in edge cases.  
  - Several methods are partial/stubbed (`trackChanges` ignored except `FIXME`; last-played category methods `E_NOTIMPL`).  
  - Error-path COM pointer hygiene is fragile in long XML loops (many reusable interface pointers).
- **Study notes:** Stats stored under `%LOCALAPPDATA%\Microsoft\Windows\GameExplorer\GameStatistics\<AppId>\<AppId>.gamestats`; API returns `S_FALSE` for truncation behavior in setters.

## `sources/gaming/wine/dlls/gameux/gameux.spec`
- **Purpose:** Export map for the DLL.
- **Important symbols/config:** ordinal `1 stub GameUxShimW`; private stdcall exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine spec/loader export mechanism.
- **Integration role:** Connects COM loader-facing entrypoints and one legacy shim symbol.
- **Risks:** `GameUxShimW` is a stub, so callers expecting behavior may fail functionally.
- **Study notes:** `-private` marks COM exports as internal loader-facing rather than regular public API.

## `sources/gaming/wine/dlls/gameux/gameux_private.h`
- **Purpose:** Internal shared declarations for constructors and helper APIs/data model.
- **Important symbols/config:** `GameExplorer_create`, `GameStatistics_create`; `struct GAMEUX_GAME_DATA`; declarations for `GAMEUX_FindGameInstanceId` and `GAMEUX_buildGameRegistryPath`.
- **Dependencies:** Public types from `gameux.h` (`GAME_INSTALL_SCOPE`, GUID-related types).
- **Integration role:** Contract layer between `factory.c`, `gameexplorer.c`, and `gamestatistics.c`.
- **Risks:** Central coupling point; any signature/schema drift can break cross-file behavior quickly.
- **Study notes:** Header comments document expected registry key layout for current-user/all-users scopes (important for debugging install/update paths).

## `sources/gaming/wine/dlls/gameux/gameux_tlb.idl`
- **Purpose:** Typelib build unit for `gameux`.
- **Important symbols/config:** `#pragma makedep regtypelib`; includes `gameux.idl`.
- **Dependencies:** IDL/type library generation pipeline and `gameux.idl` interface definitions.
- **Integration role:** Ensures COM type information is generated/registered with the DLL build.
- **Risks:** Minimal in-file logic; correctness depends on external `gameux.idl` consistency.
- **Study notes:** This file is glue rather than behavior; useful when tracing registration/typeinfo issues.

