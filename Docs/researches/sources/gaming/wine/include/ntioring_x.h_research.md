# Research: sources/gaming/wine/include/ntioring_x.h

Source group: `group-019943-575e27cec09b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/nserror.h`
- **Purpose:** Defines a very large set of `HRESULT` constants for Windows Media / NetShow (`NS_*`) status, warning, and error codes.
- **Important symbols/config:** `FACILITY_NS_WIN32`, `FACILITY_NS`, severity constants, and hundreds of `_HRESULT_TYPEDEF_(0x...)` mappings grouped by domain (WMSDK, WMP, DRM, networking, setup, server, tools).
- **Dependencies:** Requires `_HRESULT_TYPEDEF_` and `HRESULT` infrastructure from core Windows error headers.
- **Integration role:** Gives Wine-compatible numeric error identities so apps can branch on exact Windows media/network/DRM error codes.
- **Risks:** High maintenance surface; any missing/mis-numbered constant can break app compatibility in subtle ways.
- **Study notes:** Treat as canonical constant map, not behavior logic; useful for tracing app error handling paths.

### `sources/gaming/wine/include/nspapi.h`
- **Purpose:** Declares legacy Winsock Name Space Provider API types and calls (`GetAddressByName`, `SetService`, `GetService`, etc.).
- **Important symbols/config:** `XP_*` protocol capability flags, `PROTOCOL_INFO[A/W]`, `SERVICE_INFO[A/W]`, service type/value blobs, async callback (`SERVICE_ASYNC_INFO`), A/W indirection macros.
- **Dependencies:** Windows scalar/pointer types, `GUID`, `BLOB`, `WINELIB_NAME_AW`, `DECL_WINELIB_TYPE_AW`.
- **Integration role:** Compatibility layer for older name-resolution/service-discovery code paths used by legacy software.
- **Risks:** A/W signature consistency is sensitive; header shows a notable oddity (`GetServiceW` takes `LPSTR lpServiceName`), so consumers should verify expected ABI carefully.
- **Study notes:** Focus on buffer sizing and async callback contract; these APIs are pointer-heavy and error-prone.

### `sources/gaming/wine/include/ntddcdrm.h`
- **Purpose:** CD-ROM device I/O control definitions and data structures for TOC/audio/subchannel/raw-read operations.
- **Important symbols/config:** `IOCTL_CDROM_*` codes, `TRACK_DATA`, `CDROM_TOC`, MSF play/seek structs, Sub-Q structs/unions, audio status/ADR flags, `RAW_READ_INFO`.
- **Dependencies:** Storage primitives from `ntddstor.h`, `CTL_CODE`, `FILE_DEVICE_CD_ROM`, method/access constants.
- **Integration role:** Shared contract for user-mode/device-stack interactions with CD media features.
- **Risks:** Bitfields and format-specific unions are layout-sensitive; wrong `Format`/mode interpretation can produce invalid reads.
- **Study notes:** Map each `IOCTL` to required input/output struct and transport method (`BUFFERED` vs `OUT_DIRECT`).

### `sources/gaming/wine/include/ntddkbd.h`
- **Purpose:** Exposes keyboard device interface class GUID.
- **Important symbols/config:** `GUID_DEVINTERFACE_KEYBOARD`.
- **Dependencies:** `DEFINE_GUID`.
- **Integration role:** Device discovery/notification filter for keyboard interfaces.
- **Risks:** Minimal; correctness is entirely GUID identity.
- **Study notes:** Pair with SetupAPI/device interface enumeration usage.

### `sources/gaming/wine/include/ntddmou.h`
- **Purpose:** Exposes mouse device interface class GUID.
- **Important symbols/config:** `GUID_DEVINTERFACE_MOUSE`.
- **Dependencies:** `DEFINE_GUID`.
- **Integration role:** Device discovery/notification filter for mouse interfaces.
- **Risks:** Minimal; GUID must match Windows value.
- **Study notes:** Same usage pattern as keyboard interface GUIDs.

### `sources/gaming/wine/include/ntddndis.h`
- **Purpose:** NDIS IOCTLs, legacy OIDs, and wireless/network medium structures.
- **Important symbols/config:** `_NDIS_CONTROL_CODE`, `IOCTL_NDIS_*`, many `OID_GEN_*` / `OID_802_*`, 802.11 structs (`NDIS_802_11_SSID`, `NDIS_WLAN_BSSID`, etc.), `NDIS_MEDIUM`, `NDIS_PHYSICAL_MEDIUM`.
- **Dependencies:** `ifdef.h`, `devpkey.h`, `guiddef.h`, core CTL/FILE_* macros.
- **Integration role:** Enables querying/configuring adapter stats and media capabilities across compatibility layers and driver interfaces.
- **Risks:** Legacy OIDs (especially `OID_802_11_*`) may not reflect modern Native Wi-Fi behavior; variable-length `[1]` array structs require careful buffer math.
- **Study notes:** Distinguish Ethernet/Token Ring/WLAN OID families; they are numerically dense but semantically grouped.

### `sources/gaming/wine/include/ntddscsi.h`
- **Purpose:** SCSI pass-through and adapter inquiry interface declarations.
- **Important symbols/config:** `IOCTL_SCSI_*`, `IOCTL_ATA_PASS_THROUGH*`, `SCSI_PASS_THROUGH`, `SCSI_PASS_THROUGH_DIRECT`, `SCSI_ADDRESS`, capability and inquiry structs.
- **Dependencies:** Core I/O macros/types (`CTL_CODE`, access flags, integral/pointer NT types).
- **Integration role:** Lets user-mode tooling and storage layers issue direct SCSI/ATA commands and query topology.
- **Risks:** `DataBufferOffset` vs direct pointer variants are ABI/arch sensitive; timeout and transfer sizes are critical for stability.
- **Study notes:** Keep direct vs buffered pass-through semantics separate during analysis.

### `sources/gaming/wine/include/ntddstor.h`
- **Purpose:** Generic storage-class IOCTLs, class GUIDs, media descriptors, and property-query model.
- **Important symbols/config:** `IOCTL_STORAGE_*`, class GUIDs (`DiskClassGuid`, `CdRomClassGuid`, etc.), `STORAGE_PROPERTY_QUERY`, `STORAGE_DEVICE_DESCRIPTOR`, `STORAGE_BUS_TYPE`, hotplug/media structs.
- **Dependencies:** NT device/control macros, GUID support, base NT types.
- **Integration role:** Common storage control surface used by disk/cdrom/tape and higher management code.
- **Risks:** Property IDs and descriptor sizes are version-sensitive; callers must use `Version/Size` fields defensively.
- **Study notes:** Understand `IOCTL_STORAGE_QUERY_PROPERTY` + descriptor header pattern; that’s the key interoperability path.

### `sources/gaming/wine/include/ntddvdeo.h`
- **Purpose:** Display-related device interface/arrival GUID declarations.
- **Important symbols/config:** `GUID_DEVINTERFACE_DISPLAY_ADAPTER`, `GUID_DEVINTERFACE_MONITOR`, `GUID_DISPLAY_DEVICE_ARRIVAL`.
- **Dependencies:** `DEFINE_GUID`.
- **Integration role:** Used for PnP device interface enumeration and display change notifications.
- **Risks:** Minimal, identity-only constants.
- **Study notes:** Useful anchor when tracing display device notifications.

### `sources/gaming/wine/include/ntdef.h`
- **Purpose:** Core NT foundational enums/macros/types and a few RTL structures.
- **Important symbols/config:** `EVENT_TYPE`, `TIMER_TYPE`, `WAIT_TYPE`; status test macros (`NT_SUCCESS`, etc.); `InitializeObjectAttributes`; base integral typedef fallback; `RTL_BALANCED_NODE`, `RTL_RB_TREE`, `RTL_CONSTANT_STRING`.
- **Dependencies:** `basetsd.h`, `specstrings.h`; assumes other NT macros/types in broader include graph.
- **Integration role:** Shared low-level definitions consumed across many Wine NT-facing headers/modules.
- **Risks:** Conditional `ULONG` definition differs by platform macros; include-order/type-compat assumptions can affect ABI compatibility.
- **Study notes:** `InitializeObjectAttributes` and status macros are ubiquitous in syscall wrappers.

### `sources/gaming/wine/include/ntdsapi.h`
- **Purpose:** Directory Services (DS) API declarations for SPN construction, name cracking, and SPN registration.
- **Important symbols/config:** `DsMakeSpn*`, `DsCrackNames*`, `DsServerRegisterSpn*`; enums for name flags/formats/SPN operation; `DS_NAME_RESULT*` result structs.
- **Dependencies:** Windows string/handle/GUID types and Wine A/W macros.
- **Integration role:** Supports AD-related identity translation and SPN management semantics expected by enterprise apps.
- **Risks:** Returned result buffers are API-owned and lifecycle-sensitive; ANSI/Unicode pair correctness is essential.
- **Study notes:** Track offered vs desired format in `DsCrackNames` to avoid misinterpreting output.

### `sources/gaming/wine/include/ntgdi.h`
- **Purpose:** Large internal NTGDI/Win32k syscall interface plus GDI shared-memory/layout definitions and D3DKMT bridge entry points.
- **Important symbols/config:** `W32KAPI`, `GDI_HANDLE_ENTRY`, handle type masks, internal enum selectors, `GDI_SHARED_MEMORY`, `DC_ATTR` (`__WINESRC__`), extensive `NtGdi*` and `NtGdiDdDDI*` prototypes, Wine Vulkan/OpenGL extension hooks.
- **Dependencies:** `wingdi.h`, `winternl.h`, `winspool.h`, `ddk/d3dkmthk.h`.
- **Integration role:** Core ABI boundary between user-side GDI callers and Wine’s kernel-style graphics subsystem.
- **Risks:** Extremely ABI-sensitive; comments explicitly mark non-Windows-compatible internal enum values/structs, so misuse across boundaries can break rendering.
- **Study notes:** Separate stable Win32-like calls from Wine-internal extensions when auditing behavior differences.

### `sources/gaming/wine/include/ntioring_x.h`
- **Purpose:** Minimal io_uring-like NT I/O ring enum definitions.
- **Important symbols/config:** `IORING_VERSION` (`INVALID`, `1`, `2`, `3=300`) and `IORING_FEATURE_FLAGS` (`UM_EMULATION`, `SET_COMPLETION_EVENT`).
- **Dependencies:** None beyond basic C enum support.
- **Integration role:** Feature/version negotiation constants for I/O ring support code paths.
- **Risks:** Non-linear version value (`3 = 300`) can surprise naive comparisons.
- **Study notes:** Treat version as protocol constant, not arithmetic sequence.

### `sources/gaming/wine/include/ntlsa.h`
- **Purpose:** Small supplemental LSA function prototype declarations.
- **Important symbols/config:** `LsaEnumerateAccounts`, `LsaLookupPrivilegeDisplayName`, `LsaLookupPrivilegeName`.
- **Dependencies:** Expects LSA types (`LSA_HANDLE`, `LSA_UNICODE_STRING`, `LUID`, etc.) from other headers.
- **Integration role:** Adds selected LSA APIs not declared in that file itself.
- **Risks:** No include guard in shown content; intended as adjunct header, so include-order discipline matters.
- **Study notes:** Verify where this is included to ensure type completeness and duplicate declaration safety.

### `sources/gaming/wine/include/ntquery.h`
- **Purpose:** Content indexing/query helper declarations.
- **Important symbols/config:** packed `CI_STATE` struct, APIs `CIState`, `LocateCatalogs[A/W]`, `LoadIFilter`.
- **Dependencies:** `stgprop.h`, COM-style `IUnknown`, `STDAPI`; explicit `#pragma pack(push,4)`.
- **Integration role:** Supports index catalog location/state checks and IFilter loading compatibility.
- **Risks:** Packing must match caller expectations; wrong structure alignment breaks binary interop.
- **Study notes:** Keep `CI_STATE.cbStruct` initialization in mind for callers.

### `sources/gaming/wine/include/ntsecapi.h`
- **Purpose:** Broad LSA/security policy/Kerberos API and data model definitions.
- **Important symbols/config:** Policy access masks, logon-right names, core LSA structs/enums, trust-domain data, Kerberos message/etype/ticket structs, extensive `Lsa*`/`Rtl*` function declarations.
- **Dependencies:** `guiddef.h` plus many NT/security base types/macros; includes guarded fallback typedef blocks.
- **Integration role:** Primary contract for policy management, account rights, auth package interaction, and Kerberos ticket operations.
- **Risks:** Very high complexity and ABI sensitivity (variable arrays, nested `UNICODE_STRING`, pointer ownership); include-order can still be tricky despite guards.
- **Study notes:** Distinguish `WINADVAPI` policy APIs from lower-level logon package calls; they have different privilege and lifecycle expectations.

### `sources/gaming/wine/include/ntsecpkg.h`
- **Purpose:** Security package (SSP/AP) interface contract: flags, structures, callback typedefs, and versioned function tables.
- **Important symbols/config:** `SECPKG_INTERFACE_VERSION*`, credential/context structs, `LSA_SECPKG_FUNCTION_TABLE`, `SECPKG_FUNCTION_TABLE`, `SECPKG_USER_FUNCTION_TABLE`, many `Sp*` and `PLSA_*` function pointer signatures.
- **Dependencies:** NTSTATUS/LSA/SSPI/security types from surrounding headers.
- **Integration role:** Defines plugin ABI between LSA and authentication packages in both LSA-mode and user-mode.
- **Risks:** Function-table version boundaries are critical; wrong version or field ordering causes hard ABI failures.
- **Study notes:** When analyzing a package, first map which interface version it advertises, then validate only the table suffix expected for that version.

