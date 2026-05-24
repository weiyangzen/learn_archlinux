# Research: sources/gaming/wine/dlls/msvcp71/msvcp71.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp71/msvcp71.spec`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp71/msvcp71.spec/chunk-ee8409a6ba8c-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp71/msvcp71.spec/chunk-ee8409a6ba8c-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp71/msvcp71.spec/chunk-ee8409a6ba8c-00003-of-00004_research.md` |
| 4 | 786432-920392 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp71/msvcp71.spec/chunk-ee8409a6ba8c-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ee8409a6ba8c-00001-of-00004`

## `sources/gaming/wine/dlls/msvcp71/msvcp71.spec` (chunk `00001/00004`)

- **Purpose**
  - Wine `.spec` export table for `msvcp71` (MSVC++ runtime compatibility): binds decorated C++ symbol names to Wine-side implementation entrypoints, per architecture and calling convention.
  - Acts as ABI contract layer, not business logic.

- **Important symbols/configuration in this chunk**
  - **Export declaration forms**: `@ cdecl`, `@ thiscall`, `@ stub`, `@ extern`, plus `-arch=win32|win64|i386|arm`.
  - **I/O operator wrappers**: many `basic_istream_*_read_*` and `basic_ostream_*_print_*` exports for `char`, `G` (short/wide variant), `_W` (wchar).
  - **`std::basic_string` surface**: constructors/destructors, assignment, append, comparisons (`equal/not_equal/leq/greater/geq`), concatenation, `operator[]`.
  - **`std::complex` surface**: arithmetic operators, comparisons, transcendental functions (`sin/cos/exp/log/pow/sqrt/...`), abs/arg/norm/real/imag, ctor/dtor/assign variants for `float/double/long double`.
  - **Locale/facet classes**: `locale`, `_Locinfo`, `ctype`, `codecvt`, `collate`, `num_get/num_put`, `time_get/time_put`, with many ctor/dtor exports.
  - **Stream/file classes**: `basic_streambuf`, `basic_ios`, `basic_istream`, `basic_ostream`, `basic_iostream`, `basic_ifstream/ofstream/fstream`, `basic_stringstream` ctor/dtor exports.
  - **Vtable exports**: `@ extern` entries for class vtables (seen near chunk end).

- **Dependencies**
  - Depends on matching implementation symbols in Wine `msvcp71` source (C/C++ files) for each alias.
  - Depends on Microsoft C++ name mangling and architecture-specific ABI details.
  - Depends on runtime support for stream, locale, and complex math internals.

- **Integration role**
  - Central compatibility map letting Windows binaries dynamically link expected `MSVCP71.DLL` C++ symbols against Wine’s implementations.
  - Bridges multiple ABIs (`thiscall` i386 vs `cdecl` win64/arm) using per-arch export lines.

- **Risks observed**
  - High **ABI fragility**: any wrong calling convention/signature/mangled name can cause crashes or silent corruption.
  - Significant **stub coverage** in locale/money/time/facet areas: apps using those paths may fail or degrade behavior.
  - Multiple near-duplicate wide-char symbol families (`G` and `_W`) increase maintenance/error risk.
  - Chunk ends mid-entry (`basic_if...`), so completeness/consistency checks require later chunks.

- **Study notes**
  - Treat this file as generated/curated ABI inventory; review by symbol family and by arch, not linearly.
  - For debugging unresolved imports, map: decorated symbol -> alias name -> implementation function -> `stub`/real status.
  - Prioritize validating non-stub exports in high-traffic families first: `basic_string`, stream I/O operators, and `complex` ops.

### Chunk 2: `chunk-ee8409a6ba8c-00002-of-00004`

### `sources/gaming/wine/dlls/msvcp71/msvcp71.spec` (chunk `ee8409a6ba8c-00002-of-00004`)

**Purpose**
- This chunk is the ABI export map for a large middle section of `msvcp71.dll` in Wine.
- It declares C++ mangled symbols for MSVC 7.1 STL internals, so Windows binaries can link and call expected `std::` runtime entry points.

**Important symbols and configuration**
- Export classes/patterns visible here:
  - `??_7...` / `??_8...`: vtables and vbtables for iostream/locale/string-related classes.
  - `??_D...`: virtual-base destructors.
  - `??_F...`: ctor helpers for facets, stream buffers, strings, and internals.
  - Many `basic_string`, `basic_streambuf`, `num_get`, `num_put`, `time_get`, `codecvt`, `collate`, `ctype` member exports.
- Per-architecture ABI mapping is explicit:
  - `thiscall -arch=i386`
  - `cdecl -arch=arm`
  - `cdecl -arch=win64`
  - occasional `-ret64` and `-arch=win32`/`win64` splits.
- Export kinds:
  - `@ extern`: symbol is exported as data/object/vtable/global.
  - `@ stub`: symbol exists but implementation is intentionally missing.
  - normal function export lines with aliases (e.g., `MSVCP_basic_string_*`, `num_put_*`).

**Dependencies**
- Depends heavily on CRT and locale/time structures: `_iobuf`, `tm`, `lconv`, locale facet internals.
- Depends on MSVC name-mangling and calling-convention correctness across CPU targets.
- Relies on other Wine/CRT implementations for real behavior behind exported aliases.

**Integration role**
- This section is compatibility glue between game binaries and Wine’s C++ runtime implementation.
- It covers core runtime behavior for:
  - stream initialization/locking/cleanup,
  - locale facet registration and lookup,
  - numeric/time formatting and parsing,
  - `basic_string` mutation/access APIs.
- Presence of global stream pointers and init counters (`cout/cin/cerr` pointers, init globals) indicates startup/teardown integration points.

**Risks**
- Many locale/money/messages paths are still `stub`; apps hitting those code paths may fail, return wrong formatting, or crash.
- ABI fragility is high: a wrong calling convention, wrong arch gate, or mismatched mangled name can break binary compatibility silently.
- Duplicate-looking wide-character families (`G` and `_W`) increase risk of subtle type/ABI confusion.
- The chunk is partial and ends mid-symbol list, so completeness cannot be judged from this slice alone.

**Study notes**
- Read this file as grouped by STL subsystem: iostreams, locale facets, numeric/time facets, then string/traits.
- Treat `stub` entries as immediate compatibility gaps to prioritize when debugging game/runtime issues.
- For triage, map failing mangled symbols from crash logs directly to these aliases to identify whether failure is missing export, stubbed behavior, or downstream implementation bug.

### Chunk 3: `chunk-ee8409a6ba8c-00003-of-00004`

### `sources/gaming/wine/dlls/msvcp71/msvcp71.spec` (chunk 3/4)

- **Purpose**
  - This chunk is an ABI/export map for `msvcp71`: it binds many mangled MSVC STL symbols to Wine implementation entrypoints (or stubs/extern data), especially for iostream/locale/string/numeric APIs.

- **Important symbols/configuration**
  - Heavy use of per-arch export variants: `-arch=arm`, `-arch=i386`, `-arch=win64`, plus some `win32`-only forms.
  - Calling convention and ABI markers are explicit: `cdecl`, `thiscall`, `-ret64`.
  - Repeated char-type families are present for `D`, `G`, `_W` variants (char/short-or-wide/wchar-style symbol families).
  - Large functional groups in this chunk:
    - locale facets: `num_get`, `num_put`, `time_get`, `time_put`, `ctype`, `collate`, `codecvt`, `numpunct`
    - iostream/core state: `basic_istream`, `basic_ostream`, `basic_streambuf`, `basic_filebuf`, `ios_base`
    - string/traits: `basic_string::*` (`find*`, `insert`, `erase`, `length`, `max_size`, `push_back`), `char_traits::*`
    - numeric limits/constants: `min/max/epsilon/infinity/quiet_NaN`, plus exported flags (`is_signed`, `radix`, etc.)
  - Many `@ stub` entries indicate declared-but-unimplemented exports.
  - `@ extern` entries export data symbols (`locale::id` objects, numeric trait flags, `npos` constants).
  - `# extern ...` commented lines show intentionally disabled/omitted exports in this file.

- **Dependencies**
  - Depends on corresponding implementation symbols (e.g., `num_put_char_put_long`, `basic_istream_char_getline`, `codecvt_char_in`) defined elsewhere in Wine’s `msvcp71` sources.
  - Depends on ABI-correct mangled names and calling conventions matching MSVC 7.1 expectations across architectures.
  - Depends on locale/iostream/string internals being layout-compatible enough for Windows binaries.

- **Integration role**
  - Acts as the compatibility contract layer between Windows binaries importing `msvcp71.dll` and Wine’s internal runtime implementations.
  - Ensures symbol-level parity for STL-heavy game/application code using streams, locale, and string operations.

- **Risks**
  - **Stubbed exports** can cause runtime failures or subtle behavior gaps in locale/money/messages facets.
  - **ABI drift risk**: wrong calling convention, return width (`-ret64`), or mangled name mismatch can break calls silently/crash.
  - **Arch parity risk**: incomplete coverage across arm/i386/win64 may produce architecture-specific regressions.
  - **Data symbol accuracy risk** (`extern` constants/ids): mismatched values can corrupt facet lookup or numeric behavior.

- **Study notes**
  - Verify one representative API across all char families and all arches (example: `num_get::get`, `time_put::put`) to confirm consistency.
  - Prioritize auditing `@ stub` groups that are commonly hit by real apps (`messages`, `money_*`, `_Mpunct` formatting members).
  - Cross-check commented-out `# extern` lines against native `msvcp71` export expectations to identify intentional vs missing coverage.

### Chunk 4: `chunk-ee8409a6ba8c-00004-of-00004`

## `sources/gaming/wine/dlls/msvcp71/msvcp71.spec` (chunk `ee8409a6ba8c-00004-of-00004`)

### Purpose
Late-section export map for Wine’s `msvcp71` shim, declaring C++ runtime/STL symbols (mostly iostream/string/locale/math support) with per-architecture ABI signatures. This chunk is focused on symbols from `r*` through `w*`/`x*` plus CRT helper functions.

### Important symbols/configuration
- Export declaration pattern:
  - `@ <cc> -arch=<arch> <decorated-symbol>(args) <internal-name>`
  - calling conventions vary by arch (`thiscall` i386, `cdecl` win64/arm).
- Heavy STL/iostream coverage:
  - `rdbuf`, `read/readsome`, `seekg/seekp`, `seekoff/seekpos`, `tellg/tellp`, `setstate`, `sync`, `underflow/uflow`, `xsgetn/xsputn`.
- `basic_string` API overload matrix:
  - `replace`, `reserve`, `resize`, `rfind`, `substr`, `swap`, `size`.
  - variants for `char` and wide char instantiations (`G` and `_W` template encodings both present).
- Locale/ctype/numpunct/collate surface:
  - `tolower/toupper/widen/scan_is/scan_not/table`, `thousands_sep`, `truename`, `transform`.
- Numeric/math traits exports:
  - `numeric_limits::*` (`round_error`, `signaling_NaN`) and `_Ctraits` trig/sqrt wrappers.
- Global externs and std globals:
  - e.g., `wcin/wcout/wcerr/wclog`, numeric trait flags (`traps`, `tinyness_before`, `round_style`).
- Stubbed/incomplete entries explicitly marked `stub` (e.g., `_Atexit`, `_Cosh`, some `thousands_sep` on `_Mpunct`).

### Dependencies
- Depends on Wine implementations behind internal names like `MSVCP_basic_string_*`, `basic_streambuf_*`, `ctype_*`, `codecvt_*`.
- Binds to CRT-style helper symbols (`_Stod`, `_Mbrtowc`, `_Wcrtomb`, `_Tolower`, etc.), mixing std:: and low-level locale/mb/wc conversions.
- Requires strict ABI compatibility with MSVC 7.1 name mangling and type widths across `i386`, `win64`, `arm`.

### Integration role
- Acts as the ABI contract layer between Windows binaries expecting `msvcp71.dll` exports and Wine’s internal implementations.
- This tail chunk completes large portions of stream buffer behavior, locale facets, and wchar/mb conversion paths that many C++ apps indirectly rely on.

### Risks
- High ABI fragility:
  - wrong convention/signature/return-width (`-ret64`) can cause crashes or silent corruption.
- Dual wchar template encodings (`G` vs `_W`) increase chance of partial coverage mismatch.
- `stub` exports may satisfy loader resolution but fail behaviorally at runtime.
- Locale/encoding paths are especially regression-prone across different host libc behaviors.

### Study notes
- Treat this file as generated-like ABI inventory; grouping by internal alias prefix (`basic_string_`, `basic_streambuf_`, `ctype_`) is the fastest way to audit implementation completeness.
- For validation, prioritize:
  1. non-stubbed status of commonly hit stream/string methods,
  2. cross-arch signature parity,
  3. wide-char + locale conversion correctness (`mbrtowc/wcrtomb`, `numpunct`, `ctype`).
