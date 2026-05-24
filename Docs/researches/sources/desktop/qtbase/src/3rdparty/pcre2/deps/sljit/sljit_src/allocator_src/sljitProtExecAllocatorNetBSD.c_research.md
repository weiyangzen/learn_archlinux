# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitProtExecAllocatorNetBSD.c

Source group: `group-014028-0c7925107c3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitExecAllocatorApple.c`
- Purpose: Apple-specific executable allocator front-end for SLJIT; provides `alloc_chunk`/`free_chunk` and platform W^X hooks, then reuses `sljitExecAllocatorCore.c`.
- Important symbols/configuration: `SLJIT_MAP_JIT`, `SLJIT_UPDATE_WX_FLAGS`, `get_map_jit_flag()`, arch gates (`SLJIT_CONFIG_X86`, `SLJIT_CONFIG_ARM`, `SLJIT_CONFIG_PPC`), Apple target gates (`TARGET_OS_OSX`, etc.).
- Dependencies: `mmap/munmap`, `uname`, `atoi`, `pthread_jit_write_protect_np`, `TargetConditionals.h`, `AvailabilityMacros.h`.
- Integration role: Normalizes Apple runtime policy differences (notably `MAP_JIT` and ARM JIT write-protect API) before entering shared allocator logic.
- Risks: Runtime behavior depends on kernel/runtime hardening state detection; x86 path’s probe-based `MAP_JIT` decision can be brittle across policy changes; ARM path assumes correct thread-local write-protect transitions.
- Study notes: On ARM, `SLJIT_UPDATE_WX_FLAGS` toggles JIT write protection; on x86, `MAP_JIT` is conditionally enabled based on OS/runtime capability probing.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitExecAllocatorCore.c`
- Purpose: Core chunk/block allocator for executable memory, shared by multiple OS backends.
- Important symbols/configuration: `block_header`, `free_block`, `sljit_free_blocks`, `sljit_allocated_size`, `sljit_total_size`, `CHUNK_SIZE`, `CHUNK_HEADER_SIZE`, `SLJIT_HAS_CHUNK_HEADER`, `SLJIT_HAS_EXECUTABLE_OFFSET`, `SLJIT_UPDATE_WX_FLAGS`.
- Dependencies: Requires backend-provided `alloc_chunk/free_chunk`; requires `SLJIT_ALLOCATOR_LOCK/UNLOCK`; optionally uses chunk header/executable offset metadata.
- Integration role: Implements `sljit_malloc_exec`, `sljit_free_exec`, `sljit_free_unused_memory_exec` and optional `sljit_exec_offset`; all platform files include this to share allocation/coalescing policy.
- Risks: Global free-list first-fit scan is O(n) and can fragment; correctness depends on strict lock discipline and header arithmetic; memory-reclaim heuristic may retain extra executable memory or free aggressively depending on workload.
- Study notes: Allocations are aligned and carved from chunk tails; free path coalesces neighbors and may release whole chunks when free-space ratio exceeds threshold.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitExecAllocatorFreeBSD.c`
- Purpose: FreeBSD executable allocator backend with W^X policy handling.
- Important symbols/configuration: `sljit_is_wx_block()`, `SLJIT_IS_WX_BLOCK`, optional `PROC_WXMAP_CTL`, `PROT_MAX`, `MAP_ANON` fallback to `/dev/zero`.
- Dependencies: `mmap/mprotect/munmap`, `procctl`, `sys/procctl.h`, shared helpers like `open_dev_zero`/`dev_zero` when `MAP_ANON` is absent.
- Integration role: Supplies `alloc_chunk/free_chunk` to core allocator and retries mapping after attempting to permit W+X mappings.
- Risks: `retry` loop can spin if mapping keeps failing for reasons unrelated to W^X; assumes `mprotect` verification catches HardenedBSD quirks; policy APIs are compile-time optional.
- Study notes: After mapping, it explicitly re-validates RWX with `mprotect` because some environments may report success but apply stricter effective permissions.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitExecAllocatorPosix.c`
- Purpose: Generic POSIX executable allocator backend (RWX mapping).
- Important symbols/configuration: `PROT_READ|PROT_WRITE|PROT_EXEC`, `PROT_MAX` if present, `MAP_ANON` or `/dev/zero` fallback.
- Dependencies: `mmap/munmap`, optional `open_dev_zero` path.
- Integration role: Minimal platform shim feeding chunk allocation/free into `sljitExecAllocatorCore.c`.
- Risks: Direct RWX mapping may violate hardened W^X policies and fail at runtime; fallback behavior depends on legacy `/dev/zero` support.
- Study notes: This is the baseline non-W^X-specialized POSIX path; security-constrained systems should use protected/W^X variants instead.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitExecAllocatorWindows.c`
- Purpose: Windows executable allocator backend using direct executable pages.
- Important symbols/configuration: `VirtualAlloc(..., PAGE_EXECUTE_READWRITE)`, `VirtualFree(..., MEM_RELEASE)`, no-op `SLJIT_UPDATE_WX_FLAGS`.
- Dependencies: Win32 virtual memory APIs.
- Integration role: Supplies chunk allocation/free primitives; delegates block management to shared core.
- Risks: RWX pages are broadly permissive; relies on system mitigations/policy outside this file.
- Study notes: Simplest Windows path; no permission flipping, just always executable+writeable mappings.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitProtExecAllocatorNetBSD.c`
- Purpose: NetBSD protected-exec allocator using separate writable/executable aliases.
- Important symbols/configuration: `SLJIT_HAS_CHUNK_HEADER`, `SLJIT_HAS_EXECUTABLE_OFFSET`, `sljit_chunk_header { void *executable; }`, `mremap(..., MAP_REMAPDUP)`, `PROT_MPROTECT(PROT_EXEC)`.
- Dependencies: NetBSD-specific `MAP_REMAPDUP`, dual `mmap`/`mprotect` behavior.
- Integration role: Provides dual-mapping chunk backend so core allocator can hand out writable pointers while executable address is tracked via offset.
- Risks: Strong OS/version/feature-macro dependence; alias mapping semantics are platform-specific and easy to break in ports.
- Study notes: Core’s executable-offset support is essential here; free path must unmap both aliases.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitProtExecAllocatorPosix.c`
- Purpose: POSIX protected-exec allocator via dual mapping of one temporary file (RW view + RX view).
- Important symbols/configuration: `SLJIT_HAS_CHUNK_HEADER`, `SLJIT_HAS_EXECUTABLE_OFFSET`, `create_tempfile()`, `memfd_create` fast path, `O_TMPFILE`/`mkostemp` fallback, `secure_getenv("TMPDIR")`.
- Dependencies: `mmap`, `ftruncate`, `fchmod`, `unlink`, temp-file/open flags, optional GNU APIs.
- Integration role: Backend for core allocator where OS disallows straightforward RWX mappings but shared-file aliasing is allowed.
- Risks: Heavily environment-dependent (kernel/filesystem/features/macros); multiple fallback branches increase failure surface; temp-file API portability is tricky.
- Study notes: Security posture is improved by unlinking and chmod 0; still depends on whether executable mappings from that backing object are permitted.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitWXExecAllocatorPosix.c`
- Purpose: Standalone W^X allocator for POSIX that flips page protections RW↔RX per region.
- Important symbols/configuration: Overrides `SLJIT_UPDATE_WX_FLAGS`, per-allocation `mmap` with size header, `sljit_update_wx_flags()`, `SLJIT_WX_IS_BLOCK` probe, optional mutex for thread-safe one-time detection.
- Dependencies: `mmap`, `mprotect`, `munmap`, optional `pthread_mutex`.
- Integration role: Does not use core allocator; directly implements `sljit_malloc_exec/free_exec/free_unused_memory_exec` for strict W^X environments.
- Risks: Caller must prevent concurrent execution while toggling protections (explicitly documented); per-allocation mapping wastes memory due page rounding; no free-list reuse.
- Study notes: `from/to` addresses are page-aligned before `mprotect`; allocator self-disables if system blocks required permission transitions.

### `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/allocator_src/sljitWXExecAllocatorWindows.c`
- Purpose: Standalone W^X allocator for Windows with runtime `VirtualProtect` flips.
- Important symbols/configuration: `VirtualAlloc(... PAGE_READWRITE)`, stored size prefix, `sljit_update_wx_flags()` using `VirtualProtect` with `PAGE_EXECUTE` vs `PAGE_READWRITE`.
- Dependencies: Win32 `VirtualAlloc`, `VirtualFree`, `VirtualProtect`.
- Integration role: Alternative to RWX core-based Windows allocator when strict write/execute separation is desired.
- Risks: Same concurrency hazard as POSIX W^X variant during permission flips; one mapping per allocation increases overhead/fragmentation potential.
- Study notes: `sljit_free_unused_memory_exec` is a no-op because there is no internal pool/cache; every allocation is independent.

