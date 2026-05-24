# Research: sources/gaming/wine/dlls/msvcp100/msvcp100.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp100/msvcp100.spec`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp100/msvcp100.spec/chunk-f41c0c7b9bc3-00001-of-00002_research.md` |
| 2 | 262144-495102 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp100/msvcp100.spec/chunk-f41c0c7b9bc3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f41c0c7b9bc3-00001-of-00002`

## Chunk: `sources/gaming/wine/dlls/msvcp100/msvcp100.spec` (bytes 0–262144)

- **Purpose**
  - This `.spec` chunk is an export map for Wine’s `msvcp100` (MSVC++ 2010 runtime) DLL.
  - It binds mangled MSVC C++ symbols to Wine implementation entrypoints, with per-architecture calling conventions and signatures.

- **Important symbols / configuration patterns**
  - Export line patterns encode ABI details:
    - `@ cdecl|thiscall ... -arch=i386|win64|arm ... alias`
    - `@ stub ...` means exported but not implemented.
    - `@ extern ...` means symbol is provided as external data/object (vtables, globals).
  - Large coverage of STL/iostream/locale internals:
    - `basic_ios/basic_istream/basic_ostream/basic_iostream/basic_streambuf`
    - locale facets (`ctype`, `codecvt`, `num_get`, `num_put`, `time_get`, `time_put`)
    - `ios_base`, `_Locinfo`, `locale::_Locimp`, `numeric_limits`.
  - ABI surface includes constructors/destructors/operators (`??0`, `??1`, `??4`, `??5`, `??6`) and virtual infrastructure (`vtable`, `vbtable`, vbase dtors).
  - Character-type matrix appears in three families (`D`, `G`, `_W`) across most facets/streams.
  - Concurrency Runtime symbols are present (`_Concurrent_queue_base_v4`, `_Concurrent_vector_base_v4`, `agent`, `NFS_*`, threading helpers).
  - Some exports are intentionally commented out (`# extern ...`), signaling known omissions.

- **Dependencies implied by this chunk**
  - Depends on matching implementations in Wine’s `msvcp100` source (entrypoint aliases must exist).
  - Depends on CRT/locale/thread primitives beneath STL internals (`_Mutex`, `_Lockit`, stdext thread mutex helpers, locale globals).
  - Depends on strict MSVC ABI compatibility per architecture and calling convention.

- **Integration role**
  - Acts as the ABI contract between Windows binaries and Wine’s runtime implementation.
  - Enables C++ binaries linked against `msvcp100.dll` to resolve mangled symbols exactly, including class layout-related artifacts (vtables/vbtables).

- **Risks**
  - High `stub` density means runtime failures are likely when applications hit unimplemented code paths (especially Concurrency/TR1/less-common facet paths).
  - Any signature/calling-convention mismatch can cause hard crashes or subtle corruption.
  - Partial or asymmetric char-type coverage (`D/G/_W`) can break apps depending on specific template instantiations.
  - Commented-out exports may create compatibility gaps for binaries expecting those exact symbols.

- **Study notes**
  - Treat this file as ABI inventory first, implementation guide second.
  - Prioritize non-stub high-traffic paths: iostream state ops, locale initialization, numeric parsing/formatting, lock/mutex lifecycle.
  - For follow-up diffing/testing, group symbols by subsystem:
    - stream core (`basic_*stream*`, `ios_base`)
    - locale facets (`ctype/codecvt/num_get/num_put/time_*`)
    - concurrency (`_Concurrent_*`, `agent`, `NFS_*`)
    - globals/metadata (`extern` vtables, `cin/cout/cerr`, locale globals).

### Chunk 2: `chunk-f41c0c7b9bc3-00002-of-00002`

### `sources/gaming/wine/dlls/msvcp100/msvcp100.spec` (chunk `f41c0c7b9bc3-00002-of-00002`)

**Purpose**
- This chunk is an ABI map for a large middle/late portion of `msvcp100` exports, not implementation code.
- It binds many C++ mangled MSVC symbols (iostream, locale facets, numeric limits, codecvt/ctype, streambuf, time facets, Concurrency agent APIs, CRT helper routines) to Wine-side entrypoints/stubs/externs.
- Primary goal is binary compatibility across architectures (`arm`, `i386`, `win64`, plus some `win32`-only entries).

**Important symbols / configuration patterns**
- Export entry format encodes:
  - Calling convention (`cdecl`, `thiscall`), sometimes `-ret64`, `-norelay`.
  - Per-arch decoration (`-arch=arm|i386|win64|win32`).
  - Mangled C++ symbol -> internal Wine symbol mapping.
- Dominant families in this chunk:
  - `std::num_put` / `std::num_get` overload matrices for char/wchar-like types and scalar types (`long`, `int64`, `double`, `bool`, pointers).
  - `std::time_get` / `std::time_put` (including format overloads), with notable `G` variant stubs.
  - `std::ctype` (`is`, `scan_is`, `tolower/toupper`, `widen/narrow`, `table`) and `std::codecvt` (`in/out/unshift/length`).
  - `basic_istream`, `basic_ostream`, `basic_streambuf`, `basic_ios`, `ios_base` method surfaces (`get`, `getline`, `seek*`, `tell*`, `setstate`, `flags`, `precision`, `width`, `rdbuf`, `imbue`, etc.).
  - `std::numeric_limits` static functions (`min/max/lowest/epsilon/infinity/quiet_NaN/signaling_NaN/round_error`) and many trait-like extern constants.
  - Global stream objects (`wcin/wcout/wcerr/wclog`, plus `G`/`_W` variants).
  - Legacy/CRT helpers (`_Stod/_Stoll/...`, `_Getctype`, `_Tolower`, `_Wcscoll`, etc.).
  - Concurrency `agent` methods (`start/status/...`) mostly as `stub`.
- `# extern ...` commented lines indicate intentionally omitted exports in this build/spec slice.

**Dependencies**
- Depends on matching implementations (or deliberate stubs) in Wine’s `msvcp100` DLL sources for every mapped alias.
- Strong dependency on MSVC ABI correctness:
  - Mangled names, overload resolution, return-width behavior (`-ret64`), and calling-convention correctness per arch.
- Locale/ctype/codecvt/time parsing and numeric conversion helpers rely on CRT-like backend functions (`_Get*`, `_Sto*`, `_Dtest/_Dscale`, etc.), some of which are stubs.

**Integration role**
- Acts as the compatibility contract between Windows binaries and Wine’s C/C++ runtime emulation.
- Bridges high-level STL/I/O API calls from applications into Wine-exported implementations.
- Central to loading/linking success for C++ apps built against MSVCP100, especially stream/locale heavy code.

**Risks**
- **Stubbed critical APIs**: Concurrency agent methods and several math/locale helpers can compile/link but fail behaviorally at runtime.
- **Partial facet coverage**: `time_get` `G` variants are stubbed while char/`_W` variants exist; mixed behavior possible depending on template instantiation path.
- **ABI fragility**: Any mismatch in calling convention, symbol signature, or `-ret64` handling can cause subtle corruption/crashes.
- **Type-variant complexity**: Parallel support for `D`, `G`, `_W` char families increases maintenance/error surface.
- **Commented-out externs**: Missing exports may break edge-case binaries expecting full MSVC surface.

**Study notes**
- Treat this file as an export index; verify behavior by tracing internal aliases (e.g., `num_put_char_put_long`) into implementation files.
- Prioritize audit of non-stub vs stub high-traffic APIs:
  - Streams (`get/read/write/seek/sync`), locale/ctype transforms, numeric parse/format paths.
- For compatibility triage, group failures by symbol family and char-type variant (`D`/`G`/`_W`) to spot template-surface gaps quickly.
- Cross-arch checks are mandatory; same logical API appears with different ABI shapes across `i386`/`win64`/`arm`.
