# Research: sources/gaming/wine/dlls/msvcrt/handler4.c

Source group: `group-019177-99b5168f4fa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrt/file.c`

- **Purpose:** Core Wine `msvcrt` implementation for low-level fd I/O (`_open/_read/_write/_close/...`), stdio `FILE*` lifecycle/buffering (`fopen/fread/fwrite/fflush/...`), file metadata/time (`_stat*`, `_utime*`), temp file/name APIs, mode parsing, and printf-to-stream plumbing.
- **Important symbols/configuration:**
  - `ioinfo`, `MSVCRT___pioinfo[]`, `MSVCRT___badioinfo`: fd table and per-fd state (`WX_*` flags, text/unicode mode, lookahead, lock).
  - `MSVCRT__iob`, `MSVCRT_fstream`, `MSVCRT_stream_idx`, `MSVCRT_max_streams`: stdio stream table management.
  - Version gates (`_MSVCR_VER >= 80/140`) heavily alter struct layouts, locking init, exported APIs (`__acrt_iob_func`, `_stdio_common_v*`).
  - Text encoding state machine: `TEXTMODE_ANSI/UTF8/UTF16LE`, BOM detection/writing, CRLF translation, console-vs-file path.
  - Global lock `MSVCRT_file_cs` plus per-fd/per-stream critical sections.
- **Dependencies:**
  - Win32/NT APIs (`CreateFileW`, `ReadFile`, `WriteFile`, `SetFilePointer`, `RtlUnwindEx`, `NtQueryInformationFile`, `GetStartupInfoA`, etc.).
  - Internal runtime helpers/macros from `msvcrt.h`/`mtdll.h` (`MSVCRT_CHECK_PMT`, `_lock`, `msvcrt_set_errno`, conversion helpers, formatting engine hooks).
- **Integration role:**
  - Foundation layer for virtually all CRT stream/file behavior in Wine; bridges C-runtime semantics to Windows handles and process startup inheritance.
  - Provides compatibility shims for legacy MSVCRT and newer UCRT-style exports in one codepath.
- **Risks/edge cases:**
  - Very high complexity around text mode + UTF8/UTF16 + CRLF + lookahead; regressions likely in boundary reads/writes.
  - Concurrency sensitivity in fd/stream allocation and lock initialization.
  - Known FIXME/compat hacks (`_locking` reliability note, MoleBox `SetFilePointer` requirement, odd EOF behaviors).
  - Legacy/unsafe APIs preserved (`gets`, `tmpnam`, `mktemp`) for compatibility.
- **Study notes:**
  - Follow call chains by domain: open-path (`_open`→`_sopen_dispatch`→`_wsopen_dispatch`), stdio-open (`fopen`→`_wfsopen`), read/write (`_read`→`read_i`, `_write` text branches).
  - Track state mutations in `wxflag`, `file->_flag`, and text mode together; many bugs hide in cross-flag interactions.
  - For printf family, centralize on `vfprintf_helper`/`vfwprintf_helper` and option flags.

## `sources/gaming/wine/dlls/msvcrt/handler4.c`

- **Purpose:** x86_64, `_MSVCR_VER>=140` implementation of C++ exception handling “version 4” frame handler (`__CxxFrameHandler4`) including metadata decoding, unwind, catch matching, rethrow handling, and SEH-to-C++ translation.
- **Important symbols/configuration:**
  - Guarded by `#if defined(__x86_64__) && _MSVCR_VER>=140`.
  - Metadata structs: `cxx_function_descr_v4`, `unwind_info_v4`, `catchblock_info_v4`.
  - Decoder pipeline: `decode_uint`, `read_unwind_info`, `read_tryblock_info`, `read_catchblock_info`, `read_ipmap_info`.
  - Runtime state: `fls_index` stores per-thread try-level/state transitions.
  - Core flow: `__CxxFrameHandler4` → `cxx_frame_handler4` → `find_catch_block4` / `cxx_local_unwind4`.
- **Dependencies:**
  - Wine exception helpers (`wine/exception.h`), C++ EH internals from `cppexcept.h`, runtime globals (`__processing_throw`, `__current_exception`), Windows unwind API (`RtlUnwindEx`).
- **Integration role:**
  - Critical ABI compatibility piece for modern MSVC-compiled C++ binaries under Wine; interprets compiler-emitted EH metadata and drives destructor/catch control flow.
- **Risks/edge cases:**
  - Variable-length metadata decoding is fragile; malformed/unexpected flags currently hit `FIXME` paths and may crash/terminate.
  - Strong terminate-on-inconsistency behavior (`noexcept` violations, invalid trylevel).
  - Complex consolidate-unwind/catch-return-address logic; plugin/app compatibility depends on nuanced behavior (explicit 3ds Max compatibility comment).
- **Study notes:**
  - Start with `__CxxFrameHandler4` descriptor parsing, then trace one exception through `find_catch_block4`.
  - Map all `ExceptionInformation[]` slot usage in consolidate records; this is the implicit ABI contract.
  - Compare `CXX_EXCEPTION` and non-C++ SEH paths to understand translator behavior.

## `sources/gaming/wine/dlls/msvcrt/heap.c`

- **Purpose:** CRT heap and allocation API layer (`malloc/free/realloc/calloc`, C++ `new/delete`, aligned allocators, heap diagnostics, secure mem copy/move helpers).
- **Important symbols/configuration:**
  - Heaps: `heap` (primary), optional `sb_heap` (small-block heap, mostly 32-bit path).
  - New-handler/new-mode globals: `MSVCRT_new_handler`, `MSVCRT_new_mode`, `_callnewh`, `_set_new_mode`.
  - Small-block threshold: `MSVCRT_sbh_threshold`, `_set_sbh_threshold`.
  - Aligned allocation metadata via `SAVED_PTR`/`ALIGN_PTR`.
  - Version differences: `_MSVCR_VER<=100` uses `HeapCreate`; newer uses `GetProcessHeap`; UCRT `_xxx_base` exports under `_MSVCR_VER>=140`.
- **Dependencies:**
  - Win32 heap APIs (`HeapAlloc/ReAlloc/Free/Validate/Walk/Compact/Create/Destroy`), CRT parameter validation/error plumbing.
- **Integration role:**
  - Central allocator backend for CRT object and buffer allocation, including operator new semantics and compatibility exports.
  - Supports both standard CRT APIs and Microsoft-specific diagnostics/aligned interfaces.
- **Risks/edge cases:**
  - Split-heap logic (`heap` vs `sb_heap`) depends on `HeapValidate` heuristic; wrong-heap detection is subtle.
  - Aligned realloc/free correctness relies on hidden saved pointer layout; invalid pointer/alignment changes intentionally fail.
  - Some legacy APIs are partial or non-functional (`_heapadd` ENOSYS, `_heapwalk` notes no `sb_heap` support).
- **Study notes:**
  - For allocation bugs, first determine which heap path was used (`MSVCRT_sbh_threshold` and pointer validation).
  - Track ownership of aligned pointers carefully: public pointer differs from actual allocation base.
  - New-handler loops in `malloc`/`operator_new` are key behavioral compatibility points.

## `sources/gaming/wine/dlls/msvcrt/iob.c`

- **Purpose:** Tiny compatibility shim exporting `__acrt_iob_func` for UCRT/mingw import expectations, backed by classic `__iob_func`.
- **Important symbols/configuration:**
  - `__acrt_iob_func(unsigned idx)` returns `__iob_func() + idx`.
  - `__ASM_GLOBAL_IMPORT(__acrt_iob_func)` ensures import visibility.
  - `#pragma makedep implib` block indicates import-lib compatibility intent.
- **Dependencies:**
  - Depends on `__iob_func` implementation from the CRT (`file.c` provides it in this codebase variant).
- **Integration role:**
  - ABI bridge for binaries/libraries expecting UCRT symbol naming while still using Wine’s `msvcrt` stdio table.
- **Risks/edge cases:**
  - Assumes contiguous `FILE` entries and stable layout semantics of `__iob_func` base.
  - Any mismatch between runtime stdio table model and this pointer arithmetic would break callers quickly.
- **Study notes:**
  - Keep in sync with `MSVCRT__iob` handling in `file.c`; this file is intentionally minimal but ABI-critical.

