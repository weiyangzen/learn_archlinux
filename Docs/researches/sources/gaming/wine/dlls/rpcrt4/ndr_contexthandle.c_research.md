# Research: sources/gaming/wine/dlls/rpcrt4/ndr_contexthandle.c

Source group: `group-019383-b80f9f607618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/rpcrt4/Makefile.in`
- **Purpose:** Build recipe for `rpcrt4.dll` (Wine RPC runtime/COM proxy-stub core).
- **Important symbols/config:** `MODULE=rpcrt4.dll`, `IMPORTLIB=rpcrt4`, compile defs `-D_RPCRT4_ -DMSWMSG`, `VER_PRODUCTVERSION=5,1,2600,2180`.
- **Dependencies:** Direct imports `uuid`, `advapi32`; delay-load imports include networking/security/COM libs (`ws2_32`, `secur32`, `ole32`, etc.).
- **Integration role:** Declares compilation unit set for proxy/stub, NDR marshalling, RPC transport/server/client plumbing.
- **Risks:** Delay imports can shift failures to runtime; tight coupling across many source units raises ABI/regression risk.
- **Study notes:** This file is the module boundary map; use it first to scope rpcrt4 feature areas.

### `sources/gaming/wine/dlls/rpcrt4/cproxy.c`
- **Purpose:** COM client-side proxy implementation (`IRpcProxyBuffer`) plus NDR proxy helper exports.
- **Important symbols/config:** `StdProxyImpl`, `StdProxy_Construct`, `StdProxy_*` vtable methods, `fill_stubless_table`, `NdrProxyInitialize/GetBuffer/SendReceive/FreeBuffer/ErrorHandler`.
- **Dependencies:** `rpcproxy.h`, `cpsf.h`, `ndr_misc.h`, `ndr_stubless.h`, `IRpcChannelBuffer`, Wine debug/asm thunk symbols (`ObjectStublessClient3/4`).
- **Integration role:** Bridges COM interface calls to RPC channel operations and NDR marshalling phases.
- **Risks:** Method-count/thunk-table limits (`NB_THUNK_ENTRIES`), reliance on assembly entry spacing, disconnected-channel exception paths, delegated proxy lifecycle complexity.
- **Study notes:** Track ownership/refcount edges (`pChannel`, `base_proxy`, `base_object`) and phase transitions (`PROXY_GETBUFFER` → marshal/send/unmarshal).

### `sources/gaming/wine/dlls/rpcrt4/cpsf.c`
- **Purpose:** `IPSFactoryBuffer` implementation for proxy/stub creation and proxy DLL registration.
- **Important symbols/config:** `FindProxyInfo`, `CStdPSFactory_*`, `init_psfactory`, `NdrDllGetClassObject`, `NdrDllCanUnloadNow`, `NdrDllRegisterProxy`, `NdrDllUnregisterProxy`.
- **Dependencies:** `rpcproxy.h`, `cpsf.h`, Windows registry APIs (`RegCreateKeyW`, `RegSetValue*`, `RegDeleteTreeW`).
- **Integration role:** Entry point for COM class-object lookup and per-IID proxy/stub instantiation; writes COM registration metadata.
- **Risks:** Registry operations assume permissions and expected key layout; partial failures are not deeply rolled back; table patching mutates generated vtables in-place.
- **Study notes:** `TableVersion > 1` and `pDelegatedIIDs` paths are key to stubless/delegating behavior.

### `sources/gaming/wine/dlls/rpcrt4/cpsf.h`
- **Purpose:** Shared definitions for rpcrt4 COM proxy/stub internals.
- **Important symbols/config:** `StdProxyImpl`, `cstdstubbuffer_delegating_t`, constructors, delegated/stubless table fillers, `NB_THUNK_ENTRIES=1024`, `delegating_vtbl` layout contract.
- **Dependencies:** RPC/COM interfaces from included rpcrt4 headers.
- **Integration role:** ABI contract between `cproxy.c`, `cpsf.c`, `cstub.c`, and assembly thunk machinery.
- **Risks:** Commented offset constraint (`base_object` relative to `PVtbl`) indicates fragile coupling to assembly thunks.
- **Study notes:** Treat this as the structural invariants file; layout changes can silently break delegated proxy dispatch.

### `sources/gaming/wine/dlls/rpcrt4/cstub.c`
- **Purpose:** COM server-side stub buffer implementation (`IRpcStubBuffer`), including delegating stub mode.
- **Important symbols/config:** `CStdStubBuffer_Construct`, `CStdStubBuffer_Invoke`, `NdrCStdStubBuffer_Release`, `NdrCStdStubBuffer2_Release`, `fill_delegated_proxy_table`, `NdrStubForwardingFunction`, `NdrStubInitialize/GetBuffer`.
- **Dependencies:** `rpcproxy.h`, `cpsf.h`, Wine SEH helpers, NDR server helpers.
- **Integration role:** Receives RPC messages, dispatches via generated dispatch table or `NdrStubCall2`, manages server object binding.
- **Risks:** Exception filtering maps faults to HRESULTs; connect/disconnect semantics are subtle; delegating stub two-layer refcounting can leak or double-release if misused.
- **Study notes:** Compare normal vs delegating vtable paths; verify `Invoke` behavior when `pDispatchTable` is null (interpreted stubs).

### `sources/gaming/wine/dlls/rpcrt4/epm.idl`
- **Purpose:** Builds Endpoint Mapper client stubs by including shared `wine/epm.idl`.
- **Important symbols/config:** `#pragma makedep client`.
- **Dependencies:** `wine/epm.idl` (external definition source).
- **Integration role:** Pulls EPM interface definitions into rpcrt4 build-generated artifacts.
- **Risks:** Real interface content is indirect; behavior depends on included IDL version.
- **Study notes:** For protocol details, inspect `wine/epm.idl` and generated headers/stubs, not this wrapper.

### `sources/gaming/wine/dlls/rpcrt4/epm_towers.h`
- **Purpose:** Endpoint Mapper tower protocol constants and packed floor structs.
- **Important symbols/config:** `EPM_PROTOCOL_*` numeric IDs; packed structs `twr_uuid_floor_t`, `twr_tcp_floor_t`, `twr_ipv4_floor_t`, `twr_empty_floor_t`.
- **Dependencies:** `epm.h`, GUID types, fixed-width integer types.
- **Integration role:** Encodes/decodes tower floors for endpoint mapping over multiple transports.
- **Risks:** `#pragma pack(push,1)` makes alignment strict; endian/packing assumptions are protocol-critical.
- **Study notes:** Protocol IDs map transport/address layers; useful when debugging EPM tower parsing.

### `sources/gaming/wine/dlls/rpcrt4/ncastatus.h`
- **Purpose:** Defines NCA transport/fault status constants.
- **Important symbols/config:** `NCA_S_*` codes (comm failures, protocol errors, fault categories).
- **Dependencies:** None beyond consumers needing these constants.
- **Integration role:** Shared status vocabulary for mapping wire-level NCA failures to runtime errors/HRESULTs.
- **Risks:** Misclassification in callers can distort fault-vs-comm handling.
- **Study notes:** Cross-check with status mapping logic (e.g., `NdrMapCommAndFaultStatus`) during fault debugging.

### `sources/gaming/wine/dlls/rpcrt4/ndr_clientserver.c`
- **Purpose:** Core client/server NDR message/stub-message initialization and generic send/receive buffer helpers.
- **Important symbols/config:** `NdrClientInitializeNew`, `NdrServerInitializeNew`, `NdrGetBuffer`, `NdrFreeBuffer`, `NdrSendReceive`, `NdrMapCommAndFaultStatus`.
- **Dependencies:** `rpcproxy.h`, `rpcndr.h`, low-level runtime calls (`I_RpcGetBuffer`, `I_RpcSendReceive`, `I_RpcFreeBuffer`).
- **Integration role:** Baseline setup routines used by generated proxy/stub code across RPC calls.
- **Risks:** TODO/FIXME indicates uncertainty in some semantics; some defensive checks are minimal; incorrect `BufferLength` computation would expose wire garbage.
- **Study notes:** This file is foundational state setup; many other NDR helpers assume these fields are initialized exactly this way.

### `sources/gaming/wine/dlls/rpcrt4/ndr_contexthandle.c`
- **Purpose:** Client/server context-handle marshalling, lookup, lifecycle, and binding association logic.
- **Important symbols/config:** `ndr_context_handle`, `context_handle_entry`, global list + critical section, `NDRCContext*`, `NDRSContext*`, `RpcSm/RpcSsDestroyClientContext`.
- **Dependencies:** `rpc_assoc.h`, `rpcndr.h`, GUID utilities, Wine list/locking primitives.
- **Integration role:** Maintains mapping between wire UUID context handles and local context objects for stateful RPC sessions.
- **Risks:** Global mutable list requires strict lock discipline; misuse can trigger `RPC_X_SS_CONTEXT_MISMATCH`; server-side release paths are intentionally nuanced (double-release branch).
- **Study notes:** Focus on null-UUID semantics (free context) and guard handling (`CtxGuard`, flags) in `NDRSContextUnmarshall2`.

### `sources/gaming/wine/dlls/rpcrt4/ndr_es.c`
- **Purpose:** MES (MIDL Encode/Decode Serialization) handle management and procedure encode/decode runtime.
- **Important symbols/config:** `Mes*HandleCreate/Reset/Free`, `NdrMesProcEncodeDecode`, internal helpers `es_data_alloc/read/write`, procedure header marshal/unmarshal.
- **Dependencies:** `midles.h`, `ndrtypes.h`, `ndr_stubless.h`, `rpc.h`, stub descriptor metadata.
- **Integration role:** Enables non-transport serialization flows (pickling/unpickling-like behavior) using MIDL format strings.
- **Risks:** Several FIXMEs/unimplemented `NdrMesType*2`; buffer validation is partial; relies on caller-provided callbacks for incremental mode correctness.
- **Study notes:** `NdrMesProcEncodeDecode` mirrors stubless arg walking; header format validation (`0x0101`, transfer syntax match) is key for decode safety.

### `sources/gaming/wine/dlls/rpcrt4/ndr_fullpointer.c`
- **Purpose:** Full-pointer translation tables for NDR full-pointer identity/refid tracking.
- **Important symbols/config:** `NdrFullPointerXlatInit/Free`, `NdrFullPointerQueryPointer`, `NdrFullPointerQueryRefId`, `NdrFullPointerInsertRefId`, `NdrFullPointerFree`.
- **Dependencies:** `rpcndr.h` full-pointer table types, heap allocation APIs.
- **Integration role:** Supports full-pointer marshalling semantics (aliasing, cycle/reference identity) during encode/decode.
- **Risks:** Limited allocation-failure handling in some paths (e.g., no immediate malloc-null checks for new hash elements); custom hash may diverge from native behavior; table growth failure zeros entry count and can degrade later behavior.
- **Study notes:** Understand state-bit usage (`QueryType`, `0x20` free marker) to reason about duplicate/free suppression and alias tracking.

