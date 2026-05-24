# Research: sources/gaming/wine/dlls/icmui/Makefile.in

Source group: `group-018891-fd72eb8a923e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/icmui/Makefile.in`

**Purpose**
- Declares build metadata for Wine’s `icmui` DLL module.

**Important symbols/configuration**
- `MODULE = icmui.dll`: target DLL name.
- `IMPORTLIB = icmui`: import library name.
- `SOURCES = icmui.c`: only one translation unit is compiled into this module.

**Dependencies**
- Implicit dependency on Wine build system conventions for `Makefile.in`.
- No extra source files or explicit external libs listed here.

**Integration role**
- Registers `icmui` as a standalone Wine DLL with a generated import library, enabling other Wine/Windows components to link against exported APIs.

**Risks**
- Single-source minimal module suggests very limited functionality coverage.
- If spec exports grow but `SOURCES` stays minimal, runtime stubs/failures are likely.

**Study notes**
- Cross-check with `icmui.spec` to ensure export declarations match implemented symbols.
- Track future additions to `SOURCES` as indicator of API coverage expansion.

---

### FILE: `sources/gaming/wine/dlls/icmui/icmui.c`

**Purpose**
- Implements `icmui.dll` runtime code; currently only provides a stub for wide-char color matching setup.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(icmui);`: enables Wine debug logging channel `icmui`.
- `BOOL WINAPI SetupColorMatchingW(COLORMATCHSETUPW *cms)`: exported API implementation.
- Behavior: logs `FIXME("... - stub!")`, sets `LastError` to `ERROR_INVALID_PARAMETER`, returns `FALSE`.

**Dependencies**
- Windows/Wine headers: `windef.h`, `winbase.h`, `wingdi.h`, `winuser.h`, `icm.h`.
- Wine debug infra via `wine/debug.h`.
- Uses Win32 error reporting (`SetLastError`).

**Integration role**
- Provides the callable backend for `SetupColorMatchingW` declared in `.spec`.
- Current behavior is intentionally non-functional placeholder; callers get deterministic failure.

**Risks**
- Functional gap: color matching setup is unimplemented.
- Error semantics may be inaccurate (`ERROR_INVALID_PARAMETER` used regardless of input), potentially breaking apps that branch on expected error codes.
- No validation path or partial success path; all calls fail.

**Study notes**
- Confirm expected Windows behavior for `SetupColorMatchingW` (success conditions, UI behavior, last-error contract).
- If implementing, inspect `COLORMATCHSETUPW` fields and interaction with ICM/GDI subsystems.
- Keep `FIXME` removal tied to real implementation to avoid masking unsupported status.

---

### FILE: `sources/gaming/wine/dlls/icmui/icmui.spec`

**Purpose**
- Defines exported entry points and calling conventions for `icmui.dll`.

**Important symbols/configuration**
- `@ stub SetupColorMatchingA`: ANSI variant exported as unresolved stub (no C implementation here).
- `@ stdcall SetupColorMatchingW(ptr)`: wide-char variant exported with `stdcall`, one pointer argument.

**Dependencies**
- Coupled to implementation file (`icmui.c`) for `SetupColorMatchingW`.
- Coupled to Wine loader/spec processing pipeline for export table generation.

**Integration role**
- Public ABI surface for consumers of `icmui.dll`.
- Signals partial API availability: W entry exists but currently fails; A entry is pure stub.

**Risks**
- API parity issue: `A`/`W` pair incomplete and inconsistent in implementation depth.
- Applications calling `SetupColorMatchingA` may fail earlier/differently than `W` callers.

**Study notes**
- Verify whether `SetupColorMatchingA` should thunk to `W` once implemented.
- Keep spec and C symbols synchronized to avoid missing-export or unresolved-entry regressions.

