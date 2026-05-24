# Research: sources/gaming/wine/dlls/msvcp110/msvcp110.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp110/msvcp110.spec`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp110/msvcp110.spec/chunk-f4efa365e30d-00001-of-00002_research.md` |
| 2 | 262144-487566 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp110/msvcp110.spec/chunk-f4efa365e30d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f4efa365e30d-00001-of-00002`

### `sources/gaming/wine/dlls/msvcp110/msvcp110.spec` (chunk `00001/00002`)

**Purpose**
- Wine `.spec` export map for `msvcp110.dll` (MSVC++ 11 runtime).
- Declares exported C++ symbols (mangled names), calling conventions, arch variants, and whether each symbol is implemented, forwarded to helper functions, or stubbed.

**Important symbols/configuration observed**
- Entry types:
  - `@ cdecl` / `@ thiscall`: concrete exports mapped to internal Wine symbol names (e.g., `basic_istream_char_read_int`, `_Locinfo_ctor_cstr`).
  - `@ stub`: export exists but functionality is not implemented.
  - `@ extern`: exported data/vtables (e.g., `cout`, `cin`, locale/time facet vtables, placeholder objects).
- ABI controls:
  - `-arch=arm|i386|win64|win32` per symbol.
  - `-ret64` for 64-bit return on 32-bit ABI boundaries.
  - `-norelay` for exception-heavy/internal calls (`_Rethrow_future_exception`).
- Heavy symbol groups in this chunk:
  - iostream/streambuf (`basic_ios`, `basic_istream`, `basic_ostream`, `basic_iostream`), including many `operator<<` / `operator>>` overloads.
  - locale facets (`ctype`, `codecvt`, `num_get`, `num_put`, `time_get`, `time_put`, `_Locinfo`, `locale::_Locimp`).
  - STL runtime internals (`_Container_base12`, iterator orphan/swap helpers, lock/init helpers).
  - Concurrency runtime internals (`_Concurrent_queue_base_v4`, `_Concurrent_vector_base_v4`, `agent`-related stubs).
  - TR2 filesystem/sys wrappers (`_Stat`, `_Open_dir`, `_Read_dir`, `_Copy_file`, `_Symlink`, etc. for narrow/wide).

**Dependencies**
- Depends on matching implementations in Wine’s `msvcp110` C/C++ sources (the aliases at line ends are the binding targets).
- External runtime/system coupling implied by exports:
  - C runtime/stdio (`_Fiopen`, `_iobuf`),
  - filesystem/time/thread primitives (TR2 sys APIs, lock/mutex helpers),
  - C++ exception/error mapping (`_X*`, `_Throw_*`, `_Syserror_map`, `_Winerror_map`).

**Integration role**
- Compatibility contract layer: this file is the ABI surface applications link/load against.
- Bridges MSVC-mangled binary interface to Wine’s internal symbol names, per-architecture.
- Data exports (global streams, vtables, placeholder objects) are as important as functions for C++ binary compatibility.

**Risks**
- High ABI fragility: wrong calling convention/parameter shape breaks app behavior silently.
- Large stub footprint in core areas (notably some `time_get`, concurrency, error helpers) can cause runtime feature gaps.
- Arch skew risk: symbol implemented on one arch but stubbed/missing on another.
- Mangled-name precision risk: tiny mismatch prevents dynamic resolution.
- This chunk ends mid-entry (`@ cdecl`), so full file review is required before conclusions on completeness.

**Study notes**
- Use alias names (final token per line) to locate concrete implementation quickly.
- Prioritize non-stub hot paths first:
  1. stream extraction/insertion (`??5`/`??6` operators),
  2. locale/num/time parsing/formatting,
  3. TR2 filesystem wrappers,
  4. concurrency vector/queue internals.
- Track commented-out exports (`# extern ...`) as potential intentional omissions/known gaps.

### Chunk 2: `chunk-f4efa365e30d-00002-of-00002`

## `sources/gaming/wine/dlls/msvcp110/msvcp110.spec` (chunk `00002/00002`)

### Purpose
This chunk is the export-definition tail for Wine’s `msvcp110` shim. It maps MSVC-mangled C++ STL/runtime symbols to Wine internal entrypoints, with per-architecture ABI annotations (`arm`, `i386`, `win64`) and implementation status (`cdecl/thiscall`, `stub`, `extern`).

### Important symbols/configuration
- Heavy coverage of STL locale/IO facets:
  - `codecvt_*` (`in/out/unshift/length`)
  - `ctype_*` (`is`, `scan_is/not`, `tolower/toupper`, `widen/narrow`)
  - `num_get_*`, `num_put_*`, `time_get_*`, `time_put_*`
- Broad `basic_streambuf/basic_ios/basic_istream/basic_ostream/ios_base` API surface:
  - buffering (`setg/setp`, `sgetc/sputc/xsgetn/xsputn`)
  - state/format (`flags`, `setf/unsetf`, `precision`, `width`, `exceptions`, `setstate`)
  - positioning (`seekg/seekp`, `pubseekoff/pubseekpos`, `tellg/tellp`)
- Runtime globals and locale IDs exported via `extern` (e.g., `wcin/wcout/wcerr`, facet `id` objects).
- Concurrency and CRT-low-level exports:
  - thread/mtx/cnd APIs (`_Thrd_*`, `_Mtx_*`, `_Cnd_*`)
  - conversion helpers (`_Stod/_Stoll/_Stoul*`)
  - FP classification/scaling helpers (`_Dtest`, `_FDtest`, `_Dscale`, etc.), with many still `stub`.
- Commented-out (`# extern`) entries indicate intentionally omitted/unimplemented exports.

### Dependencies
- Depends on implementation symbols named on the right side (e.g., `basic_streambuf_char_xsputn`), likely implemented in `msvcp110` C sources.
- Relies on Wine CRT/threading/time/locale infrastructure for `_Thrd_*`, `_Mtx_*`, `_Cnd_*`, wide-char transforms, and collation.
- ABI correctness depends on architecture-specific calling conventions and return-width markers (`-ret64`).

### Integration role
- Acts as the ABI contract layer so Windows binaries linked against `msvcp110.dll` can resolve exact decorated symbols.
- Bridges C++ template-heavy MSVC names to stable C-style internal functions.
- Critical for app compatibility in games using iostream/locale formatting, parsing, and threading primitives.

### Risks
- Numerous `stub` exports (notably parts of `Concurrency::agent`, some FP helpers, some `time_get` variants) can cause runtime feature gaps or crashes in edge paths.
- ABI drift risk: wrong calling convention/parameter shape in spec vs implementation can silently corrupt state.
- Dual “old/new” overload exports (e.g., `pubseekoff/pubseekpos` variants) increase compatibility complexity.
- Commented-out exports may break binaries expecting fuller MSVC surface.

### Study notes
- When debugging app failures, first verify:
  1. symbol exists for target arch,
  2. non-`stub` status,
  3. correct convention (`thiscall` vs `cdecl`) and width (`-ret64`).
- Prioritize tests around:
  - locale/time parsing/formatting (`time_get/time_put`),
  - stream positioning/buffer ops,
  - numeric parse/format conversions,
  - thread and mutex interop APIs.
- Compare this spec against adjacent `msvcp` versions to identify missing exports likely required by specific titles.
