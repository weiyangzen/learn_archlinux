# Research: sources/gaming/wine/dlls/ole2nls.dll16/ole2nls.dll16.spec

Source group: `group-019284-4a958be14858`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/ole2nls.dll16/Makefile.in`

- **Purpose**: Build definition for Wine’s 16-bit `ole2nls` compatibility DLL (`ole2nls.dll16`), which exposes Win16-era OLE/NLS entry points.
- **Important configuration**:
  - `MODULE = ole2nls.dll16` sets target module identity.
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,ole32.dll` forces 16-bit build mode and associates it with `ole32.dll` as main module context.
  - Version metadata:
    - `VER_FILEDESCRIPTION_STR = "Wine OLE dll"`
    - `VER_PRODUCTVERSION = 2,10,3050,1`
  - `SOURCES = ole2nls.c` indicates a single-source thin wrapper implementation.
- **Dependencies**: Wine build system conventions (`MODULE`, `EXTRADLLFLAGS`, `SOURCES`) and the 16-bit toolchain/linker behavior implied by `-m16`.
- **Integration role**: Packaging/registration layer that connects source and spec-defined exports into a loadable 16-bit DLL artifact.
- **Risks**:
  - Tight coupling to legacy 16-bit build machinery; misconfiguring `-m16` or main-module mapping can break runtime binding.
  - Sparse metadata may be historical and not strongly validated against modern module versioning expectations.
- **Study notes**:
  - Cross-check `EXTRADLLFLAGS` semantics in nearby Wine 16-bit DLLs for consistency.
  - Confirm how `--main-module,ole32.dll` affects loader behavior for these thunked APIs.

---

### FILE: `sources/gaming/wine/dlls/ole2nls.dll16/ole2nls.c`

- **Purpose**: Implements Win16-exported OLE2NLS APIs primarily as pass-through wrappers to Win32 NLS/user locale functions.
- **Important symbols**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(ole)` for debug logging channel selection.
  - `static LPVOID lpNLSInfo` stores one registered pointer for `RegisterNLSInfoChanged16`.
  - Wrapper exports:
    - `GetLocaleInfo16 -> GetLocaleInfoA`
    - `GetStringType16 -> GetStringTypeExA`
    - `GetUserDefaultLCID16 -> GetUserDefaultLCID`
    - `GetSystemDefaultLCID16 -> GetSystemDefaultLCID`
    - `GetUserDefaultLangID16 -> GetUserDefaultLangID`
    - `GetSystemDefaultLangID16 -> GetSystemDefaultLangID`
    - `LCMapString16 -> LCMapStringA`
    - `CompareString16 -> CompareStringA`
    - `RegisterNLSInfoChanged16` custom stateful stub-like behavior.
- **Dependencies**:
  - Win32 headers/APIs: `windef.h`, `winbase.h`, `winnls.h`, `winuser.h`.
  - Wine 16-bit interop types/macros: `wine/winbase16.h`.
  - Debug infra: `wine/debug.h`.
- **Integration role**: Thunk/compatibility bridge allowing 16-bit callers to use locale/string services provided by Wine’s Win32 implementation.
- **Risks**:
  - **Type-width/sign issues**: Win16-style `INT16` lengths are passed into Win32 APIs expecting `int`; edge cases for large/negative lengths rely on caller discipline.
  - **Behavioral mismatch**: `RegisterNLSInfoChanged16` logs `FIXME` and stores pointer state but “doesn’t effect anything”; can mislead software expecting actual notification behavior.
  - **Global state**: `lpNLSInfo` is process-global and unsynchronized; potential race/ordering problems under concurrent calls.
- **Study notes**:
  - Validate expected Win16 semantics for length and return ranges against native behavior docs/tests.
  - Look for conformance tests around export #9 (`RegisterNLSInfoChanged`) to assess whether this minimal behavior is intentional compatibility.

---

### FILE: `sources/gaming/wine/dlls/ole2nls.dll16/ole2nls.dll16.spec`

- **Purpose**: Defines ordinal-based 16-bit export table and calling conventions for `ole2nls.dll16`.
- **Important symbols/configuration**:
  - Ordinals `1..9` mapped to implemented functions in `ole2nls.c`.
  - Uses `pascal` convention with 16-bit return annotations (`-ret16`) where appropriate.
  - Signature declarations encode Win16 ABI-level argument widths (`word`, `long`, `ptr`, `str`).
  - Stubbed exports:
    - `10 WEP`
    - `11 LIBMAIN`
    - `12 NOTIFYWINDOWPROC`
- **Dependencies**:
  - Wine spec-file parser/tooling and ABI glue generation.
  - Exact name/ordinal matching with callers expecting historical OLE2NLS export layout.
- **Integration role**: ABI contract surface; ensures binary compatibility by fixed ordinals and Win16 calling convention declarations.
- **Risks**:
  - Any ordinal/signature drift can break legacy binaries even if C symbols still compile.
  - Stubbed lifecycle-related exports may be acceptable for many apps but can fail software relying on side effects.
  - `GetLocaleInfoA` comment in C about last parameter type ambiguity (`WORD`?) suggests possible ABI uncertainty worth validating.
- **Study notes**:
  - Compare this spec with native/other Wine historical versions to confirm argument typing and `-ret16` usage.
  - Prioritize ordinal-accurate test coverage over name-based linkage checks.

