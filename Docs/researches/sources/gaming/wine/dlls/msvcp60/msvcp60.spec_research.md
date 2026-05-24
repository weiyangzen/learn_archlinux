# Research: sources/gaming/wine/dlls/msvcp60/msvcp60.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp60/msvcp60.spec`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp60/msvcp60.spec/chunk-1d6efeeba5b9-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp60/msvcp60.spec/chunk-1d6efeeba5b9-00002-of-00003_research.md` |
| 3 | 524288-670939 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp60/msvcp60.spec/chunk-1d6efeeba5b9-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1d6efeeba5b9-00001-of-00003`

### `sources/gaming/wine/dlls/msvcp60/msvcp60.spec` (chunk 1/3)

**Purpose**
- Defines a large portion of the `msvcp60` export surface for Wine’s MSVC++ runtime compatibility layer.
- Acts as an ABI contract: maps mangled C++ symbols to Wine-side implementation entry points and calling conventions.

**Important symbols / configuration patterns**
- Export directives are heavily structured by:
  - `@ cdecl`, `@ thiscall` (calling convention)
  - `-arch=win32`, `-arch=win64`, plus many `arm`/`i386` entries
  - Parameter metadata like `(ptr ptr long)` used by Wine’s spec tooling.
- Three major export states appear:
  - Implemented mappings (`@ cdecl ... <internal_name>`)
  - Unimplemented placeholders (`@ stub ...`)
  - External data symbol exports (`@ extern ...`) including many vtables/vbtables.
- High-volume symbol families in this chunk:
  - iostream operators (`operator>>`, `operator<<`) for char/wchar + numeric/pointer/function overloads.
  - `basic_string` operations (construct/assign/append/concat/compare/indexing for char/wchar).
  - `std::complex` arithmetic/comparison/transcendentals (`abs`, `arg`, `pow`, `sin`, `cos`, etc.).
  - Locale/facet types (`locale`, `codecvt`, `collate`, `ctype`, `num_get`, `num_put`, `time_put`), with ctor/dtor/operator variants.
  - Exception classes (`bad_alloc`, `bad_cast`, `logic_error`, `runtime_error`, etc.) with mixed implemented/stubbed coverage.

**Dependencies and coupling**
- Depends on matching implementations in Wine `msvcp60` source objects for every mapped internal helper name.
- Tightly coupled to MSVC name mangling and class layout expectations (especially vtables/vbtables/vbase destructors).
- Math-heavy complex functions likely depend on CRT/libm behavior matching native MSVCP60 edge cases.

**Integration role**
- Central glue between PE export resolution and runtime behavior.
- Ensures Windows binaries importing decorated `msvcp60.dll` symbols bind correctly across architectures and calling conventions.

**Risks**
- `@ stub` coverage gaps can cause runtime failures for apps hitting less-common STL/locale/complex paths.
- ABI break risk is high if calling convention, symbol spelling, or class-layout-related externs drift.
- Duplicate/alternate mangled variants (`??...std@@...` and related forms) raise consistency risk if one variant is implemented and another stubbed.
- Chunk ends mid-entry, so full-file completeness and cross-chunk consistency must be verified before conclusions on total coverage.

**Study notes**
- Treat this file as an export matrix, not business logic.
- For debugging app crashes: first confirm import symbol + arch + calling convention row in this spec, then trace mapped helper implementation.
- Prioritize validation of non-stubbed high-traffic iostream/string operators and locale/base class vtable exports, since these are common startup/runtime touchpoints.

### Chunk 2: `chunk-1d6efeeba5b9-00002-of-00003`

## CHUNK Notes: `msvcp60.spec` (partial export table)
File: [sources/gaming/wine/dlls/msvcp60/msvcp60.spec](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msvcp60/msvcp60.spec)

- **Purpose in this chunk**
  - Defines a large slice of exported C++ ABI symbols for `msvcp60`, mostly STL/locale/iostream/codecvt/string/num facets.
  - Maps mangled MSVC names to Wine-side implementation entrypoints (e.g., `MSVCP_basic_string_*`, `num_get_*`, `ios_base_*`) and marks many exports as `stub` or `extern`.

- **Important symbols/config patterns**
  - Uses per-architecture export directives: `-arch=arm`, `-arch=i386`, `-arch=win64`, with calling convention differences (`thiscall` on i386 vs `cdecl` elsewhere).
  - Heavy symbol families in this chunk:
    - `basic_string` char/wchar methods (`append`, `assign`, `at`, `compare`, `find*`, `insert`, `erase`, `length`, `capacity`, etc.).
    - Locale/facet plumbing (`_Locinfo`, `locale`, `facet`, `collate`, `ctype`, `codecvt`, `numpunct`, `num_get`, `num_put`, `time_get`, `time_put`).
    - iostream/streambuf/filebuf methods (`clear`, `flags`, `imbue`, `get*`, `getline`, `close`, `is_open`, `gptr/egptr/epptr`, etc.).
    - `numeric_limits<T>` static methods (`min`, `max`, `epsilon`, `infinity`, `denorm_min`).
  - `extern` entries expose global objects/state (`cin`, `cout`, `cerr`, `clog`, locale IDs, counters, global locale pointers).
  - `stub` markers show declared but unimplemented exports.
  - Commented-out lines (`# extern ...`) indicate intentionally omitted/deferred exports in this table.

- **Dependencies**
  - Depends on concrete implementations in corresponding Wine `msvcp60` sources for mapped helper names.
  - Depends on CRT-like types/APIs (`_iobuf`, `tm`, `lconv`) and locale internals.
  - Some symbols are explicitly redirected to newer runtime implementations (`msvcp90.?...`), creating cross-runtime coupling.

- **Integration role**
  - Acts as ABI contract surface so Windows binaries importing legacy MSVC STL symbols can link/run under Wine.
  - Normalizes architecture-specific decorated names into shared internal functions.

- **Risks / compatibility concerns**
  - High `stub` density in facets (`messages`, money/time locale helpers, complex math pieces) can cause runtime `unimplemented` failures in apps that touch those paths.
  - ABI drift risk: wrong signature/calling-convention/width mapping (notably 32-bit vs 64-bit `_K`, `_J`, pointer/reference forms) can cause subtle memory corruption.
  - Cross-runtime forwarding to `msvcp90` may diverge semantically from true `msvcp60` behavior.
  - This chunk is mid-file and ends mid-line, so coverage/behavior here is incomplete by itself.

- **Study notes**
  - Best read by grouping exports by subsystem (`basic_string`, locale facets, iostream, numeric_limits) rather than linearly.
  - Track implementation completeness with a matrix: `implemented` vs `stub` per symbol family and per architecture.
  - Prioritize validation around hot paths (`basic_string`, `num_get/num_put`, `istream/getline`, locale conversion) since these dominate real app behavior.

### Chunk 3: `chunk-1d6efeeba5b9-00003-of-00003`

## `sources/gaming/wine/dlls/msvcp60/msvcp60.spec` (CHUNK `00003/00003`, bytes `524288-670939`)

### Purpose
This chunk defines the tail of the `msvcp60` export table for Wine, mostly covering `std::` iostream/string/locale facets, numeric traits, and CRT-style wide/multibyte conversion helpers, with per-architecture ABI mappings.

### Important symbols and configuration
- Heavy use of architecture/calling-convention selectors:
  - `-arch=arm` + `cdecl`
  - `-arch=i386` + `thiscall`
  - `-arch=win64` + `cdecl`-style decorated C++ ABI
- Export categories in this range:
  - Stream/streambuf APIs: `open`, `overflow`, `pbackfail`, `pubseekoff`, `seekg/seekp/seekoff/seekpos`, `sync`, `sgetc/sputc/sgetn/sputn/xsgetn/xsputn`, `underflow/uflow`, `tellg/tellp`.
  - String APIs: `replace`, `resize`, `reserve`, `rfind`, `substr`, `swap`, reverse iterators (`rbegin/rend`), `size`.
  - Locale/facet APIs: `ctype::{tolower,toupper,widen,narrow,scan_is,scan_not}`, `numpunct::thousands_sep/truename`, `collate::transform`.
  - I/O state/manipulators: `ios_base::{setf,unsetf,width,precision,pword,xalloc,register_callback,sync_with_stdio}`, plus `setbase/setw/setprecision/setiosflags/resetiosflags`.
  - Numeric limits exports: `quiet_NaN`, `signaling_NaN`, `round_error` for many primitive types.
  - CRT helper exports: `_Dscale/_Dtest/_Exp`, `_Mbrtowc`, `_Wcrtomb`, `_Stod/_Stof/_Stold`, `_Tolower/_Toupper`, `mbrtowc/wcrtomb/wcsrtombs/wctype/...`.
- Notable linkage forms:
  - `stub` placeholders (many complex math, monetary, and locale members).
  - `extern` data symbols (`wcin/wcout/wcerr/wclog`, `_Inf`, `_Nan`, etc.).
  - Forwarders/aliases to other libs/functions (e.g., `msvcp90.?to_int_type...`, `_LDscale -> _Dscale`).
  - `-norelay` on `_Getcoll/_Getctype/_Getcvt`.

### Dependencies
- Depends on internal Wine implementations for mapped targets (e.g., `basic_streambuf_*`, `MSVCP_basic_string_*`).
- Depends on `msvcp90` for some `char_traits` helper forwarders.
- Depends on CRT/locale/wchar machinery for multibyte and floating-point support symbols.

### Integration role
- Acts as ABI glue so Windows binaries linked against `msvcp60` can resolve mangled C++ symbols across x86/ARM/x64.
- Preserves old/new overload variants (`open` mode forms, seek signatures, iterator vs index-based string overloads), improving compatibility with compiler/runtime variations.

### Risks
- Large number of `stub` exports means runtime gaps remain for specific callers (especially complex math and monetary/locale punctuation facets).
- High overload density raises risk of subtle signature mismatches (notably `_K`/64-bit size parameters on win64).
- Mixed forwarders to `msvcp90` can create behavioral/version coupling if semantics differ from true `msvcp60`.

### Study notes
- Audit by family, not alphabetically: streambuf virtuals, `basic_string` overload sets, locale facets, then CRT helpers.
- Prioritize unstubbed high-traffic paths (`read/write/seek/sync`, `replace/rfind/substr`) when validating app compatibility.
- Track `stub` call frequency in real workloads to guide implementation priorities.
