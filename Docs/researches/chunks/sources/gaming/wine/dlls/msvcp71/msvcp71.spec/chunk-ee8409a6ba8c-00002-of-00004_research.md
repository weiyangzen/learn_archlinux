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
