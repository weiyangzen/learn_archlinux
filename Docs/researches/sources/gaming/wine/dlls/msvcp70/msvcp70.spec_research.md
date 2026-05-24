# Research: sources/gaming/wine/dlls/msvcp70/msvcp70.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp70/msvcp70.spec`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp70/msvcp70.spec/chunk-d4ab68122edb-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp70/msvcp70.spec/chunk-d4ab68122edb-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp70/msvcp70.spec/chunk-d4ab68122edb-00003-of-00004_research.md` |
| 4 | 786432-877320 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp70/msvcp70.spec/chunk-d4ab68122edb-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d4ab68122edb-00001-of-00004`

## `sources/gaming/wine/dlls/msvcp70/msvcp70.spec` (chunk `d4ab68122edb-00001-of-00004`)

- **Purpose**
  - Defines a large part of the `msvcp70.dll` export surface for Wine using `.spec` directives.
  - Maps MSVC-mangled C++ symbols (constructors, destructors, operators, RTTI-related tables) to Wine implementation entrypoints, with per-architecture ABI annotations.

- **Important symbols/configuration observed**
  - Directive patterns: `@ cdecl`, `@ thiscall`, `@ stub`, `@ extern`, plus `-arch=arm|i386|win32|win64`.
  - Heavy coverage of STL families: `basic_string`, `basic_istream`/`basic_ostream`/`fstream` variants, `locale` facets (`num_get`, `num_put`, `time_get`, `time_put`, `ctype`, `collate`, `codecvt`), `complex`, `ios_base`.
  - Many exports are forwarded to internal helper names like `MSVCP_basic_string_char_ctor_*`, `basic_istream_*`, `complex_*`, etc.
  - Many entries are explicitly `stub` (unimplemented placeholders).
  - Vtable/vbtable exports are explicitly declared via `@ extern ..._vtable` and `..._vbtable`.
  - Some symbol lines are commented (`# extern ...`), indicating intentionally disabled/omitted exports.
  - Chunk ends mid-symbol (`?_Addcats@_Locinfo...`), confirming this is a partial file view.

- **Dependencies**
  - Depends on matching implementations of all mapped helper functions in the corresponding Wine `msvcp70` sources.
  - Depends on exact C++ name mangling/ABI compatibility across architectures and calling conventions.
  - Depends on class layout artifacts (vtable/vbtable symbols) being present and binary-compatible.

- **Integration role**
  - Acts as ABI contract glue between Windows binaries (especially games/apps built with VC7 STL) and Wine’s `msvcp70` implementation.
  - Critical for dynamic linking success: the app resolves decorated exports from this table, then executes Wine-side implementations.

- **Risks**
  - High ABI fragility: wrong calling convention or mangled signature can cause hard crashes.
  - Large number of `stub` exports may lead to runtime `fixme`/`stub` failures for apps using those code paths.
  - Mixed char types (`char`/`short`/`wchar_t`) and duplicated operator families increase maintenance and mismatch risk.
  - Commented-out externs may indicate known gaps in full MSVCP70 parity.

- **Study notes**
  - Treat this as a symbol manifest, not business logic.
  - Best way to reason: track by family (`string`, `istream/ostream`, `locale`, `complex`) and by operation class (ctor/dtor/op/extern table).
  - For debugging unresolved imports/crashes, first verify: exact decorated name, arch-specific entry, calling convention, and whether the target is `stub` vs real implementation.

### Chunk 2: `chunk-d4ab68122edb-00002-of-00004`

## Chunk Notes: `sources/gaming/wine/dlls/msvcp70/msvcp70.spec` (chunk-d4ab68122edb-00002-of-00004)

### Purpose
This chunk is an export map for Wine’s `msvcp70` shim, defining a large part of the MSVC7 C++ standard library ABI surface (not implementation logic).  
It binds mangled C++ symbols to Wine-side entrypoints, marks unimplemented exports as `stub`, and exposes some runtime globals as `extern`.

### Important symbols/configuration
- Export directives are ABI-critical:
  - `cdecl` / `thiscall`
  - `-arch=arm|i386|win64|win32`
  - `stub` and `extern`
- Heavy coverage areas in this slice:
  - `std::basic_string` methods (`append`, `assign`, `at`, `compare`, `find`, `erase`, `clear`, `capacity`, `c_str`, etc.) for `char`, `G`, `_W`.
  - Locale/facet stack (`_Locinfo`, `codecvt`, `collate`, `ctype`, `numpunct`, `time_get`, `time_put`, `num_get`, `num_put`).
  - I/O stream internals (`ios_base`, `basic_streambuf`, `basic_filebuf`, `basic_ios`, `close`, `copyfmt`, `exceptions`, `fill`, etc.).
  - Numeric traits/constants (`numeric_limits::*`, `digits`, `digits10`, `epsilon`, `denorm_min`).
  - Global stream objects/pointers (`cin`, `cout`, `cerr`, `clog`, `_Ptr_*`).
- Pattern: many overload families are exported per character type and per architecture with different mangled signatures (`I` vs `_K`, pointer constness, return-width markers like `-ret64`).

### Dependencies
- Depends on matching implementation symbols elsewhere in Wine (`MSVCP_*`, `codecvt_*`, `num_get_*`, etc.).
- Depends on MSVC name mangling and calling-convention compatibility for binary loading.
- Depends on CRT/locale/time/stream subsystems for behavior behind these exports.

### Integration role
This spec file is the loader contract between Windows binaries and Wine’s `msvcp70.dll` replacement.  
If an export/signature is wrong or missing, apps fail at load time or misbehave at runtime even if code exists.

### Risks
- High stub density in money/messages/complex and some locale helpers means partial runtime compatibility.
- Calling-convention or width mismatches (`long`/`_K`, `thiscall` vs `cdecl`) are high-impact ABI break risks.
- Duplicate-looking wide-char families (`G` and `_W`) require careful type/ABI mapping validation.
- Disabled lines (`# extern ...`) and mixed old/new symbol variants (`*_Getcat_old`) imply compatibility edge cases.

### Study notes
- Prioritize non-stub coverage for frequently used paths: `basic_string`, `ios_base`, `num_get/num_put`, `ctype`.
- Audit unresolved stubs that are likely hit by real C++ apps (money/messages/time facets can surface via iostream formatting/parsing).
- Verify global stream init/order symbols (`_Init_cnt`, `_Ptr_*`, `ios_base` init/tidy) for startup correctness.
- This chunk is mid-file and ends mid-symbol list (`find_first_not_of`), so conclusions are partial by design.

### Chunk 3: `chunk-d4ab68122edb-00003-of-00004`

## CHUNK Notes: `sources/gaming/wine/dlls/msvcp70/msvcp70.spec` (chunk-d4ab68122edb-00003-of-00004)

### Purpose
This chunk is an export-definition block for Wine’s `msvcp70` DLL, mapping MSVC-mangled C++ symbols to Wine implementation entry points, stubs, or extern data. It preserves ABI compatibility for C++ runtime consumers across architectures.

### Important symbols/configuration in this chunk
- High-volume `basic_string` exports for `char` (`D`) and wide variants (`G`, `_W`): `find_*`, `rfind`, `insert`, `replace`, `reserve`, `resize`, `length`, `max_size`, `push_back`.
- I/O stream family coverage: `basic_istream`/`basic_ostream`/`basic_streambuf` methods like `get`, `getline`, `read`, `readsome`, `peek`, `put`, `putback`, `ignore`, `flush`, `seekg`, `rdbuf`, `pubseekoff/pubseekpos`, `overflow`, `pbackfail`, `sbumpc`.
- Locale/facet operations: `ctype::*`, `codecvt::*`, `numpunct::grouping`, `num_get::get`, `num_put::put`, `time_get::*`, `time_put::put`, `locale::global/name`, `ios_base::{flags,precision,imbue,getloc,rdstate,iword,pword,register_callback}`.
- Numeric limits/statics exported as data/functions: `min/max/infinity/quiet_NaN/round_error`, `is_*` traits, exponent/radix constants.
- Export-state markers:
  - `@ stub` = declared but unimplemented placeholder.
  - `@ extern` = exported data symbol.
  - `# extern ...` = intentionally disabled/commented export line.
- ABI selectors:
  - `-arch=arm`, `-arch=i386`, `-arch=win64`, occasional `-arch=win32`.
  - calling conventions (`cdecl`, `thiscall`) and `-ret64` for 64-bit return ABI details.

### Dependencies and coupling
- Couples directly to Wine `msvcp70` implementation symbols (e.g., `MSVCP_basic_string_*`, `basic_istream_*`, `num_put_*`).
- Depends on precise C++ name mangling and per-arch calling convention behavior.
- Depends on locale/time/numeric facet object layout and exported static IDs (`locale::id` family).

### Integration role
Acts as the DLL contract layer between Windows binaries and Wine runtime implementation. This file determines which C++ runtime APIs resolve at load/link time and which currently degrade to stubs.

### Risks observed
- Large stub surface (notably `messages`, `money_*`, multiple complex-number APIs, several `_Mpunct` methods) can cause runtime `fixme`/incorrect behavior in locale/format-heavy apps.
- Multiple “old/new” overload variants (`open`, `pubseekoff/pubseekpos`, mode arg width `H` vs `I`) raise ABI-drift risk if mapped incorrectly.
- Cross-arch signature drift risk is high in this dense section (pointer/size-width differences between i386 and win64).
- Commented-out `extern` IDs may break apps expecting those facet IDs to exist.

### Study notes
- Read this as an ABI matrix, not business logic: mangled name + arch + convention + Wine target symbol.
- Prioritize verification of `stub` entries that are frequently used by real apps (`money_*`, `messages`, complex functions).
- For debugging unresolved symbols, match the exact decorated name and arch-specific signature first, then trace to the mapped Wine symbol.

### Chunk 4: `chunk-d4ab68122edb-00004-of-00004`

## CHUNK Notes: `sources/gaming/wine/dlls/msvcp70/msvcp70.spec` (chunk `d4ab68122edb-00004-of-00004`)

### Purpose
This tail chunk is the export table segment for MSVCP70 compatibility, focused on symbols from roughly `seek*` through wide-char conversion APIs (`wctype`, `wctrans`). It maps mangled C++ stdlib names to Wine-side implementation entrypoints, per architecture and calling convention.

### Important symbols / configuration patterns
- Export directives encode ABI surface:
  - `@ cdecl`, `@ thiscall`, `-arch=arm/i386/win64`, `-ret64`, `-norelay`
  - `@ stub` (declared but unimplemented)
  - `@ extern` (exported data symbol)
- Heavy template-family coverage across char types:
  - `D` (char), `G` (short/wchar-like in old ABI), `_W` (wchar_t)
- Major functional clusters:
  - Stream positioning and buffering: `seekg/seekp/seekoff/seekpos/tellg/tellp`, `setbuf`, `setg/setp`, `sync`, `underflow/uflow`, `xsgetn/xsputn`
  - Stringstream/string APIs: `str(...)` getters/setters across `istringstream/ostringstream/stringbuf/stringstream`, `size`, `substr`, `swap`
  - I/O state/manipulators: `setf/unsetf/setstate`, `setprecision`, `setw`, `ws`, `sync_with_stdio`, `xalloc`, `width`
  - Locale/ctype/numpunct/collate: `tolower/toupper/widen`, `thousands_sep`, `truename`, `transform`
  - Math traits and numeric limits: `_Ctraits::{sin,sqrt,tan}`, `numeric_limits::signaling_NaN`
  - C runtime/wide-char conversion exports: `_Mbrtowc`, `_Wcrtomb`, `_Getwctype`, `mbrtowc`, `mbsrtowcs`, `wcsrtombs`, `wctype`, `wctrans`, etc.
- Notable aliases:
  - `_LDscale -> _Dscale`, `_LDtest -> _Dtest`, `_Stold -> _Stod`

### Dependencies and integration role
- Depends on corresponding implementation bodies elsewhere in Wine’s `msvcp70` sources; `.spec` is the ABI contract layer.
- Integrates with Windows binaries expecting MSVCP70-mangled names and exact calling conventions, including arch-specific ABI differences.
- Exports both function and data symbols (`wcerr/wcin/wcout`, numeric constants like `_Inf`, `_Nan`, etc.) to mirror runtime layout.

### Risks / compatibility concerns
- Many `@ stub` entries (notably complex trig/hyperbolic overloads, some locale facets) can cause runtime behavior gaps in apps that hit them.
- ABI fragility: wrong calling convention, return width (`-ret64`), or decorated-name mismatch can break binary compatibility silently.
- Duplicate-looking wchar families (`G` and `_W`) indicate legacy ABI bridging; inconsistent implementation coverage could produce subtle divergence.
- Mixed real+stub patterns for similar names (e.g., `showmanyc` variants) increase risk of arch/signature-specific regressions.

### Study notes
- Treat this chunk as “ABI inventory,” not behavior logic.
- For follow-up validation, correlate each non-`extern`/non-`stub` export alias (e.g., `basic_streambuf_char_xsputn`) to its implementation function and test coverage.
- Prioritize auditing:
  1. `@ stub` symbols used by real software paths.
  2. Arch-specific signatures that differ materially (`i386 thiscall` vs `win64 cdecl`/MS x64 ABI).
  3. Data exports required during CRT/iostream initialization.
