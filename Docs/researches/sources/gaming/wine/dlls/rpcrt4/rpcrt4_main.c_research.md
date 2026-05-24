# Research: sources/gaming/wine/dlls/rpcrt4/rpcrt4_main.c

Source group: `group-019387-3f35b7ec6604`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/rpcrt4/rpcrt4.spec`

**Purpose**
Defines the exported ABI surface of Wine’s `rpcrt4` DLL: calling convention, symbol name, aliases/forwards, arch-conditional entries, and which exports are currently stubbed.

**Important symbols/configuration**
- Export classes are broad:
  - RPC core APIs: `Rpc*`, `I_Rpc*`
  - NDR marshalling/stub runtime: `Ndr*`, `Ndr64*`, `Ndrp*`
  - COM proxy/stub helpers: `CreateProxyFromTypeInfo`, `CreateStubFromTypeInfo`, `CStdStubBuffer_*`
  - UUID/text/tower helpers: `Uuid*`, `DceErrorInqText*`, `Tower*`
- Uses export metadata features:
  - `@ stdcall ...`, `@ varargs ...`
  - aliasing/forwarding (example: `RpcAbortAsyncCall -> RpcAsyncAbortCall`)
  - arch-gated entries (`-arch=win64`, `-arch=i386`, `-arch=!i386`)
  - private export (`-private DllRegisterServer`)
- Large number of `@ stub ...` exports explicitly mark unimplemented API portions.

**Dependencies**
- Tightly coupled to implementation spread across many `rpcrt4` source files.
- ABI compatibility depends on exact argument counts/types and architecture annotations.

**Integration role**
- This file is the contract between Wine loader/import resolution and `rpcrt4` implementation.
- Determines what Windows binaries can link/call successfully and where they fail with stubs.

**Risks**
- Any signature mismatch here can cause hard ABI breakage/crashes.
- Stub-heavy areas can produce runtime behavior gaps in games/apps that expect full RPC/DCOM behavior.
- Arch-specific differences are easy to regress (especially varargs and legacy quirks like `I_RpcBindingSetAsync` note).

**Study notes**
- Prioritize mapping frequently used stubbed exports to runtime failures in target workloads.
- Track alias/forward pairs during debugging to avoid setting breakpoints on obsolete names.
- Compare implemented vs stubbed clusters (async RPC, NS, server protseq variants) to identify highest-impact missing coverage.

---

## `sources/gaming/wine/dlls/rpcrt4/rpcrt4_main.c`

**Purpose**
Provides foundational `rpcrt4` runtime behavior: DLL lifecycle hooks, UUID operations, RPC string/error helpers, status mapping, per-thread RPC state, and thread cancel plumbing.

**Important symbols/configuration**
- Global synchronization/state:
  - `uuid_cs`, `threaddata_cs`, `threaddata_list`
  - per-thread state stored in `NtCurrentTeb()->ReservedForNtRpc`
- Key structs:
  - `threaddata` (thread id, current connection, call handle, context handle stack)
  - `context_handle_list`
  - `interface_header` (used by `RpcIfInqId`)
- UUID path:
  - `UuidCreate` => RFC4122 v4-style random UUID (`RtlGenRandom`, version/variant bits)
  - `UuidCreateSequential` => v1-style timestamp+node+sequence with adapter MAC fallback
- Error and status helpers:
  - `DceErrorInqTextW/A` via `FormatMessage`
  - `I_RpcMapWin32Status` large Win32 RPC -> NTSTATUS mapping table
  - `RpcExceptionFilter` classification
- Thread cancel path:
  - `RpcCancelThreadEx` resolves thread id and calls `rpcrt4_conn_cancel_call()` via tracked `threaddata`.

**Dependencies**
- Windows/NT APIs: `RtlGenRandom`, `GetSystemTimeAsFileTime`, `GetAdaptersInfo`, `FormatMessageW`, `GetThreadId`.
- Internal rpcrt4 modules: `rpc_binding.h`, `rpc_server.h`, `rpcrt4_conn_cancel_call`, protseq/auth cleanup helpers.

**Integration role**
- Acts as shared utility/lifecycle layer used by higher RPC transport, binding, NDR, and server/client machinery.
- Thread-local call/connection context here is a coordination point for cancellation and context-handle semantics.

**Risks**
- Several APIs are stubs or partial (`RpcError*`, `RpcMgmtSetCancelTimeout`, `RpcCancelThreadEx` timeout path), so behavior may diverge from Windows.
- `DllMain` thread detach logs if connection/binding not cleaned; indicates strict lifetime expectations and potential leaks in callers.
- Per-thread fields are not uniformly guarded (some writes without `tdata->cs`), so correctness depends on thread-local usage assumptions.
- Sequential UUID persistence caveat is documented (no reboot/DLL reload compensation).

**Study notes**
- Validate how `ReservedForNtRpc` is used across other rpcrt4 files for consistency.
- Audit cancellation path end-to-end from `RpcCancelThreadEx` to connection layer for actual interrupt behavior.
- If debugging UUID issues, distinguish v4 (`UuidCreate`) vs v1-like (`UuidCreateSequential`) callers.

---

## `sources/gaming/wine/dlls/rpcrt4/thunks.c`

**Purpose**
Implements architecture-specific assembly thunks for RPC “stubless” COM proxy calls and proxy forwarding, plus generic server-call trampolines.

**Important symbols/configuration**
- `ALL_THUNK_ENTRIES` generates method thunks for indices `3..1023` (IUnknown slots skipped).
- `call_stubless_func`:
  - Per-arch argument capture/shim.
  - Resolves procedure format metadata and dispatches to `NdrpClientCall2`/`ndr_stubless_client_call`.
- `ObjectStublessClientN` thunks and `stubless_thunks` symbol:
  - Dense auto-generated entrypoint set for vtable method dispatch.
- `NdrProxyForwardingFunctionN` thunks and `vtbl_thunks`:
  - Replace incoming `This` with delegated server object then jump through target vtable slot.
- `delegating_vtbl`:
  - IUnknown methods are minimal placeholders (`QI` always returns same object; refcount returns `1`).
  - Method table filled with forwarding thunk pointers.
- `args_stack_to_regs` (ARM/AArch64):
  - Reconstructs register/stack args from NDR format metadata.
- `call_server_func`:
  - Cross-arch ABI bridge to call function pointers with reconstructed argument layout.

**Dependencies**
- Heavy coupling to NDR/proxy internals: `rpcproxy.h`, `cpsf.h`, `ndrtypes.h`, `ndr_stubless.h`.
- Uses Wine asm macro layer (`wine/asm.h`) and exact platform ABI details.

**Integration role**
- Core low-level dispatch glue enabling MIDL stubless proxies and delegating stubs to invoke the right method body across architectures.
- Critical for COM/RPC interface calls where generated per-method C stubs are absent.

**Risks**
- Highly brittle ABI-sensitive assembly: small calling-convention mistakes can cause silent corruption/crashes.
- Fixed thunk range (up to 1023) is a hard ceiling.
- Delegating `QueryInterface`/refcount behavior is intentionally minimal and may not reflect full COM semantics.
- Forwarding assumes valid object/vtable layout; bad `This` leads to immediate control-flow faults.

**Study notes**
- Pair this file with consumers of `stubless_thunks`/`delegating_vtbl` to understand object layout contracts.
- For arch bugs, inspect prologue/argument marshalling differences first (x86/x64/arm/aarch64 paths diverge substantially).
- Method index convention starts at 3 due to COM IUnknown slots; keep that in mind when mapping interface method numbers.

