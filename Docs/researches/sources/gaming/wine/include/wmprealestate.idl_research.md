# Research: sources/gaming/wine/include/wmprealestate.idl

Source group: `group-019970-723b99fd2351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/winver.h`
- **Purpose:** Public Win32 version-info API declarations (`Ver*`, `GetFileVersionInfo*`) used to read embedded PE version resources.
- **Important symbols/config:** ANSI/Wide pairs with `WINELIB_NAME_AW` aliases; `RC_INVOKED` guard prevents prototypes during resource compilation.
- **Dependencies:** `#include <verrsrc.h>` for version resource structs/constants.
- **Integration role:** Header contract between app code and Wine’s `version`/`ver.dll`-compatible implementation.
- **Risks:** A/W aliasing and buffer-length parameters are easy misuse points; incorrect `PUINT/LPDWORD` sizing can cause truncation/overrun.
- **Study notes:** Track call flow `GetFileVersionInfoSize* -> GetFileVersionInfo* -> VerQueryValue*`.

### FILE: `sources/gaming/wine/include/wlanapi.h`
- **Purpose:** Native WLAN API surface (interface enumeration, scan, notifications, network list, query/set interface state).
- **Important symbols/config:** Core enums (`WLAN_INTERFACE_STATE`, `WLAN_INTF_OPCODE`), variable-length list structs with trailing `[1]`, callback type `WLAN_NOTIFICATION_CALLBACK`, allocator pair `WlanAllocateMemory`/`WlanFreeMemory`.
- **Dependencies:** `windot11.h`, GUID/HANDLE/Win32 base types.
- **Integration role:** Compatibility layer for apps expecting Windows WLAN service behavior.
- **Risks:** Flexible-array structs require exact allocation math; notification callback threading/lifetime bugs are likely; opcode ranges are semantically significant.
- **Study notes:** Map which APIs return caller-freed memory and which expect input GUID/interface identity.

### FILE: `sources/gaming/wine/include/wldp.h`
- **Purpose:** Windows Lockdown Policy (code integrity / dynamic code policy) query API declarations.
- **Important symbols/config:** Lockdown bit flags, `WLDP_HOST_ID`, `WLDP_WINDOWS_LOCKDOWN_MODE`, `WLDP_HOST_INFORMATION`.
- **Dependencies:** Win32 scalar types (`DWORD`, `HANDLE`, `WCHAR`, `HRESULT`).
- **Integration role:** Lets security-sensitive components query policy state and host context.
- **Risks:** Flag interpretation errors (defined-bit + policy bits) can invert security decisions.
- **Study notes:** Treat returned policy bits as authoritative policy contract, not heuristic hints.

### FILE: `sources/gaming/wine/include/wmcodecdsp.idl`
- **Purpose:** IDL for WM codec/DMO/MFT class IDs and one resampler properties interface.
- **Important symbols/config:** Many `MEDIASUBTYPE_*` GUID definitions; coclasses like `CMSH264DecoderMFT`, `CWMVDecMediaObject`; `IWMResamplerProps`.
- **Dependencies:** `mediaobj.idl`, `strmif.idl`.
- **Integration role:** Registers/declares COM activation and media subtype identity used by media pipelines.
- **Risks:** GUID mismatch breaks codec discovery; IDL coclass presence does not imply implementation completeness.
- **Study notes:** Cross-check CLSIDs and subtype GUIDs against actual factory/registration code.

### FILE: `sources/gaming/wine/include/wmdrmsdk.idl`
- **Purpose:** Minimal WM DRM content-enabler type library definitions and DRM OPL-related structs.
- **Important symbols/config:** `DRM_*` output protection structs; `WMDRMContentEnablerLib` and coclass `WMDRMContentEnablerActivate`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `mfobjects.idl`, `mfidl.idl`.
- **Integration role:** Type metadata for DRM-related COM activation/interoperation.
- **Risks:** Packed struct layout and pointer fields (`*rgIds`, `*rgVop`) are ABI-sensitive.
- **Study notes:** Verify marshalling assumptions for pointer-containing structs across COM boundaries.

### FILE: `sources/gaming/wine/include/wmistr.h`
- **Purpose:** WMI kernel/user-mode event block constants and base `WNODE_HEADER`.
- **Important symbols/config:** `WNODE_FLAG_*` bitmask family, `WMIDPREQUESTCODE`, `WNODE_HEADER` unions for historical context/timestamp/handle.
- **Dependencies:** Core Win32 types (`GUID`, `HANDLE`, `LARGE_INTEGER`).
- **Integration role:** Shared structural contract for WMI data/event packets.
- **Risks:** Union-field interpretation mistakes can corrupt event parsing.
- **Study notes:** Understand which `WNODE_FLAG_*` combinations imply payload format.

### FILE: `sources/gaming/wine/include/wmium.h`
- **Purpose:** User-mode WMI API declarations for querying, setting, and notification registration.
- **Important symbols/config:** `WMIAPI` calling-convention macro; `MOFRESOURCEINFOA/W`; notification flags/callback; `WmiInsertTimestamp` macro.
- **Dependencies:** `guiddef.h`, `basetsd.h`, `wmistr.h`.
- **Integration role:** Front-door API for legacy WMI block operations in user-mode tooling/components.
- **Risks:** Extensive A/W aliasing and buffer-size in/out params are easy to misuse; callback pointer types are weakly typed (`void *` contexts).
- **Study notes:** Trace ownership rules for returned buffers and expected `WmiFreeBuffer` usage.

### FILE: `sources/gaming/wine/include/wmiutils.idl`
- **Purpose:** COM interfaces for WMI path parsing/manipulation (`IWbemPath`, `IWbemPathKeyList`).
- **Important symbols/config:** Path status/create/text flag enums; path component mutators (`SetServer`, `SetNamespaceAt`, `SetClassName`, keys/scope operations); coclass `WbemDefPath`.
- **Dependencies:** `oaidl.idl`.
- **Integration role:** Utility COM layer used by WMI clients/providers to normalize and inspect object paths.
- **Risks:** Buffer-length in/out patterns and mutable path state increase off-by-one and state-consistency errors.
- **Study notes:** Focus on relative vs absolute path behavior (`IsRelative`, flags in `SetText`).

### FILE: `sources/gaming/wine/include/wmp.idl`
- **Purpose:** Large Windows Media Player type library: player object model, media/playlist/network/settings interfaces, events, coclass.
- **Important symbols/config:** Many enums (`WMPOpenState`, `WMPPlayState`, etc.), layered interfaces (`IWMPCore` -> `IWMPCore3` -> `IWMPPlayer4`), event interfaces (`IWMPEvents*`), coclass `WindowsMediaPlayer`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`; conditional macros for `threading/progid` outside WIDL.
- **Integration role:** Core COM automation and ActiveX contract for WMP-compatible hosting and scripting.
- **Risks:** Huge dispatch-ID/API surface; partial interface implementation causes app regressions; event ordering/dispatch compatibility is critical.
- **Study notes:** Prioritize `IWMPCore`/`IWMPPlayer4` plus `_WMPOCXEvents` for practical compatibility.

### FILE: `sources/gaming/wine/include/wmpids.h`
- **Purpose:** DISPID constants for WMP core and OCX events.
- **Important symbols/config:** `DISPID_WMPCOREEVENT_*` and `DISPID_WMPOCXEVENT_*` numeric IDs.
- **Dependencies:** None beyond C preprocessor.
- **Integration role:** Keeps event dispatch stable for automation/event sinks.
- **Risks:** Numeric mismatch with IDL event signatures breaks scripting clients silently.
- **Study notes:** Cross-validate against `IWMPEvents*` definitions in `wmp.idl`.

### FILE: `sources/gaming/wine/include/wmprealestate.idl`
- **Purpose:** Small WMP render configuration interfaces.
- **Important symbols/config:** `IWMPVideoRenderConfig::presenterActivate`, `IWMPRenderConfig::inProcOnly`.
- **Dependencies:** `unknwn.idl`, `ocidl.idl`, `mfidl.idl`.
- **Integration role:** Allows host/player configuration of rendering pipeline and activation model.
- **Risks:** `IMFActivate*` lifetime/threading assumptions can cause runtime faults.
- **Study notes:** Check where these interfaces are queried from player objects.

### FILE: `sources/gaming/wine/include/wmpservices.idl`
- **Purpose:** Graph creation hook interface for WMP service integration.
- **Important symbols/config:** `IWMPGraphCreation` with pre/post-render callbacks and `GetGraphCreationFlags`; `WMPGC_FLAGS_SUPPRESS_DIALOGS`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`.
- **Integration role:** Extension point for customizing DirectShow graph building behavior.
- **Risks:** Callback timing bugs can destabilize graph construction.
- **Study notes:** Confirm expected `filter_graph` interface identity at each callback.

### FILE: `sources/gaming/wine/include/wmsbuffer.idl`
- **Purpose:** Buffer abstraction interfaces used by WM SDK reader/writer paths.
- **Important symbols/config:** `INSSBuffer`, `INSSBuffer2`, `INSSBuffer3` with length/buffer access and property APIs.
- **Dependencies:** `objidl.idl`.
- **Integration role:** Fundamental media sample container contract across WM interfaces.
- **Risks:** Direct `BYTE **` access + mutable length can produce ownership and bounds bugs.
- **Study notes:** Understand max-length vs current-length semantics before implementing sample transforms.

### FILE: `sources/gaming/wine/include/wmsdk.h`
- **Purpose:** Umbrella include for Windows Media SDK public interfaces and error codes.
- **Important symbols/config:** Includes `wmsdkidl.h`, `asferr.h`, `nserror.h`; note says largely unimplemented on Wine.
- **Dependencies:** The included headers.
- **Integration role:** Convenience entry point for WM SDK consumers.
- **Risks:** Consumers may assume full Windows parity though implementation is partial.
- **Study notes:** Treat this as aggregation only; functionality lies in `wmsdkidl.idl`-driven interfaces.

### FILE: `sources/gaming/wine/include/wmsdkidl.idl`
- **Purpose:** Main Windows Media SDK COM/struct/type definition set (reader, writer, profile, codec, DRM, networking, metadata).
- **Important symbols/config:** Massive interface hierarchy (`IWMReader*`, `IWMWriter*`, `IWMProfile*`, `IWMHeaderInfo*`, `IWMDRMReader*`), status/data enums (`WMT_STATUS`, `WMT_ATTR_DATATYPE`), creation APIs via `cpp_quote` (`WMCreateReader`, etc.), media subtype GUID declarations.
- **Dependencies:** `oaidl.idl`, `wmsbuffer.idl`, `drmexternals.idl`.
- **Integration role:** Canonical ABI contract for WM components and media pipeline interoperability.
- **Risks:** Very high ABI/marshalling sensitivity; many size-is/in-out buffer contracts; partial implementation likely across interface versions.
- **Study notes:** Break study by subsystem: profile/config, async reader, sync reader, writer, DRM/network, metadata.

### FILE: `sources/gaming/wine/include/wmsecure.idl`
- **Purpose:** Secure channel/authorization interfaces for WM secure data exchange.
- **Important symbols/config:** `IWMAuthorizer`, `IWMSecureChannel`, `IWMGetSecureChannel`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`.
- **Integration role:** Provides certificate/signature exchange and encrypted shared-data operations in WM ecosystem.
- **Risks:** Crypto/security semantics are opaque from IDL alone; incorrect buffer ownership on `BYTE **` returns is dangerous.
- **Study notes:** Validate caller ownership rules and expected certificate formats in implementation code.

### FILE: `sources/gaming/wine/include/wnaspi32.h`
- **Purpose:** ASPI/SCSI API compatibility header with command/status constants and SRB packet layouts.
- **Important symbols/config:** `SC_*` command codes, `SS_*`/`HASTAT_*` statuses, packed SRB structs/unions (`#pragma pack(push,1)`), core APIs (`SendASPI32Command` etc.).
- **Dependencies:** Win32 base types, C calling conventions.
- **Integration role:** Supports legacy CD/DVD/SCSI software expecting Adaptec/MS ASPI interfaces.
- **Risks:** Strict packed layout and callback fields are ABI-critical; wrong packing/calling convention breaks hardware I/O paths.
- **Study notes:** Compare struct offsets against MS/Adaptec docs when debugging device issues.

### FILE: `sources/gaming/wine/include/wofapi.h`
- **Purpose:** Declares `WofShouldCompressBinaries`.
- **Important symbols/config:** Single API: `BOOL WINAPI WofShouldCompressBinaries(const WCHAR *, ULONG *)`.
- **Dependencies:** Win32 types.
- **Integration role:** Minimal WOF (Windows Overlay Filter) policy query surface.
- **Risks:** Sparse header suggests limited coverage; callers may expect broader WOF API set.
- **Study notes:** Find implementation to determine supported path types and output semantics.

### FILE: `sources/gaming/wine/include/wownt16.h`
- **Purpose:** Minimal WOW16 generic thunk constants.
- **Important symbols/config:** `CPEX_DEST_STDCALL`, `CPEX_DEST_CDECL`.
- **Dependencies:** None.
- **Integration role:** Calling-convention selection flags for 16-bit thunking helpers.
- **Risks:** Wrong flag yields stack/call corruption in cross-arch callbacks.
- **Study notes:** Pair with `wownt32.h` callback APIs for end-to-end thunk path.

### FILE: `sources/gaming/wine/include/wownt32.h`
- **Purpose:** WOW32 thunking API declarations and handle conversion helpers between 16-bit and 32-bit worlds.
- **Important symbols/config:** `WOWGetVDMPointer*`, `WOWGlobal*16`, `WOWHandle16/32`, `WOWCallback16/Ex`, `WOW_HANDLE_TYPE`; Wine-specific `__WINESRC__` macro remaps to `K32*`.
- **Dependencies:** Win32 handle/types and calling conventions.
- **Integration role:** Core compatibility bridge for 16-bit app support on 32-bit subsystem emulation.
- **Risks:** Conversion macros differ between Wine/internal and external builds; handle truncation assumptions (`LOWORD`) are fragile.
- **Study notes:** Distinguish optimized macro fast-paths vs function-based conversions.

### FILE: `sources/gaming/wine/include/wpcapi.idl`
- **Purpose:** Windows Parental Controls COM interfaces and coclass.
- **Important symbols/config:** Restriction/visibility enums, interfaces `IWPCSettings`, `IWPCGamesSettings`, `IWPCWebSettings`, `IWindowsParentalControls*`, coclass `WindowsParentalControls`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`.
- **Integration role:** Policy query/override contract for app filtering, web restrictions, game blocking.
- **Risks:** Policy semantics are security-sensitive; missing/partial behavior can misreport restrictions.
- **Study notes:** Validate SID-based query flows and override prompt behavior.

### FILE: `sources/gaming/wine/include/ws2bth.h`
- **Purpose:** Winsock Bluetooth socket definitions.
- **Important symbols/config:** `BTHPROTO_RFCOMM`/`WS_BTHPROTO_RFCOMM`, `BT_PORT_ANY`, packed `SOCKADDR_BTH`.
- **Dependencies:** Bluetooth types (`BTH_ADDR`, `GUID`) from broader winsock/bluetooth headers.
- **Integration role:** Enables AF_BTH address formatting and protocol selection for RFCOMM sockets.
- **Risks:** `#pragma pack(push,1)` means strict wire/layout expectations.
- **Study notes:** Check interactions with `USE_WS_PREFIX` namespacing mode.

### FILE: `sources/gaming/wine/include/ws2def.h`
- **Purpose:** Base Winsock2 common types, address families, protocol enums, socket address structs, cmsg macros.
- **Important symbols/config:** `USE_WS_PREFIX` dual-namespace macro strategy; `SOCKADDR`, `SOCKADDR_IN`, `SOCKADDR_STORAGE`, `WSAMSG`, `ADDRINFOEXA/W`, `IPPROTO` enum.
- **Dependencies:** `inaddr.h`.
- **Integration role:** Foundational networking type layer used by higher ws2 headers and API declarations.
- **Risks:** Prefix mode changes symbol names globally; macro-heavy cmsg traversal is error-prone; padding/alignment constants are ABI-sensitive.
- **Study notes:** Understand `WS(x)` indirection and where prefixed vs unprefixed builds are expected.

### FILE: `sources/gaming/wine/include/ws2ipdef.h`
- **Purpose:** IPv4/IPv6 socket option constants, address structs, multicast/request structs, helper macros/functions.
- **Important symbols/config:** `SOCKADDR_IN6`, `SOCKADDR_INET`, `IPV6_*`/`IP_*` options, `IN6_IS_ADDR_*` inline checks, many prefix init constants.
- **Dependencies:** `in6addr.h`, types from `ws2def.h`.
- **Integration role:** IP-level options/types shared by ws2tcpip and socket option handling.
- **Risks:** Enormous constant surface; prefix-mode duplication can drift; inline address checks depend on byte-order assumptions.
- **Study notes:** Verify constant values against platform expectations when diagnosing `setsockopt` incompatibilities.

### FILE: `sources/gaming/wine/include/ws2spi.h`
- **Purpose:** Winsock Service Provider Interface (SPI) management and utility APIs.
- **Important symbols/config:** Provider install/update/deinstall APIs (`WSCInstallProvider`, `WSCUpdateProvider`, etc.), `WPUCompleteOverlappedRequest`, `WSC_PROVIDER_INFO_TYPE`.
- **Dependencies:** `winsock2.h`.
- **Integration role:** Used by namespace/protocol provider installers and LSP-style integrations.
- **Risks:** Registry/provider-order operations are high-impact; wrong provider path/order can break networking stack.
- **Study notes:** Track expected privilege/environment assumptions for provider management calls.

### FILE: `sources/gaming/wine/include/ws2tcpip.h`
- **Purpose:** TCP/IP helper API declarations (`getaddrinfo`, `getnameinfo`, `inet_ntop/pton`, extended async variants).
- **Important symbols/config:** `ADDRINFOA/W`, `AI_*` and `NI_*` flags, `gai_strerrorA/W` inline stubs, A/W and prefixed aliases.
- **Dependencies:** `winsock2.h`, `ws2ipdef.h`, `limits.h`.
- **Integration role:** Modern hostname/address resolution and textual IP conversion layer on top of Winsock.
- **Risks:** `gai_strerror*` currently returns empty string (stub behavior); inconsistent macro aliasing in mixed Unicode builds can surprise callers.
- **Study notes:** Confirm behavior of `GetAddrInfoEx*` overlapped/cancel paths in implementation.

### FILE: `sources/gaming/wine/include/wsdapi.h`
- **Purpose:** Umbrella include for WSD (Web Services on Devices) API components.
- **Important symbols/config:** Includes `wsdbase.h`, `wsdxml.h`, `wsdxmldom.h`, `wsdtypes.h`, `wsddisco.h`, `wsdutil.h`.
- **Dependencies:** Those subordinate headers.
- **Integration role:** Single entry point for consumers of WSD discovery/XML/message APIs.
- **Risks:** None intrinsic; risk is hidden transitive dependency complexity.
- **Study notes:** Use as top-level include; drill down per sub-header for behavior.

### FILE: `sources/gaming/wine/include/wsdbase.idl`
- **Purpose:** Base WSD transport/address/message-parameter COM interfaces.
- **Important symbols/config:** `IWSDAddress`, `IWSDTransportAddress`, `IWSDUdpAddress`, `IWSDMessageParameters`, `IWSDUdpMessageParameters`; creation helpers `WSDCreateUdpAddress`, `WSDCreateUdpMessageParameters`.
- **Dependencies:** `objidl.idl`.
- **Integration role:** Provides common transport/address abstraction for WSD discovery and SOAP messaging.
- **Risks:** Uses `SOCKADDR_STORAGE` interop and local COM interfaces; marshalling assumptions must match in-process usage.
- **Study notes:** Pay attention to safe serialization flag and retransmit parameter semantics.

### FILE: `sources/gaming/wine/include/wsddisco.idl`
- **Purpose:** WSD discovery provider/publisher/service interfaces.
- **Important symbols/config:** `IWSDiscoveryProvider*`, `IWSDiscoveryPublisher*`, `IWSDiscoveredService`, scope matching rule interface; create functions for provider/publisher.
- **Dependencies:** `objidl.idl`, `wsdxmldom.h`, `wsdtypes.h`.
- **Integration role:** Defines discovery workflow: search/probe/resolve, publish/unpublish, callbacks.
- **Risks:** Async notification sequencing and optional argument handling can cause interoperability bugs.
- **Study notes:** Map the provider-notify and publisher-notify callback lifecycle.

### FILE: `sources/gaming/wine/include/wsdtypes.h`
- **Purpose:** Core WSD SOAP/discovery data structures.
- **Important symbols/config:** `WSD_SOAP_HEADER`, `WSD_SOAP_MESSAGE`, endpoint reference structs, linked-list types (`WSD_NAME_LIST`, `WSD_URI_LIST`), probe/scope structs.
- **Dependencies:** Forward references to XML types (`WSDXML_*`) and `IWSDMessageParameters`.
- **Integration role:** Shared in-memory schema for WSD XML/SOAP operations.
- **Risks:** Pointer-rich linked structures need careful lifetime management.
- **Study notes:** Understand list topology (`Next`) and ownership conventions before mutation.

### FILE: `sources/gaming/wine/include/wsdutil.h`
- **Purpose:** WSD memory-linking helpers and XML utility routines.
- **Important symbols/config:** Linked-memory allocator family (`WSDAllocateLinkedMemory`, attach/detach/free) and XML helper APIs (`WSDXMLAddChild`, `WSDXMLGetValueFromAny`, etc.).
- **Dependencies:** WSD XML types.
- **Integration role:** Utility layer for building/managing WSD XML trees with coordinated memory lifetimes.
- **Risks:** Misusing parent/child linked memory can leak or double-free.
- **Study notes:** Treat linked-memory API as ownership graph, not plain malloc/free.

### FILE: `sources/gaming/wine/include/wsdxml.idl`
- **Purpose:** WSD XML context interface for namespace/name/type registration.
- **Important symbols/config:** `IWSDXMLContext` methods `AddNamespace`, `AddNameToNamespace`, `SetNamespaces`, `SetTypes`; `WSDXMLCreateContext`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `wsdxmldom.h`.
- **Integration role:** Central registry/context feeding XML serialization/deserialization in WSD stack.
- **Risks:** Layer-number ordering in `SetNamespaces/SetTypes` may affect resolution precedence.
- **Study notes:** Inspect how context layering is consumed by discovery/provider code.

### FILE: `sources/gaming/wine/include/wsdxmldom.h`
- **Purpose:** Plain C structs for WSD XML DOM representation.
- **Important symbols/config:** Namespace/name/attribute/node/element/text structs; node type enum (`ElementType`, `TextType`).
- **Dependencies:** None beyond base types.
- **Integration role:** Data model backing WSD XML utilities and serializers.
- **Risks:** Manual pointer graph manipulation is fragile; cyclic/invalid linkage can corrupt traversal.
- **Study notes:** Follow parent/next/first-child relationships carefully when editing trees.

### FILE: `sources/gaming/wine/include/wshisotp.h`
- **Purpose:** ISO TP protocol constants for Winsock.
- **Important symbols/config:** `ISOPROTO_TP4`, alias `ISOPROTO_TP`.
- **Dependencies:** None.
- **Integration role:** Legacy protocol-number compatibility.
- **Risks:** Very small surface; main risk is assuming wider API coverage.
- **Study notes:** Likely consumed only by niche legacy transport code.

### FILE: `sources/gaming/wine/include/wsipx.h`
- **Purpose:** IPX socket address struct and NSPROTO constants.
- **Important symbols/config:** `SOCKADDR_IPX`, `NSPROTO_IPX/SPX/SPXII` (+ prefixed variants).
- **Dependencies:** `USE_WS_PREFIX` macro mode.
- **Integration role:** Supports legacy Novell/IPX network software expectations.
- **Risks:** Legacy protocol support may be partial in modern stacks.
- **Study notes:** Validate prefix mode and struct layout before interop testing.

### FILE: `sources/gaming/wine/include/wsnwlink.h`
- **Purpose:** NWLink/IPX socket option constants and address info struct.
- **Important symbols/config:** `IPX_*` socket options; `IPX_ADDRESS_DATA`.
- **Dependencies:** `USE_WS_PREFIX` macro mode.
- **Integration role:** Option-level control surface for IPX/NWLink providers.
- **Risks:** Option constants are platform-compatibility critical; unsupported options may fail silently.
- **Study notes:** Correlate with socket `getsockopt/setsockopt` implementation coverage.

### FILE: `sources/gaming/wine/include/wspiapi.h`
- **Purpose:** Minimal compatibility header for ws2spi helper layer.
- **Important symbols/config:** Includes only C runtime headers (`stdio.h`, `stdlib.h`, `string.h`).
- **Dependencies:** CRT headers.
- **Integration role:** Placeholder/shim include to satisfy source compatibility.
- **Risks:** No API declarations here; consumers expecting full Microsoft `wspiapi.h` behavior may be surprised.
- **Study notes:** Check where this header is included to see if it is only a build-time compatibility artifact.

### FILE: `sources/gaming/wine/include/wtsapi32.h`
- **Purpose:** Terminal Services / Remote Desktop session management API declarations.
- **Important symbols/config:** Session/process/server structs (`WTS_SESSION_INFO*`, `WTS_PROCESS_INFO*`, `WTSINFO*`), enums for info/config/state classes, core APIs (`WTSEnumerate*`, `WTSQuerySessionInformation*`, notifications, remote control).
- **Dependencies:** Win32 security/session types (`PSID`, `PHANDLE`, `HWND`, etc.).
- **Integration role:** Enables remote-session-aware management utilities and app behavior checks.
- **Risks:** Extensive A/W pointer-return APIs require `WTSFreeMemory`; session ID constants (`WTS_CURRENT_SESSION`, `WTS_ANY_SESSION`) are easy to misuse.
- **Study notes:** Prioritize memory ownership and cross-session privilege requirements.

### FILE: `sources/gaming/wine/include/wtypes.idl`
- **Purpose:** Foundational COM/OLE/Win32 type IDL definitions and wire-marshalling contracts.
- **Important symbols/config:** Handle marshal unions (`userHGLOBAL`, `userHBITMAP`, etc.), automation core (`BSTR`, `VARIANT_BOOL`, `VARENUM`, `DECIMAL`, `CY`), many basic Win32 structs/macros mirrored via IDL/C `cpp_quote`.
- **Dependencies:** `wtypesbase.idl`.
- **Integration role:** Baseline type system used by many COM IDLs; critical for RPC/marshalling compatibility.
- **Risks:** Extremely ABI-sensitive; incorrect wire format definitions break COM/RPC interoperability broadly.
- **Study notes:** Treat as canonical type contract; changes must be validated against generated proxy/stub behavior.

