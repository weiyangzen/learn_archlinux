# Research: sources/gaming/wine/dlls/stdole32.tlb/std_ole_v1.idl

Source group: `group-019489-856b611fbb81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/stdole32.tlb/Makefile.in`

### Purpose
Build script fragment for Wine’s `stdole32.tlb` module, defining how the OLE Automation type library artifact is generated from IDL.

### Important symbols / configuration
- `MODULE = stdole32.tlb`
  - Declares this target as a type library module.
- `EXTRAIDLFLAGS = --oldtlb --win32`
  - Forces old-style TLB generation and Win32-oriented type-library output behavior.
- `EXTRADLLFLAGS = -Wb,--data-only`
  - Marks output as data-only (fits `.tlb` packaging rather than executable code export needs).
- `VER_FILEDESCRIPTION_STR = "Wine stdole32"`
  - Version/resource description string.
- `SOURCES = std_ole_v1.idl`
  - Single IDL source driving output.

### Dependencies
- Build-time dependency on Wine IDL/toolchain handling of `--oldtlb`, `--win32`, and `-Wb` options.
- Direct source dependency on `std_ole_v1.idl`.

### Integration role
Acts as the glue between Wine’s build system and the automation type definitions in `std_ole_v1.idl`, producing the `stdole32.tlb` binary metadata consumed by COM/OLE automation components.

### Risks
- Legacy flag choices (`--oldtlb`) may preserve compatibility but can constrain modernization.
- Incorrect toolchain behavior for these flags could produce subtle typelib incompatibilities at runtime.
- Data-only packaging means all functional semantics must be faithfully encoded in IDL metadata.

### Study notes
- Correlate these flags with other Wine `.tlb` modules to understand compatibility policy.
- Verify where `stdole32.tlb` is registered/loaded in Wine runtime paths for COM automation.

---

## FILE: `sources/gaming/wine/dlls/stdole32.tlb/std_ole_v1.idl`

### Purpose
Defines the `stdole` type library (`uuid 00020430-...`, version `1.0`) with core OLE Automation interface/type declarations used for COM dispatch and variant enumeration metadata.

### Important symbols / configuration
- `#pragma makedep regtypelib`
  - Signals dependency/registration handling for typelib generation.
- `library stdole`
  - Top-level typelib scope with `restricted`, `helpstring("OLE Automation")`.
- Fundamental typedefs (placeholder-style for typelib naming):
  - `VARIANT`, `BSTR`, `SCODE`, `HRESULT`
- Core structs:
  - `GUID`
  - `DISPPARAMS` (dispatch call argument packaging)
  - `EXCEPINFO` (automation exception transport)
- Interfaces (ODL, canonical COM/OLE UUIDs):
  - `IUnknown` (`00000000-...`)
    - `QueryInterface`, `AddRef`, `Release`
  - `IDispatch` (`00020400-...`) : `IUnknown`
    - `GetTypeInfoCount`, `GetTypeInfo`, `GetIDsOfNames`, `Invoke`
  - `IEnumVARIANT` (`00020404-...`) : `IUnknown`
    - `Next`, `Skip`, `Reset`, `Clone`

### Dependencies
- Depends on MIDL/ODL-compatible processing in Wine build tooling.
- Relies on canonical COM ABI expectations (method ordering/signatures/UUID identity).
- Implicitly coupled to consumers expecting standard `stdole` typelib identifiers.

### Integration role
Provides shared automation metadata so COM clients/servers in Wine can resolve standard interface/type information consistently (especially `IDispatch` invocation and variant enumeration semantics).

### Risks
- Typedef note explicitly says definitions are compiler-known and not stored in typelib; mismatch between placeholder declarations and consumer assumptions can be confusing during maintenance.
- Any accidental signature/UUID drift would break interop compatibility severely.
- Uses `char **rgszNames` in `GetIDsOfNames`; encoding/ANSI-vs-Unicode expectations may be a compatibility sensitivity point depending on toolchain interpretation.
- `restricted` methods reduce exposure in some automation contexts; incorrect attribute usage can affect generated bindings.

### Study notes
- Compare against Microsoft `stdole`/OLE Automation canonical IDL for strict compatibility validation.
- Inspect generated `stdole32.tlb` with typelib inspection tools to confirm emitted interface layouts and attributes.
- Trace where Wine registers this typelib and how automation clients query `ITypeInfo`/`IDispatch` against it.

