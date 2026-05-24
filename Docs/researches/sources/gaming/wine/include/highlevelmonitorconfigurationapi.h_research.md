# Research: sources/gaming/wine/include/highlevelmonitorconfigurationapi.h

Source group: `group-019934-58f149d0c1d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/gdiplusimaging.h`
- **Purpose:** GDI+ imaging ABI surface: image format/frame GUIDs, lock/rotate enums, codec/bitmap/property metadata structs, and EXIF/property tag constants.
- **Important symbols/config:** `ImageFormat*` GUIDs, `FrameDimension*`, `EncoderParameter(s)`, `ImageCodecInfo`, `BitmapData`, `PropertyItem`, `ImageLockMode`, `RotateFlipType`, many `PropertyTag*` and `PropertyTagType*` defines.
- **Dependencies:** Core Win32/GDI+ types (`GUID`, `CLSID`, `WCHAR`, `BYTE`, `PROPID`, `PixelFormat`, `UINT_PTR`), C vs C++ dual definitions.
- **Integration role:** Shared contract between GDI+ callers and codecs/metadata handlers; constants must match Windows for binary compatibility.
- **Risks:** Flexible-array pattern (`Parameter[1]`, `Entries[1]` style usage), undocumented `BitmapData.Reserved` behavior in C path, alias values in `RotateFlipType` can confuse logic if treated as unique.
- **Study notes:** Treat property tags as protocol constants; verify packing/size assumptions before serializing or FFI binding.

### `sources/gaming/wine/include/gdiplusinit.h`
- **Purpose:** Startup/shutdown API for GDI+ runtime initialization.
- **Important symbols/config:** `DebugEventLevel`, callback typedefs, `GdiplusStartupInput` (C++ ctor defaulting `GdiplusVersion=1`), `GdiplusStartupOutput`, `GdiplusStartup`, `GdiplusShutdown`.
- **Dependencies:** `Status` enum (from GDI+ base types), WinAPI calling convention/types.
- **Integration role:** Required entry point handshake before most GDI+ operations.
- **Risks:** Mismatched startup/shutdown token lifecycle, callback ABI mismatch, suppress flags changing threading/codec behavior.
- **Study notes:** Check caller ownership of token and whether background thread suppression requires manual notification hooks.

### `sources/gaming/wine/include/gdiplusmem.h`
- **Purpose:** Declares GDI+ allocator/free pair.
- **Important symbols/config:** `GdipAlloc`, `GdipFree`, `WINGDIPAPI`, Wine allocation attributes (`__WINE_ALLOC_SIZE`, `__WINE_DEALLOC`, `__WINE_MALLOC`).
- **Dependencies:** Compiler attribute support and consistent calling convention.
- **Integration role:** Centralized heap boundary for GDI+ objects crossing module boundaries.
- **Risks:** Mixing with non-`GdipFree` deallocator or incorrect calling convention leads to heap corruption.
- **Study notes:** Keep allocation/deallocation paired; useful signal for static analysis via attributes.

### `sources/gaming/wine/include/gdiplusmetaheader.h`
- **Purpose:** Metafile header structures and C++ helper accessors for WMF/EMF/EMF+ metadata.
- **Important symbols/config:** `ENHMETAHEADER3`, packed `WmfPlaceableFileHeader`, `MetafileHeader` fields/helpers, `GDIP_EMFPLUSFLAGS_DISPLAY`.
- **Dependencies:** `METAHEADER`, `RECTL`, `SIZEL`, `MetafileType`, `Rect`, packing pragmas.
- **Integration role:** Parsing/reporting metafile characteristics in imaging/printing paths.
- **Risks:** `#pragma pack(push,2)` ABI sensitivity, union interpretation depends on `Type`, C and C++ layouts must stay identical.
- **Study notes:** Validate structure sizes/offsets when porting; use `Type` guard methods before reading union members.

### `sources/gaming/wine/include/gdipluspixelformats.h`
- **Purpose:** Pixel format encoding constants/utilities plus palette/dither enums.
- **Important symbols/config:** `ARGB`, `PixelFormat`, format flag bitmasks, canonical `PixelFormat*` values, helpers (`IsIndexedPixelFormat`, `GetPixelFormatSize`), `ColorPalette`, `DitherType`, `PaletteType`.
- **Dependencies:** Win32 integral types and shared pixel semantics across GDI+.
- **Integration role:** Standard format vocabulary for decoders, bitmap locks, conversion logic.
- **Risks:** Bitfield-encoded formats are easy to misuse (confusing ID vs bpp bits), `Entries[1]` variable-size struct handling.
- **Study notes:** Decode format with masks/helpers instead of hardcoding assumptions.

### `sources/gaming/wine/include/gdiplustypes.h`
- **Purpose:** Core GDI+ primitive types/status codes and geometry helper classes.
- **Important symbols/config:** `REAL`, `Status` enum, abort callback typedefs, `Point/PointF/Rect/RectF/SizeF/PathData/CharacterRange` C++ and C variants.
- **Dependencies:** `EmfPlusRecordType`, WinAPI callback macros/types.
- **Integration role:** Foundational types consumed across most GDI+ headers/APIs.
- **Risks:** C++ `PathData` destructor uses `delete` (not `delete[]`) for pointer members; several `FIXME` comments imply partial API parity.
- **Study notes:** Treat this as compatibility surface first, feature-completeness second; audit memory ownership conventions around `PathData`.

### `sources/gaming/wine/include/getdts.idl`
- **Purpose:** IDL for `IGetDataSource` COM interface.
- **Important symbols/config:** `GetDataSource` with `iid_is`, `[local]` + `RemoteGetDataSource` (`call_as`) RPC form and `IErrorInfo` out param.
- **Dependencies:** COM base (`IUnknown`, `REFIID`, marshalling attributes).
- **Integration role:** Data-source retrieval abstraction for OLE DB style components.
- **Risks:** Local/remote signature mismatch bugs can break proxy/stub interoperability.
- **Study notes:** `call_as` pattern is key for dual local/RPC behavior; check generated proxy code.

### `sources/gaming/wine/include/guiddef.h`
- **Purpose:** Canonical GUID/IID/CLSID type and macro definitions, including `DEFINE_GUID` behavior.
- **Important symbols/config:** `GUID` struct (LP64-sensitive `Data1` type), `__CRT_UUID_DECL`, `__uuidof` emulation templates, `REFGUID/REFIID/...`, `IsEqualGUID`, C++ operators.
- **Dependencies:** Compiler feature macros (`__GNUC__`, `__MINGW32__`, C++) and `EXTERN_C`.
- **Integration role:** Core identity/ABI layer for all COM/Win32 interface declarations.
- **Risks:** `INITGUID` controls definition vs declaration (ODR/multiple-definition hazards), platform-width differences can break binary interop if redefined incorrectly.
- **Study notes:** Never duplicate GUID struct definitions elsewhere; rely on this header to keep ABI consistent.

### `sources/gaming/wine/include/hidusage.h`
- **Purpose:** HID usage page/usage ID constants and `USAGE` typedef.
- **Important symbols/config:** Many `HID_USAGE_*` and `HID_USAGE_PAGE_*` defines covering generic desktop, keyboard, LED, digitizer, telephony, haptics, etc.
- **Dependencies:** `USHORT` type; consumer expects USB HID Usage Tables semantics.
- **Integration role:** Lookup constants for HID report parsing/mapping in input stack.
- **Risks:** Spec drift noted explicitly in haptics comments; duplicate-like values (e.g., generic indicator) can confuse reverse maps.
- **Study notes:** Prefer page+usage pair handling, not usage alone.

### `sources/gaming/wine/include/highlevelmonitorconfigurationapi.h`
- **Purpose:** High-level monitor configuration enum types (DDC/CI style feature categories).
- **Important symbols/config:** `MC_COLOR_TEMPERATURE`, `MC_POSITION_TYPE`, `MC_SIZE_TYPE`, `MC_DRIVE_TYPE`, `MC_GAIN_TYPE`, `MC_DISPLAY_TECHNOLOGY_TYPE`.
- **Dependencies:** Plain C enums and pointer typedefs.
- **Integration role:** Shared type layer for monitor config APIs in display-management code.
- **Risks:** Enum value ordering is API contract; changing order breaks callers.
- **Study notes:** This header is type-only; operational semantics live in corresponding API functions elsewhere.

### `sources/gaming/wine/include/hlguids.h`
- **Purpose:** Declares CLSIDs for hyperlinking COM classes/services.
- **Important symbols/config:** `CLSID_StdHlink`, `CLSID_StdHlinkBrowseContext`, `CLSID_IID_IExtensionServices`.
- **Dependencies:** `DEFINE_GUID` from GUID infrastructure.
- **Integration role:** Activation/identity constants for `hlink` subsystem.
- **Risks:** Naming oddity (`CLSID_IID_IExtensionServices`) may be historically accurate but easy to misuse.
- **Study notes:** Ensure GUID declarations are included in exactly one `INITGUID` translation unit if definitions are needed.

### `sources/gaming/wine/include/hlink.idl`
- **Purpose:** Full COM contract for hyperlink navigation framework (`IHlink`, site/frame/browse-context/target/extension interfaces).
- **Important symbols/config:** Many enums/flags (`HLNF`, `HLFNAMEF`, stack IDs), helper exported `Hlink*` functions via `cpp_quote`, interfaces `IHlink`, `IHlinkSite`, `IHlinkBrowseContext`, `IHlinkFrame`, etc.
- **Dependencies:** `urlmon.idl`, monikers/binding COM types (`IMoniker`, `LPBC`, `IBindStatusCallback`, `RECT`, `BSTR`).
- **Integration role:** Navigation/history plumbing used by URL moniker and host containers (browser-like embedding scenarios).
- **Risks:** Mix of `[local]` interfaces and automation-unfriendly types complicates proxy generation; many optional pointers require strict null-handling.
- **Study notes:** Map this as protocol state machine (register, navigate, stack update) rather than isolated methods.

### `sources/gaming/wine/include/holographicspaceinterop.idl`
- **Purpose:** WinRT interop interface to create holographic space objects from `HWND`.
- **Important symbols/config:** `IHolographicSpaceInterop::CreateForWindow(HWND, REFIID, void**)`.
- **Dependencies:** `inspectable.idl` (`IInspectable`) and Win32 window handle types.
- **Integration role:** Bridge between classic desktop windows and WinRT holographic APIs.
- **Risks:** IID-driven output typing means caller-side interface mismatch can fail at runtime.
- **Study notes:** Treat as factory/adapter boundary; thread apartment and window ownership likely matter in implementation.

### `sources/gaming/wine/include/hrtfapoapi.idl`
- **Purpose:** HRTF audio APO definitions and control interface.
- **Important symbols/config:** gain/distance constants, spatial structs (`HrtfPosition`, `HrtfOrientation`), directivity/distance decay enums+structs, `CreateHrtfApo`, `IXAPOHrtfParameters`.
- **Dependencies:** `xapo.idl`, `IXAPO`, COM `IUnknown`, float math limits.
- **Integration role:** Defines initialization and runtime parameter control for 3D spatialization APO.
- **Risks:** Nested struct polymorphism by convention (e.g., cardioid/cone extending base) is ABI-fragile in C; pointer fields in `HrtfApoInit` require lifetime discipline.
- **Study notes:** Validate parameter ranges against defined min/max constants before calling setters.

### `sources/gaming/wine/include/hstring.idl`
- **Purpose:** Declares WinRT `HSTRING` and `HSTRING_HEADER` ABI types.
- **Important symbols/config:** opaque `HSTRING__`, `wire_marshal(wireBSTR)`, `DECLARE_HANDLE(HSTRING_BUFFER)`, architecture-sized `HSTRING_HEADER.Reserved2`.
- **Dependencies:** `wtypes.idl`, RPC marshalling behavior.
- **Integration role:** Core string handle type for WinRT-compatible interfaces.
- **Risks:** Size/layout differs by `_WIN64`; misuse as plain `wchar_t*` is invalid.
- **Study notes:** Handle is opaque; creation/deletion functions are elsewhere and must be used for safety.

### `sources/gaming/wine/include/htiface.idl`
- **Purpose:** COM interfaces for target frame navigation internals (legacy MSHTML/urlmon ecosystem).
- **Important symbols/config:** `ITargetFrame`, `ITargetFramePriv`, `ITargetFramePriv2`, navigation flags and marshalled `NAVIGATEDATA`.
- **Dependencies:** `objidl.idl`, `oleidl.idl`, `urlmon.idl`, includes `htiframe.h`.
- **Integration role:** Higher-level frame lookup/navigation orchestration around hyperlinks and URIs.
- **Risks:** Multiple similar interfaces increase ambiguity; URL string vs `IUri` overload path (`AggregatedNavigation2`) can diverge behavior.
- **Study notes:** Compare with `htiframe.idl` to separate public vs private/extended responsibilities.

### `sources/gaming/wine/include/htiframe.idl`
- **Purpose:** COM interfaces for frame notification/container behavior (`ITargetNotify`, `ITargetFrame2`, `ITargetContainer`).
- **Important symbols/config:** frame option enums (`FRAMEOPTIONS_*`), find flags, methods for frame naming/src/options/margins and target aliasing.
- **Dependencies:** `objidl.idl`, `oleidl.idl`.
- **Integration role:** Lower-level frame/container contract used by host implementations and navigation layers.
- **Risks:** Similar method names across related interfaces can cause incorrect QI/use paths.
- **Study notes:** Useful to model frame lifecycle callbacks (`OnCreate`, `OnReuse`) during host integration analysis.

### `sources/gaming/wine/include/htmlhelp.h`
- **Purpose:** HTML Help API constants, structs, notifications, and `HtmlHelpA/W` declaration.
- **Important symbols/config:** command IDs (`HH_*`), window property/toolbar/tab flags, large config structs (`HH_WINTYPEA/W`), popup/alink/query structs, notification types, `HH_GPROPID`.
- **Dependencies:** Win32 UI types (`HWND`, `RECT`, `NMHDR`, `HINSTANCE`, `VARIANT` guarded by `__oaidl_h__`).
- **Integration role:** Defines wire format for CHM help viewer control and host-window configuration.
- **Risks:** Very large structs with many string pointers and ANSI/Unicode dual forms are error-prone; command constants overlap intentionally (`HH_DISPLAY_TOPIC`/`HH_HELP_FINDER`).
- **Study notes:** Always set `cbStruct` and match A/W variant consistently.

### `sources/gaming/wine/include/http.h`
- **Purpose:** HTTP Server API (http.sys style) types, flags, request/response structs, and function prototypes.
- **Important symbols/config:** version structs/macros, queue/session/url-group IDs, header enums, `HTTP_REQUEST_V1/V2`, `HTTP_RESPONSE_V1/V2`, data chunks, QoS/binding properties, `Http*` function family.
- **Dependencies:** Winsock headers, overlapped I/O types, security/handle types.
- **Integration role:** Kernel-style async HTTP server contract for applications emulating/using Windows HTTP API.
- **Risks:** Struct versioning and C/C++ layout differences (`inheritance` vs embedded struct), many pointer-length pairs, async completion semantics.
- **Study notes:** Treat request/response objects as externally sized buffers; preserve strict field initialization rules.

### `sources/gaming/wine/include/httprequest.idl`
- **Purpose:** Automation library for `WinHttpRequest` COM component.
- **Important symbols/config:** `WinHttp` type library, proxy/credentials enums, `WinHttpRequestOption`, `WinHttpRequestAutoLogonPolicy`, dual `IWinHttpRequest` interface methods/properties, coclass `WinHttpRequest`.
- **Dependencies:** `httprequestid.h` DISPIDs, `oaidl.idl`, `stdole2.tlb`.
- **Integration role:** Script/automation-facing wrapper over WinHTTP client behavior.
- **Risks:** DISPIDs must remain stable; optional `VARIANT` arguments require careful default handling and conversion.
- **Study notes:** Interface is dual/oleautomation, so both vtable and `IDispatch` callers depend on signature stability.

### `sources/gaming/wine/include/httprequestid.h`
- **Purpose:** Central DISPID assignments for `IWinHttpRequest`.
- **Important symbols/config:** `DISPID_HTTPREQUEST_*` macros from a single base.
- **Dependencies:** Used by IDL and COM automation implementation.
- **Integration role:** Guarantees stable method/property IDs for late-bound clients.
- **Risks:** Reordering/changing values breaks scripting compatibility.
- **Study notes:** Keep this as source of truth for dispatch map.

### `sources/gaming/wine/include/i_cryptasn1tls.h`
- **Purpose:** Internal ASN.1 TLS-related crypto module handles and install/get APIs.
- **Important symbols/config:** opaque `ASN1decoding_t` / `ASN1encoding_t` / `ASN1module_t`, module handle `HCRYPTASN1MODULE`, `I_CryptInstallAsn1Module`, decoder/encoder getters.
- **Dependencies:** WinAPI types and calling conventions.
- **Integration role:** Dynamic ASN.1 module registration/access used by crypto components.
- **Risks:** Opaque pointer handles hide ownership/lifetime; misuse can leak or dangle module resources.
- **Study notes:** API naming indicates internal contract; verify expected caller module lifecycle before use.

### `sources/gaming/wine/include/iads.idl`
- **Purpose:** Large Active Directory Services (ADSI) type library and interface definitions.
- **Important symbols/config:** Numerous ADS enums/types (`ADS_RIGHTS_ENUM`, `ADSVALUE`, search structs), core interfaces (`IADs`, `IADsContainer`, `IADsUser`, `IDirectorySearch`, `IDirectoryObject`, etc.), coclasses (`Pathname`, `ADSystemInfo`, `DNWithBinary`, `DNWithString`).
- **Dependencies:** `oaidl.idl`, COM automation, many Win32 directory/security data types.
- **Integration role:** Primary COM contract for directory object access, schema/property manipulation, search operations.
- **Risks:** Extremely broad surface with mixed local/non-local interfaces; complex unions and provider-specific semantics make marshalling and type coercion fragile.
- **Study notes:** Break study by interface family (automation object model vs low-level search/object interfaces) to manage complexity.

### `sources/gaming/wine/include/icftypes.idl`
- **Purpose:** Shared enum types for Internet Connection Firewall / Windows Firewall COM APIs.
- **Important symbols/config:** profile/version/policy/scope/service/protocol/rule/action/modify-state enums (`NET_FW_*`).
- **Dependencies:** `wtypes.idl`.
- **Integration role:** Common type vocabulary consumed by firewall-related interfaces in other IDLs.
- **Risks:** Bitmask vs ordinal enums mixed (`NET_FW_PROFILE_TYPE2` is flags); treating all as plain enums can cause logic bugs.
- **Study notes:** Distinguish legacy profile model (`PROFILE_TYPE`) from v2 flags model (`PROFILE_TYPE2`).

### `sources/gaming/wine/include/icm.h`
- **Purpose:** Image Color Management (ICM/WCS) API declarations, profile/color data structures, constants, and function prototypes.
- **Important symbols/config:** `HPROFILE`/`HTRANSFORM`, `COLOR` union and `COLORTYPE`, `BMFORMAT`, profile headers (`PROFILEHEADER`, `PROFILE`), enumeration filters (`ENUMTYPEA/W`), extensive `*ColorProfile*`, `Translate*`, `Wcs*` APIs, many ICC signature constants.
- **Dependencies:** GDI/Win32 types (`CIEXYZ`, `LOGCOLORSPACE`, callbacks, ANSI/Unicode duals).
- **Integration role:** Core color pipeline interface for profile management and color-space transforms.
- **Risks:** Large API with many in/out buffers and encoding variants; structure initialization and buffer-size negotiation errors are common.
- **Study notes:** Track separately: profile store operations, transform creation, and per-pixel translation functions.

### `sources/gaming/wine/include/icmpapi.h`
- **Purpose:** ICMP echo API declarations for IPv4/IPv6 ping operations.
- **Important symbols/config:** handle lifecycle (`IcmpCreateFile`, `Icmp6CreateFile`, `IcmpCloseHandle`), send APIs (`IcmpSendEcho`, `IcmpSendEcho2`, `IcmpSendEcho2Ex`, `Icmp6SendEcho2`), reply parsers.
- **Dependencies:** IP helper/socket-related types (`IPAddr`, `sockaddr_in6`, `PIP_OPTION_INFORMATION`), optional `PIO_APC_ROUTINE` based on include guards.
- **Integration role:** User-mode network diagnostics and reachability checks.
- **Risks:** Async APC/event variants require careful synchronization; conditional `ApcRoutine` type changes with include order (`__WINE_WINTERNL_H`).
- **Study notes:** Include-order sensitivity is notable; standardize headers before consuming these prototypes.

### `sources/gaming/wine/include/icodecapi.idl`
- **Purpose:** COM interface for codec parameter discovery/configuration and settings serialization.
- **Important symbols/config:** `CodecAPIEventData`, `ICodecAPI` methods (`IsSupported`, range/value APIs, event registration, defaults, notify variants, stream load/save).
- **Dependencies:** `unknwn.idl`, `oaidl.idl`, `IStream`, `VARIANT`, `GUID`.
- **Integration role:** Generic control plane for media codec properties across encoder/decoder components.
- **Risks:** Methods returning allocated arrays (`VARIANT**`, `GUID**`) require clear allocation/free conventions; interface marked `local` affects remoting assumptions.
- **Study notes:** Group methods by capability: introspection, mutation, notification, bulk settings persistence.

