# Research: sources/gaming/wine/dlls/msvcp_win/msvcp_win.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp_win/msvcp_win.spec`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp_win/msvcp_win.spec/chunk-4221760ae4b5-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp_win/msvcp_win.spec/chunk-4221760ae4b5-00002-of-00003_research.md` |
| 3 | 524288-681266 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp_win/msvcp_win.spec/chunk-4221760ae4b5-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4221760ae4b5-00001-of-00003`

## `sources/gaming/wine/dlls/msvcp_win/msvcp_win.spec` (CHUNK `00001/00003`)

### Purpose
This chunk is an export-spec table for Wine’s `msvcp_win` surface, defining a large C++ ABI for MSVC STL/runtime symbols. It mostly forwards exports to `msvcp140`, with selective `stub` placeholders for unimplemented symbols.

### Important Symbols / Configuration
- Export directives use Wine spec syntax:
  - `@ cdecl/thiscall ... symbol(...) msvcp140.symbol` = forwarded export.
  - `@ stub ...` = exported but not implemented.
  - `@ extern ...` = exported data symbols (vtables/globals).
- Heavy arch-specific ABI mapping: `-arch=arm`, `-arch=i386`, `-arch=win64`, plus `win32/win64` entries for some helpers.
- Calling convention split is explicit:
  - `i386` frequently uses `thiscall`.
  - `arm/win64` primarily use `cdecl`-style entries in spec.
- Families covered in this chunk:
  - STL iostream core: `basic_ios`, `basic_istream`, `basic_ostream`, `basic_iostream`, `basic_streambuf` (ctors/dtors/operators).
  - Locale/facets: `ctype`, `codecvt`, `num_get/num_put`, `time_get/time_put`, `_Locinfo`, `_Locimp`, `facet`, `id`.
  - Internal runtime helpers: `_Init*`, `_Tidy*`, `_Lockit*`, `_Getcat*`, `_Fiopen`, `_Throw_*`, `_X*` exception helpers.
  - Concurrency/PPL internals: `_ContextCallback`, task logger methods, chore scheduling helpers.
  - Exported globals/vtables (`??_7...`, `?_Ptr_cout`, `?_Id_cnt`, etc.).

### Dependencies
- Primary dependency is `msvcp140` (forward target for most concrete implementations).
- ABI depends on MSVC-mangled symbol identity and exact per-arch calling convention signatures.
- Runtime behavior also depends on Wine loader/export resolution and C++ data symbol layout compatibility.

### Integration Role
This file is an ABI compatibility bridge: it lets binaries targeting `msvcp_win` resolve a broad MSVC STL/Concurrency symbol set by forwarding to `msvcp140` where possible, while still exposing incomplete symbols as stubs so load/link can proceed.

### Risks
- `stub` exports can defer failures to runtime when code paths are hit.
- Any mismatch in calling convention, return width flags (e.g., `-ret64`), or mangled name will cause hard-to-debug crashes/corruption.
- Data exports (vtables/globals) are high-risk ABI points; wrong forwarding/layout breaks polymorphic behavior.
- Coverage asymmetry is visible (some char-type variants forwarded, others stubbed), which may produce type/locale-specific behavior gaps.

### Study Notes
- Treat this as generated/curated ABI inventory, not logic implementation.
- For behavior debugging, trace a symbol here first:
  1. Is it `forward`, `stub`, or `extern`?
  2. Which arch/calling convention variant is active?
  3. If forwarded, inspect corresponding implementation in `msvcp140`.
- This chunk ends mid-entry (`__ExceptionPtr...`), so completeness analysis must wait for chunks `00002/00003` and `00003/00003`.

### Chunk 2: `chunk-4221760ae4b5-00002-of-00003`

### CHUNK Notes: `sources/gaming/wine/dlls/msvcp_win/msvcp_win.spec` (chunk `00002/00003`)

**Purpose**
- This chunk is an export map for `msvcp_win` that exposes a large C++ STL/iostream/locale ABI surface.
- Most entries are forwarded to `msvcp140` implementations, preserving Microsoft-decorated symbol names and per-arch calling conventions.

**Important symbols / configuration patterns**
- Export directives include:
  - `@ cdecl|thiscall ...` with `-arch=arm|i386|win64|win32`
  - `extern` for exported globals (for example `std::cin/cout/cerr/clog`, locale facet `id` objects)
  - `stub` for unimplemented exports
  - `-ret64` for 64-bit return handling on 32-bit ABIs
- Symbol families heavily represented:
  - Exception pointer helpers: `__ExceptionPtr*`
  - `ios_base` / `basic_ios` state: `clear`, `flags`, `exceptions`, `imbue`, `fill`, `good/fail/eof`
  - Locale/time/number facets: `num_get`, `num_put`, `time_get`, `time_put`, `codecvt`, `ctype`
  - Streambuf internals: `eback/egptr/epptr/gptr/gbump`, `in_avail`, `overflow`, `pbackfail`
  - I/O operations: `get`, `getline`, `ignore`, `flush`, `ipfx/opfx`, `isfx/osfx`
- Many narrow/wide template instantiations appear (`D`, `G`, `_W` mangled forms), with mixed implementation status.

**Dependencies**
- Primary runtime dependency is `msvcp140` (forward target for most real implementations).
- ABI dependency on MSVC C++ name mangling and exact calling convention metadata.
- Relies on standard-library global objects/facet IDs being exported consistently (`extern` lines).

**Integration role**
- Acts as Wine’s compatibility shim layer for Windows binaries expecting `msvcp_win` exports.
- Bridges app-linked symbols to available `msvcp140` behavior while keeping DLL export signatures stable across architectures.

**Risks**
- `stub` exports indicate behavioral gaps; callers may hit runtime failures or partial functionality.
- High risk of subtle ABI breakage if any calling convention/arch flag/signature is wrong.
- Large repetitive surface is maintenance-heavy; symbol drift between VC++ runtime versions is likely.
- Asymmetric coverage across char-type/arch variants can cause hard-to-debug locale/iostream edge failures.

**Study notes**
- Treat this chunk as an ABI contract table, not algorithmic logic.
- For deeper validation, track one symbol family end-to-end (`spec` entry -> `msvcp140` target -> implementation/stub behavior).
- Prioritize auditing `stub` entries in high-use paths (`time_get`, `num_get/num_put`, streambuf virtuals).

### Chunk 3: `chunk-4221760ae4b5-00003-of-00003`

## `sources/gaming/wine/dlls/msvcp_win/msvcp_win.spec` (chunk `00003-of-00003`)

### Purpose
This chunk is an ABI/export map for Wine’s `msvcp_win` forwarding into `msvcp140`, covering the later alphabetic portion (`p*` through `x*` plus many `_` helpers). It defines which C++ runtime symbols are exported, per architecture and calling convention, including decorated C++ names.

### Important symbols and configuration patterns
- Per-arch ABI lines: `-arch=arm`, `-arch=i386`, `-arch=win64`.
- Calling convention/ABI qualifiers: `cdecl`, `thiscall`, `-ret64`, `extern`, `stub`, `-norelay`.
- Heavy iostream surface:
  - `basic_streambuf` ops: `pbackfail`, `pbase`, `pbump`, `pptr`, `sgetc/sgetn/sputc/sputn`, `underflow/uflow`, `seekoff/seekpos`, `setg/setp`, `sync`, etc.
  - `basic_istream/basic_ostream/basic_ios` ops: `peek`, `put`, `putback`, `read/readsome`, `seekg/seekp`, `tellg/tellp`, `tie`, `swap`, `setstate`.
  - `ios_base` state/manipulators: `setf/unsetf`, `precision`, `width`, `rdstate`, `sync_with_stdio`, `xalloc`, `register_callback`, plus `setiosflags/resetiosflags/setw/setprecision/setbase`.
- Locale/ctype/codecvt coverage:
  - `ctype` scans and case/widen (`scan_is`, `scan_not`, `tolower/toupper`, `widen`, `table`, `table_size` extern).
  - `codecvt::unshift` variants for multiple character types.
- Runtime helpers and globals:
  - Exception state (`uncaught_exception`, `uncaught_exceptions`), global wide streams (`wcin/wcout/wcerr/wclog` externs), and numeric constants (`_Inf`, `_Nan`, `_Snan`, etc.).
- Concurrency/filesystem/C-runtime bridge exports:
  - `_Cnd_*`, `_Mtx_*`, `_Thrd_*`, `_Xtime_*`.
  - `_Open_dir/_Read_dir/_Stat/_Lstat/_Rename/_Symlink/...`.
  - String-to-number and collation transforms (`_Stod/_Stoll/...`, `_Strcoll/_Wcscoll`, `__crtCompareString*`, `__crtLCMapString*`).

### Dependencies
- Tight coupling to `msvcp140` symbol set and mangled-name ABI.
- Depends on Wine loader/spec machinery for forwarding/stubs/extern exports.
- Interacts with Windows-like CRT/locale/thread/filesystem shims exposed under `_...` names.

### Integration role
This chunk is the compatibility contract layer: it ensures binaries expecting MSVC STL/CRT exports can link and call into Wine’s implementation with architecture-correct signatures. It bridges high-level C++ standard library behavior (streams, locale, threads, filesystem) into Wine’s runtime.

### Risks
- ABI mismatch risk is high: wrong `thiscall/cdecl`, wrong `-ret64`, or wrong signedness (`H` vs `I`) can break calls silently.
- `stub` entries indicate incomplete behavior (potential runtime failures in code paths that hit those APIs).
- Duplicate template variants (`D`, `G`, `_W`) multiply maintenance surface and drift risk across char/wchar implementations.
- `extern` globals must match data layout/linkage exactly; mismatch can crash early during stream initialization/use.

### Study notes
- Best read strategy: group by subsystem, not by raw symbol order:
  1. Streambuf/iostream methods.
  2. `ios_base` flags/manipulators/state.
  3. Locale/ctype/codecvt.
  4. Thread/condvar/mutex/time helpers.
  5. Filesystem/path and conversion helpers.
- Verify tricky signatures first: all `seek*`, `tell*`, `readsome/sgetn/xsgetn/xsputn`, and callback/thread APIs.
- Track every `stub` as a likely functional gap for app compatibility triage.
