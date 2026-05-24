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
