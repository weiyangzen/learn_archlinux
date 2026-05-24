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
