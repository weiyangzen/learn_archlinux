# Research: sources/gaming/wine/dlls/w32sys.dll16/w32sys.dll16.spec

Source group: `group-019608-5f7bed569126`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/w32sys.dll16/Makefile.in`
**Purpose**
Build recipe for the 16-bit `w32sys` helper DLL used by Wine’s Win32s support layer.

**Important symbols/configuration**
- `MODULE = w32sys.dll16`: identifies the output 16-bit module.
- `EXTRADLLFLAGS = -m16 -Wb,--main-module,w32skrnl.dll`:
  - `-m16` forces 16-bit code generation.
  - `--main-module,w32skrnl.dll` ties this helper DLL to `w32skrnl.dll` as its main module context.
- `SOURCES = w32sys.c`: single-source implementation.

**Dependencies**
- Wine build system handling 16-bit DLL targets and Winebuild flags.
- Runtime linkage expectations around `w32skrnl.dll`.

**Integration role**
Defines how this compatibility DLL is built so exports declared in the `.spec` are materialized from `w32sys.c`.

**Risks**
- Tight coupling to 16-bit toolchain and Win32s-era ABI; easy to break with modern build changes.
- Main-module binding may fail if `w32skrnl.dll` assumptions change.

**Study notes**
- To understand behavior fully, pair with `w32sys.dll16.spec` (export surface) and `w32skrnl.dll` usage sites.

---

## `sources/gaming/wine/dlls/w32sys.dll16/w32sys.c`
**Purpose**
Implements a minimal Win32s helper API surface for a 16-bit DLL, mostly compatibility stubs plus basic PE-format detection.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(dll)`: logs under `dll` debug channel.
- `WIN32SINFO` struct (`bMajor`, `bMinor`, `wBuildNumber`, `fDebug`).
- Implemented exports:
  - `GetWin32sInfo16`: returns Win32s version-like data (`1.3`, build `0`, non-debug).
  - `GetW32SysVersion16`: returns `0x100`.
  - `GetPEResourceTable16`: currently returns `0` (placeholder behavior).
  - `LoadPeResource16`: `FIXME` stub, returns `0`.
  - `IsPeFormat16`: checks DOS header + NT signature to detect PE files.

**Dependencies**
- Win32/Wine headers: `windef.h`, `winbase.h`, `wine/windef16.h`, `wine/winbase16.h`, `wine/debug.h`.
- File APIs: `OpenFile`, `_llseek`, `_lread`, `_lclose`, `DosFileHandleToWin32Handle`.
- PE constants/types: `IMAGE_DOS_HEADER`, `IMAGE_DOS_SIGNATURE`, `IMAGE_NT_SIGNATURE`.

**Integration role**
Provides callable implementations for ordinals defined in the spec file; practical functionality is concentrated in `IsPeFormat16`, while other functions mostly satisfy legacy API presence.

**Risks**
- No null check for `lpInfo` in `GetWin32sInfo16`.
- `GetPEResourceTable16` and `LoadPeResource16` are non-functional stubs; callers may silently get unusable success-like values (`0`).
- `IsPeFormat16` assumes seek/read operations succeed; failure collapses to `FALSE` without diagnostic detail.
- Version values are hardcoded and may only emulate a narrow expected Win32s behavior.

**Study notes**
- `IsPeFormat16` is the only meaningful logic path; useful anchor for understanding real compatibility behavior.
- Investigate whether any app relies on unimplemented ordinals (`EXECPE`, `LOADPERESOURCE`, etc.) for missing-feature impact.

---

## `sources/gaming/wine/dlls/w32sys.dll16/w32sys.dll16.spec`
**Purpose**
Defines 16-bit export table/ordinals and calling conventions for `w32sys.dll16`.

**Important symbols/configuration**
- Ordinal-based exports, including:
  - `2`: `IsPeFormat` -> `IsPeFormat16` (`pascal -ret16`).
  - `5`: `GetW32SysVersion` -> `GetW32SysVersion16`.
  - `7`: `GetPEResourceTable` -> `GetPEResourceTable16` (`pascal -ret16`).
  - `11`: `LoadPeResource` -> `LoadPeResource16`.
  - `12`: `GetWin32sInfo` -> `GetWin32sInfo16` (`pascal -ret16`).
- Multiple entries are declared `stub` (`EXECPE`, `GETPEEXEINFO`, `EXECPEEX`, `ITSME`, `W32SERROR`, etc.).
- `#1 WEP` present as ordinal 1 entry.

**Dependencies**
- Must match implemented symbols in `w32sys.c`.
- ABI-sensitive: 16-bit `pascal` conventions and return-width annotations.

**Integration role**
Acts as the authoritative ABI contract for legacy callers expecting Win32s `W32SYS` ordinals.

**Risks**
- ABI break risk if ordinals/signatures drift from historical expectations.
- Stub-heavy surface means broad API presence but limited behavior.
- `WEP`/stub handling depends on Wine’s 16-bit loader/runtime conventions.

**Study notes**
- Best read side-by-side with `w32sys.c` to map implemented vs stubbed functionality and identify real compatibility coverage.

