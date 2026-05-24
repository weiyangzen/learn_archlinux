# Research: sources/gaming/wine/dlls/ntdll/unix/virtual.c

Source group: `group-019265-f582a22af8be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/unix/virtual.c`

### Purpose
Implements Wine’s Unix-side core of Win32/NT virtual memory behavior inside `ntdll`: reservation/allocation/protection/free, section/image mapping, page-fault handling, thread stack/TEB setup, query APIs, write-watch, and platform-specific memory barriers. It translates NT semantics onto `mmap/mprotect/munmap` plus wineserver coordination.

### Important symbols and configuration
- Core tracking:
  - `struct file_view` + `views_tree` (RB tree): authoritative map of virtual views.
  - `pages_vprot` (per-page protection bytes) + `VPROT_*` flags.
  - `reserved_areas` list and `free_ranges` array for reserved-space management.
- Global limits/policy:
  - `address_space_start`, `address_space_limit`, `user_space_limit`, `working_set_limit`, `host_addr_space_limit`.
  - `force_exec_prot`, `enable_write_exceptions`.
- Synchronization:
  - `virtual_mutex` (recursive), commonly entered via `server_enter_uninterrupted_section()`.
- Key alloc/map helpers:
  - `map_view()`, `map_fixed_area()`, `map_reserved_area()`, `create_view()`, `delete_view()`.
  - NT entrypoints: `NtAllocateVirtualMemory(Ex)`, `NtFreeVirtualMemory`, `NtProtectVirtualMemory`, `NtMapViewOfSection(Ex)`, `NtUnmapViewOfSection(Ex)`, `NtQueryVirtualMemory`.
- Image/PE mapping:
  - `map_image_into_view()`, relocation helpers (`process_relocation_block()`, ARM64X/ARM64EC updates).
- Write watch:
  - Software mode via `VPROT_WRITEWATCH`.
  - Optional kernel-backed mode (`USE_UFFD_WRITEWATCH`) using `userfaultfd` + `PAGEMAP_SCAN`.
- Platform conditionals:
  - 32-bit vs 64-bit vprot table layout.
  - `__aarch64__` host page size + ARM64EC bitmap path.
  - macOS Mach APIs for reservation/fallback mapping.
  - Linux `membarrier` path for `NtFlushProcessWriteBuffers`.

### Dependencies
- Unix syscalls/libs: `mmap`, `mprotect`, `mlock/munlock`, `madvise`, `pread/read/recvmsg`, `dlopen/dlsym/dlclose`, optional `userfaultfd`/`ioctl`.
- Wine infrastructure:
  - wineserver request macros (`SERVER_START_REQ/...`) for mapping metadata, committed ranges, cross-process APC operations.
  - Wine containers/utilities (`wine/list.h`, `wine/rbtree.h`), debug channels.
  - PE/NT types and constants from Win32 headers.

### Integration role
- This is the memory-management backbone for Wine user-mode process emulation.
- Bridges Nt* memory APIs and section/image loader paths to host VM primitives while preserving Windows-visible semantics (allocation granularity, guard pages, placeholders, write-watch, image relocation/protection).
- Coordinates loader/module lifecycle via builtin-module bookkeeping and unixlib loading hooks.

### Risks / tricky areas
- Concurrency correctness: many operations require strict lock discipline; view tree + per-page metadata must stay consistent.
- Subtle host/guest mismatch:
  - Host page size vs Windows page size (notably AArch64).
  - Reserved-area vs real mappings split behavior.
- Security/protection edge cases:
  - `force_exec_prot` and exec/write transitions.
  - Write-watch + exception mode interactions.
- Portability:
  - Heavy `#ifdef` matrix (Linux/macOS/FreeBSD, 32/64-bit, ARM64EC).
  - Kernel feature assumptions for UFFD/pagemap scan.
- Loader correctness:
  - PE section alignment, relocation handling, ARM64X/ARM64EC metadata parsing.
- Fault handling complexity:
  - Guard-page stack growth and write-fault reclassification (macOS Rosetta workaround).

### Study notes
- Best reading path:
  1. `virtual_init()` and global state setup.
  2. View lifecycle: `map_view()` → `create_view()` / `register_view()` → `delete_view()` / `free_pages()`.
  3. Protection pipeline: `get_vprot_flags()` → `set_vprot()` → `mprotect_range()`.
  4. Section/image paths: `virtual_map_section()` and `map_image_into_view()`.
  5. Fault/write-watch path: `virtual_handle_fault()`, `NtGetWriteWatch()`, `NtResetWriteWatch()`.
- Keep a quick mapping table while reading:
  - Win32 `PAGE_*` ↔ `VPROT_*` ↔ Unix `PROT_*`.
- Validate assumptions around “reserved area” behavior; many allocation/unmap branches depend on it.

