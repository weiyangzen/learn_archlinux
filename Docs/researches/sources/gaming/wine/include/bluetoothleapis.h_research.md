# Research: sources/gaming/wine/include/bluetoothleapis.h

Source group: `group-019914-2695d1ed8177`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/axextend.idl`
- **Purpose:** Large DirectShow/ActiveMovie extension IDL surface (filter graph, capture, tuner, overlay, stream control, property sets, resource arbitration).
- **Important symbols/configuration:** `IFilterMapper(2/3)`, `IGraphBuilder`/`IFilterGraph2`, `ICaptureGraphBuilder(2)`, `IAMStreamConfig`, `IAMVideoProcAmp`, `IAMTuner`/`IAMTVTuner`, `IKsPropertySet`, many media structs (`REGFILTER2`, `REGFILTERPINS2`, `AM_STREAM_INFO`, `AMCOPP*`).
- **Dependencies:** COM base interfaces (`IUnknown`, `IMoniker`, `IPin`, `IBaseFilter`, `IPropertyBag`), DirectShow media structs/types (`AM_MEDIA_TYPE`, `REFERENCE_TIME`, `ALLOCATOR_PROPERTIES`), plus `axextendenums.h`.
- **Integration role:** Canonical ABI contract for Wine’s DirectShow-compatible components and apps expecting Microsoft interface GUIDs/method signatures.
- **Risks:** Very high ABI/marshalling sensitivity (`[local]`/`[call_as]`, `size_is`, unions by version); any signature drift breaks binary compatibility.
- **Study notes:** Map interface families by domain (graph build, capture, hardware control, tuning) and track legacy vs newer variants (`IFilterMapper` vs `IFilterMapper2/3`).

### `sources/gaming/wine/include/axextendenums.h`
- **Purpose:** Defines enum types used by `axextend.idl`.
- **Important symbols/configuration:** `TunerInputType` (`TunerInputCable`, `TunerInputAntenna`) wrapped in `ENUM16 TAG(...)`.
- **Dependencies:** `exposeenums2managed.h` / `unexposeenums2managed.h` macros for managed/WIDL enum exposure behavior.
- **Integration role:** Keeps tuner-related enum width/representation stable across IDL/C headers.
- **Risks:** Enum-size mismatch if macro behavior changes.
- **Study notes:** Verify where `ENUM16` is consumed to ensure 16-bit expectations are preserved.

### `sources/gaming/wine/include/basetsd.h`
- **Purpose:** Fundamental Win32/Win64-sized integer and pointer typedef layer.
- **Important symbols/configuration:** `INT_PTR`, `LONG_PTR`, `SIZE_T`, `DWORD_PTR`, conversion helpers (`PtrToUlong`, `UIntToPtr`, etc.), `_WIN64` autodetection for target arch.
- **Dependencies:** Compiler/ABI macros (`_WIN64`, `__midl`, `__WIDL__`, compiler-specific attributes).
- **Integration role:** Core portability bridge between Unix host models (LP64) and Windows model (LLP64).
- **Risks:** Subtle truncation/sign bugs from pointer conversion macros/functions; architecture-conditional paths must match actual ABI.
- **Study notes:** Audit callsites doing pointer-int casts, especially in 32/64 mixed interfaces.

### `sources/gaming/wine/include/basetyps.h`
- **Purpose:** COM calling-convention and interface declaration macro foundation.
- **Important symbols/configuration:** `STDMETHOD`, `DECLARE_INTERFACE`, `STDAPI`, C++ vs C-interface macro branches.
- **Dependencies:** `guiddef.h`, `WINAPI`/`WINAPIV` macros, C++ `CINTERFACE` mode.
- **Integration role:** Enables headers/IDL-generated code to express COM interfaces consistently in C and C++.
- **Risks:** Macro incompatibility with compiler modes can break vtable layout or calling conventions.
- **Study notes:** If COM compile issues appear, check this header first for mode/macro conflicts.

### `sources/gaming/wine/include/bcrypt.h`
- **Purpose:** CNG (bcrypt) API declarations, constants, blob formats, and function prototypes.
- **Important symbols/configuration:** Algorithm/property names (`BCRYPT_AES_ALGORITHM`, `BCRYPT_CHAINING_MODE`), key blob structs (`BCRYPT_RSAKEY_BLOB`, `BCRYPT_ECCKEY_BLOB`), pseudo handles, padding/flag constants, `BCrypt*` APIs.
- **Dependencies:** Windows primitive types (`NTSTATUS`, `ULONG`, `WCHAR`, GUID), compiler branch for literal definitions.
- **Integration role:** ABI contract for crypto consumers and Wine bcrypt implementation parity.
- **Risks:** Security-critical API; mistakes in flags/blob parsing or struct packing can cause vulnerabilities or interop failures.
- **Study notes:** Track differences between algorithm-provider properties and key-operation flags; test import/export blob round-trips.

### `sources/gaming/wine/include/bdaiface.idl`
- **Purpose:** BDA (Broadcast Driver Architecture) COM interfaces for tuner/network/demod/conditional-access control.
- **Important symbols/configuration:** `IBDA_*` family (`IBDA_NetworkProvider`, `IBDA_DigitalDemodulator(2/3)`, `IBDA_ConditionalAccess*`, `IBDA_WMDRMSession`, etc.), PID map interfaces.
- **Dependencies:** `unknwn.idl`, `strmif.idl`, `bdatypes.h`, `bdaiface_enums.h`.
- **Integration role:** Defines TV/capture broadcast stack control ABI used by media apps/drivers.
- **Risks:** Many buffer-sized parameters (`size_is`) and BSTR-heavy methods; ABI/memory ownership mistakes are likely failure points.
- **Study notes:** Group interfaces by pipeline stage (signal source, demod, CA/DRM, transport stream) for easier implementation mapping.

### `sources/gaming/wine/include/bdaiface_enums.h`
- **Purpose:** Supplementary enums/structs used by BDA interfaces.
- **Important symbols/configuration:** `EntitlementType`, `BDA_DrmPairingError`, `UICloseReasonType`, `SmartCard*` enums, `SmartCardApplication`, `EALocationCodeType`.
- **Dependencies:** Uses `ApplicationTypeType` from `bdatypes.h`, and COM types like `BSTR`.
- **Integration role:** Shared semantic types across `IBDA_ConditionalAccess*` methods.
- **Risks:** Cross-header ordering dependency (`ApplicationTypeType`) can break standalone usage.
- **Study notes:** Verify include order in consuming headers/IDL generation.

### `sources/gaming/wine/include/bdatypes.h`
- **Purpose:** Core BDA data model (node descriptors, modulation/FEC enums, PID mappings, CA session enums).
- **Important symbols/configuration:** `BDANODE_DESCRIPTOR`, `BDA_SIGNAL_TIMEOUTS`, `PID_MAP`, `BDA_MUX_PIDLISTITEM` (`#pragma pack(push,2)`), RF/demod enums (`ModulationType`, `FECMethod`, etc.).
- **Dependencies:** Basic Windows scalar/GUID/BSTR types.
- **Integration role:** Structural backbone for BDA COM methods and driver interactions.
- **Risks:** Packed struct and enum value fidelity are ABI-critical.
- **Study notes:** Confirm packing/alignment assumptions in serializers and RPC stubs.

### `sources/gaming/wine/include/binres.idl`
- **Purpose:** OLE DB `IBindResource` interface definition for URL/resource binding.
- **Important symbols/configuration:** Local/remote `Bind` pair (`RemoteBind` with session plumbing and bind status outputs).
- **Dependencies:** OLE DB types (`DBBINDURLFLAG`, `DBIMPLICITSESSION`, `DBBINDURLSTATUS`), `IAuthenticate`.
- **Integration role:** Provider-facing COM contract for creating bound resource/session objects.
- **Risks:** Complicated remote signature and optional session outputs can desync from local contract.
- **Study notes:** Compare with related OLE DB IDLs to verify remoting parity.

### `sources/gaming/wine/include/bits.idl`
- **Purpose:** Base BITS COM API (jobs/files/errors/manager/callback).
- **Important symbols/configuration:** `IBackgroundCopyJob`, `IBackgroundCopyManager`, enum types (`BG_JOB_STATE`, `BG_JOB_PRIORITY`), notification flags, library/coclass registration.
- **Dependencies:** `unknwn.idl`; includes `bitsmsg.h`; chains to `bits1_5.h`.
- **Integration role:** Primary contract for background transfer service behavior.
- **Risks:** Ownership and async lifecycle semantics (callbacks, error states) can be tricky; enum/value parity must match Windows.
- **Study notes:** Model job lifecycle transitions and notification conditions first.

### `sources/gaming/wine/include/bits1_5.idl`
- **Purpose:** BITS 1.5 extensions to base job interface.
- **Important symbols/configuration:** `IBackgroundCopyJob2` (`SetNotifyCmdLine`, reply data/file APIs, credential structs/unions).
- **Dependencies:** Imports `bits.idl`; includes `bits2_0.h`.
- **Integration role:** Adds auth and upload-reply features while preserving base manager interface.
- **Risks:** Credential union marshalling and reply-buffer size semantics are error-prone.
- **Study notes:** Validate `[switch_type]` auth union behavior in generated stubs.

### `sources/gaming/wine/include/bits2_0.idl`
- **Purpose:** BITS 2.0 incremental API additions.
- **Important symbols/configuration:** `IBackgroundCopyJob3` (ranges, ACL flags), `IBackgroundCopyFile2` (range query, remote rename), `BG_FILE_RANGE`.
- **Dependencies:** Imports `bits.idl` and `bits1_5.idl`; includes `bits2_5.h`.
- **Integration role:** Enables partial-file transfer and ACL-copy controls.
- **Risks:** Range arrays and EOF semantics (`BG_LENGTH_TO_EOF`) need strict bounds handling.
- **Study notes:** Test overlapping/invalid ranges against `BG_E_OVERLAPPING_RANGES` etc.

### `sources/gaming/wine/include/bits2_5.idl`
- **Purpose:** HTTP/security options interface for BITS jobs.
- **Important symbols/configuration:** `IBackgroundCopyJobHttpOptions` (client cert selection, custom headers, security flags).
- **Dependencies:** Imports previous BITS IDLs; includes `bits3_0.h`.
- **Integration role:** Bridges BITS transfers with TLS/client-auth and request-header control.
- **Risks:** Certificate-hash buffer handling and header string validation/security implications.
- **Study notes:** Map security flags to transport backend behavior in implementation.

### `sources/gaming/wine/include/bits3_0.idl`
- **Purpose:** BITS 3.0 extensions for callback granularity and peer caching.
- **Important symbols/configuration:** `IBackgroundCopyCallback2::FileTransferred`, `IBackgroundCopyJob4` peer-cache/time-limit methods and constants.
- **Dependencies:** Imports `bits.idl`, `bits2_0.idl`.
- **Integration role:** Adds enterprise/distributed caching controls and richer notifications.
- **Risks:** Peer caching flags can be silently ignored if backend not fully wired.
- **Study notes:** Verify compatibility matrix across job versions (`Job`→`Job4`).

### `sources/gaming/wine/include/bits5_0.idl`
- **Purpose:** BITS 5.0 property bag-like extension on jobs.
- **Important symbols/configuration:** `IBackgroundCopyJob5`, `BITS_JOB_PROPERTY_ID`, union `BITS_JOB_PROPERTY_VALUE`, cost-state define.
- **Dependencies:** Imports all earlier BITS IDLs.
- **Integration role:** Versioned extension point for modern job-level behaviors (cost, dynamic content, perf, stored creds).
- **Risks:** Union misuse/type mismatch between property id and value field.
- **Study notes:** Build an ID-to-type validation table before implementing setters/getters.

### `sources/gaming/wine/include/bitsmsg.h`
- **Purpose:** BITS success/error HRESULT constant definitions.
- **Important symbols/configuration:** `BG_S_*`, `BG_E_*` including HTTP-mapped and policy/range/job-limit errors.
- **Dependencies:** None beyond standard integer macro usage.
- **Integration role:** Shared error vocabulary across BITS APIs and callers.
- **Risks:** Incorrect constant values break app-side error handling logic.
- **Study notes:** Keep synchronized with Windows values used in tests.

### `sources/gaming/wine/include/bluetoothapis.h`
- **Purpose:** Classic Bluetooth Win32 API declarations (radio/device discovery, auth, SDP parsing, service state).
- **Important symbols/configuration:** Device/radio/search/auth structs, callback typedefs, `Bluetooth*` function prototypes, SDP element structures.
- **Dependencies:** `bthdef.h` and SDP-related types (`SDP_TYPE`, `SDP_SPECIFICTYPE`, 128-bit int structs).
- **Integration role:** User-mode API layer over Wine Bluetooth stack/services.
- **Risks:** Struct-size fields (`dwSize`) and callback ABI must match Windows exactly; auth flows are security-sensitive.
- **Study notes:** Verify all `dwSize` initialisation requirements in callsites.

### `sources/gaming/wine/include/bluetoothleapis.h`
- **Purpose:** Minimal Bluetooth LE GATT API prototypes.
- **Important symbols/configuration:** `BluetoothGATTGetServices`, `BluetoothGATTGetCharacteristics`, `BluetoothGATTGetCharacteristicValue`.
- **Dependencies:** `bthledef.h` for LE types.
- **Integration role:** Entry points for BLE discovery/read workflows.
- **Risks:** Output-count/buffer-length contracts are easy to misuse.
- **Study notes:** Confirm Windows-compatible two-call pattern (query size then fetch data).

### `sources/gaming/wine/include/bthdef.h`
- **Purpose:** Core Bluetooth definitions, GUIDs, device info, authentication requirement enum.
- **Important symbols/configuration:** Interface/event GUIDs, `BTH_DEVICE_INFO`, `BTH_RADIO_IN_RANGE`, `AUTHENTICATION_REQUIREMENTS`.
- **Dependencies:** GUID and base Windows types.
- **Integration role:** Low-level shared type layer for classic Bluetooth headers/APIs/driver IOCTLs.
- **Risks:** Flag definitions must stay consistent across user/kernel-facing components.
- **Study notes:** Check duplicate/overlapping flag values (`BDIF_SSP_*`) when interpreting device flags.

### `sources/gaming/wine/include/bthioctl.h`
- **Purpose:** IOCTL contract for Wine Bluetooth driver (`winebth.sys`).
- **Important symbols/configuration:** `IOCTL_BTH_*` codes, packed structs `BTH_LOCAL_RADIO_INFO`, `BTH_DEVICE_INFO_LIST`.
- **Dependencies:** `CTL_CODE` and `FILE_DEVICE_BLUETOOTH`, plus `BTH_DEVICE_INFO`.
- **Integration role:** User/kernel boundary for radio and device queries/disconnect.
- **Risks:** `#pragma pack(push,1)` layout mismatch is a major ABI risk.
- **Study notes:** Validate buffer sizing for variable-tail `deviceList[1]` patterns.

### `sources/gaming/wine/include/bthledef.h`
- **Purpose:** BLE datatype definitions and UUID utilities.
- **Important symbols/configuration:** `BTH_LE_UUID`, GATT service/characteristic/value structs, BLE interface GUIDs, `IsBthLEUuidMatch()` inline helper.
- **Dependencies:** GUID/base types, `memcmp`.
- **Integration role:** Shared schema for BLE API calls and device interface discovery.
- **Risks:** Header guard typo mismatch (`__BTHLEAPIS_H` vs `__BTHLEDEFS_H`) can permit double inclusion.
- **Study notes:** Confirm `Data[1]` flexible-buffer usage conventions in allocation code.

### `sources/gaming/wine/include/bthsdpdef.h`
- **Purpose:** Bluetooth SDP data type/enum definitions.
- **Important symbols/configuration:** 128-bit integer structs, `SDP_TYPE`, `SDP_SPECIFICTYPE`, `SdpQueryUuid`, attribute range.
- **Dependencies:** Basic scalar/GUID types.
- **Integration role:** Used by SDP parsing APIs in `bluetoothapis.h`.
- **Risks:** Potential typo/value issue (`SDP_ST_UUID32` shares `0x0220` value with `SDP_ST_INT32`) could cause interpretation bugs.
- **Study notes:** Cross-check constants against Windows SDK before relying on strict type decoding.

### `sources/gaming/wine/include/cderr.h`
- **Purpose:** Common dialog (`Comdlg32`) error code constants.
- **Important symbols/configuration:** `CDERR_*`, `PDERR_*`, `CFERR_*`, `FNERR_*`, `FRERR_*`, `CCERR_*`.
- **Dependencies:** None.
- **Integration role:** Standardized `CommDlgExtendedError()` style diagnostics for dialog APIs.
- **Risks:** Low technical risk; primary risk is mismatch with expected numeric constants.
- **Study notes:** Useful for mapping legacy application error handling paths.

### `sources/gaming/wine/include/cdosys.idl`
- **Purpose:** CDO for Windows 2000 COM automation type library (message/config/body parts/data source).
- **Important symbols/configuration:** `IMessage`, `IBodyPart(s)`, `IConfiguration`, `IDataSource`, enums (`CdoDSNOptions`, `CdoMHTMLFlags`), `Message` coclass.
- **Dependencies:** `unknwn.idl`, `objidl.idl`, `oaidl.idl`, `msado15_backcompat.idl`, `stdole2.tlb`.
- **Integration role:** Mail/message automation ABI used by scripts and legacy COM clients.
- **Risks:** Automation marshaling (`BSTR`, `VARIANT_BOOL`, optional params) and dual-interface dispatch IDs must remain exact.
- **Study notes:** Track DISPID mapping carefully; many methods depend on ADODB stream/fields types.

### `sources/gaming/wine/include/cfg.h`
- **Purpose:** Configuration Manager shared constants/enums (device problems, devnode flags, veto reasons, policy constants).
- **Important symbols/configuration:** `PNP_VETO_TYPE`, `CM_PROB_*`, `DN_*`, `LCPRI_*`, panel metadata constants.
- **Dependencies:** None major; consumed by cfgmgr32/setup APIs.
- **Integration role:** Semantic constants for device manager/config manager status and policy handling.
- **Risks:** Bitflag aliasing/legacy synonyms can confuse consumers; must match Windows definitions.
- **Study notes:** Keep mapping between `CM_PROB_*` and `DN_*` flags handy for diagnostics.

### `sources/gaming/wine/include/cfgmgr32.h`
- **Purpose:** Massive API surface for Windows Configuration Manager (`CM_*` functions).
- **Important symbols/configuration:** `CONFIGRET`/`CR_*`, `DEVINST`/`DEVNODE`, property IDs (`CM_DRP_*`), notify structures, extensive ANSI/Unicode and `_Ex` variants.
- **Dependencies:** `cfg.h`, `devpropdef.h`, `guiddef.h`, registry and Windows base types.
- **Integration role:** Core PnP/device tree/property operations for installers, setup tools, and system components.
- **Risks:** Huge ABI surface with many buffer-size APIs and A/W indirection macros; high chance of partial/incorrect behavior.
- **Study notes:** Prioritize high-traffic calls (`CM_Locate_DevNode`, `CM_Get_DevNode_Registry_Property`, interface list APIs) for compatibility testing.

### `sources/gaming/wine/include/cguid.h`
- **Purpose:** External declarations for many COM/OLE GUID/IID/CLSID symbols.
- **Important symbols/configuration:** `GUID_NULL`, numerous `IID_*`, `CLSID_*`, `GUID_TRISTATE`.
- **Dependencies:** `IID`/`CLSID` type definitions from COM headers.
- **Integration role:** Central declaration point so GUID objects are linked from implementation units.
- **Risks:** Missing/mismatched definitions at link time cause unresolved symbols or wrong COM identity.
- **Study notes:** Pair with the source file that actually defines these constants to ensure one-definition correctness.

### `sources/gaming/wine/include/chprst.idl`
- **Purpose:** OLE DB `IChapteredRowset` interface for chapter reference management.
- **Important symbols/configuration:** `AddRefChapter` / `ReleaseChapter` with remote variants carrying `IErrorInfo`.
- **Dependencies:** OLE DB chapter/count types (`HCHAPTER`, `DBREFCOUNT`) and COM error info.
- **Integration role:** Supports hierarchical rowset navigation/reference counting in data providers.
- **Risks:** Refcount semantics across local/remote paths can diverge if not implemented consistently.
- **Study notes:** Validate remote error propagation behavior vs local HRESULTs.

### `sources/gaming/wine/include/cierror.h`
- **Purpose:** Content Indexing / word-breaker HRESULT constants.
- **Important symbols/configuration:** `WBREAK_E_*`, `LANGUAGE_*`, `CI_E_*`.
- **Dependencies:** None.
- **Integration role:** Error code namespace for indexing/search-related components.
- **Risks:** Low implementation risk; mainly value parity.
- **Study notes:** Useful when tracing legacy indexing APIs and filters.

### `sources/gaming/wine/include/clusapi.h`
- **Purpose:** Basic Windows Cluster API declarations.
- **Important symbols/configuration:** Opaque handles `HCLUSTER`/`HCLUSENUM`, `CLUSTERVERSIONINFO`, functions (`OpenCluster`, `ClusterEnum`, `GetClusterInformation`).
- **Dependencies:** Standard Windows types and calling conventions.
- **Integration role:** Entry-level cluster management ABI for apps/tools probing cluster state.
- **Risks:** Incomplete API coverage may satisfy compile-time but not runtime app expectations.
- **Study notes:** Current header exposes core discovery/enumeration only; advanced cluster ops live elsewhere.

### `sources/gaming/wine/include/cmdbas.idl`
- **Purpose:** OLE DB `ICommand` base interface definition.
- **Important symbols/configuration:** `Cancel`, `Execute`, `GetDBSession` with detailed remote signatures (`RMTPACK`, bindings/status arrays).
- **Dependencies:** OLE DB command/parameter rowset types and COM error interfaces.
- **Integration role:** Central command execution contract for OLE DB providers.
- **Risks:** Remote `Execute` marshalling is complex and fragile.
- **Study notes:** Keep local/remote argument mapping table to avoid stub/proxy mismatch.

### `sources/gaming/wine/include/cmdpre.idl`
- **Purpose:** OLE DB `ICommandPrepare` interface.
- **Important symbols/configuration:** `Prepare(ULONG runs)` and `Unprepare()` with remote error channel.
- **Dependencies:** `IUnknown`, `IErrorInfo`.
- **Integration role:** Allows providers to precompile/optimize commands.
- **Risks:** Providers may ignore or partially implement prepare semantics; clients can depend on them for perf.
- **Study notes:** Ensure idempotency and state transitions around prepare/unprepare.

### `sources/gaming/wine/include/cmdprp.idl`
- **Purpose:** OLE DB `ICommandProperties` interface.
- **Important symbols/configuration:** `GetProperties`/`SetProperties` and remote forms returning per-property status.
- **Dependencies:** `DBPROPIDSET`, `DBPROPSET`, `DBPROPSTATUS`.
- **Integration role:** Command-level feature/config negotiation between consumer and provider.
- **Risks:** Property array sizing and status propagation errors are common interop bugs.
- **Study notes:** Verify property status indexing aligns with input order and total count semantics.

### `sources/gaming/wine/include/cmdstrm.idl`
- **Purpose:** OLE DB `ICommandStream` interface for command-as-stream scenarios.
- **Important symbols/configuration:** `GetCommandStream`, `SetCommandStream` using `(IID, dialect GUID, IUnknown stream object)`.
- **Dependencies:** COM base + dialect GUID semantics from provider.
- **Integration role:** Alternative to textual command APIs for non-text command representations.
- **Risks:** `local`-only definition can limit remoting expectations.
- **Study notes:** Check provider support for dialect GUIDs before usage.

### `sources/gaming/wine/include/cmdtxt.idl`
- **Purpose:** OLE DB `ICommandText` extension over `ICommand`.
- **Important symbols/configuration:** `GetCommandText`/`SetCommandText` with local and remote forms, dialect GUID parameter.
- **Dependencies:** Inherits `ICommand`; uses COM/OLE string types.
- **Integration role:** Primary SQL/text-command path for many OLE DB consumers.
- **Risks:** Dialect GUID handling and null-command semantics vary across providers.
- **Study notes:** Track encoding and lifetime of returned `LPOLESTR`.

### `sources/gaming/wine/include/cmdwpr.idl`
- **Purpose:** OLE DB `ICommandWithParameters` definition.
- **Important symbols/configuration:** `DBPARAMBINDINFO`, `GetParameterInfo`, `MapParameterNames`, `SetParameterInfo` and remote marshaling layouts.
- **Dependencies:** OLE DB parameter types (`DB_UPARAMS`, `DBPARAMINFO`, `DB_LPARAMS`, flags).
- **Integration role:** Enables named/typed parameter binding metadata for prepared/executed commands.
- **Risks:** Parameter ordinal/name mapping and string-buffer marshalling are high-risk interop points.
- **Study notes:** Validate `uparams` counts against all companion output arrays.

### `sources/gaming/wine/include/cmnquery.idl`
- **Purpose:** Common Query COM interfaces/type definitions for shell/query UI persistence and invocation.
- **Important symbols/configuration:** `IPersistQuery`, `ICommonQuery`, `OPENQUERYWINDOW` struct, `OQWF_*` flags, `CommonQuery` coclass.
- **Dependencies:** `oaidl.idl`, `IPersist`, `IPropertyBag`, `IDataObject`, HWND types.
- **Integration role:** Defines host-query dialog contract and persisted query parameter plumbing.
- **Risks:** Union field (`pFormParameters` vs `ppbFormParameters`) requires correct flag-driven interpretation.
- **Study notes:** Focus on `OPENQUERYWINDOW` ownership/lifetime rules and optional handler parameter semantics.

