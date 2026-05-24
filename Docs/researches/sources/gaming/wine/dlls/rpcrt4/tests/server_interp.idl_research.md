# Research: sources/gaming/wine/dlls/rpcrt4/tests/server_interp.idl

Source group: `group-019389-2538211f0183`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/rpcrt4/tests/rpc.c`

- **Purpose**
  - Broad API-level conformance suite for `rpcrt4`: UUID utilities, string binding parse/compose, error mapping, exception filters, tower encode/decode, auth info, endpoint mapper, server listen lifecycle.
- **Important symbols/config**
  - Static UUID fixtures: `Uuid_Table`, `Uuid_Comparison_Grid`.
  - Minimal server interface fixture: `IFoo___RpcServerInterface`, `IFoo_v0_0_s_ifspec`.
  - Tower golden bytes: `tower_data_tcp_ip1`, `tower_data_tcp_ip2`.
  - Environment gates: `is_firewall_enabled()`, `is_process_elevated()`, firewall mutation via `set_firewall(APP_ADD/APP_REMOVE)`.
  - Compatibility markers: heavy use of `todo_wine`, `broken(...)`, `win_skip(...)`.
- **Dependencies**
  - Win32/RPC headers (`rpc.h`, `rpcdce.h`, `secext.h`) and internal RPC exports (`TowerConstruct`, `TowerExplode`, `I_RpcMapWin32Status`, `I_RpcFree`).
  - COM firewall APIs (`INetFwMgr`, `INetFwPolicy`, `INetFwProfile`, authorized apps collection).
- **Integration role**
  - Acts as low-level behavior contract for Wine `rpcrt4` implementation against Windows quirks, including transport registration and auth query semantics.
- **Risks**
  - Machine-state sensitivity: firewall status, elevation, local protocol support (`ncacn_np`, endpoint mapper behavior).
  - Legacy-version divergence is intentionally tolerated; test expectations are conditional and can hide regressions if overused.
- **Study notes**
  - Good entry point for expected status-code mapping and binding/auth edge cases.
  - Tower tests are valuable for NDR/RPC floor encoding subtleties.

---

## `sources/gaming/wine/dlls/rpcrt4/tests/rpc_async.c`

- **Purpose**
  - Focused tests for async RPC runtime primitives (`RpcAsyncInitializeHandle`, `RpcAsyncGetCallStatus`).
- **Important symbols/config**
  - Validates struct initialization details of `RPC_ASYNC_STATE` (signature, reserved fields, intentionally unset fields).
  - Negative size checks (`sizeof(async) - 1`, oversized buffer) expect `ERROR_INVALID_PARAMETER`.
  - `todo_wine` around `RpcAsyncGetCallStatus` behavior.
- **Dependencies**
  - `rpc.h`, `rpcasync.h`, Wine test macros.
- **Integration role**
  - Guards ABI/initialization contract for async call state handling; catches subtle field-init regressions.
- **Risks**
  - Struct layout assumptions are version-sensitive; strict field expectations may break with ABI differences.
- **Study notes**
  - Small file, high signal for async-state semantics; useful when touching async runtime internals.

---

## `sources/gaming/wine/dlls/rpcrt4/tests/server.c`

- **Purpose**
  - End-to-end RPC server/client integration harness covering generated stubs, marshalling modes, protocol transports, auth, context handles, explicit handles, reconnect/listening lifecycle.
- **Important symbols/config**
  - Transport constants: TCP `PORT "4114"`, NP `PIPE "\\pipe\\wine_rpcrt4_test"`, LRPC GUID endpoints.
  - Massive function-pointer matrix (`SERVER_FUNCTIONS`) toggled by `set_interp_interface()` / `set_mixed_interface()` to test different WIDL-generated server sides.
  - Dynamic API probing: `RpcServerRegisterIfEx`, `RpcBindingSetAuthInfoExA`, `NDRSContextMarshall2/Unmarshall2`.
  - Lifecycle controls: `stop_event`, `stop_wait_event`, `run_client()`, `server()`, `test_server_listening()`, `test_reconnect()`.
  - Custom user marshalers: `puint_t_*`, `us_t_*`, `bstr_t_*`.
- **Dependencies**
  - Generated artifacts from IDL (`server.h`, `server_interp.h`, `explicit_handle.h`) plus COM (`IStream`), security APIs (`GetUserNameExA`), firewall COM APIs.
- **Integration role**
  - Core integration testbed validating wire compatibility and runtime behavior across transports (`ncacn_ip_tcp`, `ncacn_np`, `ncalrpc`) and authentication modes.
- **Risks**
  - Highly environment-dependent (firewall, privileges, protocol availability, old Windows compatibility).
  - Concurrency/process orchestration introduces timing flake risk (`WaitForSingleObject` windows).
  - `todo_wine`/`broken` blocks encode known deltas; changing them requires cross-version validation.
- **Study notes**
  - Best file to understand practical RPC call flow in Wine: register interface -> listen -> bind -> invoke -> stop/wait.
  - Contains many data-shape tests (conformant/varying arrays, unions, full/context pointers) that mirror WIDL codegen stress points.

---

## `sources/gaming/wine/dlls/rpcrt4/tests/server.idl`

- **Purpose**
  - Master RPC interface definition used to generate client/server stubs for the large integration suite.
- **Important symbols/config**
  - Interface identity macros: `IFACE_NAME`, `IFACE_HANDLE`, `ISERVER_UUID` with defaults and override hooks.
  - `implicit_handle(handle_t IFACE_HANDLE)` drives default binding model.
  - Extensive IDL coverage: fixed/conformant/varying arrays, unions (`switch_is`), `[wire_marshal]`, `[context_handle]`, `[range]`, `[ptr]/[unique]/[ref]`, string arrays, interface pointers (`IStream*` union case).
  - `#pragma makedep client/server` indicates dual stub generation.
- **Dependencies**
  - Imports `objidl.idl`; includes shared constants from `server_defines.h`.
- **Integration role**
  - Contract source for generated headers/stubs consumed by `server.c` and related tests.
- **Risks**
  - IDL annotation correctness is critical; incorrect correlation metadata can cause marshal/unmarshal crashes (noted by inline `FIXME` comments).
- **Study notes**
  - Central document for understanding what each server test validates at wire level.

---

## `sources/gaming/wine/dlls/rpcrt4/tests/server_defines.h`

- **Purpose**
  - Shared discriminator/constants header between IDL and C test logic.
- **Important symbols/config**
  - Union/list tags: `SUN_I`, `SUN_F1`, `SUN_F2`, `SUN_PI`, `TL_NULL`, `TL_LIST`, `ENCU_I`, `ENCU_F`.
- **Dependencies**
  - Included by `server.idl` and C side.
- **Integration role**
  - Ensures discriminant values stay aligned across generated marshaling code and hand-written tests.
- **Risks**
  - Any mismatch here silently breaks switch-union semantics.
- **Study notes**
  - Small but essential; treat as ABI constants for this test interface.

---

## `sources/gaming/wine/dlls/rpcrt4/tests/server_interp.idl`

- **Purpose**
  - Thin variant of `server.idl` that reuses the same method/type contract but changes interface identity for interpreter-stub path testing.
- **Important symbols/config**
  - Overrides before inclusion:
    - `IFACE_NAME IInterpServer`
    - `IFACE_HANDLE IInterpServer_IfHandle`
    - `ISERVER_UUID ...0001`
  - Includes `server.idl` to avoid duplicate contract definitions.
- **Dependencies**
  - Directly depends on `server.idl` macro-parameterization design.
- **Integration role**
  - Enables side-by-side testing of mixed/interpreter-generated server implementations in `server.c`.
- **Risks**
  - Macro override pattern is concise but brittle if `server.idl` changes assumption about override points.
- **Study notes**
  - Demonstrates reuse pattern for IDL contract cloning with alternate UUID/handle identities.

