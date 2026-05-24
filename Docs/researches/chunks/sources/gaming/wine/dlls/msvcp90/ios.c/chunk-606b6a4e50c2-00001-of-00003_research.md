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
