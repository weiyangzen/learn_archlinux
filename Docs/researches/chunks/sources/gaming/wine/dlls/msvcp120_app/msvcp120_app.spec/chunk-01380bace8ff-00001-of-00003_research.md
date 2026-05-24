### `sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec` (chunk `chunk-01380bace8ff-00001-of-00003`)

**Purpose**
- Export-definition file for Wine’s `msvcp120_app` shim layer.
- Declares a very large MSVC++ ABI surface (mostly mangled C++ symbols) and maps each symbol to either:
  - a forward to `msvcp120.<symbol>`, or
  - a `stub` placeholder, or
  - an `extern` data export.

**Important symbols / configuration patterns**
- Per-arch export entries: `-arch=arm`, `-arch=i386`, `-arch=win64`.
- ABI/calling-convention mapping: `cdecl`, `thiscall`, plus return-width flags like `-ret64`.
- Heavy STL/iostream/locale facet coverage:
  - `basic_ios`, `basic_istream`, `basic_ostream`, `basic_iostream`, `basic_streambuf`
  - locale facets (`ctype`, `codecvt`, `num_get`, `num_put`, `time_get`, `time_put`)
  - helper internals (`_Locinfo`, `_Locimp`, `_Lockit`, `_Pad`, `_Timevec`)
- Concurrency runtime symbols:
  - `_Concurrent_queue_base_v4`, `_Concurrent_vector_base_v4`, related internal methods.
- Filesystem/TR2 symbols:
  - `_Copy_file`, `_Open_dir`, `_Read_dir`, `_Make_dir`, `_Last_write_time`, `_File_size`, etc.
- Data/metadata exports include vtables and globals (`??_7...`, `??_8...`, `_Ptr_cout`, `_Ptr_cin`, placeholders `_1.._20`).

**Dependencies**
- Primary dependency is `msvcp120` (most entries forward directly there).
- Depends on Wine PE export loader behavior and strict C++ name mangling compatibility.
- Depends on architecture-specific ABI correctness for ARM/x86/x64.

**Integration role**
- Acts as an ABI compatibility contract for App-targeted VC++ runtime consumers.
- Bridges apps expecting `msvcp120_app` exports to Wine’s available implementation paths.
- Provides graceful partial coverage via stubs where full implementation is missing.

**Risks**
- High breakage risk from `stub` entries: unresolved runtime behavior in real applications.
- ABI mismatch risk if signature/calling convention/ret-width is wrong on any arch.
- Large surface area increases regression risk when syncing with upstream MSVC symbol sets.
- Commented-out exports (e.g., some `time_get/time_base` entries) indicate known gaps/inconsistencies.

**Study notes**
- This chunk is dominated by constructors/destructors/operators for stream and locale machinery plus internal helper functions.
- Distinguish three export styles when auditing:
  1. forwarded (`... msvcp120.<sym>`),
  2. stubbed (`@ stub ...`),
  3. data externs (`@ extern ...`).
- For compatibility triage, prioritize non-forwarded stubs in iostream/time/locale/concurrency paths, since these are common runtime touchpoints.
