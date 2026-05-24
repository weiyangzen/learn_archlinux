# Research: sources/gaming/wine/dlls/typelib.dll16/typelib.dll16.spec

Source group: `group-019519-6c621745e6cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/typelib.dll16/Makefile.in`

- **Purpose**
  - Build definition for Wine’s 16-bit `typelib` compatibility DLL module.

- **Important symbols/configuration**
  - `MODULE = typelib.dll16`
  - `IMPORTS = oleaut32 advapi32`
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,oleaut32.dll`
  - `SOURCES = typelib.c`

- **Dependencies**
  - `oleaut32`: main 32-bit OLE Automation implementation this 16-bit shim relies on.
  - `advapi32`: registry-related support used by code paths like type library path lookup.

- **Integration role**
  - Produces a 16-bit façade DLL wired to the 32-bit OLE automation stack for legacy app compatibility.

- **Risks**
  - Strong reliance on cross-arch/legacy thunking (`-m16`, main-module linkage) may be fragile.
  - Minimal source surface means missing APIs are likely handled as stubs elsewhere.

- **Study notes**
  - Investigate Wine build system handling of `--main-module` for 16/32-bit dispatch details.
  - Compare with sibling legacy DLLs (`ole2disp` etc.) for compatibility patterns.

---

## FILE: `sources/gaming/wine/dlls/typelib.dll16/typelib.c`

- **Purpose**
  - Implements selected 16-bit TYPELIB exports as backward-compatibility wrappers/stubs for old OLE Automation clients.

- **Important symbols/configuration**
  - `WINE_DEFAULT_DEBUG_CHANNEL(ole)` for logging.
  - `QueryPathOfRegTypeLib16(...)`:
    - Builds registry key under `HKLM\SOFTWARE\Classes\Typelib\{guid}\maj.min\lcid\win16`.
    - Uses `RegQueryValueA` to resolve typelib path.
    - Falls back from sublanguage LCID to primary LCID via recursive call.
    - Allocates result with `HeapAlloc`, maps to 16-bit segmented pointer via `MapLS`.
  - `LoadTypeLib16(...)`:
    - Stub; logs `FIXME`, zeroes output, returns `E_FAIL`.
  - `LHashValOfNameSys16(...)`:
    - Thin pass-through to `LHashValOfNameSysA`.
  - `OaBuildVersion16(...)`:
    - Returns hardcoded OLE Automation build pairs (`MAKELONG`) based on masked `GetVersion()` values.
    - Unknown versions return `0` and log `FIXME`.

- **Dependencies**
  - Win32/Win16 interop and base APIs: `winbase`, `wine/winbase16`, `objbase`, `oleauto`, registry/user/base headers.
  - Runtime APIs: `RegQueryValueA`, `HeapAlloc`, `GetProcessHeap`, `MapLS`, `GetVersion`, `LHashValOfNameSysA`.

- **Integration role**
  - Bridges legacy 16-bit TYPELIB entry points to modern Wine internals where possible.
  - Provides minimal behavior needed for old installers/apps that probe typelib registration or OA version.

- **Risks**
  - `LoadTypeLib16` is non-functional (hard fail), so apps needing actual 16-bit typelib loading may break.
  - `QueryPathOfRegTypeLib16` handles only real GUID pointers (`HIWORD(guid)`); non-standard caller patterns fail.
  - Uses fixed-size buffers with `sprintf`; potential overflow risk if assumptions change.
  - Returned `MapLS` pointer requires correct lifecycle/unmapping by caller; leak/lifetime risk if misused.
  - Version mapping in `OaBuildVersion16` is static and incomplete; unknown OS/version paths return `0`.

- **Study notes**
  - Trace callers of export ordinal 14 and verify expected ownership/freeing for `SEGPTR *path`.
  - Check whether Wine emulates historical registry layout exactly for `win16` typelib keys.
  - Validate if newer Windows version emulation modes still hit `default` case in `OaBuildVersion16`.

---

## FILE: `sources/gaming/wine/dlls/typelib.dll16/typelib.dll16.spec`

- **Purpose**
  - Declares 16-bit DLL export table (ordinals, calling conventions, symbol bindings, and stubs).

- **Important symbols/configuration**
  - Implemented exports:
    - `3 pascal LoadTypeLib(...) -> LoadTypeLib16`
    - `4 pascal LHashValOfNameSys(...) -> LHashValOfNameSys16`
    - `14 pascal QueryPathOfRegTypeLib(...) -> QueryPathOfRegTypeLib16`
    - `15 pascal OaBuildVersion() -> OaBuildVersion16`
  - Stubbed exports:
    - `2 CREATETYPELIB`
    - `10 REGISTERTYPELIB`
    - `11 LOADREGTYPELIB`
  - Exported IID variables:
    - `_IID_ICreateTypeInfo`, `_IID_ICreateTypeLib`, `_IID_ITypeComp`, `_IID_ITypeInfo`, `_IID_ITypeLib`

- **Dependencies**
  - Must stay aligned with implementations in `typelib.c`.
  - IID values expose COM identity constants expected by legacy consumers.

- **Integration role**
  - ABI contract layer for legacy 16-bit callers; ordinal-level compatibility is key.

- **Risks**
  - Stubbed ordinals indicate incomplete API surface; runtime behavior may diverge from native expectations.
  - Any mismatch between `.spec` signatures and C implementations would cause call/stack issues.

- **Study notes**
  - Cross-check ordinals/signatures against historical Microsoft `TYPELIB.DLL` behavior for compatibility coverage.
  - Verify whether stubbed exports are intentionally unreachable in common Wine workloads or represent known gaps.

