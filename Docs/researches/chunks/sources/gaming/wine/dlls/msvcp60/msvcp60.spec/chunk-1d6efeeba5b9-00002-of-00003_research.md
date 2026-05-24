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
