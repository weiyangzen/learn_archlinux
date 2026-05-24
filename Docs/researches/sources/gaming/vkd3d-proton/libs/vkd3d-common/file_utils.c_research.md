# Research: sources/gaming/vkd3d-proton/libs/vkd3d-common/file_utils.c

Source group: `group-018334-03c78273e943`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/libs/vkd3d-common/debug.c`

**Purpose**
Core debug/logging utility layer: channel/level filtering, output routing (stderr/file/Wine log hook), optional buffered logging, formatted helper buffers, and debug option parsing from environment/list strings.

**Important symbols / configuration**
- `vkd3d_dbg_init_once()`: one-time init of debug levels from `VKD3D_DEBUG` and `VKD3D_SHADER_DEBUG`.
- `VKD3D_LOG_BUFFERED`: enables chunked in-memory log buffering (`vkd3d_dbg_buffer`).
- `VKD3D_LOG_FILE`: redirects output to file (binary mode when buffered).
- `vkd3d_dbg_printf()`: hot-path logger with thread id prefix and level/function tagging.
- `vkd3d_dbg_flush()`: explicit flush of buffered logs.
- `debugstr_a()`, `debugstr_w()`: escaped debug string formatters.
- `vkd3d_env_var_as_uint()`, `vkd3d_debug_list_has_member()`, `vkd3d_parse_debug_options()`.

**Dependencies**
- Internal: `vkd3d_debug.h`, `vkd3d_threads.h`, `vkd3d_platform.h`.
- Concurrency: `pthread_once`, custom spinlocks, atomic load/store helpers.
- Platform: optional Wine `__wine_dbg_output` on Windows.

**Integration role**
Shared diagnostics backbone for vkd3d-common and likely higher layers; also provides parsing helpers used by feature/config flag handling.

**Risks**
- Buffered mode can lose in-flight logs on crash/early exit (explicitly acknowledged in code).
- `vsnprintf` return handling (`required_count`) can exceed local buffer reality; fallback prints truncated local buffer.
- Global log state + manual spinlock discipline means misuse elsewhere could interleave output.
- `debugstr_w()` uses `isprint()` on `WCHAR`, which is locale/width-sensitive.

**Study notes**
- Initialization is optimized for very frequent log calls (atomic fast path before `pthread_once`).
- Log output paths differ materially across buffered/non-buffered and Win32/Wine hook paths.

---

### `sources/gaming/vkd3d-proton/libs/vkd3d-common/file_utils.c`

**Purpose**
Cross-platform file primitives for cache-like workflows: rename semantics, deletion, exclusive creation, and read-only memory mapping.

**Important symbols / configuration**
- `vkd3d_file_rename_overwrite()`: overwrite-safe rename (`ReplaceFileA` fallback on Windows).
- `vkd3d_file_rename_no_replace()`: no-clobber rename (`renameat2(..., RENAME_NOREPLACE)` on non-Windows).
- `vkd3d_file_open_exclusive_write()`: exclusive writer open (`wbx` POSIX, `_open(..._O_EXCL...)` on Windows).
- `vkd3d_file_map_read_only()` / `vkd3d_file_unmap()` for mmap/MapViewOfFile lifecycle.

**Dependencies**
- Internal: `vkd3d_file_utils.h`, `vkd3d_debug.h` (`ERR` logging).
- OS APIs: Win32 file mapping APIs; POSIX `open/fstat/mmap/unlink/renameat2`.

**Integration role**
Low-level storage/cache utility layer used by components needing atomic-ish file updates and fast read-only file access.

**Risks**
- Linux path relies on `renameat2`; unsupported kernels/libcs can fail at runtime.
- POSIX mmap branch checks `file->mapped != MAP_FAILED` but final success check uses `file->mapped != NULL`; `MAP_FAILED` handling is partly indirect and easy to misuse if refactored.
- Error reporting is sparse for some failure branches.

**Study notes**
- `MAP_PRIVATE` is intentionally used to avoid external clobbering effects while reading cache data.
- Windows code prefers compatibility over elegance (POSIX-like `_open` bridge for exclusive `FILE*`).

---

### `sources/gaming/vkd3d-proton/libs/vkd3d-common/memory.c`

**Purpose**
Dynamic array growth helper with overflow-aware capacity management.

**Important symbols / configuration**
- `vkd3d_array_reserve(void **elements, size_t *capacity, size_t element_count, size_t element_size)`.
- Growth strategy: start at max(current, 4), double until enough, clamp to required count.
- Overflow guard: `max_capacity = ~(size_t)0 / element_size`.

**Dependencies**
- Internal allocator wrapper: `vkd3d_realloc` from `vkd3d_memory.h`.

**Integration role**
Shared container primitive to centralize safe reallocation behavior across modules.

**Risks**
- Caller must maintain invariant consistency (`elements`, `capacity`, and element type sizing).
- Potential large final allocation if `element_count` jumps sharply (by design).

**Study notes**
- Straightforward and robust against multiplication overflow before realloc.

---

### `sources/gaming/vkd3d-proton/libs/vkd3d-common/meson.build`

**Purpose**
Defines `vkd3d_common` static library composition and exports dependency metadata.

**Important symbols / configuration**
- `vkd3d_common_src`: `debug.c`, `memory.c`, `utf8.c`, `profiling.c`, `string.c`, `file_utils.c`, `platform.c`.
- `vkd3d_common_lib = static_library(...)`.
- `vkd3d_common_dep = declare_dependency(...)` with include dirs and link target.

**Dependencies**
- Build vars from parent scope: `vkd3d_header_files`, `vkd3d_private_includes`, `vkd3d_public_includes`, `vkd3d_extra_libs`.

**Integration role**
Single aggregation point exposing common runtime/support utilities to other vkd3d components.

**Risks**
- Missing/extra source entry here directly changes symbol availability and link behavior project-wide.

**Study notes**
- `private_dir_include()` inclusion suggests consumers may rely on generated/private headers from this target.

---

### `sources/gaming/vkd3d-proton/libs/vkd3d-common/platform.c`

**Purpose**
Platform abstraction layer for dynamic loading, program-name retrieval, Linux kernel version detection, and environment variable access.

**Important symbols / configuration**
- `vkd3d_dlopen/dlsym/dlclose/dlerror`: OS-specific module loading wrappers.
- `vkd3d_get_program_name()`: derives executable name.
- `vkd3d_get_linux_kernel_version()`: Linux direct via `uname`; Windows via Wine `wine_get_host_version` in `ntdll`.
- `vkd3d_get_env_var()`: unified env lookup API.

**Dependencies**
- Internal: `vkd3d_platform.h`.
- Linux: `dlfcn`, `uname`, `realpath`, `program_invocation_name`.
- Windows: `LoadLibraryA/GetProcAddress/GetEnvironmentVariableA`.

**Integration role**
Foundational portability layer consumed by debug/profiling and likely other subsystems.

**Risks**
- Linux `program_invocation_name` is non-standard GNU extension.
- Windows env var check uses `len <= value_size`; boundary behavior around truncation must remain carefully interpreted.
- Non-Linux/Win fallback stubs mostly return “not implemented,” limiting portability.

**Study notes**
- `vkd3d_parse_linux_release()` accepts `major.minor` or `major.minor.patch`; patch defaults to 0.

---

### `sources/gaming/vkd3d-proton/libs/vkd3d-common/profiling.c`

**Purpose**
Optional (`VKD3D_ENABLE_PROFILING`) shared-memory/file-backed profiling region tracker for accumulating tick and iteration counters across named regions.

**Important symbols / configuration**
- Activation via compile-time macro and runtime env `VKD3D_PROFILE_PATH`.
- `vkd3d_init_profiling()`, `vkd3d_uses_profiling()`.
- `vkd3d_profiling_register_region()`: assigns 1-based region IDs with latch + lock discipline.
- `vkd3d_profiling_notify_work()`: accumulates totals per region.
- `VKD3D_MAX_PROFILING_REGIONS` = 256.

**Dependencies**
- Internal: profiling/platform/thread/debug headers; atomics/spinlocks.
- OS APIs for file mapping (`CreateFileMapping/MapViewOfFile` or `mmap`).

**Integration role**
Instrumentation sink for performance-sensitive code paths, with minimal per-event overhead after registration.

**Risks**
- Region cap hard-limited to 256; overflow logs error and returns 0 (disabled index).
- Linux mmap failure check uses `if (!mapped_blocks)` instead of explicit `MAP_FAILED` check, which is subtle/fragile.
- Shared file lifecycle and path permissions can silently disable profiling.

**Study notes**
- Registration uses release-store on latch so readers see initialized region metadata.
- Region index 0 is reserved sentinel meaning “profiling inactive/unregistered.”

---

### `sources/gaming/vkd3d-proton/libs/vkd3d-common/string.c`

**Purpose**
Basic string duplication and comparison helpers for narrow and `WCHAR` strings, plus entry-point name conversion to UTF-16-ish storage.

**Important symbols / configuration**
- `vkd3d_strdup`, `vkd3d_strdup_n`, `vkd3d_wstrdup`.
- `vkd3d_export_strequal*` variants for exact/mixed/substr checks.
- `vkd3d_dup_entry_point[_n]`: byte-wise char→`WCHAR` widening.
- `STATIC_ASSERT(sizeof(WCHAR) == sizeof(uint16_t))`.

**Dependencies**
- Internal: `vkd3d_string.h`, `vkd3d_memory.h` (`vkd3d_malloc`, `vkd3d_wcslen`).

**Integration role**
Utility routines for shader/export symbol handling and mixed API boundary string processing.

**Risks**
- Mixed compare assumes ASCII-compatible equivalence (no case folding/Unicode normalization).
- `dup_entry_point_n` widens bytes directly; non-ASCII semantics are intentionally simplistic.

**Study notes**
- Null input handling in compare helpers is strict (`false` if either pointer is null).

---

### `sources/gaming/vkd3d-proton/libs/vkd3d-common/utf8.c`

**Purpose**
UTF-16 (`WCHAR`) to UTF-8 conversion utility with surrogate-pair handling and optional max-element bound.

**Important symbols / configuration**
- `vkd3d_strdup_w_utf8(const WCHAR *wstr, size_t max_elements)`.
- Internals: `vkd3d_utf8_len`, `vkd3d_utf8_append`, `vkd3d_utf16_read`.
- Loop bound helper: `vkd3d_string_should_loop_u16`.

**Dependencies**
- Internal allocator: `vkd3d_malloc` via `vkd3d_memory.h`.
- Type definitions from `vkd3d_utf8.h`.

**Integration role**
Canonical conversion path where UTF-16 data must be exported/logged/processed as UTF-8.

**Risks**
- Invalid surrogate sequences are skipped (`vkd3d_utf16_read` returns 0), potentially dropping data silently.
- No normalization; pure encoding conversion only.
- Assumes valid `wstr` pointer from caller.

**Study notes**
- Two-pass design (size then encode) avoids realloc and ensures exact destination sizing.

