# Research: sources/gaming/wine/dlls/rpcrt4/tests/explicit_handle.idl

Source group: `group-019388-dfb739b0d6ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/rpcrt4/tests/Makefile.in`
- **Purpose:** Build recipe for the `rpcrt4` test DLL; wires C tests plus MIDL-generated proxy/stub artifacts.
- **Important config:** `TESTDLL = rpcrt4.dll`, `IMPORTS = oleaut32 ole32 rpcrt4 secur32 advapi32`, `EXTRADEFS = -DPROXY_DELEGATION`.
- **IDL generation knobs:** Global `EXTRAIDLFLAGS = --prefix-server=s_`; per-IDL overrides (`server_EXTRAIDLFLAGS = -Os --prefix-client=mixed_`, `server_interp_EXTRAIDLFLAGS = -Oicf --prefix-client=interp_`) indicate multiple marshaling/interpreter codegen modes are intentionally tested.
- **Sources role:** Mixes hand-written tests (`cstub.c`, `ndr_marshall.c`, etc.) with IDL inputs (`cstub.idl`, `explicit_handle.idl`, `server*.idl`) for generated RPC glue validation.
- **Dependencies:** COM + RPC runtime DLLs and security/registry-related Windows APIs via imported libs.
- **Risks:** Build/test behavior is sensitive to MIDL flags and generated symbol prefixes; changing one IDL flag can silently invalidate expectations in C tests.
- **Study notes:** Trace each IDL file to its generated C artifacts and confirm which tests consume each generated proxy/stub symbol.

## FILE: `sources/gaming/wine/dlls/rpcrt4/tests/cstub.c`
- **Purpose:** End-to-end unit tests for COM proxy/stub factory and `CStdStubBuffer` behavior in `rpcrt4` (creation, delegation, connect/disconnect, invoke, refcount, registration, cross-process delegation).
- **Important symbols/config:**  
  `PSFactoryBuffer`, custom `Object_StubDesc` alloc/free hooks, synthetic IIDs/CLSID (`IID_if1..if4`, `CLSID_psfact`), manual `CInterfaceProxyVtbl`/`CInterfaceStubVtbl` tables, `ExtendedProxyFileInfo` (`my_proxy_file_info`), and `proxy_file_list`.
- **Core test coverage:**  
  `test_NdrDllGetClassObject`, `test_NdrStubForwardingFunction`, `test_CreateProxy`, `test_CreateStub`, `test_Connect`, `test_Disconnect`, `test_Release`, `test_delegating_Invoke`, `test_NdrDllRegisterProxy`, `test_delegated_methods`, `test_ChannelBufferRefCount`.
- **Integration role:** Validates that rpcrt4 correctly patches vtables for delegating vs non-delegating stubs/proxies, honors COM lifetime rules, supports proxy registration/unregistration, and handles local-server delegated calls.
- **Dependencies:** Heavy COM/RPC surface (`ole2`, `rpcproxy`, class object registration APIs, `CoRegisterPSClsid`, process creation/sync APIs, `IRpc*` interfaces).
- **Risks:**  
  OS-version-specific behavior is explicitly encoded (`check_address`, `todo_wine`, comments for Win7/8/10); tests rely on brittle layout assumptions (`(void**)pstub-1/-2`) and exported symbol addresses.  
  Potential fragility if internal `rpcrt4` implementation or COM loader behavior changes.
- **Study notes:** Start at `test_NdrDllGetClassObject()` to understand table patching rules, then `test_Connect()/test_Release()` for lifetime semantics, then `test_delegated_methods()` for real multi-process proxy/stub path.

## FILE: `sources/gaming/wine/dlls/rpcrt4/tests/cstub.idl`
- **Purpose:** IDL fixture to generate COM proxy/stub code used by `cstub.c` delegated-method tests.
- **Important symbols/config:** `#pragma makedep proxy`; `ITest1 : IPersist` with `square(int)` method; coclass `test_ps` exposing `IPSFactoryBuffer`; stable UUIDs for both interface and coclass.
- **Dependencies:** Imports `oleidl.idl` for COM base contracts.
- **Integration role:** Provides generated `aProxyFileList`, `gPFactory`, and related CLSID/IID metadata consumed by local server/client class-object tests in `cstub.c`.
- **Risks:** UUID/signature drift breaks runtime registration (`CoRegisterPSClsid`) and `CoCreateInstance` wiring.
- **Study notes:** Match `CLSID_test_ps` / `IID_ITest1` usage in `cstub.c` against this IDL’s generated artifacts.

## FILE: `sources/gaming/wine/dlls/rpcrt4/tests/explicit_handle.idl`
- **Purpose:** RPC IDL fixture for explicit binding-handle semantics.
- **Important symbols/config:** Interface attribute `explicit_handle`; methods include handle argument in varying positions (`add`, `getNum`, `Shutdown`) to validate parameter handling.
- **Dependencies:** `#pragma makedep client` and `#pragma makedep server` forces both sides of generated code.
- **Integration role:** Supports test coverage for explicit `handle_t` marshaling and dispatch behavior in rpcrt4 test suite.
- **Risks:** Handle-position assumptions can regress if generated stubs/client thunks change argument ordering or binding resolution rules.
- **Study notes:** Compare generated client/server stubs to confirm how `hBinding` is threaded for each method signature variant.

## FILE: `sources/gaming/wine/dlls/rpcrt4/tests/generated.c`
- **Purpose:** Auto-generated ABI conformance test for RPC/NDR type packing, alignment, offsets, and signedness.
- **Important symbols/config:** Macro test framework (`TEST_TYPE_SIZE`, `TEST_FIELD_OFFSET`, etc.); split `_WIN64` vs non-`_WIN64` expected layouts; exhaustive `test_pack_*` functions and single `test_pack()` dispatcher.
- **Dependencies:** RPC/NDR headers (`rpc.h`, `rpcndr.h`, `rpcproxy.h`) and compiler alignment behavior.
- **Integration role:** Guards binary compatibility of public RPC structures across architectures/compilers; catches silent layout drift that would break marshaling/interoperability.
- **Risks:** Generated expectations can become stale relative to SDK/header evolution; compile-time assertions may fail on nonstandard compilers/packing modes.
- **Study notes:** Treat as authoritative snapshot from `tools/winapi/tests.dat`; when failures occur, diff header definitions first, not this file.

## FILE: `sources/gaming/wine/dlls/rpcrt4/tests/ndr_marshall.c`
- **Purpose:** Broad behavioral test suite for low-level NDR marshal/unmarshal routines, memory ownership, pointer models, struct/array/string handling, and RPC buffer/correlation helpers.
- **Important symbols/config:**  
  Custom `Object_StubDesc` alloc/free hooks; runtime pointer-style probe (`determine_pointer_marshalling_style`, pointer IDs vs raw pointer values); many hand-authored format strings (`FC_*`) used to drive specific NDR paths.
- **Core test coverage:**  
  Primitive marshalling (`test_ndr_simple_type`, `test_simple_types`), complex pointers/structs (`test_nontrivial_pointer_types`, `test_simple_struct`, `test_struct_align`), interface pointers (`test_iface_ptr`), full-pointer xlat tables, client/server stub init, allocator bookkeeping (`NdrAllocate`), conformant/nonconformant arrays/strings, complex conformant structures/arrays, RPC transport buffer lifecycle (`NdrGetBuffer/NdrFreeBuffer`), status mapping, user marshal info, MES handle APIs, correlation init, pointer validation edge cases.
- **Integration role:** Acts as behavioral contract for rpcrt4’s NDR engine across client/server modes and historical Windows quirks (`todo_wine`, `broken(...)` expectations).
- **Dependencies:** COM init, RPC runtime server/client APIs, midl engine types (`midles.h`, `ndrtypes.h`), and detailed `MIDL_STUB_MESSAGE` internals.
- **Risks:**  
  High brittleness due to undocumented/legacy behavior checks and OS-specific exceptions; many tests intentionally encode quirks.  
  Memory/refcount correctness is central; small allocator or flag-handling changes can cause cascading failures.
- **Study notes:** Focus first on shared harness helpers (`test_pointer_marshal`, `test_simple_struct_marshal`, `test_common_stub_data`) since most individual tests specialize those invariants.

