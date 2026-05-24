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
