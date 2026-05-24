# Research: sources/gaming/wine/dlls/msvcrt20/msvcrt20.spec

Source group: `group-019185-273ec02198d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrt20/Makefile.in`
- **Purpose:** Declares `msvcrt20.dll` build unit in Wine as a very small compatibility DLL.
- **Important configuration:** `MODULE = msvcrt20.dll`, `IMPORTS = msvcrt`, `SOURCES = msvcrt20.c`.
- **Dependencies:** Hard link-time dependency on Wine’s `msvcrt` implementation; no direct `msvcirt` import listed here (that is handled via spec forwarding).
- **Integration role:** Build glue only; ensures this DLL is produced and linked against core CRT so legacy binaries that request `msvcrt20.dll` can load.
- **Risks:** If `msvcrt` ABI/behavior changes, this thin wrapper DLL inherits behavior changes immediately.
- **Study notes:** Confirms architecture: this DLL is mostly export-forwarding plus a tiny set of behavioral shims.

## `sources/gaming/wine/dlls/msvcrt20/msvcrt20.c`
- **Purpose:** Implements only the few functions that cannot be plain forwards because `msvcrt20` ABI differs from newer CRT signatures.
- **Important symbols:**  
  `MSVCRT20__getmainargs`, `MSVCRT20__wgetmainargs` adapt `new_mode` from value to pointer;  
  `MSVCRT20__matherr` returns `0` unconditionally.
- **Dependencies:** Uses CRT entrypoints `__getmainargs`, `__wgetmainargs` (`process.h`) and `_exception` (`math.h`).
- **Integration role:** Acts as ABI shim between old `msvcrt20` callers and Wine `msvcrt` implementations.
- **Risks:**  
  `_matherr` always returning `0` may differ from app expectations that install/customize math error handling.  
  Argument adapter correctness is critical; wrong pointer/value handling would break startup argument/env initialization.
- **Study notes:** Minimal implementation strongly indicates intentional reliance on forwarding in `.spec` for almost everything else.

## `sources/gaming/wine/dlls/msvcrt20/msvcrt20.spec`
- **Purpose:** Massive export map defining `msvcrt20.dll` public ABI, mostly by forwarding to `msvcrt` (C runtime) and `msvcirt` (legacy iostream/C++ runtime).
- **Important symbols/configuration:**  
  Arch-qualified exports (`-arch=i386/win64/arm`) with calling convention control (`cdecl`, `thiscall`, `stdcall`).  
  Decorated C++ symbols (`??...`) for class methods/vtables/statics in `msvcirt`.  
  Local shim bindings: `__getmainargs -> MSVCRT20__getmainargs`, `__wgetmainargs -> MSVCRT20__wgetmainargs`, `_matherr -> MSVCRT20__matherr`.  
  Explicit stubs on i386 (`??_EIostream_init...`, `??_GIostream_init...`).
- **Dependencies:** Runtime dependency graph is primarily `msvcrt` + `msvcirt`; this file is the contract tying legacy app imports to those providers.
- **Integration role:** Core compatibility surface for old MSVC-era binaries; preserves symbol names, ordinals/ABIs, and per-arch calling semantics.
- **Risks:**  
  Very high ABI fragility: one wrong decorated name/signature/calling convention can crash at runtime.  
  Stubbed symbols may produce partial feature behavior in apps needing those exact operators/init paths.  
  Heavy cross-DLL forwarding increases sensitivity to `msvcrt`/`msvcirt` implementation gaps.
- **Study notes:** Best read by grouping exports into buckets: iostream class methods/vtables (`msvcirt`), general CRT APIs (`msvcrt`), and local shims/stubs; this makes maintenance impact analysis tractable.

