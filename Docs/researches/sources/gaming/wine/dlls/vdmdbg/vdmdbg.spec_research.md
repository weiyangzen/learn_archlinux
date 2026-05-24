# Research: sources/gaming/wine/dlls/vdmdbg/vdmdbg.spec

Source group: `group-019591-7b642235b5cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/vdmdbg/Makefile.in`

**Purpose**
Defines build metadata for Wine’s `vdmdbg.dll` module (VDM/WOW debugging support shim).

**Important symbols/configuration**
- `MODULE = vdmdbg.dll`: output DLL name.
- `IMPORTLIB = vdmdbg`: generates/imports `vdmdbg` import library.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: loader/build hint to prefer a native Windows DLL when present.
- `SOURCES = vdmdbg.c`: single C implementation unit.

**Dependencies**
- Wine build system (`Makefile.in` conventions, `-Wb` Wine build flags).
- Source file `vdmdbg.c`.

**Integration role**
- Registers this DLL into Wine’s DLL build graph.
- Signals interoperability strategy (`prefer-native`) for compatibility-sensitive legacy APIs.

**Risks**
- `--prefer-native` can mask Wine implementation gaps during testing and create behavior variance depending on host DLL availability.
- Single-source module indicates minimal implementation surface.

**Study notes**
- Pair with `vdmdbg.spec` to understand exported ABI contract vs actual implementation coverage.
- Investigate where `prefer-native` is used elsewhere in Wine for similar compatibility shims.

---

## FILE: `sources/gaming/wine/dlls/vdmdbg/vdmdbg.c`

**Purpose**
Provides current C-side implementation for a small subset of `vdmdbg` exports; currently stubbed.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(vdmdbg)`: enables categorized Wine debug logging.
- Implemented exports:
  - `INT WINAPI VDMEnumTaskWOW(DWORD dwProcessId, TASKENUMPROC fp, LPARAM lparam)`
  - `INT WINAPI VDMEnumProcessWOW(PROCESSENUMPROC fp, LPARAM lparam)`
- Both functions emit `FIXME(... "stub!")` and return `0`.

**Dependencies**
- Windows type/API headers: `windef.h`, `winbase.h`, `vdmdbg.h`.
- Wine diagnostics: `wine/debug.h` (`FIXME` macro and debug channel infra).

**Integration role**
- Satisfies linker/export presence for two `vdmdbg` APIs referenced in `.spec`.
- Runtime behavior is placeholder-only (no enumeration callbacks invoked).

**Risks**
- Functional gap: callers expecting WOW task/process enumeration will get empty/failure-like result.
- Potential app compatibility issues for legacy tooling/debuggers depending on these APIs.
- Debug logs may be noisy for repeated calls, but useful for coverage detection.

**Study notes**
- Check expected Win32 semantics for return value and callback invocation patterns to assess correctness of eventual implementation.
- Locate consumers in Wine/tests to quantify real-world impact of stubs.

---

## FILE: `sources/gaming/wine/dlls/vdmdbg/vdmdbg.spec`

**Purpose**
Declares exported DLL entry points and calling conventions for `vdmdbg.dll`.

**Important symbols/configuration**
- Export table includes mostly `@ stub ...` entries (unimplemented placeholders), e.g. `VDMDetectWOW`, `VDMProcessException`, `VDMTerminateTaskWOW`.
- Two non-stubbed mapped exports:
  - `@ stdcall VDMEnumProcessWOW(ptr long)`
  - `@ stdcall VDMEnumTaskWOW(long ptr long)`
- Uses ordinal-style `@` declarations per Wine spec format.

**Dependencies**
- Must match function signatures implemented in `vdmdbg.c`.
- Consumed by Wine build/link tooling to generate export stubs/thunks.

**Integration role**
- Defines ABI surface expected by applications loading `vdmdbg.dll`.
- Keeps broad API visibility while implementation remains incomplete.

**Risks**
- Large stubbed surface can satisfy load-time linking but fail at runtime behavior.
- Signature mismatch risk if C prototypes drift from `.spec` declarations.
- Legacy 16-bit/WOW debugging scenarios likely under-supported.

**Study notes**
- Cross-verify every non-stub export has a concrete implementation.
- Prioritize stubs by app telemetry/bug reports to guide incremental implementation.

