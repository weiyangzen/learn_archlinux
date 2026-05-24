# Research: sources/gaming/wine/dlls/msvcp90/msvcp90.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp90/msvcp90.spec`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/msvcp90.spec/chunk-e90cc7436751-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/msvcp90.spec/chunk-e90cc7436751-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/msvcp90.spec/chunk-e90cc7436751-00003-of-00004_research.md` |
| 4 | 786432-1036954 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/msvcp90.spec/chunk-e90cc7436751-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e90cc7436751-00001-of-00004`

## `sources/gaming/wine/dlls/msvcp90/msvcp90.spec` (chunk `e90cc7436751-00001-of-00004`)

### Purpose
This chunk is the export map for `msvcp90.dll` in Wine: it binds MSVC-mangled C++ symbols to Wine-side implementation entrypoints (or marks them as `stub`) across multiple architectures.

### Important symbols/configuration
- Entry format encodes calling convention + architecture + mangled export + local alias, e.g. `@ cdecl -arch=win64 ... basic_istream_char_read_int`.
- Architecture split is explicit and broad: `win32`, `win64`, `i386`, `arm`.
- Conventions vary by ABI: `cdecl`, `thiscall`, plus `stub`.
- Major symbol families in this chunk:
  - iostream operators (`basic_istream_*`, `basic_ostream_*` read/print overloads).
  - `basic_string` helpers (`equal`, `not_equal`, relational ops, concat, assign, ctor/dtor).
  - `std::complex` math/operators (`add/sub/mult/div/pow`, trig/exponential/log, ctor/assign).
  - Locale/facet machinery (`locale`, `_Locinfo`, `codecvt`, `ctype`, `collate`, `num_get/put`, `time_get/put`, `numpunct`, etc.).
  - Stream/file classes ctor/dtor exports (`basic_filebuf/fstream/ifstream/ofstream/...`).
- Many locale/money/messages/time facet exports are marked `stub` for one or more arches.

### Dependencies
- Depends on matching implementation functions elsewhere in Wine’s `dlls/msvcp90` sources.
- ABI correctness depends on MSVC name mangling, parameter layout, and per-arch calling conventions.
- Integrates with Wine loader/export resolution and with app binaries expecting VC90 STL/runtime behavior.

### Integration role
This file is the ABI contract layer: Windows binaries importing `msvcp90.dll` resolve to these exports. Correctness here determines whether C++ runtime calls land on compatible Wine implementations.

### Risks
- `stub` exports can cause runtime feature gaps/crashes in apps using those facets/functions.
- Any signature/calling-convention mismatch is high-risk (stack/register corruption).
- High-volume repetitive entries increase drift risk between arch variants.
- Partial coverage across `G` vs `_W` wchar-like variants may create subtle behavior gaps.
- Chunk ends mid-entry, so downstream continuity must be validated in later chunks.

### Study notes
- For follow-up, correlate each alias (e.g. `MSVCP_basic_string_*`, `complex_*`) with concrete implementation files/tests.
- Quantify stub density by subsystem (locale/time/money facets look especially incomplete here).
- Validate that win32/win64/i386/arm variants exist consistently for high-use iostream/string exports.
- Treat this chunk as declarative ABI metadata, not behavior: behavior must be confirmed in implementation sources.

### Chunk 2: `chunk-e90cc7436751-00002-of-00004`

## CHUNK: `sources/gaming/wine/dlls/msvcp90/msvcp90.spec` (`chunk-e90cc7436751-00002-of-00004`)

### Purpose
This chunk is a large ABI/export declaration segment for Wine’s `msvcp90` compatibility DLL. It maps MSVC-mangled C++ symbols to Wine-side export names/handlers, with per-architecture calling convention annotations and parameter signatures.

### Important symbols and configuration patterns
- Export entry forms:
- `@ cdecl|thiscall ...` with `-arch=arm|i386|win64|win32`
- `@ extern ...` for exported data/vtables/globals
- `@ stub ...` for declared-but-unimplemented exports
- Major symbol families in this chunk:
- iostream/filebuf/streambuf/stringbuf/stringstream APIs (`_Init`, `_Tidy`, `_Ipfx`, `_Osfx`, `_Read_s`, `_Sgetn_s`, `close`, etc.)
- `basic_string` and `char_traits` operations (`append`, `assign`, `compare`, `at`, `copy`, `_Grow`, `_Eos`, `_Myptr`, `_Copy_s`, `_Move_s`)
- locale/facet/ctype/collate/codecvt/numpunct/num_get/num_put/time_get/time_put plumbing (`_Getcat`, `_Init`, `_Tidy`, `do_*`, `_Locinfo`, `_Locimp`)
- allocator primitives (`allocate/deallocate/construct/destroy/address`)
- numeric/static data exports (`numeric_limits::*`, `digits`, `digits10`)
- runtime globals for standard streams (`cout/cin/cerr/clog`, `_Ptr_*`, init counters/flags)
- Cross-arch ABI detail is explicit and repetitive, indicating this spec is correctness-critical for binary compatibility.

### Dependencies (from visible symbols)
- Heavy dependence on MSVC STL object model and mangling conventions.
- Interacts with C runtime/file layer via `_iobuf`, open/close helpers, formatting/parsing helpers.
- Depends on locale/time/numeric facet internals and global initialization state.

### Integration role
This spec is the contract layer between Windows binaries expecting `msvcp90.dll` exports and Wine implementations. It enables symbol resolution, calling-convention-correct dispatch, and exposure of expected vtables/globals.

### Risks
- `@ stub` exports are runtime hazard points: apps may load but fail when hitting unimplemented methods.
- ABI fragility: wrong calling convention, parameter width, or arch mapping can cause hard crashes/corruption.
- C++ surface complexity (vtables/vbtables, locale facets, stream internals) increases regression risk when changing exports.
- Duplicate/near-duplicate wchar/short variants can hide mismatches.

### Study notes
- Treat this as an ABI manifest, not business logic.
- Group analysis by subsystem (string, iostream, locale, numeric, allocator) rather than by raw symbol order.
- Prioritize auditing `stub` entries and cross-arch parity for high-impact runtime compatibility gaps.

### Chunk 3: `chunk-e90cc7436751-00003-of-00004`

## `sources/gaming/wine/dlls/msvcp90/msvcp90.spec` (chunk `e90cc7436751-00003-of-00004`)

### Purpose (within this chunk)
This section is an export map for `msvcp90` locale, iostream, string, and numeric facilities. It binds MSVC-mangled C++ symbols to Wine-side implementation entrypoints (or marks them `stub`) across ABIs/architectures.

### Important symbols and configuration patterns
- Export directive pattern:
  - Implemented forwarding: `@ <cc> -arch=<arch> <mangled>(...) <impl_name>`
  - Not implemented: `@ stub ...`
  - Data exports: `@ extern <mangled> <impl_name>`
  - Disabled exports are commented with `# extern ...`
- ABI/calling convention coverage:
  - `i386` mostly `thiscall` for member methods.
  - `arm`/`win64` mostly `cdecl`-style wrappers with explicit `this` pointer.
  - Some `win32`/`win64`-only template helper exports (e.g., `char_traits` static funcs).
- Major symbol families in this chunk:
  - Locale facets: `ctype`, `collate`, `codecvt`, `numpunct`, `num_get`, `num_put`, `time_get`, `time_put`, plus many `messages`/`money_*` stubs.
  - Stream/IOS: `basic_streambuf` pointer accessors (`eback/gptr/egptr/epptr`), `basic_istream::{get,getline,ignore,ipfx,isfx}`, `basic_ostream::flush`, `ios_base::{flags,exceptions,getloc,imbue,good,fail,eof,iword}`.
  - String API surface: dense `basic_string` overload matrix (`empty/end/erase/find/find_first_* / find_last_* / insert/length/get_allocator`) for `char`, `short` (`G`), and `wchar_t` (`_W`).
  - Numeric traits/constants: many `numeric_limits::*` functions and exported trait flags (`is_signed`, `is_integer`, `has_infinity`, etc.), plus locale facet `id` data exports.

### Dependencies and linkage implications
- Depends on matching C implementation symbols named in the last column (e.g., `num_get_char_do_get_uint`, `basic_istream_char_getline`).
- Depends on strict MSVC name mangling compatibility and exact per-arch signatures.
- Data-symbol exports (`locale::id`, numeric trait flags) are ABI-visible globals used by facet/type machinery.

### Integration role in Wine
- This chunk is part of the compatibility contract for Windows games/apps expecting `MSVCP90.DLL`.
- It provides broad STL/locale/iostream ABI coverage so binaries can link and dispatch into Wine’s runtime shims.
- Extensive overload/charset coverage (`char`/`short`/`wchar_t`) suggests focus on binary parity rather than minimal functional subset.

### Risks / gaps observed
- Many `stub` exports in `messages`, `money_get`, `money_put`, `_Mpunct`/`moneypunct`-adjacent areas: likely runtime behavior gaps for locale/money/message formatting.
- Commented-out `extern ?id@...` and `intl@moneypunct...` indicate intentionally missing facet globals; code depending on those may fail or degrade.
- Signature drift risk is high due huge overload matrix and arch-specific calling conventions.
- Chunk ends mid-symbol list (`max_exponent...`), so completeness must be verified against neighboring chunks before conclusions on full coverage.

### Study notes
- Best way to reason about this file: group by facet/type family, not by line order.
- Treat each export as ABI contract metadata; implementation quality is determined in target C files, but this spec is where compatibility can silently break first.
- Prioritize auditing:
  1. `stub` density in locale/money/messages.
  2. `extern` facet IDs expected by locale composition.
  3. Any arch-specific signature asymmetry (`i386 thiscall` vs `win64` wrappers).

### Chunk 4: `chunk-e90cc7436751-00004-of-00004`

## `sources/gaming/wine/dlls/msvcp90/msvcp90.spec` (chunk `e90cc7436751-00004-of-00004`)

### Purpose
This chunk is the tail of Wine’s `msvcp90` export spec: it maps decorated MSVC++ runtime symbols to Wine entrypoints (or `stub`/`extern`) to preserve binary ABI compatibility for apps built against MSVCP90.

### Important symbols and configuration seen here
- Heavy STL/iostream export surface for `p*` through `w*`: `open`, `overflow`, `pbackfail`, `pubseek*`, `read*`, `seek*`, `set*`, `str`, `substr`, `swap`, `sync`, `tell*`, `write`, `xsgetn/xsputn`, etc.
- Extensive `basic_string` overload families (`replace`, `resize`, `reserve`, `rfind`, `rbegin/rend`) for `char`, `unsigned short` (`G`), and `wchar_t` (`_W`) variants.
- Locale/ctype/numpunct/collate/time/num facets (`tolower`, `toupper`, `widen`, `narrow`, `thousands_sep`, `truename`, `transform`, `num_put`, `time_put`).
- Numeric traits/math exports: `numeric_limits::*` (`min`, `quiet_NaN`, `signaling_NaN`, `round_error`) and `_Ctraits` trigonometric/power functions.
- ABI selectors are explicit: `-arch=arm|i386|win64`, calling convention (`cdecl`/`thiscall`), and return ABI markers like `-ret64`.
- Export kinds vary:
  - Real mapped exports (`... mapped_symbol_name`)
  - `extern` data exports (e.g., `wcin`, `wcout`, `radix`, `table_size`)
  - `stub` placeholders (not yet implemented)
  - alias forwarding (e.g., `_LDscale -> _Dscale`, `_Stold -> _Stod`)
  - `-norelay` for selected internal helpers.

### Dependencies and integration role
- Depends on concrete Wine implementations named on the right side (e.g., `basic_streambuf_char_sgetc`, `MSVCP_basic_string_char_replace...`).
- Depends on CRT-style helper globals/functions (`_Inf`, `_Nan`, `_Stodx`, `_Getctype`, etc.) likely shared with C runtime/math/locale layers.
- Integrates at loader/link level: this spec is the ABI contract that Windows binaries resolve against `msvcp90.dll` under Wine.

### Risks and compatibility concerns
- Many locale/money/threading helpers are still `stub` (`money_put`, `_Mtx*`, `_Once`, etc.), so runtime failures are likely in codepaths requiring them.
- High risk of subtle ABI breakage if calling convention/width markers are wrong (`thiscall` vs `cdecl`, `_J/_K` 64-bit paths, old/new overload pairs).
- Duplicate char-type families (`G` and `_W`) increase maintenance burden and chance of inconsistent behavior.
- Data exports (`extern`) must exactly match expected storage/initialization semantics, not just symbol presence.

### Study notes
- Treat this as an ABI matrix, not algorithmic code; verification should focus on symbol coverage and signature correctness.
- Prioritize implementation audit for non-stubbed high-traffic paths: file/stream I/O (`open/read/write/seek/sync`), `basic_string` mutation/search, locale conversion (`ctype`/`codecvt`).
- Track stubs by subsystem (money, mutex/once, some long-double math) to estimate app compatibility gaps.
