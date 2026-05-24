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
