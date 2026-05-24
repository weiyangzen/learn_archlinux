# Research: sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec/chunk-01380bace8ff-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec/chunk-01380bace8ff-00002-of-00003_research.md` |
| 3 | 524288-680352 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec/chunk-01380bace8ff-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-01380bace8ff-00001-of-00003`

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

### Chunk 2: `chunk-01380bace8ff-00002-of-00003`

## CHUNK: `sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec` (bytes 262144–524288)

### Purpose
This chunk is an export table segment for `msvcp120_app`, mapping many decorated MSVC++ runtime symbols to `msvcp120` implementations, plus explicit `stub` and `extern` entries. It is ABI-surface plumbing, not algorithmic code.

### Important symbols/configuration seen
- Export directives are architecture/calling-convention specific:
  - `-arch=win32/win64/i386/arm`
  - `cdecl`, `thiscall`, `-ret64`, `-norelay`
- Forwarders to `msvcp120.?...` dominate (e.g. `@ cdecl ... msvcp120.?symbol...`).
- `stub` exports indicate intentionally unimplemented symbols (examples: `_Throw_Cpp_error`, multiple `time_get<...G...>`/`move`/`agent` methods).
- `extern` exports expose runtime globals/facet IDs:
  - streams: `std::cin`, `std::cout`, `std::cerr`, `std::clog`
  - locale facet IDs: `codecvt`, `ctype`, `collate`, `num_get`, `num_put`, `time_get`, `time_put`, `numpunct`, etc.
- `# extern` commented-out lines indicate intentionally disabled/unexported entries in this spec segment.

### Dependency picture
- Hard dependency on `msvcp120` for actual behavior (this file mostly forwards to it).
- Depends on exact MSVC name-mangled symbol spellings and per-arch ABI signatures.
- Wine loader/spec infrastructure depends on these declarations to expose DLL exports correctly.

### Integration role
- Acts as a compatibility façade for a very large part of the C++ runtime surface:
  - iostream core (`get`, `getline`, `ignore`, `flush`, `copyfmt`, state/flags APIs)
  - locale/codecvt/ctype facets (`do_*`, `in/out`, `narrow/widen`, case conversion, classification)
  - numeric/time facets (`num_get`, `num_put`, `time_get`, `time_put` families)
  - filesystem-style `std::tr2::sys` helpers (`_Rename`, `_Stat`, `_Statvfs`, `_Symlink`, `_Unlink`, `_Remove_dir`)
  - exception helpers (`_Xbad_alloc`, `_Xruntime_error`, etc.)
  - some Concurrency Runtime hooks.

### Risks
- Any signature/calling-convention mismatch can cause hard ABI breakage/crashes.
- Large stubbed areas may fail apps that require those exact runtime paths.
- High maintenance burden: symbol list drift vs native runtime updates is likely.
- Commented-out `extern` entries can create subtle missing-symbol behavior for specific apps/locales/char-type paths.

### Study notes
- Treat this as an ABI contract file; correctness is in export presence + exact prototype metadata.
- Investigate by symbol family, not line-by-line:
  - `do_*` (virtual facet internals) vs public wrappers (`get`, `put`, `in`, `out`, etc.)
  - char-type variants: `D` (char), `G` (short/wchar-like ABI variant), `_W` (wide).
- For compatibility triage, prioritize:
  1. non-stub exports used by target app,
  2. stubbed symbols in app call traces,
  3. arch-specific discrepancies (i386 `thiscall` vs win64 `cdecl` forms).

### Chunk 3: `chunk-01380bace8ff-00003-of-00003`

## CHUNK: `sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec` (bytes 524288–680352)

**Purpose**
- This chunk is an export map segment for `msvcp120_app`, not implementation code.
- It declares many C++ ABI-level exports (mostly `std::` iostream/locale/ctype/thread/runtime helpers) and forwards most of them to `msvcp120.*` symbols.
- It appears to be the tail portion of the spec (chunk `00003-of-00003`), covering symbols from `overflow/...` through `xtime_get`.

**Important symbols/configuration patterns**
- Architecture-specific calling conventions are explicit per export: `-arch=arm`, `-arch=i386` (`thiscall` heavy), `-arch=win64`.
- ABI details are encoded in decorators such as `-ret64`, `extern`, `stub`, and `-norelay`.
- Heavy template-surface coverage for stream/locale classes:
  - `basic_streambuf` methods (`overflow`, `underflow`, `uflow`, `setg/setp`, `sgetn/sputn`, `seekoff/seekpos`, etc.).
  - `basic_istream`/`basic_ostream` operations (`read`, `write`, `seekg/seekp`, `tellg/tellp`, `putback`, `sync`, `ws`).
  - `ios_base` state/config APIs (`setf`, `unsetf`, `setstate`, `width`, `precision`, `xalloc`, `sync_with_stdio`).
  - Locale facets (`ctype::{tolower,toupper,widen,scan_is,scan_not}`, `codecvt::unshift`, `time_put::put`, `num_put::put`).
- Character-type variants are repeated across `char`/`wchar_t` families via mangled forms (`D`, `G`, `_W`).
- Concurrency and CRT-like low-level exports are included: `_Mtx_*`, `_Cnd_*`, `_Thrd_*`, `_Call_once*`, `xtime_get`, `_Xtime_*`.
- Several entries are explicitly `stub` (unimplemented here), and many constants/globals are `extern` (`wcout`, `wcin`, numeric constants like `_Inf`, `_Nan`, etc.).
- Some lines are commented with `# extern ...`, suggesting intentionally omitted/disabled exports in this spec view.

**Dependencies**
- Primary dependency is `msvcp120` as the implementation target for forwarded symbols.
- Depends on Wine’s `.spec` export mechanism and PE loader behavior for ABI/calling-convention correctness.
- Runtime behavior also depends on availability/quality of underlying CRT/thread/locale support for forwarded low-level helpers.

**Integration role**
- Acts as ABI-compatibility glue so binaries targeting `msvcp120_app` resolve expected MSVC 12 runtime exports while reusing Wine’s `msvcp120` implementation.
- Bridges higher-level STL surface and lower-level C runtime/thread primitives in one export layer.
- Ensures per-architecture symbol shape compatibility without duplicating full implementations in `msvcp120_app`.

**Risks**
- `stub` exports are high risk for runtime failures when applications hit those code paths.
- Signature or calling-convention drift across architectures (especially `thiscall` vs `cdecl`, and `-ret64`) can cause hard-to-debug crashes/corruption.
- Data symbol (`extern`) ABI mismatches are risky, especially for global iostream objects and floating-point classification constants.
- Commented-out `# extern` entries may indicate missing ABI surface relative to some consumers.
- Since this is a partial chunk, completeness of related export families must be validated against full file/module expectations.

**Study notes**
- Treat this file as an ABI contract ledger, not behavior source.
- Prioritize auditing `stub` and commented-out exports first; they represent likely compatibility gaps.
- When debugging app failures, map failing mangled name to this spec entry, then verify arch-specific signature and forward target in `msvcp120`.
- For stream/locale issues, cluster by family (`basic_streambuf`, `basic_ios`, `ctype`, `codecvt`) to spot missing overload variants quickly.
