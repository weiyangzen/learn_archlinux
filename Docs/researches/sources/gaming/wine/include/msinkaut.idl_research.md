# Research: sources/gaming/wine/include/msinkaut.idl

Source group: `group-019941-c27c48bbe7f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/msinkaut.idl`
- **Purpose:** Defines the COM type library `MSINKAUTLib` (Ink Automation) used for digital ink capture, editing, rendering, recognition, clipboard, tablet/cursor metadata, and overlay behavior.
- **Important symbols/config:** Large enum set (`InkBoundingBoxMode`, `InkPersistenceFormat`, `InkClipboardFormats`, `InkCollectorEventInterest`, etc.); core interfaces (`IInkDisp`, `IInkStrokeDisp`, `IInkStrokes`, `IInkCollector`, `IInkOverlay`, `IInkRenderer`, recognition interfaces); coclasses `InkDisp` and `InkOverlay`.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `stdole2.tlb`, Win32 structs/types (`RECT`, `XFORM`, `LONG_PTR`, `IDataObject`, `IPictureDisp`, `BSTR`, `VARIANT`).
- **Integration role:** This is the ABI/automation contract that Wine must match for apps using Tablet PC / MS Ink COM APIs.
- **Risks:** Very large automation surface with many DISPIDs/default args; ABI sensitivity (`long` vs `LONG_PTR` for window handles across interfaces); many `[in,out] VARIANT*` and collection semantics can break scripting clients if behavior mismatches.
- **Study notes:** Treat `IInkDisp` as model, `IInkRenderer` as view transform/draw path, `IInkCollector`/`IInkOverlay` as input/controller; recognition and tablet/cursor interfaces are side subsystems.

### `sources/gaming/wine/include/msiquery.h`
- **Purpose:** Public MSI query/install C API declarations used by clients interacting with Windows Installer databases, views, records, transforms, and install state.
- **Important symbols/config:** Enums like `MSIMODIFY`, `MSIRUNMODE`, `MSIDBERROR`, `MSITRANSFORM_VALIDATE`; sentinel `MSI_NULL_INTEGER`; DB open pseudo-constants (`MSIDBOPEN_*` cast from small integers); A/W dual APIs with `WINELIB_NAME_AW`.
- **Dependencies:** Includes `msi.h`; relies on Win32 types (`MSIHANDLE`, `INSTALLSTATE`, `FILETIME`, `LANGID`, etc.).
- **Integration role:** Header-level compatibility for code compiling against MSI; routes to `msi.dll` exports and determines caller-visible signatures.
- **Risks:** Easy misuse of handle lifecycle and string buffer sizing; subtle ANSI/Unicode mapping issues; unusual mode constants as pointer-casts are ABI-compatible but non-obvious.
- **Study notes:** Group APIs by subsystem: view/record, property/state, transforms, summary info, sequencing, and UI preview.

### `sources/gaming/wine/include/msopc.idl`
- **Purpose:** Defines OPC factory COM contract (`IOpcFactory`) for creating URIs, packages, streams, and signature manager objects.
- **Important symbols/config:** `IOpcFactory` methods (`CreatePartUri`, `CreatePackage`, `ReadPackageFromStream`, `WritePackageToStream`, `CreateDigitalSignatureManager`); coclass `OpcFactory`.
- **Dependencies:** `unknwn.idl`, `ocidl.idl`, and included OPC IDLs (`opcbase.idl`, `opcobjectmodel.idl`, `opcparturi.idl`); COM `IStream`.
- **Integration role:** Entry point for Open Packaging Convention object model consumers (e.g., OOXML-like package processing).
- **Risks:** `CreateStreamOnFile` is `[local]` (no proxy/stub), so remoting semantics differ; strong dependency on exact OPC flag/type definitions from included IDLs.
- **Study notes:** This file is intentionally small: it wires factory orchestration; detailed package/signature behavior lives in included OPC interfaces.

### `sources/gaming/wine/include/mssip.h`
- **Purpose:** Declares Subject Interface Package (SIP) structures and APIs for signed data extraction/creation/verification (Authenticode-style workflows).
- **Important symbols/config:** `SIP_SUBJECTINFO`, `SIP_INDIRECT_DATA`, provider-dispatch table `SIP_DISPATCH_INFO`, provider registration struct `SIP_ADD_NEWPROVIDER`; flags (`MSSIP_FLAGS_*`, `SPC_*`); callback typedefs `pCryptSIP*`.
- **Dependencies:** Crypto/Catalog types (`CRYPT_HASH_BLOB`, `CRYPT_ALGORITHM_IDENTIFIER`, `CRYPTCAT*`, `HCRYPTPROV`, etc.) from CryptoAPI headers.
- **Integration role:** Contract between generic trust verification code and file-type-specific SIP providers.
- **Risks:** Packed structs (`#pragma pack(push,8)`) are ABI-critical; union selection via `dwUnionChoice` must match; caller-owned buffers/sizes (`cbSize`, `cbStruct`) are common failure points.
- **Study notes:** Understand flow: resolve subject GUID -> load dispatch -> get/put signed message or indirect data -> verify/remove.

### `sources/gaming/wine/include/msstkppg.h`
- **Purpose:** Defines CLSIDs for stock COM property pages (Color/Font/Picture).
- **Important symbols/config:** `CLSID_StockColorPage`, `CLSID_StockFontPage`, `CLSID_StockPicturePage`.
- **Dependencies:** `DEFINE_GUID` availability and usual COM GUID header setup.
- **Integration role:** Lets components reference standard property pages by CLSID without redefining IDs.
- **Risks:** Mostly include-order/build hygiene (GUID macro definitions); functionally low-risk.
- **Study notes:** Minimal header; value is canonical GUID constants.

### `sources/gaming/wine/include/mstask.idl`
- **Purpose:** Defines legacy Task Scheduler 1.0 COM interfaces (`ITaskScheduler`, `ITask`, triggers, enumeration, property pages).
- **Important symbols/config:** Scheduler constants via `cpp_quote` (`TASK_*` day/month/flag masks); interfaces `IEnumWorkItems`, `ITaskTrigger`, `IScheduledWorkItem`, `ITask`, `ITaskScheduler`; coclasses `CTaskScheduler`, `CTask`.
- **Dependencies:** `oaidl.idl`, `oleidl.idl`, Win32 types (`SYSTEMTIME`, `HWND`, `LPWSTR`, `HPROPSHEETPAGE`).
- **Integration role:** ABI for applications using pre-Taskschd2 scheduler APIs.
- **Risks:** Interfaces marked `local` imply in-proc/non-marshaled usage assumptions; trigger struct/flag semantics are strict and easy to mis-handle.
- **Study notes:** Model hierarchy is important: `ITask` extends `IScheduledWorkItem`; trigger behavior centered on `TASK_TRIGGER` + `ITaskTrigger`.

### `sources/gaming/wine/include/mstcpip.h`
- **Purpose:** Winsock TCP/IP extension definitions (keepalive control, receive-all modes, vendor IOCTL codes, IPv4 initializer macros).
- **Important symbols/config:** `struct tcp_keepalive`; `SIO_*`/`WS_SIO_*`; `RCVALL_*`; `IN4ADDR_*_INIT` and prefixed equivalents under `USE_WS_PREFIX`.
- **Dependencies:** `nldef.h`; WSA IOCTL macro machinery from Winsock headers.
- **Integration role:** Shared constants/structs for socket `WSAIoctl` operations and IP behavior toggles.
- **Risks:** Prefix mode (`USE_WS_PREFIX`) mismatch can break symbol resolution; IOCTL support differs by provider/platform.
- **Study notes:** This is mostly constants; runtime behavior depends on lower socket stack implementation.

### `sources/gaming/wine/include/mswsock.h`
- **Purpose:** Declares Microsoft Winsock extension constants, GUIDs, structures, callback signatures, and a few exported helper APIs.
- **Important symbols/config:** Socket option constants (`SO_*`), transfer flags (`TF_*`), extension function GUIDs (`WSAID_ACCEPTEX`, `WSAID_CONNECTEX`, etc.), structs (`TRANSMIT_FILE_BUFFERS`, `TRANSMIT_PACKETS_ELEMENT`, `WSACMSGHDR`, `NLA_BLOB`), function pointer typedefs (`LPFN_ACCEPTEX`...).
- **Dependencies:** Winsock/Win32 primitive types and IOCTL macros; optional `USE_WS_PREFIX` namespace remapping.
- **Integration role:** Enables retrieval/use of provider extension functions and advanced send/receive metadata features.
- **Risks:** Variable-length/union structs (`NLA_BLOB`, packet elements) are easy to parse incorrectly; direct calls vs extension lookup behavior can differ.
- **Study notes:** Distinguish compile-time constants from runtime extension negotiation path (usually via `WSAIoctl` + function GUIDs).

### `sources/gaming/wine/include/msxml.idl`
- **Purpose:** Defines older MSXML library (`MSXML`, v2.0) with legacy XML document/element COM automation interfaces and coclass `XMLDocument`.
- **Important symbols/config:** Legacy interfaces (`IXMLElement`, `IXMLElement2`, `IXMLElementCollection`, `IXMLDocument`, `IXMLDocument2`, `IXMLAttribute`, `IXMLError`), enum `XMLELEM_TYPE`, struct `XML_ERROR`, notification sink.
- **Dependencies:** `msxmldid.h`, `msxml2did.h`, `idispids.h`, and included `xmldom.idl`/`xmldso.idl`; standard COM IDLs.
- **Integration role:** Backward compatibility layer for early MSXML automation clients and script hosts.
- **Risks:** Legacy overlapping concepts with later MSXML2 DOM interfaces can confuse implementers; many automation signatures depend on exact DISPIDs and variant handling.
- **Study notes:** Treat as compatibility surface separate from newer `IXMLDOM*` ecosystem even when names overlap.

### `sources/gaming/wine/include/msxml2.idl`
- **Purpose:** Main MSXML2 COM contract (library v3.0) covering DOM, SAX, XSLT, XMLHTTP/ServerXMLHTTP, schema object model (SOM), namespace management, and writer/reader components.
- **Important symbols/config:** Large interface families (`IXMLDOM*`, `ISAX*`, `IVBSAX*`, `IMX*`, `ISchema*`, `IXMLHTTPRequest`, `IServerXMLHTTPRequest*`), many coclasses across version lines (2.6/3.0/4.0/6.0), DOM/SOM enums, compatibility alias `#define DOMDocument DOMDocument2`.
- **Dependencies:** `msxml2did.h`, `idispids.h`, `unknwn.idl`, `objidl.idl`, `oaidl.idl`, `stdole2.tlb`.
- **Integration role:** Central automation/type-library boundary for a wide range of Windows XML clients; Wine must preserve UUIDs, DISPIDs, inheritance, and coclass registrations.
- **Risks:** Extremely broad ABI surface; versioned coclasses with subtle interface differences (`IXMLDOMDocument3`, `IServerXMLHTTPRequest2`); threading/progid metadata impacts COM activation behavior.
- **Study notes:** Read in layers: DOM core, parser errors/events, XSLT, HTTP clients, SAX, SOM, then concrete coclass mappings.

### `sources/gaming/wine/include/msxml2did.h`
- **Purpose:** Defines DISPID constants used by MSXML/MSXML2 automation interfaces.
- **Important symbols/config:** Dense DISPID ranges for DOM, XMLDOM extensions, SAX, writer/reader controls, namespace manager, SOM/schema, XTLRuntime, and events.
- **Dependencies:** COM automation conventions and `DISPID_*` base symbols (e.g., `DISPID_NEWENUM`, `DISPID_READYSTATECHANGE`).
- **Integration role:** Dispatch ID stability layer; IDL method `id(...)` values map here to preserve script/client binary compatibility.
- **Risks:** Any accidental renumbering breaks automation clients; overlapping numeric ranges across unrelated interface families require careful scoping.
- **Study notes:** Use as authoritative ID map when validating IDL changes or debugging late-bound dispatch issues.

