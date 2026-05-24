# Research: sources/gaming/wine/include/dragdropinterop.idl

Source group: `group-019930-cc20047fa367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/dpfilter.h`
- **Purpose:** Defines Windows debug print filter taxonomy (`DPFLTR_TYPE`) and severity levels used by kernel/user diagnostics.
- **Important symbols/config:** `DPFLTR_ERROR_LEVEL..DPFLTR_INFO_LEVEL`, `DPFLTR_MASK`, and a large `DPFLTR_TYPE` enum ending at `DPFLTR_ENDOFTABLE_ID`.
- **Dependencies:** Self-contained; only basic C types expected from prior Windows headers.
- **Integration role:** Shared constant source so tracing/logging code can map component IDs and levels consistently with Windows.
- **Risks / study notes:** Enum values are ABI-sensitive; reordering/changing numeric IDs would break compatibility with code expecting exact filter IDs.

### `sources/gaming/wine/include/dplay.h`
- **Purpose:** Legacy DirectPlay (pre-DirectPlay8) public API surface: GUIDs, HRESULTs, structs, flags, callbacks, and COM interfaces `IDirectPlay` through `IDirectPlay4`.
- **Important symbols/config:**  
  - Creation/enumeration: `DirectPlayCreate`, `DirectPlayEnumerateA/W`.  
  - Core data: `DPID`, `DPCAPS`, `DPNAME`, `DPSESSIONDESC/DPSESSIONDESC2`, `DPLCONNECTION`.  
  - Protocol/control flags: `DPSEND_*`, `DPRECEIVE_*`, `DPSESSION_*`, `DPENUM*`.  
  - System message IDs and payloads: `DPSYS_*`, `DPMSG_*`.
- **Dependencies:** `ole2.h` + COM macros/types; relies on Windows typedef ecosystem (`DWORD`, `GUID`, etc.).
- **Integration role:** Contract layer for old games/middleware; implementations must match method signatures, structure layout, and message semantics.
- **Risks / study notes:** High compatibility risk around ANSI/Unicode unions, versioned interface inheritance, and structure size/version drift (comments already flag ambiguity for DP3+ message extensions).

### `sources/gaming/wine/include/dplay8.h`
- **Purpose:** DirectPlay8 API contract (client/server/peer/threadpool/NAT resolver models), message handler protocol, async networking operations.
- **Important symbols/config:**  
  - Dispatcher: `PFNDPNMESSAGEHANDLER`, `DPN_MSGID_*`.  
  - Error space: `MAKE_DPNHRESULT`, `DPNERR_*`, `DPNSUCCESS_*`.  
  - Core types: `DPN_APPLICATION_DESC`, `DPN_CAPS(_EX)`, `DPN_CONNECTION_INFO`, `DPN_PLAYER_INFO`, `DPN_GROUP_INFO`, `DPN_SP_CAPS`, many `DPNMSG_*`.  
  - COM classes/interfaces: `CLSID_DirectPlay8*`, `IID_IDirectPlay8*`, `DirectPlay8Create`.
- **Dependencies:** `ole2.h`, `dpaddr.h`, COM conventions, socket/address abstractions through DirectPlay8 address interfaces.
- **Integration role:** Primary multiplayer API for DX8/9-era titles; headers define both app-facing APIs and callback payload ABI.
- **Risks / study notes:** Many async flags and completion paths (`DPNHANDLE`, `DPNERR_PENDING`) require strict lifetime management; duplicated macro wrappers and DX9-extended fields imply version-conditional behavior to verify in implementations.

### `sources/gaming/wine/include/dplobby.h`
- **Purpose:** Legacy DirectPlay Lobby API (v1/v2/v3) for launching, configuring, and messaging game sessions externally.
- **Important symbols/config:**  
  - COM IDs: `CLSID_DirectPlayLobby`, `IID_IDirectPlayLobby*`.  
  - Property GUIDs: `DPLPROPERTY_*` and related message structs (`DPLMSG_*`).  
  - Address chunk model: `DPADDRESS`, `DPAID_*`, `DPCOMPOUNDADDRESSELEMENT`.  
  - Entry points: `DirectPlayLobbyCreateA/W`.
- **Dependencies:** Includes `dplay.h`; inherits all DirectPlay session and connection structures.
- **Integration role:** Bridge between launcher/lobby software and DirectPlay runtime/session setup.
- **Risks / study notes:** Variable-length message/data patterns (`[1]` tails) are easy to misuse; mixed ANSI/Unicode unions and multiple lobby interface generations need careful marshaling.

### `sources/gaming/wine/include/dplobby8.h`
- **Purpose:** DirectPlay8 lobby API for coordinating app launch/connect flow between lobby clients and lobbied applications.
- **Important symbols/config:**  
  - Message IDs/status: `DPL_MSGID_*`, `DPLSESSION_*`, `DPLCONNECT_*`.  
  - Session config: `DPL_CONNECTION_SETTINGS`, `DPL_CONNECT_INFO`, `DPL_PROGRAM_DESC`.  
  - Interfaces: `IDirectPlay8LobbiedApplication`, `IDirectPlay8LobbyClient`; factory `DirectPlay8LobbyCreate`.
- **Dependencies:** `ole2.h` plus DirectPlay8 types (`DPN_APPLICATION_DESC`, `DPNHANDLE`, `PFNDPNMESSAGEHANDLER`, `IDirectPlay8Address`).
- **Integration role:** High-level orchestration layer around DirectPlay8 networking stack.
- **Risks / study notes:** Pointer-rich structs (embedded address pointers, nested settings) imply ownership/lifetime hazards across process boundaries or callbacks.

### `sources/gaming/wine/include/dpnathlp.h`
- **Purpose:** DirectPlay NAT traversal helper API definition (`IDirectPlayNATHelp`) and status/error/flag model.
- **Important symbols/config:**  
  - Factory + IDs: `DirectPlayNATHelpCreate`, `CLSID_DirectPlayNATHelpUPnP/PAST`, `IID_IDirectPlayNATHelp`.  
  - Flags: `DPNHREGISTERPORTS_*`, `DPNHADDRESSTYPE_*`, `DPNHCAPSFLAG_*`, init/query flags.  
  - Errors: `MAKE_DPNH*`, `DPNHERR_*`, `DPNHSUCCESS_ADDRESSESCHANGED`.  
  - Methods: port register/query/lease extension and alert integration.
- **Dependencies:** `ole2.h`; socket types (`PSOCKADDR`, `INT`, `HANDLE`) expected from broader Windows networking headers.
- **Integration role:** Optional network edge helper for DirectPlay scenarios needing UPnP/NAT mapping.
- **Risks / study notes:** Interface depends on asynchronous external network state; callers must handle transient mapping availability and reentrancy-related failures (`DPNHERR_REENTRANT`).

### `sources/gaming/wine/include/dragdropinterop.idl`
- **Purpose:** Declares WinRT interop interface `IDragDropManagerInterop` to retrieve drag-drop manager objects for a window handle.
- **Important symbols/config:** Single method `GetForWindow(HWND hwnd, REFIID riid, void **ppv)`; `local` COM interface extending `IInspectable`.
- **Dependencies:** `inspectable.idl` and WinRT/COM type system.
- **Integration role:** Enables desktop window handle interop with WinRT drag-drop APIs.
- **Risks / study notes:** `local` indicates non-remotable contract; correctness depends on `riid`/`iid_is` pairing and proper interface querying.

### `sources/gaming/wine/include/driverspecs.h`
- **Purpose:** Stub header neutralizing driver verifier/SAL-style annotation macros so driver code can compile without full Microsoft verifier annotation support.
- **Important symbols/config:** Many no-op defines (`_IRQL_*`, `__drv_*`, `__kernel_*`, etc.).
- **Dependencies:** `specstrings.h`, `concurrencysal.h`.
- **Integration role:** Build compatibility shim, especially for code imported from DDK/WDK ecosystems.
- **Risks / study notes:** Annotations become compile-time no-ops, so static analysis intent is lost; safety contracts are not enforced by these macros.

### `sources/gaming/wine/include/drmexternals.idl`
- **Purpose:** Exposes DRM rights bitmask enum `WMT_RIGHTS` tied to Windows Media DRM concepts.
- **Important symbols/config:** Rights flags such as `WMT_RIGHT_PLAYBACK`, `WMT_RIGHT_COPY`, `WMT_RIGHT_ONE_TIME`, `WMT_RIGHT_SDMI_*`.
- **Dependencies:** Imports `wmdrmsdk.idl`.
- **Integration role:** Shared IDL type definition for components interacting with WM DRM policy/rights.
- **Risks / study notes:** Bit values are protocol-level constants; changing them breaks interoperability with DRM metadata/logic.

### `sources/gaming/wine/include/dsclient.h`
- **Purpose:** Declares Directory Services display-specifier COM interface (`IDsDisplaySpecifier`) and related structures/callbacks.
- **Important symbols/config:**  
  - IDs: `CLSID_DsDisplaySpecifier`, `IID_IDsDisplaySpecifier`.  
  - Flags/types: `DSECAF_NOTLISTED`, `DSCCIF_*`, `DSCLASSCREATIONINFO`, `LPDSENUMATTRIBUTES`.  
  - Methods for server/lang selection, friendly names/icons, class/container checks, attribute typing.
- **Dependencies:** COM macros/types and ADSI-related types (`ADSTYPE`) from surrounding Windows headers.
- **Integration role:** UI/management tooling abstraction over AD schema metadata and display metadata.
- **Risks / study notes:** Methods returning allocated structures (`GetClassCreationInfo`) need ownership conventions confirmed from implementation/docs.

### `sources/gaming/wine/include/dsconf.h`
- **Purpose:** DirectSound device property-set declarations used for enumerating and describing sound devices.
- **Important symbols/config:**  
  - Property set/class IDs: `CLSID_DirectSoundPrivate`, `DSPROPSETID_DirectSoundDevice`.  
  - Property enum `DSPROPERTY_DIRECTSOUNDDEVICE_*` (A/W + legacy `_1` variants).  
  - Data structs for wave mapping, descriptions, enumeration callback payloads.
- **Dependencies:** Windows base types/macros (`GUID`, `MAX_PATH`, `UNICODE`).
- **Integration role:** Contract for `IKsPropertySet`-style queries in DirectSound stack/device discovery.
- **Risks / study notes:** Multiple structure versions and A/W aliases can cause mismatch bugs; callers must select property ID and struct flavor consistently.

### `sources/gaming/wine/include/dsgetdc.h`
- **Purpose:** Declares domain controller discovery and domain trust enumeration APIs (`DsGetDcName`, `DsGetSiteName`, `DsEnumerateDomainTrusts`).
- **Important symbols/config:**  
  - Flag set for DC lookup behavior (`DS_*`, `DSGETDC_VALID_FLAGS`).  
  - Result structs `DOMAIN_CONTROLLER_INFOA/W`, `DS_DOMAIN_TRUSTSA/W`.  
  - A/W function declarations with `WINELIB_NAME_AW` mapping.
- **Dependencies:** Windows security/network/domain types (`GUID`, `PSID`, etc.).
- **Integration role:** Netlogon/AD discovery compatibility layer used by domain-aware apps/services.
- **Risks / study notes:** Flag combinations are constrained; incorrect caller assumptions about returned pointer lifetimes/allocation source can leak or crash.

### `sources/gaming/wine/include/dshow.h`
- **Purpose:** Umbrella include for DirectShow API surface, pulling core multimedia, COM, and DirectShow component headers together.
- **Important symbols/config:**  
  - Includes: `strmif.h`, `amvideo.h`, optionally `amaudio.h`, plus `control.h`, `evcode.h`, `uuids.h`, `errors.h`, etc.  
  - Utility macros: `AM_NOVTABLE`, `NUMELMS`, `OATRUE`/`OAFALSE`.
- **Dependencies:** Heavy dependency fan-in (`windows.h`, `olectl.h`, `ddraw.h`, `mmsystem.h`, `strsafe.h`).
- **Integration role:** Single entry header for DirectShow consumers to avoid manual include ordering.
- **Risks / study notes:** Large transitive include graph can increase compile-time coupling and macro namespace conflicts; `NO_DSHOW_STRSAFE` toggle alters included helper behavior.

