# Research: sources/gaming/wine/dlls/rpcrt4/ndr_stubless.c

Source group: `group-019385-75652d7048bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/rpcrt4/ndr_stubless.c`
- **Purpose:** Core stubless NDR interpreter for client/server RPC calls (`-Oi/-Oif/-Oicf`), including sync, async, and partial NDR64 dispatch.
- **Important symbols/config:**
  - Type op dispatchers: `call_buffer_sizer()`, `call_marshaller()`, `call_unmarshaller()`, `call_freer()` via `Ndr*` function tables.
  - Procedure flow drivers: `client_do_args()`, `stub_do_args()`, `ndr_client_call()`, `NdrpClientCall2()`, `NdrStubCall2()`.
  - Format/header parsing: `NDR_PROC_HEADER*`, `NDR_PROC_PARTIAL_OIF_HEADER`, `convert_old_args()`, `get_handle_desc_size()`.
  - Async paths: `do_ndr_async_client_call()`, `NdrpCompleteAsyncClientCall()`, `NdrAsyncServerCall()`, `NdrpCompleteAsyncServerCall()`.
  - Arch ABI shims: assembly wrappers for `NdrClientCall2/3`, `NdrAsyncClientCall`, `Ndr64AsyncClientCall`.
- **Dependencies:** `ndr_stubless.h`, `ndr_misc.h`, `cpsf.h`, RPC runtime APIs (`Ndr*`, `I_Rpc*`, `RpcRaiseException`), Wine exception/asm debug infrastructure.
- **Integration role:** Execution engine used by generated proxy/stub metadata and runtime-built metadata (see `ndr_typelib.c`); bridges wire buffers, stack args, and server dispatch.
- **Risks / gaps:**
  - Multiple explicit `FIXME`/stubbed features: pipes, implicit generic handles, auto-handle `NdrNs*` paths, async stub call.
  - `calc_arg_size()` has partial format coverage; unknown FC types fall back or raise.
  - Fixed local arg buffer in some conversion paths (`old_args[256]`) can hard-fail on oversized signatures.
  - Async and error paths are complex; cleanup correctness depends on phase/exception flow.
- **Study notes:** Understand the phase model (`UNMARSHAL/INITOUT/CALLSERVER/CALCSIZE/GETBUFFER/MARSHAL/MUSTFREE/FREE`) first, then compare client vs server phase order and object (`Oi_OBJECT_PROC`) vs non-object handling.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/ndr_stubless.h`
- **Purpose:** Packed on-wire/interpreter metadata definitions for stubless procedure/parameter decoding.
- **Important symbols/config:**
  - Headers: `NDR_PROC_HEADER`, `NDR_PROC_HEADER_RPC`, `NDR_PROC_PARTIAL_OIF_HEADER`.
  - Param descriptors: `NDR_PARAM_OI_BASETYPE`, `NDR_PARAM_OI_OTHER`, normalized `NDR_PARAM_OIF`.
  - Explicit handle descriptors: `NDR_EHD_PRIMITIVE`, `NDR_EHD_GENERIC`, `NDR_EHD_CONTEXT`.
  - Runtime async state carrier: `struct async_call_data`.
  - Execution phases: `enum stubless_phase`.
- **Dependencies:** `ndrtypes.h` for RPC/NDR core types and flag bitfields.
- **Integration role:** Contract shared by stubless interpreter and producers of proc/type format strings.
- **Risks:** `#pragma pack(push,1)` makes binary layout exact but brittle across ABI/compiler assumptions; any mismatch breaks parser logic.
- **Study notes:** This header is the schema behind nearly all pointer arithmetic in `ndr_stubless.c`.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/ndr_typelib.c`
- **Purpose:** Builds proxy/stub format strings dynamically from COM `ITypeInfo`, then creates runtime stubless proxy/stub objects.
- **Important symbols/config:**
  - Type/proc string synthesis: `write_type_tfs()`, `write_param_fs()`, `write_iface_fs()`, `build_format_strings()`.
  - Type classification helpers: `get_basetype()`, `type_memsize()`, `get_struct_fc()`, `get_array_fc()`.
  - Runtime constructors: `CreateProxyFromTypeInfo()`, `CreateStubFromTypeInfo()`.
  - Bootstrap dependency on generated baseline: `get_ndr_types_proxy_info()`, `get_tfs_offset()`.
- **Dependencies:** COM type metadata APIs (`ITypeInfo`, `FUNCDESC`, `TYPEATTR`), `rpcproxy.h`, `ndr_stubless.h`, generated `ndr_types` proxy artifacts.
- **Integration role:** Connects typelib-driven interfaces to the same stubless interpreter pipeline used by static MIDL-generated code.
- **Risks / gaps:**
  - Numerous `FIXME` / `E_NOTIMPL` branches for unsupported `VARTYPE`/`TYPEKIND` combinations.
  - Heavy manual offset math for embedded complex/pointer layouts; easy regression surface.
  - Architecture-specific parameter-extension encoding (ARM/AArch64/X64 float masks) is subtle.
- **Study notes:** Read in two passes: (1) type-format encoding primitives, (2) proxy/stub object assembly and ownership/lifetime logic.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/ndr_types.idl`
- **Purpose:** Minimal IDL used to generate known-good stubless metadata for common OLE Automation marshaled types.
- **Important symbols/config:** `dummy : IUnknown` with `dummy(BSTR, IUnknown*, IDispatch*, VARIANT, LPSAFEARRAY, BSTR*)`.
- **Dependencies:** `oaidl.idl`; `#pragma makedep proxy` triggers proxy codegen artifacts consumed by `ndr_typelib.c`.
- **Integration role:** Acts as a seed/reference type/proc format source for dynamic typelib marshaling generation.
- **Risks:** Narrow interface surface; if expected OLE types expand, this seed mapping may become insufficient.
- **Study notes:** This is intentionally tiny; value is in generated metadata, not interface semantics.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/rpc_assoc.c`
- **Purpose:** Manages RPC association groups, pooled client connections, bind negotiation, and server context-handle lifetime.
- **Important symbols/config:**
  - Global association registries + lock: `client_assoc_list`, `server_assoc_list`, `assoc_list_cs`.
  - Core APIs: `RPCRT4_GetAssociation()`, `RpcServerAssoc_GetAssociation()`, `RpcAssoc_Release()`.
  - Connection lifecycle: `RpcAssoc_GetClientConnection()`, `RpcAssoc_ReleaseIdleConnection()`, `RpcAssoc_BindConnection()`.
  - Context handles: `RpcServerAssoc_Allocate/Find/Update/ReleaseContextHandle()`, internal `RpcContextHandle`.
- **Dependencies:** `rpc_binding.h`, `rpc_message.h`, packet/header definitions (`rpc_defs.h` via includes), UUID and RPC transport helpers.
- **Integration role:** Shared state layer between bindings and transport connections; provides server-side context handle registry used by NDR context semantics.
- **Risks / gaps:**
  - Manual bind-ack buffer parsing and size checks are fragile.
  - Reference-count + lock choreography for context handles is correctness-critical.
  - Some comments/FIXMEs indicate known protocol/path incompleteness.
- **Study notes:** Track two lifetimes separately: association object refs and per-context-handle refs/lock ownership.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/rpc_assoc.h`
- **Purpose:** Public internal interface for association/context-handle management.
- **Important symbols/config:** `RpcAssoc` struct fields (addressing, assoc group id, pool, context list), plus exported lifecycle/query APIs.
- **Dependencies:** `rpc_binding.h`, `wine/list.h`.
- **Integration role:** Consumed by binding/runtime layers to obtain pooled or server associations and manage context handles.
- **Risks:** Mixed client/server state in one struct requires disciplined call-site usage.
- **Study notes:** Field comments identify which members are client-only vs server-only.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/rpc_async.c`
- **Purpose:** RPC async API surface and handoff to stubless async completion routines.
- **Important symbols/config:**
  - Handle init/validation: `RPC_ASYNC_SIGNATURE`, `valid_async_handle()`, `RpcAsyncInitializeHandle()`.
  - Completion routing: `RpcAsyncCompleteCall()` dispatches to `NdrpCompleteAsyncClientCall()` / `NdrpCompleteAsyncServerCall()`.
  - Stubbed APIs: `RpcAsyncGetCallStatus()`, `RpcAsyncAbortCall()`, `RpcAsyncCancelCall()`.
- **Dependencies:** `rpcasync.h`, `ndr_stubless.h`, binding/message internals.
- **Integration role:** Thin API adapter on top of async state prepared/consumed in `ndr_stubless.c`.
- **Risks:** Major async management functions are still stubs; behavior is incomplete for status/cancel/abort semantics.
- **Study notes:** Real async protocol work lives in stubless interpreter; this file is primarily validation and dispatch glue.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/rpc_binding.c`
- **Purpose:** Binding object lifecycle, string binding compose/parse, binding open/close to associations, auth/QoS setup, and impersonation helpers.
- **Important symbols/config:**
  - Binding lifecycle: `RPCRT4_CreateBinding*`, `RPCRT4_CompleteBinding*`, `RPCRT4_ResolveBinding()`, `RPCRT4_OpenBinding()`, `RPCRT4_CloseBinding()`.
  - String binding grammar: `RpcStringBindingCompose*`, `RpcStringBindingParse*` with escaping/unescaping helpers.
  - Auth/QoS: `RpcBindingSetAuthInfoExA/W()`, `RpcAuthInfo_Create/AddRef/Release/IsEqual`, `RpcQualityOfService_Create/...`.
  - Security context helpers: `RpcImpersonateClient()`, `RpcRevertToSelfEx()`, auth inquiry APIs.
- **Dependencies:** Win32 NLS/SSPI/security APIs, `rpc_assoc.h`, transport connection ops (`rpc_binding.h`).
- **Integration role:** Main user/runtime entrypoint for creating and configuring callable bindings; feeds association/connection layer.
- **Risks / gaps:**
  - Several stubs (`I_RpcBindingInqTransportType`, `RpcMgmtSetComTimeout`, partial QOS in inquiry).
  - Manual parser/escape logic is dense and error-prone.
  - Auth/QoS cloning/equality includes many pointer/length edge cases.
- **Study notes:** Best read as three subsystems: string syntax, connection/association orchestration, security configuration.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/rpc_binding.h`
- **Purpose:** Core internal RPC binding/connection/auth/QoS data model and transport vtable contract.
- **Important symbols/config:**
  - Structures: `RpcBinding`, `RpcConnection`, `RpcAuthInfo`, `RpcQualityOfService`.
  - Transport interface: `struct connection_ops` (open/read/write/auth/secure/impersonation/etc.).
  - Inline wrappers (`rpcrt4_conn_*`) normalize ops invocations.
- **Dependencies:** `rpcndr.h`, `security.h`, `rpc_defs.h`, `wine/list.h`.
- **Integration role:** Shared contract across binding management, association pooling, transport implementations, and auth paths.
- **Risks:** Large mutable structs with mixed client/server fields; misuse of ownership/refcount conventions can easily leak or UAF.
- **Study notes:** `connection_ops` defines the true transport abstraction boundary for rpcrt4.

---

### FILE: `sources/gaming/wine/dlls/rpcrt4/rpc_defs.h`
- **Purpose:** Packed DCE/RPC wire packet/header definitions and protocol constants.
- **Important symbols/config:**
  - Wire structs: `RpcPktCommonHdr`, request/response/fault/bind/bind_ack/nack/auth3/http headers, `RpcAuthVerifier`.
  - Packet union: `RpcPktHdr`.
  - Protocol constants: packet types (`PKT_*`), result/reason codes, version, flags, fragment sizes.
- **Dependencies:** `rpcndr.h` types (`RPC_SYNTAX_IDENTIFIER`, etc.).
- **Integration role:** Low-level protocol contract used by bind and call transport code (e.g., association bind negotiation).
- **Risks:** `#pragma pack(push,1)` plus direct struct casting requires strict size/endianness validation at parse sites.
- **Study notes:** Keep this as the wire-reference map when auditing transport parsing and framing logic.

