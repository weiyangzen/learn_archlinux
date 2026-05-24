# Research: sources/gaming/wine/dlls/msvcp80/msvcp80.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp80/msvcp80.spec`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp80/msvcp80.spec/chunk-7107d2e9248c-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp80/msvcp80.spec/chunk-7107d2e9248c-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp80/msvcp80.spec/chunk-7107d2e9248c-00003-of-00004_research.md` |
| 4 | 786432-1029991 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp80/msvcp80.spec/chunk-7107d2e9248c-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7107d2e9248c-00001-of-00004`

## `sources/gaming/wine/dlls/msvcp80/msvcp80.spec` (chunk `00001/00004`)

### Purpose
Defines a large portion of the `msvcp80.dll` export surface for Wine: symbol name, calling convention, architecture gating, and whether each export is implemented or stubbed. This is ABI-contract data, not algorithmic code.

### Important symbols / configuration patterns
- Export directives use Wine `.spec` syntax:
  - `@ cdecl ...`
  - `@ thiscall ...`
  - `@ stub ...`
  - `-arch=win32|win64|i386|arm` qualifiers.
- Strong focus in this chunk:
  - `basic_istream` / `basic_ostream` operator overload exports (`??5` / `??6`) for char/wchar/short variants.
  - `basic_string` ctor/assign/compare/concat helpers (`MSVCP_basic_string_*`).
  - `std::complex` arithmetic/transcendental exports (`complex_*` wrappers).
  - iostream/file/stringstream constructors/destructors across char widths.
  - locale/facet/ctype/codecvt/numpunct/time/num facet constructors/destructors.
- C++ mangled symbols are mapped to readable internal aliases (e.g., `basic_istream_char_read_int`, `complex_double_pow_cd`), which are likely implemented in C source files.

### Dependencies
- Implementation side: matching function bodies must exist in Wine `msvcp80` sources with exact ABI signatures.
- Runtime side: depends on MSVCRT-style types (`_iobuf`, locale internals like `_Locinfo`, locking/runtime init classes).
- ABI side: depends on MSVC name mangling and per-arch calling conventions (`thiscall` on 32-bit C++ methods, `cdecl` patterns on 64-bit exports here).

### Integration role
Acts as the linker/loader-facing contract for Wine’s `msvcp80` shim so Windows binaries built against VC++ 2005 C++ runtime can resolve expected STL/locale/complex/iostream symbols.

### Risks
- High ABI fragility: wrong convention/type width/arch qualifier breaks binary compatibility silently or catastrophically.
- Many `@ stub` exports indicate incomplete runtime behavior; applications may fail at first use of those APIs.
- Large overload matrix across char/wchar/short + 32/64-bit increases drift risk (one variant fixed, others left inconsistent).
- Chunk ends mid-entry, so coverage here is partial and should be validated against later chunks before conclusions on completeness.

### Study notes
- Treat `.spec` as an ABI inventory; verify any suspect export by cross-checking corresponding implementation symbol alias.
- Prioritize non-stub STL/locale exports most used by games (`basic_string`, stream I/O, locale init/teardown).
- When debugging unresolved/incorrect behavior, first confirm:
  1. mangled name exists for target arch,
  2. calling convention matches,
  3. export is not a stub.

### Chunk 2: `chunk-7107d2e9248c-00002-of-00004`

## `sources/gaming/wine/dlls/msvcp80/msvcp80.spec` (chunk `chunk-7107d2e9248c-00002-of-00004`)

- **Purpose:** This chunk is a dense ABI export map for Wine’s `msvcp80` (VC++ 8 STL runtime compatibility), listing decorated C++ symbols and mapping them to Wine-side entrypoints.
- **What dominates this chunk:** Massive coverage of `std::basic_string`, iostream/filebuf/streambuf, locale facets (`ctype`, `codecvt`, `collate`, `numpunct`, `num_get`, `num_put`, `time_get`, `time_put`), allocator helpers, and numeric limits constants/functions.
- **Configuration/signature mechanics:** Each export is architecture-qualified (`-arch=arm/i386/win32/win64`) with calling convention (`cdecl`/`thiscall`) and explicit parameter shapes (`ptr`, `long`, `str`, `wstr`, `int64`), which is critical for binary compatibility.
- **Important symbol patterns:**
  - Constructor/destructor families: `??_F...` (ctors), `??_D...` (vbase dtors), many `*_vtable` and `*_vbtable` externs.
  - STL internals: `_Init`, `_Tidy`, `_Grow`, `_Copy_s`, `_Myptr`, `_Eos`, `_Ipfx`, `_Osfx`, `_Read_s`, `_Sgetn_s`.
  - Locale/facet plumbing: `_Locinfo`, `_Locimp`, `_Addfac`, `_Getcat`, `do_*` virtual overrides.
  - Stream globals and accessors: `cin/cout/cerr/clog`, `_Cin_func/_Cout_func/...`, `_Ptr_*`.
- **Dependency picture (from symbols only):** Tied to msvcrt-style file/locale/memory primitives (`_iobuf`, locale categories), C++ object model metadata (vtable/vbtable layout), and cross-module exception/lock/init infrastructure (`_Lockit`, `_Mutex`, `_Init_cnt`).
- **Integration role:** This is the contract layer that lets Windows binaries resolve exact VC8 STL symbol names against Wine’s implementation across multiple CPU ABIs.
- **Risks observed in this chunk:**
  - Many `@ stub` exports (notably `messages`, `money_*`, parts of `time_get`, `_Mpunct`), so feature-complete locale/money/time behavior is likely incomplete.
  - High ABI fragility: wrong calling convention, constness, `_K/_J` width handling, or mangled-name mismatch would cause hard runtime failures.
  - Vtable/vbtable/virtual base exports increase risk of subtle C++ layout incompatibilities.
  - Dual “wide” families (`G` and `_W`) appear in parallel; incorrect routing between them can break apps expecting one encoding model.
- **Study notes:** Read this chunk as a symbol taxonomy, not logic. For implementation status, correlate each mapped name with its target function body; treat `stub` and commented `# extern` lines as compatibility gaps or deferred coverage.

### Chunk 3: `chunk-7107d2e9248c-00003-of-00004`

### `sources/gaming/wine/dlls/msvcp80/msvcp80.spec` (chunk `3/4`)
- **Purpose**
  - This chunk is an ABI map for MSVCP80 exports, mostly C++ STL/locale/iostream/string symbols, with per-architecture calling-convention bindings.
  - It declares which mangled symbols are implemented, stubbed, or exported as data, and which internal Wine helper each symbol resolves to.

- **Important symbols/configuration**
  - Repeated export form: `@ <cc> -arch=<arch> <mangled>(<abi args>) <impl_name>`.
  - Calling-convention split is explicit: `thiscall` on i386, `cdecl` on win64/arm (matching ABI differences).
  - Heavy coverage of locale facets and stream/string APIs:
    - `num_get_*`, `num_put_*`, `time_get_*`, `time_put_*`, `codecvt_*`, `ctype_*`, `collate_*`, `numpunct_*`.
    - `basic_string` ops: `find*`, `insert*`, `erase*`, `length`, `max_size`, iter variants.
    - `basic_istream`/`basic_ostream`/`basic_streambuf` ops: `get`, `getline`, `flush`, `gptr/gbump/eback/...`.
  - Many entries are `stub` (not implemented), especially around `messages`, `money_get/money_put`, `_Mpunct`, and some `time_get<short>` paths.
  - Data exports via `extern` include locale facet `id` objects and numeric_limits traits (`is_*`, `has_*`, exponent constants).
  - `# extern ...` lines are intentionally disabled exports in this spec slice.

- **Dependencies**
  - Depends on internal implementation functions named in the last column (e.g., `num_get_char_get_uint`, `ctype_wchar_do_toupper`, `MSVCP_basic_string_char_find_off`).
  - Depends on consistent symbol mangling and ABI parity with native `msvcp80.dll`.
  - Tied to Wine loader/spec handling for architecture-specific export resolution.

- **Integration role**
  - Acts as the central export-contract layer between Windows binaries and Wine’s MSVCP80 implementation.
  - Bridges many template-instantiated C++ symbols to a smaller set of shared helper implementations across char/wchar variants.
  - Ensures apps can link/load expected mangled STL symbols even when behavior is partial (`stub`).

- **Risks**
  - High regression risk from signature/calling-convention mismatch (especially i386 `thiscall` vs win64 pointer-sized params and `-ret64` returns).
  - `stub` coverage implies runtime feature gaps; callers may hit unimplemented locale/money/message behaviors.
  - Multiple wide-char encodings (`G` vs `_W`) often funnel to same helper; subtle semantic mismatches may surface.
  - Disabled `extern id` exports may affect facet discovery in edge cases if native behavior expects them.

- **Study notes**
  - Read this chunk as families, not line-by-line: `do_*` virtual facet hooks, public wrapper methods (`get`, `put`, etc.), then data exports.
  - Track one representative symbol across `arm/i386/win64` to understand ABI transformation patterns.
  - For debugging, map failing mangled name -> spec entry -> helper function to determine whether issue is missing export, stub, or implementation bug.

### Chunk 4: `chunk-7107d2e9248c-00004-of-00004`

## `sources/gaming/wine/dlls/msvcp80/msvcp80.spec` (chunk `00004/00004`)

### Purpose
This tail chunk is an ABI export map for Wine’s `msvcp80` shim, binding many mangled MSVC STL/CRT symbols to Wine-side implementations (or `stub`/`extern` placeholders). It primarily covers names from `narrow` through wide-char, streambuf/iostream, locale facets, string operations, numeric limits, and CRT helper functions.

### Important symbols/configuration
- Architecture-specific entries: `-arch=arm`, `-arch=i386`, `-arch=win64`, plus some `win32` only.
- Calling conventions: `cdecl`, `thiscall`; return-width tags like `-ret64`.
- Export kinds:
  - Direct implementation bindings (e.g., `basic_streambuf_*`, `MSVCP_basic_string_*`).
  - `stub` entries (unimplemented but exported).
  - `extern` data symbols (globals/constants like `wcout`, `_Inf`, numeric base flags).
  - Aliases/forwards (e.g., `_LDscale -> _Dscale`, `_Stold -> _Stod`).
- Backward-compat overload families are explicit (`*_old`, alternate `fpos`/offset forms, char/short/`_W` variants).

### Dependencies
- Depends on matching implementation symbols elsewhere in Wine (`basic_*`, `MSVCP_*`, locale/ctype/codecvt helpers).
- Depends on exact MSVC name mangling and ABI details per architecture.
- Exposes CRT/math/locale hooks expected by binaries (`_Stodx`, `_Getctype`, `_Tolower`, `wctrans`, etc.).

### Integration role
- Acts as the contract layer between Windows binaries and Wine’s C++ runtime emulation.
- Ensures apps linking against VC8 `msvcp80.dll` resolve template-heavy STL/iostream exports and data globals.
- Bridges both legacy and newer signatures so mixed-compiler-era binaries still load.

### Risks
- `stub` exports in money/locale facets and thread/once/mtx helpers can cause runtime feature gaps.
- High ABI fragility: wrong calling convention, width (`long` vs `_J`), or mangled variant breaks compatibility.
- Duplicate-looking wchar families (`G` vs `_W`) and old/new overload pairs increase maintenance error risk.
- `extern` globals (iostream objects, numeric constants) must match initialization/lifetime expectations.

### Study notes
- Read this as grouped API surfaces:
  - iostream/streambuf core (`seek*`, `underflow/overflow`, `xsgetn/xsputn`, `rdbuf`, `sync`).
  - `basic_string` heavy overload matrix (`replace`, `rfind`, `reserve`, `resize`, iter variants).
  - locale facets (`ctype`, `codecvt`, `numpunct`, `collate`, `time_put`, `num_put`).
  - numeric/meta constants (`numeric_limits::*`, `_Num_*` extern flags).
  - CRT conversion/collation helpers (`_Stod*`, `_Strxfrm`, `_Wcscoll`, case mapping).
- For implementation audits, prioritize non-stubbed frequently used paths: filebuf open/seek/sync, streambuf underflow/overflow, and string replace/rfind families.
