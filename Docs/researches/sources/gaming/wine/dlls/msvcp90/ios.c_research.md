# Research: sources/gaming/wine/dlls/msvcp90/ios.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp90/ios.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/ios.c/chunk-606b6a4e50c2-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/ios.c/chunk-606b6a4e50c2-00002-of-00003_research.md` |
| 3 | 524288-634845 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp90/ios.c/chunk-606b6a4e50c2-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-606b6a4e50c2-00001-of-00003`

## `sources/gaming/wine/dlls/msvcp90/ios.c` (chunk 1/3)

### Purpose
Implements a large part of MSVC iostream runtime ABI in Wine (`msvcp90`), including object layouts, RTTI/vtables, and core behavior for `ios_base`, `basic_ios`, `basic_streambuf`, `basic_filebuf`, `basic_stringbuf`, and early `basic_ostream` methods for `char`/`wchar_t`/`short` traits variants.

### Important symbols and configuration
- Global runtime state: `ios_base_Index`, `ios_base_Sync`.
- ABI/version gates: `_MSVCP_VER`, `STREAMOFF_BITS`, `BASIC_IOS_VTORDISP`.
- Time/file enums and structs: `fpos_mbstatet`, `space_info`, `file_type`, `basic_filebuf__Initfl`, stringbuf/strstream state enums.
- Massive class-layout structs mirror MSVC object memory layout (including virtual inheritance via vbtable math).
- RTTI/vtable scaffolding via `DEFINE_RTTI_DATA`, `__ASM_VTABLE`, and version-dependent vtable slot macros (`CALL_VTBL_FUNC` offsets vary by `_MSVCP_VER`).

### Dependencies
- C runtime I/O and conversion: `FILE`, `fopen/_fsopen/_wfsopen`, `fseek/fgetpos/setvbuf`, `fputc/fgetwc/ungetc`.
- Locale/facet layer from msvcp runtime: `locale_*`, `codecvt_*`, `ctype_*`, `num_put_*`.
- Wine/Windows plumbing: `wine/debug.h`, `windef.h`, `winbase.h`, `winnls.h`.
- Runtime support: `operator_new/delete`, `_CxxThrowException`, `_Lockit`, mutex wrappers, `throw_failure`.

### Integration role
- Acts as ABI-compatibility core for C++ stream classes exported by `msvcp90.dll` in Wine.
- Bridges high-level stream ops to C stdio and locale codecvt transformations.
- Supports multiple MSVC generations in one codepath through extensive preprocessor branching and symbol signature variants (old/new mangled forms).

### Behavioral notes from this chunk
- Base `basic_streambuf` defaults are mostly no-op/stub-like (`underflow/overflow/pbackfail` return EOF/WEOF, `sync` returns 0, seek defaults to invalid `fpos`).
- `basic_filebuf` provides real file-backed behavior, including mode mapping in `_Fiopen/_Fiopen_wchar`, codecvt conversion paths, `open/close/sync/seek`.
- `basic_stringbuf` manages in-memory dynamic buffers with growth logic, read/write mode gating, and `str()` getters/setters.
- `ios_base` implements state/exception/format management, callback registry (`register_callback`), xalloc slots (`iword/pword`), locale handling, and `sync_with_stdio`.
- `basic_ios` initializes stream state/fill char/tie/rdbuf and delegates state semantics to `ios_base`.
- Early `basic_ostream<char>` operations shown: ctor/dtor, sentry-like lock/flush lifecycle, `put`, `write`, `seekp/tellp`, numeric insertion hooks.

### Risks and correctness concerns
- Many TODO/stub paths (`ios_base_Addstd`, default streambuf virtuals, exception TODO comments) may diverge from native MSVC edge behavior.
- Version-sensitive vtable slot offsets are fragile; any mismatch breaks ABI hard.
- Fixed temporary buffers in codecvt paths (`8`/`128` bytes) rely on fallback allocations or assumptions; partial-conversion edge cases are delicate.
- `basic_filebuf_*_seekpos` casts through `LONG` in places, which may truncate on large positions depending on platform/compiler ABI.
- Some operations intentionally shallow-copy internal pointers/state (e.g., `ios_base_swap/copyfmt` internals), requiring careful lifetime compatibility with MSVC semantics.

### Study notes
- Read this file as three layers: ABI layout/RTTI/vtables -> generic streambuf primitives -> concrete backends (`filebuf`, `stringbuf`) -> stream frontends (`ios_base/basic_ios/ostream`).
- Track call flow via `call_basic_*` macros; they encode virtual dispatch slot differences across `_MSVCP_VER`.
- Invalid seek/result sentinel pattern is consistent: `off=-1`, `pos=0`, zeroed mbstate.
- This chunk ends mid-`basic_ostream_char_print_int`; remaining formatted output/extraction logic is in later chunks.

### Chunk 2: `chunk-606b6a4e50c2-00002-of-00003`

## CHUNK Notes: `sources/gaming/wine/dlls/msvcp90/ios.c` (bytes `262144-524288`)

### Purpose
This chunk implements a large middle section of Wine’s `msvcp90` iostream runtime: `basic_ostream`, `basic_istream`, `basic_iostream`, and file-stream classes for `char`, `wchar_t`, and `short`-trait variants. It maps many MSVC-mangled entrypoints to C functions via `DEFINE_THISCALL_WRAPPER`.

### Important Symbols and Configuration
- `DEFINE_THISCALL_WRAPPER(...)`: ABI glue for MSVC thiscall exports.
- Version/config gates:
  - `_MSVCP_VER >= 100` affects `streamsize` ABI and wrapper arity.
  - `_MSVCP_VER >= 110` changes `seekg/tellg` behavior (notably eof/fail handling).
  - `STREAMOFF_BITS == 64` changes seek wrapper signatures.
- Core state/format flags:
  - `IOSTATE_goodbit/failbit/badbit/eofbit`
  - `FMTFLAG_*` (`skipws`, `left`, `unitbuf`, basefield handling)
  - width reset via `ios_base_width_set(..., 0)`.
- Virtual-inheritance helpers:
  - many `*_get_basic_ios`, `*_to_basic_ios`, `*_from_basic_ios` using `vbtable` offsets.
- Sentry lifecycle:
  - `*_sentry_create/destroy` handles locking, tie flush, whitespace skipping, osfx/flush behavior.

### Dependencies
- Streambuf API: `sgetc/snextc/sbumpc/sputc/sputn/pubsync/pubseek*`, lock/unlock.
- Locale facets:
  - output: `num_put_*_use_facet`, `num_put_*_put_*`
  - input: `num_get_*_use_facet`, `num_get_*_get_*`
  - classification: `ctype_*_use_facet`, `ctype_*_is_ch`.
- String helpers: `MSVCP_basic_string_*` for extraction/insertion.
- Memory/lifetime: `operator_delete`, vector-dtor patterns with element count stored before array.

### Integration Role
- Provides exported behavior expected by MSVC-compiled binaries running under Wine.
- Bridges C++ iostream semantics to Wine’s internal C implementation with ABI-accurate symbols and calling conventions.
- Supplies both formatted and unformatted IO paths:
  - formatted numeric/bool/pointer/complex extraction/insertion
  - raw `read`, `readsome`, `write`, `getline`, `ignore`, `peek`, `putback`, `unget`, seek/tell.
- Implements file stream wrappers (`ifstream/ofstream/fstream`) over `basic_filebuf_*` with open/close/is_open/rdbuf and constructor overload families.

### Risks and Behavioral Edges
- Several formatted output functions initialize `state = goodbit` and do not explicitly propagate facet write failure from iterator state; potential divergence from strict STL error semantics.
- `basic_ostream_wchar_flush` is explicitly marked “not matching C++ specification”.
- Many paths depend on precise `vbtable` offsets; any layout mismatch breaks object identity/lifetime.
- Complex extraction supports only limited textual forms: `real`, `(real)`, `(real, imag)`.
- `ignore` uses `INT_MAX` sentinel logic while `streamsize` may be 64-bit; edge behavior may differ from modern STL expectations.
- Large duplication across char/wchar/short variants increases regression risk when fixing one path only.

### Study Notes
- Treat this as ABI-compatibility code first, idiomatic C++ second.
- Track behavior by family:
  - sentry + locking
  - formatted facet IO
  - unformatted buffer IO
  - stream class constructors/destructors/open-close wrappers.
- For debugging differences vs native MSVCP, focus on:
  - state-bit transitions after partial reads/writes
  - eof/fail interactions in `getline`, `readsome`, `seekg/tellg`
  - width/padding reset and locale facet selection paths.

### Chunk 3: `chunk-606b6a4e50c2-00003-of-00003`

### `sources/gaming/wine/dlls/msvcp90/ios.c` (chunk 3/3)

**Purpose**
- Implements late-file iostream/runtime glue for Wine’s MSVCP layer: string stream families (`basic_o/istringstream`, `basic_stringstream`), legacy `strstream*`, manipulators, global std stream objects, and TR2/filesystem helper shims.
- Preserves MSVC ABI surface via mangled-symbol-specific wrappers (`DEFINE_THISCALL_WRAPPER`) and per-version behavior branches (`_MSVCP_VER`, `STREAMOFF_BITS`).

**Important symbols and configuration**
- Stream class ctor/dtor/rdbuf/str methods for `char`, `wchar_t`, and `short`-trait variants:
  - `basic_ostringstream_*`, `basic_istringstream_*`, `basic_stringstream_*`
  - vector/vbase dtors handling scalar vs array delete flags.
- Legacy buffer/stream stack:
  - `strstreambuf__Init`, `strstreambuf_overflow/underflow/seekoff/seekpos/pbackfail`, `freeze`, `str`.
  - `ostrstream_*`, `istrstream_dtor`, `strstream_*`.
- Formatting manipulators:
  - `setprecision`, `setw`, `resetiosflags`, `setiosflags`, `setbase` (implemented as function+arg dispatch structs).
- Global std stream state and lifecycle:
  - globals for `cin/cout/cerr/clog` and wide/short-wide variants plus `_Ptr_*`.
  - `ios_base_Init__Init_cnt`, `_Winit__Init_cnt`, init/dtor hooks.
  - `init_io()` builds RTTI and binds filebufs to `stdin/stdout/stderr`; `free_io()` tears down.
- Filesystem/TR2 shims (`tr2_sys__*`) and msvcp140-style alternates (`_File_size`, `_Stat`, `_Copy_file`, etc.) using Win32 APIs.

**Dependencies**
- Internal MSVCP runtime pieces: `basic_ios_*`, `basic_streambuf_*`, `basic_filebuf_*`, `basic_[io]stream_*`, RTTI init macros, allocator helpers (`operator_new/delete`), debug/trace helpers.
- Win32 APIs: file attributes, open/close handles, directory iteration, links/symlinks, time attributes, disk space, cwd, rename/copy/remove.
- Compile-time ABI knobs: `_MSVCP_VER` and `STREAMOFF_BITS` affect wrapper signatures and semantics.

**Integration role**
- Acts as ABI bridge so Windows binaries expecting MSVC iostream/TR2 exports behave correctly under Wine.
- Centralizes process-global stream initialization/flush semantics and compatibility differences across MSVC generations (notably msvcp90/110/120/140 behavior quirks).

**Risks / sharp edges**
- `tr2_sys__Open_dir()` can pass `NULL` `dest` into `tr2_sys__Open_dir_wchar()`, but `_wchar` version immediately calls `wcslen(dest)` without null-check: potential null dereference.
- Mixed time-unit conventions:
  - `tr2_sys__Last_write_time*` returns seconds (`/ TICKSPERSEC`), while `_Last_write_time` returns raw ticks; setters mirror this split. Easy caller misuse.
- Error-policy inconsistency across APIs:
  - some return `bool`, some Win32 error codes, some `-1/0/1`, some sentinel values (`~0ULL` vs `0` for file size).
- `strstreambuf` dynamic growth/manual freeze state is sensitive; incorrect flag transitions can leak or expose stale pointer limits.
- Several comments note known Windows-version behavioral bugs being intentionally mirrored, which may surprise callers expecting “clean” semantics.

**Study notes**
- Treat this chunk as “ABI and lifecycle-heavy” code: focus on ctor/dtor ordering, vtable/vbtable adjustments, and ownership flags rather than algorithmic complexity.
- For auditing, follow three cross-cutting themes:
  1. pointer rebasing with vbtable offsets (`to_basic_ios`/`from_basic_ios` helpers),
  2. delete-path flags in vector dtors,
  3. unit/error-convention mismatches in `tr2_sys__*` vs `_` (msvcp140-style) functions.
