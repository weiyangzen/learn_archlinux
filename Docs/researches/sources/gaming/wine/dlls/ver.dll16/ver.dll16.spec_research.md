# Research: sources/gaming/wine/dlls/ver.dll16/ver.dll16.spec

Source group: `group-019592-1325b610eea7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/ver.dll16/Makefile.in`
- **Purpose**: Build definition for Wine’s 16-bit `ver.dll16` shim module.
- **Important configuration**
  - `MODULE = ver.dll16`: names the produced 16-bit DLL.
  - `IMPORTS = version lz32`: links against 32-bit version APIs and LZ compressed-file APIs.
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,version.dll`: forces 16-bit build mode and binds this DLL as a companion/thunk-style module to main `version.dll`.
  - `SOURCES = version.c`: single implementation unit.
- **Dependencies**: Wine build system (`Makefile.in` conventions), `version` and `lz32` runtime imports.
- **Integration role**: Minimal wrapper module enabling legacy Win16 version/resource entry points while delegating substantial behavior to shared Wine infrastructure and 32-bit APIs.
- **Risks**
  - Tight coupling to main module name (`version.dll`) via linker flag; rename/refactor risk.
  - Single-source module means all behavior/regressions concentrate in `version.c`.
- **Study notes**
  - Verify how `--main-module` is used in other Wine 16-bit bridge DLLs for consistency.
  - Confirm whether `IMPORTS` are only transitively needed by `version.c` or also for generated thunks.

### FILE: `sources/gaming/wine/dlls/ver.dll16/ver.dll16.spec`
- **Purpose**: Export table/spec for Win16 `VER.DLL` ABI.
- **Important symbols**
  - Exported Pascal-callable entries:  
    `GetFileResourceSize16` (ord 2), `GetFileResource16` (3), `GetFileVersionInfoSize16` (6), `GetFileVersionInfo16` (7), `VerFindFile16` (8), `VerInstallFile16` (9), `VerLanguageName16` (10), `VerQueryValue16` (11).
  - `#1 DLLENTRYPOINT`: DLL entrypoint declaration.
  - `20 stub GETFILEVERSIONINFORAW`: declared but unimplemented stub.
  - Commented thunk-data ordinals (`21`, `22`) indicate historical/compatibility artifacts.
- **Dependencies**: Function names must match implementations in `version.c`; calling convention is explicitly `pascal` for 16-bit compatibility.
- **Integration role**: ABI contract layer between legacy applications and Wine internals; ordinal mapping is critical for old binaries.
- **Risks**
  - Ordinal or signature mismatch would break binary compatibility.
  - Stubbed export may cause app-specific failures if invoked.
- **Study notes**
  - Cross-check ordinals against native Win16 `VER.DLL` behavior expectations.
  - Audit whether any consumers require `GETFILEVERSIONINFORAW` beyond stub presence.

### FILE: `sources/gaming/wine/dlls/ver.dll16/version.c`
- **Purpose**: Implements Win16 version/resource APIs, including direct resource extraction from NE/PE files and wrappers over modern `A`-variant version APIs.
- **Important symbols and behavior**
  - Resource directory helpers (copied from PE loader logic): `find_entry_by_id`, `find_entry_default`, `find_entry_by_name`.
  - File format detection: `read_xx_header` distinguishes DOS+NE vs DOS+PE using `e_lfanew` and signatures.
  - Resource location engines:
    - `find_ne_resource`: parses NE resource table (`NE_TYPEINFO`, `NE_NAMEINFO`), supports named/numeric type and id.
    - `find_pe_resource`: parses PE headers/sections and traverses resource tree to data entry.
    - `find_resource`: dispatches NE/PE path.
  - Win16 exports:
    - Direct file/resource APIs: `GetFileResourceSize16`, `GetFileResource16`.
    - Version helpers: `GetFileVersionInfoSize16`, `GetFileVersionInfo16` (map to `RT_VERSION` + `VS_VERSION_INFO`).
    - Wrapper/thunk APIs: `VerFindFile16`, `VerInstallFile16`, `VerLanguageName16`, `VerQueryValue16`.
  - 16-bit memory model handling: `VerQueryValue16` uses `MapSL`, `SEGPTR`, selector:offset arithmetic, and checks 64K segment overflow.
- **Dependencies**
  - Win32/Wine headers: `winver.h`, `lzexpand.h`, `wine/winbase16.h`, `winternl.h`, etc.
  - Runtime APIs: `LZOpenFileA/LZRead/LZSeek/LZClose`, `HeapAlloc/HeapFree`, `MultiByteToWideChar`, `Ver*A` functions.
  - PE/NE structures from platform headers.
- **Integration role**
  - Compatibility bridge for Win16 callers needing version/resource queries on executable files, including compressed file handling through LZ APIs.
  - Delegates higher-level version operations to existing ANSI APIs while adapting 16-bit parameter and pointer semantics.
- **Risks**
  - **Bounds/validation sensitivity**: parsing binary headers and sections relies on on-disk structure correctness; malformed files could stress edge handling.
  - **Assumptions on resource ordering**: binary search assumes sorted resource entries.
  - **Pointer arithmetic hazards**: `SEGPTR` offset computation in `VerQueryValue16` can fail for buffers beyond segment range; function already guards and fails in that case.
  - **Legacy encoding/case matching**: named resource matching uses ACP conversion and case-insensitive compare; behavior depends on code page.
- **Study notes**
  - Compare helper logic with current `loader/pe_resource.c` to detect divergence/bug fixes not mirrored here.
  - Add targeted tests for malformed NE/PE resource tables and large-offset `VerQueryValue16` cases.
  - Verify how compressed input paths behave through `LZ*` APIs across different file types.

