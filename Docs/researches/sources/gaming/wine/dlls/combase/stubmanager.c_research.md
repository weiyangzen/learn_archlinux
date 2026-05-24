# Research: sources/gaming/wine/dlls/combase/stubmanager.c

Source group: `group-018518-c2bf92c35418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/combase/marshal.c`

- **Purpose**: Core COM marshaling/unmarshaling implementation for Wine `combase`, including standard marshaling (`OBJREF_STANDARD`), custom marshaling dispatch (`OBJREF_CUSTOM`), free-threaded marshaler behavior, proxy manager lifecycle, and inter-apartment/interface stream helpers (`CoMarshalInterface`, `CoUnmarshalInterface`, `CoReleaseMarshalData`, etc.).
- **Important symbols/config**:
  - `NORMALEXTREFS` (5): default external refs granted for normal marshaling.
  - Private `STDOBJREF` flags: `SORFP_TABLEWEAK`, `SORFP_NOLIFETIMEMGMT`.
  - Key structs: `ifproxy` (per imported interface), `proxy_manager` (per imported object identity), `ftmarshaler` (FTM object), `stdmarshal`.
  - Public exports: `CoMarshalInterface`, `CoUnmarshalInterface`, `CoGetMarshalSizeMax`, `CoGetStandardMarshal`, `CoCreateFreeThreadedMarshaler`, stream helper APIs.
- **Dependencies**:
  - Tight coupling to apartment/stub/rpc internals via `combase_private.h`, especially `apartment_*`, `stub_manager_*`, `ipid_get_dest_context`, `rpc_create_clientchannel`.
  - Uses COM proxy/stub factory path (`CoGetPSClsid`, `IPSFactoryBuffer_CreateProxy/CreateStub`) for non-`IUnknown` interfaces.
- **Integration role**:
  - Central bridge between object identity (`OXID/OID/IPID`) and runtime proxy/stub objects.
  - Handles optimization for same-apartment/same-process cases and fallback to remote-like paths.
  - Owns proxy identity semantics (`IMultiQI` aggregation pattern) and lifecycle calls through `IRemUnknown`.
- **Risks / gaps**:
  - Multiple explicit `FIXME`/partial features (handler marshaling missing, limited `IClientSecurity`, partial `DUALSTRINGARRAY` support, some assumptions around `IRemUnknown` IPID selection).
  - Complex ref/lifetime and lock interactions (`cs`, apartment locks, mutex around remoting refs) are high regression risk for races/disconnect bugs.
  - `dest_context` “strengthening” logic is subtle and affects optimization correctness.
- **Study notes**:
  - Read call chain: `CoMarshalInterface` → marshaller choice → `IMarshal_MarshalInterface`; and `CoUnmarshalInterface` → `get_unmarshaler_from_stream` → `std_unmarshal_interface`/custom.
  - Track reference accounting across `cPublicRefs`, `ifproxy->refs`, `RemAddRef/RemRelease`; this is the correctness-critical axis.

---

## `sources/gaming/wine/dlls/combase/roapi.c`

- **Purpose**: Windows Runtime (WinRT) API surface in `combase` (`RoInitialize`, activation factory lookup/activation, agile reference support, error/reporting stubs).
- **Important symbols/config**:
  - `get_library_for_classid()`: resolves WinRT class DLL from activation context or registry `HKLM\Software\Microsoft\WindowsRuntime\ActivatableClassId\<class>\DllPath`.
  - `RoGetActivationFactory` loads DLL and calls `DllGetActivationFactory`.
  - `struct agile_reference` + `IAgileReference` impl with options `AGILEREFERENCE_DEFAULT` and `AGILEREFERENCE_DELAYEDMARSHAL`.
- **Dependencies**:
  - Depends on COM init/apartment machinery (`CoInitializeEx`, `ensure_mta`, `InternalIsProcessInitialized`).
  - Reuses COM marshaling (`CoMarshalInterface`, `CoUnmarshalInterface`, `CoReleaseMarshalData`) to implement non-agile object references.
  - Uses WinRT string APIs (`WindowsGetStringRawBuffer`) and activation contract (`IActivationFactory`).
- **Integration role**:
  - Entry point for WinRT class activation over existing COM plumbing.
  - Agile reference implementation bridges WinRT agile semantics onto COM marshaling streams.
- **Risks / gaps**:
  - Many APIs are stubs or semi-stubs (`RoGetParameterizedTypeInstanceIID`, restricted error APIs, shutdown registration, several originate/reporting functions).
  - `RoGetActivationFactory` keeps module loaded only on success path (`module=NULL` transfer), behavior relies on factory/object lifetime expectations.
  - `RoGetApartmentIdentifier` returns placeholder (`0xdeadbeef`), not real identifier semantics.
- **Study notes**:
  - Most production-relevant logic here is activation path and agile reference path; many other exports are placeholders for compatibility.

---

## `sources/gaming/wine/dlls/combase/rpc.c`

- **Purpose**: COM RPC transport/runtime glue: RPC binding setup, class object retrieval through rpcss/irot interfaces, RPC channel buffer implementations, ORPC header marshal/unmarshal, server dispatch, and channel hook extension plumbing.
- **Important symbols/config**:
  - Global locks/lists: `registered_interfaces` (`csRegIf`), `channel_hooks` (`csChannelHook`).
  - Endpoint transport fixed to `ncalrpc`; endpoint naming via `\\pipe\\OLE_%016I64x`.
  - `RPCSS_CALL_START/END` macro wraps rpcss calls with exception filtering and auto-start retry.
  - Channel buffer types: `RpcChannelBuffer`, `ClientRpcChannelBuffer`; message state in `struct message_state`.
- **Dependencies**:
  - RPC runtime APIs (`RpcStringBindingComposeW`, `I_RpcGetBuffer`, `I_RpcSendReceive`, `RpcServerRegisterIfEx`, etc.).
  - COM apartment/stub manager internals (`ipid_get_dispatch_params`, `apartment_*`, `stub_manager_*`).
  - Windows SCM for starting `RpcSs` and local COM services.
- **Integration role**:
  - Implements client/server COM call transport and dispatch behavior, including STA message-loop dispatch shortcut (`PostMessageW` + `DM_EXECUTERPC`) and MTA direct execution.
  - Exposes registration functions used by stub managers (`rpc_register_interface`, `rpc_unregister_interface`).
  - Handles class-object activation fallback by starting services/local/surrogate servers then unmarshaling class object stream.
- **Risks / gaps**:
  - Significant concurrency/reentrancy complexity (STA pump, pending call counters, causality IDs, bypass vs runtime paths).
  - Some cleanup correctness concerns: `rpc_unregister_channel_hooks()` frees entries but does not release `IChannelHook` refs.
  - Stubbed/unimplemented exports (`ServerRpcChannelBuffer_SendReceive`, `CoDecodeProxy`, `DllDebugObjectRPCHook`).
  - Hardcoded/placeholder OXID resolution and endpoint assumptions reduce distributed correctness.
- **Study notes**:
  - Key flow to trace: `ClientRpcChannelBuffer_GetBuffer`/`SendReceive` + `dispatch_rpc` + `rpc_execute_call`.
  - ORPC extension parsing (`unmarshal_ORPCTHIS/THAT`) is a security-sensitive boundary (bounds and conformance checks).

---

## `sources/gaming/wine/dlls/combase/string.c`

- **Purpose**: Implements WinRT `HSTRING` primitives (creation, duplication, slicing, concatenation, comparison, trimming, buffer preallocate/promote).
- **Important symbols/config**:
  - Internal layouts: `hstring_header`, `hstring_private`; reference-string marker `HSTRING_REFERENCE_FLAG`.
  - Null `HSTRING` represents empty string in many API contracts.
  - `WindowsCreateStringReference` stores non-owning pointer into caller-provided header storage.
- **Dependencies**:
  - Standard Win32/base APIs (`CompareStringOrdinal`, `Interlocked*`) and local `hstring.h` ABI assumptions.
- **Integration role**:
  - Fundamental string runtime used by WinRT-facing code in `combase` (`roapi.c`, `usrmarshal.c`, and higher WinRT layers).
- **Risks / gaps**:
  - Non-owning reference strings rely on caller lifetime discipline (by design), easy misuse externally.
  - Functions frequently treat `NULL` as empty; callers expecting strict non-null invariants may mis-handle.
  - `WindowsCreateStringReference` validates null terminator at `ptr[len]`, requiring accessible memory.
- **Study notes**:
  - Distinguish ownership paths: copied strings (`flags=0`, refcounted) vs referenced strings (`HSTRING_REFERENCE_FLAG`, no free on delete).
  - `WindowsPreallocateStringBuffer`/`WindowsPromoteStringBuffer` enforce strict invariants before promotion.

---

## `sources/gaming/wine/dlls/combase/stubmanager.c`

- **Purpose**: Manages server-side COM object export identity and stub lifecycle: maps objects to `stub_manager` (`OID`) and interfaces to `ifstub` (`IPID`), tracks external refs, and implements `IRemUnknown`.
- **Important symbols/config**:
  - `generate_ipid()` stamps IPID with apartment-local counter/TID/PID pattern.
  - Core APIs: `stub_manager_new_ifstub`, `get_stub_manager_from_object`, `stub_manager_ext_addref/release`, `stub_manager_notify_unmarshal`, `ipid_get_dispatch_params`.
  - `MSHLFLAGSP_REMUNKNOWN` special-case handling for `IRemUnknown`.
- **Dependencies**:
  - Uses RPC channel creation (`rpc_create_serverchannel`) and interface registration (`rpc_register_interface`).
  - Tied to apartment tracking (`apartment_*`) and marshaling entrypoints (`marshal_object`).
- **Integration role**:
  - Server-side counterpart to `marshal.c` proxy manager; enforces unmarshaling/reference rules and provides dispatch lookup by IPID.
  - `IRemUnknown` methods (`RemQueryInterface`, `RemAddRef`, `RemRelease`) are the remote lifetime/query control plane.
- **Risks / gaps**:
  - Critical correctness in `extrefs/weakrefs/norm_refs` bookkeeping; mismatches can leak or prematurely destroy objects.
  - Hacky OXID/IRemUnknown resolution noted in comments (`FIXME`, synthetic `ipidRemUnknown`) due to missing full OXID resolver.
  - Some secure/private ref paths unimplemented (`cPrivateRefs` FIXME).
- **Study notes**:
  - Follow lifetime transitions: internal refs (`refs`) vs external/public refs (`extrefs`) vs weak refs.
  - `stub_manager_release_marshal_data` and `stub_manager_notify_unmarshal` are key for enforcing marshal usage contracts.

---

## `sources/gaming/wine/dlls/combase/usrmarshal.c`

- **Purpose**: NDR user-marshal routines for COM/RPC types (window/GDI handles, `CLIPFORMAT`, `HBITMAP`, `HGLOBAL`, interface pointers, `HSTRING`).
- **Important symbols/config**:
  - Alignment helpers/macros (`ALIGN_LENGTH`, `ALIGN_POINTER`) are central to wire compatibility.
  - Context tags (`WDT_INPROC_CALL`, `WDT_REMOTE_CALL`, `WDT_INPROC64_CALL`) drive encoding paths.
  - Interface-pointer marshaling wrappers: `WdtpInterfacePointer_UserSize/Marshal/Unmarshal/Free` using `CoMarshalInterface`.
- **Dependencies**:
  - Depends heavily on Win32 object APIs (`GetBitmapBits`, `GlobalAlloc/Lock`, `RegisterClipboardFormatW`) and COM marshaling APIs.
  - Uses WinRT string APIs for `HSTRING` wire conversion.
- **Integration role**:
  - Supplies generated RPC stubs/proxies with custom type serializers needed by OLE/COM interfaces.
  - Bridges raw Win32 handles/data blocks into process-local or cross-process wire forms.
- **Risks / gaps**:
  - Some marshalers are stubs (`HPALETTE_*`), limiting compatibility.
  - Several routines trust size fields with only partial sanity checks (explicit FIXME comments).
  - Remote marshaling of inherently local handles correctly throws, but callers may still hit runtime exceptions.
- **Study notes**:
  - For security/correctness review, prioritize `*_UserUnmarshal` paths and bound checks.
  - `HSTRING_UserMarshal` currently rejects `MSHCTX_DIFFERENTMACHINE`; behavior is intentionally incomplete.

