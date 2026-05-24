# Research: sources/gaming/wine/include/ivectorchangedeventargs.idl

Source group: `group-019936-800431b20b21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/imnxport.idl`
- **Purpose:** COM/IDL contract for Internet mail transports (SMTP/POP3/IMAP, range lists, callbacks) plus related CLSIDs and HRESULT families.
- **Important symbols/config:** `IInternetTransport`, `ISMTPTransport(2)`, `IPOP3Transport`, `IIMAPTransport`, `IRangeList`; protocol defaults (`DEFAULT_SMTP_PORT`, etc.); large `IXP_E_*` status/error map; `INETSERVER`/address structs.
- **Dependencies:** `import "imnact.idl"`; COM base (`IUnknown`, `IStream`, `FILETIME`, `HWND`, etc.).
- **Integration role:** Defines the ABI Wine components must match for legacy mail/news client behavior and callback-driven protocol handling.
- **Risks/study notes:** Marked `FIXME` for several DAV/NNTP interfaces; `local` interfaces (non-remotable); typo-prone legacy names (`IXP_E_SCOKET_INIT_ERROR`, `iitDONT_AUTHENTICATe`) are compatibility-sensitive and should not be “cleaned up” casually.

## `sources/gaming/wine/include/in6addr.h`
- **Purpose:** Defines IPv6 address storage type with WinSock-prefixed/non-prefixed naming support.
- **Important symbols/config:** `IN6_ADDR`, union fields `Byte[16]` / `Word[8]`; `USE_WS_PREFIX` remapping and `s6_addr` aliases.
- **Dependencies:** Requires base integer typedefs/macros from Windows/WinSock headers.
- **Integration role:** Shared low-level type used by networking APIs (`ip2string`, `ipexport`, etc.).
- **Risks/study notes:** Macro aliasing changes member spellings based on build mode; mixed prefix modes can cause subtle source incompatibilities.

## `sources/gaming/wine/include/inaddr.h`
- **Purpose:** Defines IPv4 address type with legacy field aliases.
- **Important symbols/config:** `IN_ADDR` with byte/word/`ULONG` views; `s_addr`, `s_net`, `s_host`, etc.; `USE_WS_PREFIX` variants.
- **Dependencies:** Base Windows integer types.
- **Integration role:** Core IPv4 representation for IP helper, ICMP, string conversion APIs.
- **Risks/study notes:** Field alias macros are layout-dependent legacy conveniences; avoid assumptions beyond documented union views.

## `sources/gaming/wine/include/indexsrv.idl`
- **Purpose:** IDL for Indexing Service word-breaker interfaces.
- **Important symbols/config:** `TEXT_SOURCE`, `WORDREP_BREAK_TYPE`, `IWordSink`, `IPhraseSink`, `IWordBreaker`.
- **Dependencies:** `oaidl.idl`; function-pointer workaround injected via `cpp_quote`.
- **Integration role:** Declares tokenizer/phrase composition ABI for indexing/filter components.
- **Risks/study notes:** Explicit widl workaround indicates parser/tooling constraints; callback typedef treatment is delicate for generated headers.

## `sources/gaming/wine/include/initguid.h`
- **Purpose:** Minimal helper to force GUID definitions.
- **Important symbols/config:** `#define INITGUID` then `#include <guiddef.h>`.
- **Dependencies:** `guiddef.h`.
- **Integration role:** Included in GUID-definition translation units.
- **Risks/study notes:** Using it in multiple TUs can create duplicate symbol issues.

## `sources/gaming/wine/include/inputpaneinterop.idl`
- **Purpose:** WinRT interop interface for retrieving input pane objects by window.
- **Important symbols/config:** `IInputPaneInterop::GetForWindow(HWND, REFIID, void**)`.
- **Dependencies:** `inspectable.idl` (`IInspectable` base).
- **Integration role:** Bridge between HWND-based desktop apps and WinRT input pane APIs.
- **Risks/study notes:** Correct `riid`/`iid_is` usage is required; ABI is interface-only (no coclass here).

## `sources/gaming/wine/include/inputscope.idl`
- **Purpose:** Input scope taxonomy and TSF-style query interface.
- **Important symbols/config:** `InputScope` enum (including negative sentinel values), `ITfInputScope`, `SetInputScope*` exports, `GUID_PROP_INPUTSCOPE`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`.
- **Integration role:** Declares IME/soft-keyboard hints and retrieval contract.
- **Risks/study notes:** Mix of positive/negative enum values and BSTR array out-params makes marshaling/memory ownership worth careful validation.

## `sources/gaming/wine/include/inseng.idl`
- **Purpose:** Active Setup / install engine COM contracts (partial).
- **Important symbols/config:** `IInstallEngine`, `IInstallEngine2`, `IInstallEngineCallback`, `ICifFile`, `COMPONENT_SIZES`, coclasses `InstallEngine`/`DownloadSiteMgr`.
- **Dependencies:** Forward-declared `IStream`; custom `threading(model)` workaround for non-widl.
- **Integration role:** Interface surface for component download/install orchestration.
- **Risks/study notes:** File states `FIXME: Add full declarations`; many forward interfaces unresolved here; mostly ANSI `char*` signatures.

## `sources/gaming/wine/include/inspectable.idl`
- **Purpose:** Core WinRT base interface/type declarations.
- **Important symbols/config:** `TrustLevel` enum; `IInspectable` methods `GetIids`, `GetRuntimeClassName`, `GetTrustLevel`; `LPINSPECTABLE`.
- **Dependencies:** `wtypes.idl`, `unknwn.idl`, `hstring.idl`.
- **Integration role:** Foundational ABI for all WinRT interfaces in this tree.
- **Risks/study notes:** Must remain ABI-exact; any signature drift breaks broad WinRT interoperability.

## `sources/gaming/wine/include/interactioncontext.h`
- **Purpose:** C API for pointer gesture/manipulation interaction contexts.
- **Important symbols/config:** `HINTERACTIONCONTEXT`; interaction/config enums; output callback and processing APIs (`CreateInteractionContext`, `Process*`, `SetProperty*`, etc.).
- **Dependencies:** `windows.h` (`POINTER_INFO`, `POINTER_INPUT_TYPE`, basic Win32 types).
- **Integration role:** Exposes modern gesture state machine API for touch/pen input stacks.
- **Risks/study notes:** Struct field typo `veolcity` is ABI-visible; flags reuse across interaction families requires careful per-`interactionId` interpretation.

## `sources/gaming/wine/include/intsafe.h`
- **Purpose:** Safe integer conversion/arithmetic helper layer using overflow-checked intrinsics.
- **Important symbols/config:** Canonical integer typedefs/ranges, `INTSAFE_E_ARITHMETIC_OVERFLOW`, hundreds of `XToY` and `*Add/*Sub/*Mult` helpers/macros.
- **Dependencies:** `winapifamily.h`, `specstrings.h`; compiler builtins (`__builtin_*_overflow`) gating.
- **Integration role:** Centralized overflow-safe math API used by app-partition code.
- **Risks/study notes:** Availability is conditional (`WINAPI_FAMILY_PARTITION` + compiler support); behavior/typedef width differs by platform macros (`_WIN64`, `WINE_NO_LONG_TYPES`), so portability tests matter.

## `sources/gaming/wine/include/intshcut.h`
- **Purpose:** Internet Shortcut COM interfaces and helper APIs.
- **Important symbols/config:** `IUniformResourceLocatorA/W`, `URLINVOKECOMMANDINFOA/W`, `TranslateURLA/W`, `InetIsOffline`, error macros (`URL_E_*`, `IS_E_EXEC_FAILED`).
- **Dependencies:** `isguids.h`; COM interface macros.
- **Integration role:** Shell URL shortcut compatibility surface.
- **Risks/study notes:** A/W dual API and flag enums need consistent macro resolution (`WINELIB_NAME_AW`); import/export toggled by `_INTSHCUT_`.

## `sources/gaming/wine/include/ioringapi.h`
- **Purpose:** Public wrapper for querying io_uring-like Windows I/O ring capabilities.
- **Important symbols/config:** `IORING_CAPABILITIES` struct; `QueryIoRingCapabilities`.
- **Dependencies:** `ntioring_x.h`.
- **Integration role:** Lightweight capability discovery entry point.
- **Risks/study notes:** Very thin header; version/feature compatibility is carried by `ntioring_x.h` definitions.

## `sources/gaming/wine/include/ip2string.h`
- **Purpose:** IPv4/IPv6 parse/format API declarations.
- **Important symbols/config:** `RtlIpv4/6AddressToString*`, `...ToStringEx*`, `RtlIpv4/6StringToAddress*`, `...Ex*`; A/W macro aliases.
- **Dependencies:** Requires `IN_ADDR`, `IN6_ADDR`, `NTSTATUS`, `NTSYSAPI` context from surrounding headers.
- **Integration role:** Shared conversion layer for networking and diagnostics.
- **Risks/study notes:** `Ex` APIs depend on caller-managed buffer lengths and out-size semantics; strictness flags affect parser acceptance.

## `sources/gaming/wine/include/ipexport.h`
- **Purpose:** Common ICMP/IP helper types, statuses, and option structures.
- **Important symbols/config:** `IP_OPTION_INFORMATION`, `ICMP_ECHO_REPLY`, `ICMPV6_ECHO_REPLY`, `IP_STATUS` constants, adapter index/info structs.
- **Dependencies:** `in6addr.h`, `inaddr.h`.
- **Integration role:** Type foundation for `icmpapi` and related IP helper APIs.
- **Risks/study notes:** Packed `IPV6_ADDRESS_EX` layout is ABI-critical; IPv4/IPv6 status constant overlap is intentional but easy to mis-handle.

## `sources/gaming/wine/include/iphlpapi.h`
- **Purpose:** Main IP Helper API function declarations.
- **Important symbols/config:** Large function surface for TCP/UDP tables, route/ARP manipulation, adapter info, notifications, NET string flags.
- **Dependencies:** `iprtrmib.h`, `ipexport.h`, `iptypes.h`, `tcpestats.h`; conditional winsock-dependent blocks.
- **Integration role:** High-level networking management/statistics entry point used by system tools and apps.
- **Risks/study notes:** Some prototypes only appear with specific include-order macros (`_WINSOCK2API_`, `__WINE_WINDNS_H`, `__WINE_WINSOCKAPI_STDLIB_H`).

## `sources/gaming/wine/include/ipifcons.h`
- **Purpose:** Interface-type and operational-status constants for IP/MIB layers.
- **Important symbols/config:** Extensive `IF_TYPE_*`, `MIB_IF_TYPE_*`, admin status constants, `INTERNAL_IF_OPER_STATUS`.
- **Dependencies:** None beyond base types.
- **Integration role:** Enum/constant backbone for interface metadata returned by helper APIs.
- **Risks/study notes:** Huge historical constant set; some numeric aliases (e.g., `IF_TYPE_PLC`/`IF_TYPE_NFAS`) can surprise equality checks.

## `sources/gaming/wine/include/ipmib.h`
- **Purpose:** MIB data structures for IP, route, ARP, and ICMP statistics.
- **Important symbols/config:** `MIB_IPADDRROW/TABLE`, `MIB_IPFORWARDROW/TABLE`, `MIB_IPNETROW/TABLE`, `MIB_IPSTATS`, `MIB_ICMP(_EX)`, ICMP type enums.
- **Dependencies:** `ifmib.h`, `nldef.h`.
- **Integration role:** Struct schema consumed by `iphlpapi` table/stat functions.
- **Risks/study notes:** Variable-length trailing arrays (`table[1]`) require dynamic buffer sizing discipline.

## `sources/gaming/wine/include/iprtrmib.h`
- **Purpose:** Routing-related MIB helper enums and ownership-info types.
- **Important symbols/config:** `TCP_TABLE_CLASS`, `UDP_TABLE_CLASS`, `TCPIP_OWNER_MODULE_BASIC_INFO`, `TCPIP_OWNER_MODULE_INFO_CLASS`.
- **Dependencies:** `mprapi.h`, `ipifcons.h`, `ipmib.h`, `tcpmib.h`, `udpmib.h`.
- **Integration role:** Bridges table-class selectors and owner-module metadata for `iphlpapi`.
- **Risks/study notes:** Mostly declarative glue; correctness depends on matching dependent MIB layouts.

## `sources/gaming/wine/include/iptypes.h`
- **Purpose:** IP adapter/configuration structure definitions (legacy + modern).
- **Important symbols/config:** `IP_ADAPTER_INFO`, `FIXED_INFO`, many linked-list address structs, `IP_ADAPTER_ADDRESSES_*`, `GAA_FLAG_*`.
- **Dependencies:** `time.h`, `ifdef.h`, `nldef.h`; additional winsock types under `_WINSOCK2API_`.
- **Integration role:** Data contracts for `GetAdaptersInfo` / `GetAdaptersAddresses` families.
- **Risks/study notes:** Versioned struct variants (`_XP`, `_LH`) and optional fields demand runtime `Length`-aware parsing.

## `sources/gaming/wine/include/isguids.h`
- **Purpose:** GUID definitions for Internet Shortcut COM identities.
- **Important symbols/config:** `CLSID_InternetShortcut`, `IID_IUniformResourceLocatorA/W`, AW alias.
- **Dependencies:** Requires `DEFINE_GUID` availability.
- **Integration role:** Shared identifiers used by `intshcut.h` and shell shortcut implementations.
- **Risks/study notes:** Include-order with GUID-definition macros (`INITGUID`) matters for symbol emission.

## `sources/gaming/wine/include/ivectorchangedeventargs.idl`
- **Purpose:** WinRT `Windows.Foundation.Collections` change-event contract.
- **Important symbols/config:** `CollectionChange` enum; `IVectorChangedEventArgs` with `CollectionChange` and `Index` properties.
- **Dependencies:** `inspectable.idl`, `windowscontracts.idl`; WinRT namespace metadata.
- **Integration role:** Event payload interface for observable vector notifications.
- **Risks/study notes:** Contract/version attributes are part of metadata compatibility surface.

## `sources/gaming/wine/include/kbd.h`
- **Purpose:** Keyboard layout data structures/macros for layout DLLs.
- **Important symbols/config:** Modifier/character tables (`MODIFIERS`, `VK_TO_WCHARSn`, `KBDTABLES`), scan-code macros (`Txx`, `Xxx`, `Y1D`), `KBD_TYPE` switching.
- **Dependencies:** `windef.h`.
- **Integration role:** Defines binary/table format consumed by keyboard layout engine.
- **Risks/study notes:** Heavy macro metaprogramming and `KBD_TYPE` branching are fragile; incorrect constants propagate to system-wide key mapping errors.

## `sources/gaming/wine/include/knownfolders.h`
- **Purpose:** Declares/defines large set of Known Folder GUID constants.
- **Important symbols/config:** `DEFINE_KNOWN_FOLDER` macro behavior changes with `INITGUID`; hundreds of `FOLDERID_*` declarations.
- **Dependencies:** GUID types/macros from Windows headers.
- **Integration role:** Canonical folder IDs for shell APIs and path resolution.
- **Risks/study notes:** Definition-vs-declaration controlled by `INITGUID`; duplicate/alias IDs (e.g., `FOLDERID_SkyDrive` and `FOLDERID_OneDrive`) are intentional compatibility artifacts.

## `sources/gaming/wine/include/ks.h`
- **Purpose:** Core kernel-streaming base types.
- **Important symbols/config:** `KSIDENTIFIER`, aliases `KSPROPERTY/KSMETHOD/KSEVENT`, `KSDATAFORMAT/KSDATARANGE`, `KSPIN_DATAFLOW`.
- **Dependencies:** Windows fundamental types (`GUID`, `LONGLONG`, etc.).
- **Integration role:** Base ABI for KS media/control headers.
- **Risks/study notes:** Macro `KSDATAFORMAT_ATTRIBUTES` appears malformed (`1 (1 << 1)`), worth verification against upstream behavior before relying on it.

## `sources/gaming/wine/include/ksguid.h`
- **Purpose:** GUID-definition helper for KS-related GUID headers.
- **Important symbols/config:** `INITGUID` + `guiddef.h`.
- **Dependencies:** `guiddef.h`.
- **Integration role:** Enables one-TU GUID storage emission for KS GUID sets.
- **Risks/study notes:** Same duplicate-definition caveat as `initguid.h`.

## `sources/gaming/wine/include/ksmedia.h`
- **Purpose:** KS media GUIDs and multimedia data structures.
- **Important symbols/config:** Audio format GUIDs, speaker layout masks, jack description structs, `KS_VIDEOINFOHEADER`/`KS_BITMAPINFOHEADER`, `REFERENCE_TIME`.
- **Dependencies:** Requires prior inclusion of `ks.h`; also relies on external speaker constants/types.
- **Integration role:** Media format/type contract for audio/video KS and related components.
- **Risks/study notes:** Header enforces include order; speaker-mask comments indicate nuanced compatibility choices (5.1/7.1 variants).

## `sources/gaming/wine/include/ksuuids.h`
- **Purpose:** Bulk GUID list for KS/DirectShow categories, media subtypes, interfaces.
- **Important symbols/config:** Repeated `OUR_GUID_ENTRY(...)` macros.
- **Dependencies:** Requires `OUR_GUID_ENTRY` macro definition from includer.
- **Integration role:** Central GUID table consumed by whichever wrapper defines `OUR_GUID_ENTRY` (declaration/definition patterns).
- **Risks/study notes:** Not standalone; one IID intentionally commented due to conflict (`IKsControl`).

## `sources/gaming/wine/include/libloaderapi.h`
- **Purpose:** API-set header for selected loader/string APIs.
- **Important symbols/config:** `DLL_DIRECTORY_COOKIE`, `AddDllDirectory`, `RemoveDllDirectory`, `SetDefaultDllDirectories`, `FindStringOrdinal`.
- **Dependencies:** `apisetcconv.h`, `minwindef.h`, `minwinbase.h`.
- **Integration role:** Declares modern loader directory-management entry points.
- **Risks/study notes:** Only subset of loader APIs here; include with other loader headers for full surface.

## `sources/gaming/wine/include/lm.h`
- **Purpose:** Umbrella include for LAN Manager headers.
- **Important symbols/config:** Includes core `lm*` headers and marks some as `FIXME`.
- **Dependencies:** Multiple `lm*.h` files.
- **Integration role:** Single entry point for NetAPI consumers.
- **Risks/study notes:** Deliberately incomplete include set (several commented out), so not all historical LM APIs are guaranteed.

## `sources/gaming/wine/include/lmaccess.h`
- **Purpose:** Net user/group/account constants, structs, and function declarations.
- **Important symbols/config:** `UF_*` flags, many `USER_INFO_*` / `LOCALGROUP_*` / validation structs, `NetUser*`, `NetLocalGroup*`, `NetValidatePasswordPolicy*`.
- **Dependencies:** `lmcons.h`; Windows security types (`PSID`, `SID_NAME_USE`, `FILETIME`).
- **Integration role:** Main account-management API contract for NetAPI32 behavior.
- **Risks/study notes:** Very large level-based schema surface; memory ownership follows NetApi buffer conventions; legacy fields include plaintext password members.

## `sources/gaming/wine/include/lmapibuf.h`
- **Purpose:** Buffer allocation/free/realloc APIs for NetAPI calls.
- **Important symbols/config:** `NetApiBufferAllocate/Free/Reallocate/Size`, `NetapipBufferAllocate`.
- **Dependencies:** Net API base types.
- **Integration role:** Required allocator contract for data returned by many `Net*` APIs.
- **Risks/study notes:** Correct pairing with `NetApiBufferFree` is critical to avoid heap mismatches.

## `sources/gaming/wine/include/lmat.h`
- **Purpose:** AT scheduler service structures and APIs.
- **Important symbols/config:** `AT_INFO`, `AT_ENUM`, job flags (`JOB_*`), `NetScheduleJobAdd/Del/Enum`.
- **Dependencies:** Net API base types/macros.
- **Integration role:** Legacy task scheduling compatibility API.
- **Risks/study notes:** Legacy interface; `DWORD_PTR JobTime` width varies by architecture.

## `sources/gaming/wine/include/lmbrowsr.h`
- **Purpose:** Browser service internal API declarations.
- **Important symbols/config:** `BROWSER_EMULATED_DOMAIN`, `I_BrowserSetNetlogonState`, `I_BrowserQueryEmulatedDomains`.
- **Dependencies:** Net API types.
- **Integration role:** Internal network browser/domain emulation control surface.
- **Risks/study notes:** `I_`-prefixed functions are historically internal/less stable than public Net* APIs.

## `sources/gaming/wine/include/lmcons.h`
- **Purpose:** Core Lan Manager constants and basic type aliases.
- **Important symbols/config:** `NET_API_STATUS`, `MAX_PREFERRED_LENGTH`, size limits (`UNLEN`, `CNLEN`, etc.), platform IDs, `LMSTR`/`LMCSTR`.
- **Dependencies:** Base Windows types.
- **Integration role:** Foundational definitions for all `lm*.h` headers.
- **Risks/study notes:** Wide-string defaults (`LMSTR` as `LPWSTR`) influence API expectations across the NetAPI surface.

## `sources/gaming/wine/include/lmerr.h`
- **Purpose:** Defines `NERR_*` Lan Manager error codes.
- **Important symbols/config:** `NERR_BASE` and extensive error constant range; `MAX_NERR`.
- **Dependencies:** `winerror.h`.
- **Integration role:** Error namespace used by NetAPI functions.
- **Risks/study notes:** Numeric compatibility is essential; codes often need mapping/translation in higher-level error handling.

## `sources/gaming/wine/include/lmjoin.h`
- **Purpose:** Domain/workgroup/AAD join info types and APIs.
- **Important symbols/config:** `NETSETUP_JOIN_STATUS`, `DSREG_JOIN_INFO`/`DSREG_USER_INFO`, `NetGetJoinInformation`, `NetGetAadJoinInformation`, `NetFreeAadJoinInformation`.
- **Dependencies:** Optional `PCCERT_CONTEXT` forward decl when wincrypt not included.
- **Integration role:** Machine identity/join-state query surface.
- **Risks/study notes:** Returned `DSREG_JOIN_INFO` is pointer-rich and requires dedicated free API.

## `sources/gaming/wine/include/lmmsg.h`
- **Purpose:** Net message service definitions.
- **Important symbols/config:** `MSG_INFO_0/1`, forwarding flags, `NetMessage*` function set.
- **Dependencies:** Net API base types.
- **Integration role:** Legacy messenger-style host/user messaging compatibility.
- **Risks/study notes:** Obsolescent API area; still ABI-relevant for old software.

## `sources/gaming/wine/include/lmremutl.h`
- **Purpose:** Remote utility API for time-of-day query.
- **Important symbols/config:** `TIME_OF_DAY_INFO`, `NetRemoteTOD`.
- **Dependencies:** Net API base types/macros.
- **Integration role:** Minimal remote time metadata contract.
- **Risks/study notes:** Remote clock/timezone semantics should be validated where strict time logic depends on these fields.

