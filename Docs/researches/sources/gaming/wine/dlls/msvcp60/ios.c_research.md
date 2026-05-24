# Research: sources/gaming/wine/dlls/msvcp60/ios.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp60/ios.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp60/ios.c/chunk-11ff031418b4-00001-of-00002_research.md` |
| 2 | 262144-425501 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp60/ios.c/chunk-11ff031418b4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-11ff031418b4-00001-of-00002`

## `sources/gaming/wine/dlls/msvcp60/ios.c` (CHUNK `11ff031418b4`, bytes `0-262144`)
### Purpose
Implements a large part of Wine’s `msvcp60` iostream runtime ABI in C: `ios_base`, `basic_ios`, `basic_streambuf`, `basic_filebuf`, `basic_stringbuf`, `basic_ostream`, and `basic_istream` for both `char` and `wchar_t` variants, with MSVC-compatible symbols/signatures.

### Important symbols and configuration
- Global runtime state:
  - `ios_base_Index` (`xalloc` counter)
  - `ios_base_Sync` (`sync_with_stdio` state)
- Core internal types/enums:
  - `fpos_int` (stream position/state tuple)
  - `basic_filebuf__Initfl`, `basic_stringbuf_state`, `strstreambuf__Strstate`
- ABI plumbing:
  - Extensive `DEFINE_THISCALL_WRAPPER(...)` exports
  - Hand-built vbtable arrays for virtual inheritance layout
  - RTTI definitions via `DEFINE_RTTI_DATA(...)`
  - Assembled vtables via `__ASM_VTABLE(...)`
- Open-mode translation:
  - `_Fiopen_wchar()` maps `OPENMODE_*` bitmasks to CRT mode strings (`"r"`, `"w+"`, `"ab"`, etc.), including `_Nocreate`, `_Noreplace`, `ate`, `binary`.

### Dependencies
- Wine/Windows infra: `msvcp.h`, `wine/debug.h`, Win32 APIs (`MultiByteToWideChar`).
- CRT internals: `FILE`, `_wfsopen`, `setvbuf`, `fseek/fgetpos`, `ungetc/ungetwc`.
- MSVCP facet/runtime helpers:
  - `locale_*`, `codecvt_*`, `ctype_*`, `num_put_*`, `num_get_*`
  - `MSVCP_basic_string_*`, `operator_new/delete`, `_Lockit`.

### Integration role
This file is the core iostream compatibility layer for `msvcp60` in Wine. Native Windows binaries (including games/tools using old MSVC runtimes) depend on these mangled exports, object layouts, and stream semantics matching Microsoft behavior closely enough to avoid ABI/runtime breakage.

### Risks and gaps visible in this chunk
- Multiple intentional stubs/partial behavior:
  - `ios_base_Addstd` is `FIXME` stub.
  - `basic_ios_*_init(..., isstd)` logs standard streams as not handled.
  - Base `basic_streambuf` virtuals often default to `EOF`/`WEOF` or no-op.
- Non-portable CRT coupling:
  - `basic_filebuf_char__Init` binds directly to `FILE` internals (`_base/_ptr/_cnt`), making behavior CRT-implementation-sensitive.
- Duplication risk:
  - Near mirror implementations for `char`/`wchar_t`; bug fixes must be kept in sync manually.
- Spec/behavior caveat explicitly noted:
  - `basic_ostream_*_flush` comments say implementation does not fully match C++ spec.
- Chunk is incomplete:
  - Ends mid-symbol (`getline` template overload), so later stream/iostream parts are not visible yet.

### Study notes
- Read in layers for comprehension:
  1. ABI scaffolding (vbtable/RTTI/vtable blocks),
  2. `basic_streambuf` primitives,
  3. `basic_filebuf` and `basic_stringbuf` overrides,
  4. `ios_base` state/exception/callback machinery,
  5. `basic_ios` + `ostream/istream` sentry/formatted I/O logic.
- Pay attention to how sentry helpers gate state changes and tie/flush behavior.
- For debugging regressions, start from `*_underflow/overflow/seek*` and `ios_base_clear/setstate/exceptions` paths, since most higher-level operators funnel through them.

### Chunk 2: `chunk-11ff031418b4-00002-of-00002`

## `sources/gaming/wine/dlls/msvcp60/ios.c` (chunk `11ff031418b4-00002-of-00002`)

### Purpose
Implements a large part of Wine’s `msvcp60` iostream runtime surface for MSVC ABI compatibility, especially:
- `basic_istream` extraction/getline/read paths (`char` and `wchar_t`)
- stream class construction/destruction for file/string/strstream families
- classic manipulators (`setprecision`, `setw`, `setiosflags`, `resetiosflags`, `setbase`)
- global standard stream object lifecycle (`cin/cout/cerr/clog` and wide counterparts)

### Important Symbols / Configuration
- State handling: pervasive use of `IOSTATE_goodbit/failbit/eofbit/badbit` via `basic_ios_*_setstate`.
- Sentry flow: `basic_istream_*_sentry_create/destroy` gates most extraction behavior.
- Width/format behavior: `ios_base_width_get/set`, flags (`FMTFLAG_*`), locale facets (`ctype_*`, `num_get_*`).
- ABI glue: many `DEFINE_THISCALL_WRAPPER(...)` functions and decorated symbol comments map to MSVC mangled exports.
- Virtual inheritance offsets: helper casts like `*_to_basic_ios`, `*_from_basic_ios`, `*_get_basic_ios` rely on vbtable offsets.
- Open modes: `OPENMODE_in/out/app`, plus old overload shims (`*_open_old`).
- Legacy `strstreambuf` flags: `STRSTATE_Dynamic`, `STRSTATE_Allocated`, `STRSTATE_Frozen`, `STRSTATE_Constant`.

### Dependencies
- Internal runtime components: `basic_ios_*`, `basic_streambuf_*`, `basic_filebuf_*`, `basic_stringbuf_*`, `basic_string_*`, `locale`, `ctype`, `num_get`, allocation (`operator_new/delete`), RTTI init macros.
- C stdio integration for globals: `stdin/stdout/stderr`.
- Other parts of `ios.c`/module likely define shared vtables, vbtable arrays, and helper methods called here.

### Integration Role
This chunk is the “plumbing” layer that wires high-level C++ stream APIs to Wine’s low-level buffer/file abstractions while preserving MSVC object layout and calling conventions. It also performs process-level iostream bootstrap/teardown (`init_io`/`free_io`) and ensures standard streams/manipulators behave close to native MSVCP60.

### Risks / Fragility
- ABI/layout sensitivity: vbtable offset math is brittle; small struct/layout drift will corrupt casts.
- State-bit fidelity: subtle differences in when `failbit/eofbit` are set can break app compatibility.
- Locale/facet correctness: extraction logic depends on facet behavior for whitespace and numeric parsing.
- Memory ownership in `strstreambuf`: dynamic/frozen/allocated transitions are error-prone (leak/double-free risk).
- Initialization order/global lifetime: `ios_base_Init__Init_cnt` and `_Winit__Init_cnt` counters must match real constructor/destructor sequencing.

### Study Notes
- Read this chunk by families: `istream` ops -> stream class ctors/dtors -> `strstreambuf` internals -> globals/init.
- Compare `char` and `wchar_t` twins to spot intended symmetry and any accidental divergence.
- For behavior validation, focus on edge cases: empty input, delimiter handling, width-limited reads, EOF transitions, `seek` on `strstreambuf`, and stream open failures.
- Treat wrapper signatures + mangled-name comments as compatibility contracts, not incidental comments.
