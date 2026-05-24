# Research: sources/gaming/wine/dlls/msvcr71/msvcr71.spec

Source group: `group-019169-00f8865e6474`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcr71/Makefile.in`

**Purpose**
Build recipe for Wine’s `msvcr71.dll` module (MSVC 7.1 CRT compatibility layer), wiring source files, linkage, and parent-source reuse.

**Important symbols / configuration**
- `MODULE = msvcr71.dll`, `IMPORTLIB = msvcr71`: declares produced DLL and import lib.
- `EXTRADEFS = -D_CRTIMP=`: neutralizes CRT import decoration to match Wine’s internal build model.
- `IMPORTS = $(MUSL_PE_LIBS) ntdll`: hard dependencies for base runtime/NT layer.
- `DELAYIMPORTS = advapi32 user32`: late-bound Win32 APIs (startup/security/UI-adjacent paths).
- `PARENTSRC = ../msvcrt`: shares implementation patterns/code organization with core `msvcrt`.
- `SOURCES`: broad CRT surface (startup, exceptions per-arch, stdio/filesystem, locale, heap, math, threads, wide-char/mbcs, etc.).

**Dependencies**
- Wine build system conventions (`Makefile.in` variables/macros).
- External DLL contracts: `ntdll`, delayed `advapi32`/`user32`.
- Multi-arch exception units (`except_arm*`, `except_i386`, `except_x86_64`).

**Integration role**
Acts as the assembly point mapping many CRT subsystems into one ABI-compatible `msvcr71` binary consumed by Windows apps expecting VC7.1 runtime behavior.

**Risks**
- ABI drift if source list/export spec diverge.
- Arch-specific exception files can regress silently on less-tested targets.
- Delay-imported APIs may fail at runtime if code assumes eager availability.

**Study notes**
- Cross-check this `SOURCES` list against `msvcr71.spec` exports when auditing missing entry points.
- Compare with sibling Wine CRT modules (e.g., other `msvcr*`) to spot version-specific behavior differences.

---

### `sources/gaming/wine/dlls/msvcr71/msvcr71.spec`

**Purpose**
Export specification defining the public ABI of `msvcr71.dll`: symbol names (including mangled C++), calling conventions, architecture gating, forwarders, extern data exports, and stubs.

**Important symbols / configuration**
- C++ runtime exports: constructors/destructors/vtables for `exception`, `bad_cast`, `bad_typeid`, `type_info`, RTTI helpers, throw/frame handlers.
- Memory/new-handler surface: `operator_new/delete`, `_set_new_handler`, `_query_new_mode`, etc.
- CRT globals exported as data aliases (e.g., `__argc`, `__argv`, `_environ`, `_iob`, locale/timezone globals).
- Arch-qualified signatures (`-arch=i386|arm|win64|win32`) encode ABI differences (`thiscall` vs `cdecl`, width variants).
- Many aliases/forwarders to shared implementations (e.g., `_copysign -> copysign`, `putwc -> fputwc`, kernel32 forwards).
- Explicit `stub` entries identify not-yet-implemented exports while preserving load-time compatibility.

**Dependencies**
- Internal Wine `MSVCRT_*` symbols and shared CRT implementations.
- Windows API dependencies via forwarded calls (e.g., `kernel32.GetCurrentThreadId`).
- Strict coupling to compiler ABI/mangling for VC7.1-era C++ binaries.

**Integration role**
Primary ABI contract for app compatibility: loader/linker resolution relies on exact names, calling conventions, and data/function export types. It is the compatibility boundary between Wine internals and third-party binaries.

**Risks**
- High fragility: one wrong calling convention or arch tag can cause crashes/corruption.
- Stubbed functions may defer failures to runtime behavior rather than load-time.
- Duplicate/variant mangled names must remain consistent across architectures.
- Data exports are especially sensitive to layout/initialization assumptions in legacy apps.

**Study notes**
- Treat `.spec` as authoritative ABI map; implementation files must conform to it.
- Prioritize review of: exception handling exports, C++ RTTI symbols, and `__p__*` accessor globals (common compatibility hot spots).
- When debugging app crashes, first verify symbol resolution + convention for the exact target arch entry.

