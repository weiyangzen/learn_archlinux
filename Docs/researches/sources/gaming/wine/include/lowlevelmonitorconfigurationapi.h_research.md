# Research: sources/gaming/wine/include/lowlevelmonitorconfigurationapi.h

Source group: `group-019937-b3ce11e11666`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/lmserver.h`
- **Purpose:** LAN Manager server-management API declarations (server enumeration/info + service bits).
- **Important symbols/config:** `SERVER_INFO_100/101`; `NetServerEnum/NetServerEnumEx/NetServerGetInfo`; `SetServiceBits`; large `SV_TYPE_*` bitmask set (`SV_TYPE_ALL`, `SV_TYPE_DOMAIN_ENUM`, etc.).
- **Dependencies:** `winsvc.h` (`SERVICE_STATUS_HANDLE`), `lmcons.h` (`LMSTR`, `LMCSTR`, `NET_API_STATUS`).
- **Integration role:** Header contract for NetAPI server discovery/status in Wine’s Win32 compatibility layer.
- **Risks/study notes:** Bitmask compatibility is critical; alias `SV_TYPE_SERVER_UNIX == SV_TYPE_XENIX_SERVER` can surprise callers expecting distinct values.

### `sources/gaming/wine/include/lmshare.h`
- **Purpose:** Share and session NetAPI surface (create/delete/enumerate shares and active sessions).
- **Important symbols/config:** `SHARE_INFO_0/1/2/502`; `NetShare*` + `NetSession*` functions; share type constants `STYPE_*`; `SHI_USES_UNLIMITED`.
- **Dependencies:** `lmcons.h`; security descriptor pointer in `SHARE_INFO_502`.
- **Integration role:** ABI for SMB-like share administration and remote session management.
- **Risks/study notes:** Legacy fields (`permissions`, `passwd`) are compatibility-only on modern systems; level-specific structs must match requested info level exactly.

### `sources/gaming/wine/include/lmstats.h`
- **Purpose:** Net statistics query API for workstation/server services.
- **Important symbols/config:** `STAT_WORKSTATION_0`, `STAT_SERVER_0`, `NetStatisticsGet`.
- **Dependencies:** `lmcons.h`; uses `LARGE_INTEGER`.
- **Integration role:** Read-only performance/usage telemetry endpoint for NetAPI consumers.
- **Risks/study notes:** Counter sizes differ (`DWORD` vs `LARGE_INTEGER`); consumers must interpret service name + level correctly.

### `sources/gaming/wine/include/lmuse.h`
- **Purpose:** Net “use” (network resource connection/mapping) management API.
- **Important symbols/config:** `USE_INFO_1/2`; `NetUseAdd/Del/Enum/GetInfo`; status constants (`USE_OK`, `USE_SESSLOST`), assignment/device constants, parmnum constants.
- **Dependencies:** `lmcons.h`, `lmuseflg.h`.
- **Integration role:** Exposes mapped-resource lifecycle APIs used by admin/tools scripts.
- **Risks/study notes:** `USE_DISCONN` aliases `USE_SESSLOST`; wildcard/type constants use sentinel values (`(DWORD)-1`) needing unsigned-safe handling.

### `sources/gaming/wine/include/lmuseflg.h`
- **Purpose:** Force-level flags for `NetUseDel` semantics.
- **Important symbols/config:** `USE_NOFORCE`, `USE_FORCE`, `USE_LOTS_OF_FORCE`.
- **Dependencies:** None beyond base types.
- **Integration role:** Shared flag header consumed by `lmuse.h` and `lmwksta.h`.
- **Risks/study notes:** Small header but behavior-sensitive: force level controls disconnect aggressiveness.

### `sources/gaming/wine/include/lmwksta.h`
- **Purpose:** Workstation service structures and APIs (system/user/transport info).
- **Important symbols/config:** `WKSTA_INFO_100/101/102`, `WKSTA_USER_INFO_*`, `WKSTA_TRANSPORT_INFO_0`; `NetWksta*` function family.
- **Dependencies:** `lmcons.h`, `lmuseflg.h`.
- **Integration role:** NetAPI workstation administration contract.
- **Risks/study notes:** Info levels map to different structs; wrong level/struct pair causes ABI misuse.

### `sources/gaming/wine/include/loadperf.h`
- **Purpose:** Performance counter text/perf DLL installation API declarations.
- **Important symbols/config:** ANSI/Wide variants + `WINELIB_NAME_AW` macros for `InstallPerfDll`, `LoadPerfCounterTextStrings`, `UnloadPerfCounterTextStrings`.
- **Dependencies:** Win32 base types/macros.
- **Integration role:** Compatibility layer for installer/admin tools registering perf counters.
- **Risks/study notes:** Registry/system-side effects are expected by callers; ABI is declaration-only here.

### `sources/gaming/wine/include/lowlevelmonitorconfigurationapi.h`
- **Purpose:** Minimal low-level monitor config type declarations (DDC/CI-related).
- **Important symbols/config:** `MC_TIMING_REPORT`; `MC_VCP_CODE_TYPE` (`MC_MOMENTARY`, `MC_SET_PARAMETER`).
- **Dependencies:** Basic Win32 scalar types.
- **Integration role:** Shared type definitions for monitor configuration APIs in adjacent headers/implementations.
- **Risks/study notes:** Very partial surface in this file; callers need additional monitor headers for full API set.

### `sources/gaming/wine/include/lzexpand.h`
- **Purpose:** Legacy LZ decompression API declarations (16-bit/Win32 compatibility).
- **Important symbols/config:** `LZERROR_*` codes; file operations `LZOpenFile`, `LZRead`, `LZCopy`, `LZSeek`, `GetExpandedName`.
- **Dependencies:** WinBase/HFILE APIs, `WINELIB_NAME_AW`.
- **Integration role:** Supports installers and old software using compressed cabinet-era semantics.
- **Risks/study notes:** Uses legacy `HFILE`/`OFSTRUCT`; error codes are negative ints and easy to mishandle if treated as unsigned.

### `sources/gaming/wine/include/mapi.h`
- **Purpose:** Simple MAPI (client-facing) types, error codes, flags, and function prototypes.
- **Important symbols/config:** `MapiFileDesc`, `MapiRecipDesc`, `MapiMessage` (+W variants); many `MAPI_E_*` codes; `MAPILogon`, `MAPISendMail`, etc typedef/prototype pattern.
- **Dependencies:** Win32 base types; own `LHANDLE`/`FLAGS` guards.
- **Integration role:** High-level MAPI API consumed by mail-enabled applications.
- **Risks/study notes:** Mixes ANSI/Unicode plus duplicated constants found elsewhere; ensure consistent `FLAGS`/string model per call.

### `sources/gaming/wine/include/mapicode.h`
- **Purpose:** Extended MAPI SCODE/HRESULT-style status definitions.
- **Important symbols/config:** `MAKE_MAPI_SCODE`, `MAKE_MAPI_E/S`; many `MAPI_E_*` and `MAPI_W_*`.
- **Dependencies:** `winerror.h`, `FACILITY_ITF`.
- **Integration role:** Shared error namespace for extended MAPI interfaces/utilities.
- **Risks/study notes:** Overlaps naming with simple-MAPI errors (`mapi.h`) but numeric domains differ; avoid mixing interpretation layers.

### `sources/gaming/wine/include/mapidefs.h`
- **Purpose:** Core extended MAPI type system and COM interface declarations.
- **Important symbols/config:** Property/tag machinery (`PROP_TAG`, `PT_*`, multi-valued arrays), restrictions/sort/order/notification structs, and interfaces (`IMAPITable`, `IMAPIProp`, `IMsgStore`, `IMAPIContainer`, `IMAPIFolder`, `IMessage`, `IAttach`).
- **Dependencies:** `windows.h`, `winerror.h`, `objbase.h`, COM macros.
- **Integration role:** Foundational ABI for most MAPI headers (`mapix.h`, `mapiutil.h`, etc.).
- **Risks/study notes:** Heavy macro/CINTERFACE usage means ABI/calling-convention drift is high-risk; variable-length-array patterns (`MAPI_DIM`) require correct allocation sizing helpers.

### `sources/gaming/wine/include/mapiform.h`
- **Purpose:** MAPI form subsystem entry point and registry scope constants.
- **Important symbols/config:** `HFRMREG_*` values; `MAPIOpenLocalFormContainer`.
- **Dependencies:** `mapidefs.h`, `mapicode.h`, `mapiguid.h`, `mapitags.h`.
- **Integration role:** Narrow bridge into form-manager/container functionality.
- **Risks/study notes:** Minimal surface; relies on broader MAPI COM ecosystem to be useful.

### `sources/gaming/wine/include/mapiguid.h`
- **Purpose:** Canonical MAPI GUID definitions (IIDs/property sets).
- **Important symbols/config:** `DEFINE_MAPIGUID` macro + many `IID_*`, `PS_*`, `MUID_*` constants.
- **Dependencies:** `DEFINE_OLEGUID` availability from OLE headers.
- **Integration role:** Shared identity constants across all MAPI COM interfaces.
- **Risks/study notes:** GUID mismatches are catastrophic for COM activation/QI; centralization here reduces drift risk.

### `sources/gaming/wine/include/mapitags.h`
- **Purpose:** Massive catalog of MAPI property tags and A/W aliases.
- **Important symbols/config:** `PR_*` macros using `PROP_TAG`; `WINELIB_NAME_AW` aliases; helper `FIsTransmittable`.
- **Dependencies:** Assumes property macros/types from `mapidefs.h`-style context.
- **Integration role:** Semantic key namespace used by providers, clients, table queries, restrictions.
- **Risks/study notes:** Extremely large constant surface; wrong type/id pairing causes subtle runtime bugs, especially with Unicode/ANSI dual tags.

### `sources/gaming/wine/include/mapiutil.h`
- **Purpose:** Extended MAPI utility APIs, helper interfaces (`ITableData`, `IPropData`), copy/validation/memory helpers.
- **Important symbols/config:** `CreateIProp`, `CreateTable`, `HrQueryAllRows`, `HrGetOneProp`, `ScCopyProps`; inline `FILETIME` arithmetic helpers.
- **Dependencies:** `mapix.h` and transitively core MAPI headers/COM.
- **Integration role:** Utility layer between raw interfaces and provider/client implementations.
- **Risks/study notes:** Memory ownership via allocator callbacks is central; incorrect allocator pairing can corrupt heaps.

### `sources/gaming/wine/include/mapival.h`
- **Purpose:** Validation helper declarations/macros for MAPI data structures.
- **Important symbols/config:** `FBad*` functions/macros; many `ValidateParameters*`/`CheckParameters*` no-op macros.
- **Dependencies:** `mapiutil.h`, varargs/stddef.
- **Integration role:** Historically for defensive parameter checking; in this header many checks are stubs.
- **Risks/study notes:** Most validation macros currently resolve to no-ops (`do { } while(0)` / `FALSE`), so callers should not assume runtime validation.

### `sources/gaming/wine/include/mapix.h`
- **Purpose:** Extended MAPI session/profile/admin API layer.
- **Important symbols/config:** startup/logon/memory APIs (`MAPIInitialize`, `MAPILogonEx`, `MAPIAllocateBuffer`), `IMAPISession` interface, profile admin entry points.
- **Dependencies:** `mapidefs.h`, `mapicode.h`, `mapiguid.h`, `mapitags.h`.
- **Integration role:** Primary extended-MAPI entry header above `mapidefs`.
- **Risks/study notes:** Contains C-interface macro typo in `IMAPISession_MessageOptions` (`...->MessageOptions)(...`) that can break macro-call compilation in pure C builds.

### `sources/gaming/wine/include/mciavi.h`
- **Purpose:** MCI AVI driver-specific command/status/error constants.
- **Important symbols/config:** `MCI_MCIAVI_PLAY_*`, `MCI_AVI_STATUS_*`, `MCIERR_AVI_*`.
- **Dependencies:** MCI base constants/types (`MCIERR_CUSTOM_DRIVER_BASE`).
- **Integration role:** Supplements generic MCI for AVI playback control.
- **Risks/study notes:** Constant-only header; correctness depends on exact numeric compatibility with Windows.

### `sources/gaming/wine/include/mcx.h`
- **Purpose:** Modem capability/settings structure definitions (TAPI-related).
- **Important symbols/config:** `MODEMDEVCAPS`, `MODEMSETTINGS` with variable-tail `abVariablePortion[1]`.
- **Dependencies:** Win32 scalar types.
- **Integration role:** Shared struct ABI for modem driver/control APIs.
- **Risks/study notes:** Variable-length tail structs require size/offset discipline; classic source of buffer misuse.

### `sources/gaming/wine/include/mediaerr.h`
- **Purpose:** Basic DirectX Media Object error constants.
- **Important symbols/config:** `DMO_E_*` values (`INVALIDSTREAMINDEX`, `TYPE_NOT_SET`, etc.).
- **Dependencies:** None in-file.
- **Integration role:** Used by DMO interfaces (`mediaobj.idl`) and implementations.
- **Risks/study notes:** HRESULT-like constants without helper macros; callers must treat as failures via HRESULT semantics.

### `sources/gaming/wine/include/mediaobj.idl`
- **Purpose:** IDL for DirectX Media Object COM contracts.
- **Important symbols/config:** `DMO_MEDIA_TYPE`, `IMediaBuffer`, `IMediaObject`, `IMediaObjectInPlace`, `IDMOQualityControl`, `IDMOVideoOutputOptimizations`, stream/status flag enums.
- **Dependencies:** `unknwn.idl`, `objidl.idl`; conditional aliasing to `AM_MEDIA_TYPE`.
- **Integration role:** Defines COM ABI consumed by DMO filters/effects and wrappers.
- **Risks/study notes:** `[local]` methods and memory ownership (e.g., name arrays in `IEnumDMO::Next`) need implementation-side convention discipline.

### `sources/gaming/wine/include/medparam.idl`
- **Purpose:** IDL for media parameter automation interfaces (parameter metadata + envelopes).
- **Important symbols/config:** `IMediaParamInfo`, `IMediaParams`; `MP_PARAMINFO`, `MP_ENVELOPE_SEGMENT`; curve/flags enums.
- **Dependencies:** `strmif.idl` (`REFERENCE_TIME` context).
- **Integration role:** Control surface for runtime audio/video effect parameters.
- **Risks/study notes:** Time-format GUID negotiation and envelope segment interpretation are interoperability hotspots.

### `sources/gaming/wine/include/memoryapi.h`
- **Purpose:** Modern memory-management API declarations beyond classic `memoryapi`.
- **Important symbols/config:** `WIN32_MEMORY_INFORMATION_CLASS`, `WIN32_MEMORY_REGION_INFORMATION`, `CreateFileMapping2`, `DiscardVirtualMemory`, `QueryVirtualMemoryInformation`.
- **Dependencies:** WinBase types (`MEM_EXTENDED_PARAMETER`, `LPSECURITY_ATTRIBUTES`, etc.).
- **Integration role:** Compatibility for newer Windows virtual-memory/file-mapping behaviors.
- **Risks/study notes:** Bitfield flags in `WIN32_MEMORY_REGION_INFORMATION` are ABI-sensitive; wrong packing assumptions can break callers.

### `sources/gaming/wine/include/metahost.idl`
- **Purpose:** .NET CLR hosting/inspection COM contracts (MetaHost era).
- **Important symbols/config:** `ICLRRuntimeInfo`, `ICLRMetaHost`, `ICLRMetaHostPolicy`, `ICLRDebugging*`; policy/debug enums; `CLRCreateInstance` declaration.
- **Dependencies:** `unknwn.idl`, `oaidl.idl`, `ocidl.idl`, `mscoree.idl`.
- **Integration role:** Enables runtime discovery/loading/debugging for managed apps under Wine.
- **Risks/study notes:** Runtime version/policy selection semantics are complex; Unicode path/version buffers require strict size handling.

### `sources/gaming/wine/include/mfapi.h`
- **Purpose:** Large Media Foundation base API header: GUID catalogs, attributes, startup/shutdown, work queues, MFT registration/enumeration, media type helpers.
- **Important symbols/config:** `MF_VERSION` defaults; hundreds of `MF_MT_*` / media subtype GUIDs; `MFStartup/MFShutdown`; `MFTEnum*`, `MFTRegister*`, buffer/sample/type creation APIs.
- **Dependencies:** `mfobjects.h`, `mmreg.h`, `avrt.h`, `dxgiformat.h` plus many forward types.
- **Integration role:** Central MF plumbing layer used by almost all MF components.
- **Risks/study notes:** Enormous API surface with many optional platform features; compile-time feature guards and GUID correctness are key for binary compatibility.

### `sources/gaming/wine/include/mfd3d12.idl`
- **Purpose:** Media Foundation + D3D12 interop synchronization interfaces and related attribute GUID declarations.
- **Important symbols/config:** `IMFD3D12SynchronizationObjectCommands`, `IMFD3D12SynchronizationObject`, `MF_MT_D3D_RESOURCE_VERSION_ENUM`, `MF_D3D12_*` / `MF_SA_D3D12_*` GUIDs.
- **Dependencies:** `mfidl.idl`, `d3d12.idl`.
- **Integration role:** Coordination contract for GPU resource lifetime and queue synchronization in MF pipelines using D3D12.
- **Risks/study notes:** Cross-queue signaling/wait semantics are correctness-critical; misuse can cause deadlocks or use-after-release on GPU resources.

