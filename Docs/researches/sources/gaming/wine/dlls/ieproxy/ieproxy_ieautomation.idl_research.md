# Research: sources/gaming/wine/dlls/ieproxy/ieproxy_ieautomation.idl

Source group: `group-018900-7cebc660f4af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ieproxy/Makefile.in`
- **Purpose**: Defines build metadata for `ieproxy.dll`, a COM proxy/stub DLL in Wine for IE-related automation/history interfaces.
- **Important symbols/config**:
  - `MODULE = ieproxy.dll`
  - `IMPORTS = uuid ole32 rpcrt4` (COM/RPC runtime dependencies)
  - `SOURCES` includes two IDL wrappers:
    - `ieproxy_ieautomation.idl`
    - `ieproxy_perhist.idl`
  - `dlldata_EXTRADEFS`:
    - `WINE_REGISTER_DLL` (enable self-registration plumbing)
    - `PROXY_DELEGATION` (proxy delegation mode)
    - `PROXY_CLSID=CLSID_PSFactoryBuffer` (factory CLSID macro binding)
- **Dependencies**: Relies on Wine IDL/proxy codegen pipeline and imported COM/RPC DLLs.
- **Integration role**: Central glue that turns wrapper IDLs into one proxy DLL exposing standard COM entry points for marshalling IE interface calls.
- **Risks**: Build-time macro coupling is tight; wrong `PROXY_CLSID` or missing imports breaks registration/marshalling.
- **Study notes**: Trace generated `dlldata.c`/proxy code to confirm how both IDLs are merged and how one factory CLSID is applied.

---

### `sources/gaming/wine/dlls/ieproxy/ieproxy.spec`
- **Purpose**: Exposes the DLL exports used by COM and Wine loader for proxy/stub lifecycle.
- **Important symbols/config**:
  - `GetProxyDllInfo(ptr ptr)` (private helper export)
  - `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` (all `-private`)
- **Dependencies**: COM runtime (`ole32`) expects these canonical entry points for class factory and registration flows.
- **Integration role**: Runtime contract between generated proxy DLL and COM activation/registration mechanisms.
- **Risks**: Signature/order mismatches against generated code or COM expectations can cause registration failure or class factory lookup issues.
- **Study notes**: Compare with generated/stub implementation to ensure every export resolves and matches calling conventions.

---

### `sources/gaming/wine/dlls/ieproxy/ieproxy_ieautomation.idl`
- **Purpose**: Wrapper IDL that pulls in `ieautomation.idl` and requests proxy/register generation for this module.
- **Important symbols/config**:
  - `#pragma makedep ident`, `proxy`, `register` (Wine build directives)
  - `#include "ieautomation.idl"`
  - Declares `coclass PSFactoryBuffer` with UUID `a4a1a128-768f-41e0-bf75-e4fddd701cba`, `threading(both)`, interface `IPSFactoryBuffer`
- **Dependencies**: Depends on upstream `ieautomation.idl` interface definitions and Wine’s MIDL-like toolchain.
- **Integration role**: Contributes IE Automation interface marshalling metadata/code into `ieproxy.dll`.
- **Risks**: Wrapper is thin; any upstream interface drift in `ieautomation.idl` directly affects generated proxy ABI/registration.
- **Study notes**: Verify which interfaces from `ieautomation.idl` are actually emitted in proxy tables and registration script output.

---

### `sources/gaming/wine/dlls/ieproxy/ieproxy_perhist.idl`
- **Purpose**: Wrapper IDL for `perhist.idl`, enabling proxy/register generation for persistent-history related interfaces.
- **Important symbols/config**:
  - `#pragma makedep proxy`, `register`
  - `#include "perhist.idl"`
  - Same `PSFactoryBuffer` coclass name/UUID and `threading(both)` declaration as the other wrapper
- **Dependencies**: Depends on `perhist.idl` and same Wine IDL build pipeline.
- **Integration role**: Adds per-history COM interface marshalling into the same `ieproxy.dll`.
- **Risks**:
  - Reuse of the same `PSFactoryBuffer` UUID across both wrappers is likely intentional for a unified proxy factory, but is a potential collision point if codegen/registration merging changes.
  - Thin wrapper means upstream `perhist.idl` changes propagate directly.
- **Study notes**: Check generated registration artifacts for duplicate entries/conflicts and confirm single-class-factory behavior across both IDL sources.

