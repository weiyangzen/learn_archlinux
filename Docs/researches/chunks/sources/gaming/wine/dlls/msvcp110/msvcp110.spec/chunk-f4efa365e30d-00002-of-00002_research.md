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
