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
