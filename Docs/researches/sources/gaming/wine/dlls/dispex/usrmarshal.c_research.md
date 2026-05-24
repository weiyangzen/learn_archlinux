# Research: sources/gaming/wine/dlls/dispex/usrmarshal.c

Source group: `group-018749-869b8a88bae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dispex/Makefile.in`
- **Purpose**: Build definition for Wine’s `dispex.dll`, specifically the COM proxy/stub side for `IDispatchEx` marshalling.
- **Important symbols/config**:
  - `MODULE = dispex.dll`
  - `IMPORTS = uuid oleaut32 ole32 rpcrt4 advapi32`
  - `SOURCES = disp_ex.idl usrmarshal.c`
  - `dlldata_EXTRADEFS = -DWINE_REGISTER_DLL -DPROXY_DELEGATION`
- **Dependencies**:
  - `rpcrt4` for RPC/proxy-stub plumbing.
  - `ole32`/`oleaut32` for COM + VARIANT/DISPPARAMS handling.
  - `uuid`/`advapi32` for class registration and COM infrastructure linkage.
- **Integration role**: Wires IDL-generated proxy data and custom marshalling logic (`usrmarshal.c`) into a registerable COM DLL.
- **Risks**:
  - Build/runtime breakage if import set diverges from actual generated proxy requirements.
  - Macro defs (`WINE_REGISTER_DLL`, `PROXY_DELEGATION`) imply behavior switches; mismatch with generated code assumptions can cause registration/delegation failures.
- **Study notes**:
  - Cross-check generated `dlldata`/proxy objects from `disp_ex.idl` to confirm these defines are consumed as expected.
  - Verify this module is not a full implementation DLL, but a proxy/stub registration component.

### `sources/gaming/wine/dlls/dispex/disp_ex.idl`
- **Purpose**: IDL entry describing proxy/stub registration surface for `IDispatchEx`.
- **Important symbols/config**:
  - `#pragma makedep proxy` and `#pragma makedep register` trigger proxy and registry-related generation.
  - Includes `dispex.idl` (interface definitions live there).
  - Declares `coclass PSFactoryBuffer` with `IPSFactoryBuffer`.
  - UUID: `10e2414a-ec59-49d2-bc51-5add2c36febc`.
- **Dependencies**:
  - Relies on included `dispex.idl` for interface contract.
  - Uses COM RPC infrastructure (`IPSFactoryBuffer`) to expose class factory for proxy/stub.
- **Integration role**: Connects `IDispatchEx` interface metadata to generated COM proxy/stub factory and registration pipeline.
- **Risks**:
  - UUID/interface mismatch versus consumers breaks activation or marshaling.
  - If `dispex.idl` changes signature without regenerating/revalidating proxy artifacts, runtime marshalling issues can occur.
- **Study notes**:
  - Compare this UUID and threading model with registry output and generated proxy CLSID usage.
  - Confirm it is intentionally limited to proxy factory declaration, not business logic.

### `sources/gaming/wine/dlls/dispex/dispex.spec`
- **Purpose**: Export table for `dispex.dll` (private COM server lifecycle exports).
- **Important symbols/config**:
  - `DllCanUnloadNow`
  - `DllGetClassObject`
  - `DllRegisterServer`
  - `DllUnregisterServer`
  - All marked `-private`.
- **Dependencies**:
  - COM loader expects these entry points for class object retrieval/unload checks and self-registration.
- **Integration role**: Makes the proxy/stub DLL discoverable and registerable by COM infrastructure inside Wine.
- **Risks**:
  - Missing or signature-incompatible exports would prevent COM activation/registration.
  - Private visibility suggests internal Wine usage; external assumptions about public ABI would be unsafe.
- **Study notes**:
  - Validate these exports match generated/implemented functions from proxy build outputs.
  - Check registration scripts/tests for expected invocation of these exact names.

### `sources/gaming/wine/dlls/dispex/usrmarshal.c`
- **Purpose**: Custom proxy/stub marshalling helpers around `IDispatchEx::InvokeEx`, especially for byref argument handling across RPC boundary.
- **Important symbols/config**:
  - Flags: `NULL_RESULT (0x20000)`, `NULL_EXCEPINFO (0x40000)` encode “caller passed NULL” semantics.
  - `IDispatchEx_InvokeEx_Proxy(...)`:
    - Synthesizes local `VARIANT/EXCEPINFO` when caller passed `NULL`.
    - Splits byref args into side arrays (`ref_idx`, `ref_arg`) and copies arg list.
    - Calls `IDispatchEx_RemoteInvokeEx_Proxy(...)`.
  - `IDispatchEx_InvokeEx_Stub(...)`:
    - Reconstructs byref args.
    - Restores `NULL` behavior from flags.
    - Validates `VARTYPE` stability post-call; returns `DISP_E_BADCALLEE` if callee mutates types.
    - Handles deferred exception fill-in (`pfnDeferredFillIn`) on `DISP_E_EXCEPTION`.
- **Dependencies**:
  - COM/OLE types and APIs: `VARIANT`, `EXCEPINFO`, `DISPPARAMS`, `CoTaskMemAlloc/Free`, `VariantInit`.
  - RPC-generated proxy entry `IDispatchEx_RemoteInvokeEx_Proxy`.
  - Wine debug channel `ole`.
- **Integration role**: Bridges `IDispatchEx` invocation semantics to RPC-safe payloads while preserving COM automation invariants and error semantics.
- **Risks**:
  - Manual memory/layout handling (`CoTaskMemAlloc` packed buffers, index mapping) is error-prone.
  - Potential null-deref if callers violate assumptions (e.g., invalid `pdp`/`rgvarg`); this code trusts interface-level contract.
  - `dwFlags & 0xffff` truncation is intentional but worth verifying against full flag contract.
- **Study notes**:
  - This file is the key behavior layer; generated IDL proxy code likely handles transport, while this enforces InvokeEx-specific correctness.
  - Type-stability check for byref args is a strong invariant; investigate any callers relying on type mutation, since they would fail with `DISP_E_BADCALLEE`.

