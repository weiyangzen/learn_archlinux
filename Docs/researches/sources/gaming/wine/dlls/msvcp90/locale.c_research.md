# Research: sources/gaming/wine/dlls/msvcp90/locale.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp90/locale.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/locale.c/chunk-270509d243fe-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/locale.c/chunk-270509d243fe-00002-of-00003_research.md` |
| 3 | 524288-538619 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/locale.c/chunk-270509d243fe-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-270509d243fe-00001-of-00003`

### `sources/gaming/wine/dlls/msvcp90/locale.c` (CHUNK `00001/00003`)

**Purpose**
- Implements a large part of MSVC STL locale runtime behavior for Wine’s `msvcp90` layer.
- Bridges C++ locale facets (`collate`, `ctype`, `codecvt`, `numpunct`, `num_get`) to CRT/WinNLS primitives.

**Important Symbols / Configuration**
- Heavy ABI/version gating via `_MSVCP_VER`:
  - Type aliases (`basic_string_char` vs `_Yarn_char`), locale-name handling, structure layouts, and vtable slot offsets.
  - i386 return-value workarounds for small structs (`_Getcoll`, `_Getcvt`).
- Core globals:
  - `locale_id__Id_cnt`, `global_locale`, `locale__Locimp__Clocptr`, `lazy_facets`.
- Locale/facet lifecycle:
  - `locale_facet_ctor/_Incref/_Decref`, `locale_facet_register`, vector dtors.
- Locale snapshot helper:
  - `_Locinfo` captures/restores process locale via `setlocale`, exposes `_Getcoll/_Getctype/_Getcvt/_Getdateorder/_Getdays/_Getmonths`.
- Parsing/conversion helpers:
  - `_Mbrtowc`, `_Wcrtomb`, `_Tolower`, `_Toupper`, `_Stodx/_Stollx/_Stoulx`, etc.
- Facets covered in this chunk:
  - `collate<char,wchar,short>`
  - `ctype<char,wchar,short>`
  - `codecvt<char,char,wchar/short>` and partial `codecvt<char16_t>` / `codecvt<char32_t>` (many stubs)
  - `numpunct<char,wchar,short>`
  - `num_get<wchar/short>` and start of `num_get<char>`

**Dependencies**
- CRT: `setlocale`, `localeconv`, `strtod`, `_strtoi64`, `_strtoui64`, `_errno`, ctype/wctype helpers.
- Win32 NLS: `CompareStringA/W/Ex`, `GetLocaleInfoW/Ex`, `LocaleNameToLCID`, `MultiByteToWideChar`, `WideCharToMultiByte`, `GetCPInfo`, `GetStringTypeW`.
- Wine/MSVCP internals: `_Lockit`, `operator_new/delete`, STL string wrappers, streambuf iterators, `wine/list`, `wine/debug`.

**Integration Role**
- Acts as compatibility glue so Windows C++ binaries using locale facets behave correctly under Wine.
- Supplies facet objects on demand (`*_use_facet`, `*_Getcat`) and wires locale-aware parsing/case/conversion into iostream-style flows.

**Risks / Gaps**
- Many explicit `FIXME`/stub implementations:
  - `collate::*transform`, several `codecvt<char16_t>` methods, most `codecvt<char32_t>`, `num_get_short_do_get_ushort`, others.
- `_Locinfo` uses `setlocale(LC_ALL, ...)` globally; process-wide locale mutation can be fragile under concurrency despite `_Lockit`.
- Static singleton fallback facets (`static obj` in `*_use_facet`) may create subtle locale-mismatch behavior after first initialization.
- Complex grouping/exponent parsing paths (`num_get__Getffld`, `num_get__Getifld`) are correctness-sensitive.

**Study Notes**
- Read this file with `_MSVCP_VER` in mind first; behavior and ABI surface differ substantially by version.
- Focus review on:
  1. `*_use_facet` lazy-init + refcount paths.
  2. `_Mbrtowc/_Wcrtomb` state handling and error returns.
  3. Numeric field scanners (`_Getffld`, `_Getifld`) and grouping validation.
- This chunk ends mid-function (`num_get_char__Getffld`), so full parsing behavior is incomplete until chunks `00002/00003` and `00003/00003`.

### Chunk 2: `chunk-270509d243fe-00002-of-00003`

## `sources/gaming/wine/dlls/msvcp90/locale.c` (chunk `262144-524288`)

- **Purpose in this chunk**
  - Implements a large middle section of Wine’s MSVCP locale/facet layer: numeric parsing/formatting (`num_get`, `num_put`), time parsing/formatting (`time_get`, `time_put`), and locale implementation plumbing (`locale::_Locimp` creation/copy/facet wiring).
  - Provides char/wchar/short-specialized facet variants and version-specific ABI shims.

- **Important symbols and configuration**
  - Version gates: heavy `_MSVCP_VER` branching changes vtable slot indices, signatures, and conversion behavior.
  - Numeric input helpers: `num_get_char__Getifld` (base detection, grouping validation, sign handling), plus typed `do_get` wrappers using `_Stolx/_Stoulx/_Stollx/_Stoullx/_Stodx/_Stofx`.
  - Numeric output helpers: `num_put_*__Ifmt`, `num_put_*__Ffmt`, `num_put_*__Iput`, internal float-format helpers (`num_put_char_fput`, `num_put__fput`).
  - Time parse/format helpers: `time_get_*__Getint`, `time_get_*__Getfmt`, `time_get_*_do_get_*`, `time_put_*_do_put`, longest-token matching for month/day names.
  - Locale core: `locale__Locimp_*` ctor/dtor/copy/add-facet/makeloc, `locale__Init`, `locale_global`, `locale__Getfacet`.
  - State/flags: `FMTFLAG_*`, `IOSTATE_failbit/eofbit`, `DATEORDER_*`, category masks from `LC_*`.

- **Dependencies**
  - Internal runtime/facet infra: `_Locinfo`, `_Lockit`, `locale_facet` refcount calls, `operator_new/delete`, iterator wrappers, `MSVCP_basic_string_*`.
  - CRT/locale utilities: `_Strftime`, `_Stolx` family, `localeconv`, ctype/numpunct facets.
  - Win32 APIs: `MultiByteToWideChar`, `WideCharToMultiByte`, `LCMapStringW`, `LocaleNameToLCID`, `setlocale`.

- **Integration role**
  - Acts as glue between C++ iostream locale facets and Wine’s CRT/Win32 locale services.
  - `locale__Locimp__Makexloc/Makewloc/Makeushloc` assemble facet sets by category and optional donor locale; this is central to `std::locale` construction/merge/global switching.
  - ABI compatibility is maintained by explicit vtable-slot dispatch macros and `DEFINE_THISCALL_WRAPPER` wrappers.

- **Risks and gaps**
  - Multiple explicit stubs/semistubs: `num_get_char__Getffldx`, `MSVCP_num_get_char__Hexdig`, `num_put_*__Putgrouped`, `num_put_*__Fput`, `locale__Locimp__Clocptr_func`, locale comparison/assignment operators, and “missing facets” comments in make-loc paths.
  - Date parsing hard-limit noted: years effectively constrained to `[1900..2035]` logic path.
  - Buffer/overflow edge risks: many fixed-size temp buffers (`tmp[25]`, `tmp[32]`, `buf[64]`), manual memmove grouping insertion, and partial overflow handling delegated elsewhere.
  - Behavior divergence risk across `_MSVCP_VER` due to differing virtual slot layouts and conversion paths.
  - Static cached facet objects (`static obj`) and global locale mutation are lock-protected but lifecycle/reference interactions are complex and easy to regress.

- **Study notes**
  - Follow parse pipeline: `do_get(type)` -> field extractor (`Getifld`/`Getffld`) -> `_Sto*` conversion -> `IOSTATE` updates.
  - Follow format pipeline: `do_put(type)` -> `sprintf` with generated format -> grouping/decimal rewrite -> width/padding emission.
  - Compare char vs wchar implementations side-by-side; many are structurally mirrored, useful for auditing parity bugs.
  - Treat this chunk as mid-file: starts in numeric parsing logic and ends inside RTTI/vtable declarations; full correctness needs adjoining chunks for complete symbol context.

### Chunk 3: `chunk-270509d243fe-00003-of-00003`

## `sources/gaming/wine/dlls/msvcp90/locale.c` (chunk `00003/00003`)

### Purpose
This chunk is the locale runtime wiring layer: it declares ABI-accurate vtables for many C++ locale facets (ctype/codecvt/numpunct/num_get/num_put/time_get/time_put variants), then initializes RTTI metadata and tears locale state down at shutdown.

### Important symbols and configuration
- `__ASM_VTABLE(...)` + `VTABLE_ADD_FUNC(...)`
  - Builds facet vtables in strict slot order for MSVCP compatibility.
  - Heavy `_MSVCP_VER` branching changes slots across CRT versions (notably `>=110`, `>=140`, and `90..100`).
- `init_locale(void *base)`
  - Calls `INIT_RTTI(...)` for all locale-related classes/facets, including version-gated `codecvt_char16` / `codecvt_char32`.
- `free_locale(void)`
  - Frees global locale objects and lazily created facets.
  - Uses `LIST_FOR_EACH_ENTRY_SAFE` over `lazy_facets`.
  - Refcount path: `call_locale_facet__Decref(iter->fac)` then conditional `call_locale_facet_vector_dtor(iter->fac, 1)`.

### Dependencies
- Internal runtime macros/helpers: `__ASM_BLOCK_END`, `INIT_RTTI`, list macros, `operator_delete`.
- Locale globals and facet storage not shown here but referenced directly:
  - `global_locale`, `classic_locale`, `lazy_facets`.
- Virtual-call trampolines (`call_locale_facet__Decref`, `call_locale_facet_vector_dtor`) and facet dtors/operations defined elsewhere in file/module set.

### Integration role
- Acts as the ABI boundary glue between Wine’s msvcp implementation and Windows-expected C++ locale facet layouts.
- `init_locale` is startup registration; `free_locale` is shutdown cleanup. Together they bracket locale subsystem lifecycle.

### Risks
- Vtable slot/order drift is high-risk: wrong ordering or wrong version gating can cause silent ABI corruption/crashes.
- Refcount/destructor sequencing in `free_locale` is correctness-critical; mismatch can leak or double-destroy facets.
- `num_get_*` / `num_put_*` repeated `*_do_get_double` / `*_do_put_double` entries are likely intentional overload-slot mapping; changing them without ABI proof is dangerous.

### Study notes
- Verify each `__ASM_VTABLE` against corresponding MSVCP version symbol maps/tests before edits.
- Track `_MSVCP_VER` matrix carefully; this code is compatibility-first, not style-first.
- If debugging locale issues, start with:
  1. facet vtable slot alignment,
  2. RTTI registration completeness in `init_locale`,
  3. lazy facet lifetime/refcount behavior in `free_locale`.
