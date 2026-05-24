# Research: sources/graphics/mesa/src/util/u_stub_gfx_compute.h

Source group: `group-021772-33237f284e04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/u_idalloc.c`
- Purpose: Bitset-based ID allocator with single-ID, range, thread-safe, and sparse 32-bit-space variants.
- Important symbols/config: `struct util_idalloc` fields (`data`, `num_elements`, `num_set_elements`, `lowest_free_idx`), `util_idalloc_alloc[_range]`, `util_idalloc_reserve`, `util_idalloc_mt_*`, `util_idalloc_sparse_*`.
- Dependencies: `u_idalloc.h`, `u_math.h` macros (`DIV_ROUND_UP`, `MAX2`, `MIN2`, `BITFIELD_*`), C stdlib/`ffs`.
- Integration role: Core utility for handle/object ID management in drivers and threaded contexts (`util_idalloc_mt_init_tc` preconfigures for tc).
- Risks/study notes: `realloc` result is unchecked (potential null-deref on OOM); allocator is non-thread-safe unless `*_mt`; range allocation is 32-bit-block based; sparse range path cannot span segments (explicit TODO) and may allocate then back off.

### `sources/graphics/mesa/src/util/u_idalloc.h`
- Purpose: Public API/types/macros for ID allocation, iteration, MT wrapper, and sparse segmented allocator.
- Important symbols/config: `util_idalloc_foreach`, `util_idalloc_foreach_no_zero_safe`, `struct util_idalloc_mt`, `struct util_idalloc_sparse`, `UTIL_IDALLOC_MAX_*` macros.
- Dependencies: `simple_mtx.h`, `bitscan.h`, stdint/bool.
- Integration role: Shared header consumed broadly by components needing compact integer-handle bookkeeping.
- Risks/study notes: Iteration macros depend on internal invariants (`num_set_elements` correctness); safe-no-zero iterators intentionally skip ID 0 semantics used by GL-like APIs.

### `sources/graphics/mesa/src/util/u_math.c`
- Purpose: Runtime math init table, FP-state controls, and 4x4 matrix inversion implementation.
- Important symbols/config: `log2_table`, `util_init_math`, `util_fpstate_get/set/set_denorms_to_zero`, `util_invert_mat4x4`.
- Dependencies: `u_math.h`, `u_cpu_detect.h`, `detect.h`, SSE intrinsics on x86.
- Integration role: Backend math support for fast approximations, deterministic FP modes, and matrix ops used in state/transform paths.
- Risks/study notes: `util_init_math` uses non-atomic static flag (benign race pattern but technically unsynchronized); inversion uses exact zero pivot checks and may be numerically fragile near singular matrices.

### `sources/graphics/mesa/src/util/u_math.h`
- Purpose: Large inline math/bit/packing/alignment utility surface used across Mesa.
- Important symbols/config: float/int bit-cast unions, `util_fast_log2`, alignment helpers (`align`, `ROUND_DOWN_TO`, NPOT variants), endian helpers, conversions (`float_to_ubyte/ushort`), overflow-safe add (`util_clamped_uadd`), LOD quantization.
- Dependencies: `macros.h`, `bitscan.h`, detect headers, libc math.
- Integration role: Foundational header for performance-critical low-level operations with minimal call overhead.
- Risks/study notes: Many helpers rely on asserts for preconditions (power-of-two alignments, widths); behavior in release builds depends on caller discipline; architecture/compiler paths diverge.

### `sources/graphics/mesa/src/util/u_memory.h`
- Purpose: Portable memory allocation macro layer plus alignment/cacheline helpers.
- Important symbols/config: `MALLOC/CALLOC/FREE/REALLOC`, `*_STRUCT` macros, `CACHE_LINE_SIZE`, `EXCLUSIVE_CACHELINE`, `MALLOC_STRUCT_CL`.
- Dependencies: `os_memory.h`, `u_debug.h`, libc `memset/memcpy`.
- Integration role: Uniform allocator abstraction and cacheline-aware allocation patterns for shared util and drivers.
- Risks/study notes: Macro wrappers can hide allocator semantics; cacheline facilities require paired aligned allocation/free APIs.

### `sources/graphics/mesa/src/util/u_memset.h`
- Purpose: Fast repeated-value memory fill for 32-bit/64-bit element arrays.
- Important symbols/config: `util_memset32`, `util_memset64`; x86_64 GCC asm path with `rep stosl/stosq`, generic fallback loops.
- Dependencies: `util/detect.h`, stdint/size types.
- Integration role: Hot-path helper for buffer initialization where element-wise values are needed.
- Risks/study notes: Inline asm path is platform/compiler-specific; fallback is straightforward but potentially slower.

### `sources/graphics/mesa/src/util/u_mm.c`
- Purpose: Offset-based heap memory manager (split/join free blocks) for driver-managed heaps.
- Important symbols/config: `u_mmInit`, `u_mmAllocMem`, `u_mmFreeMem`, `u_mmFindBlock`, `u_mmDestroy`, internal `SliceBlock`/`Join2Blocks`.
- Dependencies: `u_mm.h`, `u_memory.h`, `u_debug.h`, `macros.h`.
- Integration role: Legacy/simple allocator for texture/heap regions in low-level drivers.
- Risks/study notes: Not thread-safe; uses `int` sizes/offsets (overflow/limit risk on large heaps); alignment API uses power-of-two exponent (`align2`) with assertions.

### `sources/graphics/mesa/src/util/u_mm.h`
- Purpose: Public API and block structure definition for `u_mm` heap allocator.
- Important symbols/config: `struct mem_block` doubly-linked full/free lists, `free`/`reserved` bits; alloc/free/find/destroy/dump prototypes.
- Dependencies: C linkage only.
- Integration role: Contract for drivers using util heap allocator.
- Risks/study notes: Caller is responsible for block lifetime discipline and reserved-state handling.

### `sources/graphics/mesa/src/util/u_overflow.h`
- Purpose: Checked arithmetic helpers wrapping compiler builtins with portable fallbacks.
- Important symbols/config: `util_add_overflow`, `util_add_check_overflow`, `util_sub_check_overflow`, type-specialized fallback generators.
- Dependencies: `util/macros.h` (`u_intN_max/min`), builtin feature macros.
- Integration role: Defensive arithmetic for sizes/offsets in security/stability-sensitive code.
- Risks/study notes: Fallback coverage is type-token-specific; call sites must use supported type names exactly.

### `sources/graphics/mesa/src/util/u_pack_color.h`
- Purpose: Color/depth/stencil pack/unpack helpers across Gallium `pipe_format`s.
- Important symbols/config: `union util_color`, `util_pack_color[_ub]`, `util_unpack_color_ub`, `util_pack_z[_stencil]`, mask packers, fast format switch cases with generic fallback.
- Dependencies: `u_math.h`, `u_format.h/u_formats.h`, `compiler.h`.
- Integration role: Format conversion glue for clears, texture uploads/downloads, and CPU-side color/depth handling.
- Risks/study notes: Large switch logic must stay synchronized with format definitions; clamping/precision behavior differs by format class; unsupported formats assert.

### `sources/graphics/mesa/src/util/u_pointer.h`
- Purpose: Pointer/integer/function-pointer conversion and pointer alignment helpers.
- Important symbols/config: `pointer_to_intptr/uintptr`, `intptr_to_pointer`, `align_pointer`, `align16`, `pointer_to_func`.
- Dependencies: stdint.
- Integration role: Low-level utility for hashing, handle encoding, and ABI plumbing.
- Risks/study notes: Function-pointer/object-pointer conversions are non-portable in strict C terms but commonly relied on in systems code.

### `sources/graphics/mesa/src/util/u_printf.c`
- Purpose: Decode/print GPU-side printf buffers and maintain shared format-string singleton cache.
- Important symbols/config: `u_printf_impl`, format-token helpers (`util_printf_next_spec_pos`), serialization/deserialization (`blob`), `u_printf_hash` (XXH32), singleton cache with refcount+mutex.
- Dependencies: `blob`, `hash_table`, `ralloc`, `simple_mtx`, `half_float`, `u_math` (`align_uintptr`), `xxhash`.
- Integration role: Shader/debug diagnostics pipeline from encoded GPU output to host-readable text.
- Risks/study notes: Robustness guards for malformed buffers exist but format parsing is complex; `%n` intentionally blocked; singleton assumes practical no-collision (`assert` on string match), so collision behavior is debug-guarded not fully hardened.

### `sources/graphics/mesa/src/util/u_printf.h`
- Purpose: Public API/types for printf decoding, metadata serialization, singleton cache, and context buffer flushing.
- Important symbols/config: `u_printf_info`, `u_printf_ctx`, `u_printf_with_ctx`, `u_printf_check_abort`.
- Dependencies: stdio/stdarg, `simple_mtx.h`.
- Integration role: Interface used by drivers/runtimes to manage shared printf buffers and format dictionaries.
- Risks/study notes: `u_printf_with_ctx` fast path reads map header without locking by design; callers must respect shared-memory protocol.

### `sources/graphics/mesa/src/util/u_process.c`
- Purpose: Cross-platform process metadata utilities (name, executable path, command line).
- Important symbols/config: OS-specific `__getProgramName` variants, `MESA_PROCESS_NAME` override, once-init cached `program_name`, `util_get_process_exec_path`, `util_get_command_line`.
- Dependencies: `detect_os.h`, `os_misc.h`, `u_call_once.h`, POSIX/Windows platform APIs.
- Integration role: Used for diagnostics, per-process config, naming worker threads/queues.
- Risks/study notes: Many OS branches and fallback hacks (`__progname`); path/cmdline retrieval may truncate/fail silently per platform constraints.

### `sources/graphics/mesa/src/util/u_process.h`
- Purpose: API declarations for process name/path/cmdline helpers.
- Important symbols/config: `util_get_process_name`, `util_get_process_exec_path`, `util_get_command_line`.
- Dependencies: stdbool/stddef.
- Integration role: Stable interface consumed by util and drivers.
- Risks/study notes: `util_get_command_line` contract is best-effort and platform-dependent.

### `sources/graphics/mesa/src/util/u_qsort.cpp`
- Purpose: TLS-backed fallback implementation for reentrant-style `qsort_r`.
- Important symbols/config: thread-local comparator/arg, `util_tls_qsort_r`, `util_qsort_adapter`.
- Dependencies: `u_qsort.h`, C++ `thread` TLS support.
- Integration role: Supports `util_qsort_r` abstraction when platform `qsort_r/qsort_s` signatures are unavailable/incompatible.
- Risks/study notes: TLS fallback is not safe for nested/reentrant sorts on the same thread.

### `sources/graphics/mesa/src/util/u_qsort.h`
- Purpose: Cross-platform `qsort_r` wrapper normalizing comparator signatures.
- Important symbols/config: `util_qsort_r` inline dispatch (`GNU`, `BSD`, `qsort_s`, TLS fallback), `util_qsort_adapter_data`.
- Dependencies: `detect_os.h`, libc stdlib, `u_qsort.cpp` for fallback.
- Integration role: Portable sorted-container support without scattered platform ifdefs.
- Risks/study notes: ABI/signature differences are subtle; adapter path correctness is critical on BSD/MSVC.

### `sources/graphics/mesa/src/util/u_queue.c`
- Purpose: Multi-threaded job queue with fences, dynamic thread scaling, and atexit draining.
- Important symbols/config: worker loop, `util_queue_add_job[_locked]`, `util_queue_finish`, `util_queue_drop_job`, global queue list/`atexit_handler`, optional queue resizing and thread-priority flags.
- Dependencies: `u_queue.h`, C11 threads, futex/condvars, `u_thread`, `u_process`, atomics/time helpers.
- Integration role: Central async execution primitive used by threaded subsystems.
- Risks/study notes: Concurrency-heavy code path; queue resizing and finish barrier logic are deadlock-sensitive; drop-job semantics depend on whether job already started.

### `sources/graphics/mesa/src/util/u_queue.h`
- Purpose: Public queue/fence API and structures.
- Important symbols/config: fence implementations (`UTIL_QUEUE_FENCE_FUTEX` vs `STANDARD`), `util_queue` ring buffer fields, queue init flags, monitoring struct.
- Dependencies: futex/atomics/list/thread primitives.
- Integration role: Core abstraction for producer-consumer async jobs across Mesa.
- Risks/study notes: Fence reset contract forbids concurrent waiters; callers must follow lifecycle strictly.

### `sources/graphics/mesa/src/util/u_range_remap.c`
- Purpose: Non-overlapping integer-range-to-pointer remapping with list insertion and optional sorted-array lookup.
- Important symbols/config: `util_range_insert_remap`, `util_range_switch_to_sorted_array`, `util_range_remap`, `util_create/reset_range_remap`.
- Dependencies: `ralloc`, util list API, `u_range_remap.h`.
- Integration role: Range-based lookup utility where sparse interval mapping is needed.
- Risks/study notes: Lookup requires `sorted_array` (returns NULL otherwise); insertion path uses list length + traversal (costly for large sets); overlap is rejected.

### `sources/graphics/mesa/src/util/u_range_remap.h`
- Purpose: Data structures and API for range remapping.
- Important symbols/config: `struct range_remap`, `range_entry`, `list_range_entry`.
- Dependencies: `list.h`.
- Integration role: Header contract for components doing interval association.
- Risks/study notes: `ptr` payload is opaque/untyped; lifetime ownership is external.

### `sources/graphics/mesa/src/util/u_string.c`
- Purpose: Windows-only UTF-16 to multibyte/UTF-8 duplication helpers.
- Important symbols/config: `strdup_wstr_codepage`, `strdup_wstr_utf8`.
- Dependencies: `u_string.h`, Win32 `WideCharToMultiByte`.
- Integration role: Supports Windows portability for Unicode path/string handling.
- Risks/study notes: Limited error checking on conversion API results; allocation size assumes conversion call succeeded.

### `sources/graphics/mesa/src/util/u_string.h`
- Purpose: Cross-platform string portability shims (mainly Windows).
- Important symbols/config: fallback `strchrnul`, macro remaps for `sprintf/vasprintf/asprintf/strcasecmp/strdup/strtok_r`.
- Dependencies: detect OS/macros headers, libc.
- Integration role: Normalizes missing libc pieces so util/driver code can use GNU-like APIs portably.
- Risks/study notes: Macro substitution of standard names can create surprising namespace effects.

### `sources/graphics/mesa/src/util/u_stub.h`
- Purpose: Macro framework to turn function declarations into inline stubs when feature is absent.
- Important symbols/config: `MESAPROC`, `TAIL/TAILZ/TAILV/TAILPTR/TAILB/TAILBT`, `__U_STUB__`, optional `__U_STUB__TAIL`.
- Dependencies: preprocessor only.
- Integration role: Compile-time feature gating without duplicating stub bodies.
- Risks/study notes: Include-order and macro hygiene are critical (`#undef`/redefine pattern).

### `sources/graphics/mesa/src/util/u_stub_gfx_compute.h`
- Purpose: Feature-specific stub toggle wrapper for `HAVE_GFX_COMPUTE`.
- Important symbols/config: sets `__U_STUB__` when feature missing, then includes `u_stub.h`.
- Dependencies: build macro `HAVE_GFX_COMPUTE`.
- Integration role: Minimal bridge to stub-out gfx-compute APIs in unsupported builds.
- Risks/study notes: Behavior entirely controlled by compile flags; missing flags can silently alter ABI behavior.

### `sources/graphics/mesa/src/util/u_sync_provider.c`
- Purpose: DRM syncobj-backed implementation of generic sync provider vtable.
- Important symbols/config: `util_sync_provider_drm`, wrappers for create/destroy/import/export/wait/reset/signal/query/transfer, optional timeline hooks via `drmGetCap`.
- Dependencies: `u_sync_provider.h`, `xf86drm.h`, `u_memory.h`.
- Integration role: Pluggable synchronization backend for fence/syncobj interop.
- Risks/study notes: Provider clones share same FD and do not manage FD lifetime; allocation result is not null-checked before field writes.

### `sources/graphics/mesa/src/util/u_sync_provider.h`
- Purpose: Abstract sync-provider interface with function pointers and DRM constructor.
- Important symbols/config: `struct util_sync_provider` vtable; `util_sync_provider_drm` stubbed to `NULL` when `HAVE_LIBDRM` is off.
- Dependencies: stdint, build macro `HAVE_LIBDRM`.
- Integration role: Decouples higher-level sync logic from platform-specific implementation.
- Risks/study notes: Callers must null-check provider and function pointers (timeline callbacks may be absent).

### `sources/graphics/mesa/src/util/u_thread.c`
- Purpose: Thread utility implementations (creation, naming, affinity, per-thread CPU time, barriers).
- Important symbols/config: `u_thread_create` signal masking, `util_set_thread_affinity`, `util_thread_get_time_nano`, pthread vs fallback barrier implementations.
- Dependencies: `u_thread.h`, platform APIs (pthread/Windows/sched/Haiku).
- Integration role: Shared threading substrate for queueing and parallel subsystems.
- Risks/study notes: Affinity/time support is platform-limited; signal masking policy in `u_thread_create` intentionally excludes `SIGSYS`/`SIGSEGV`.

### `sources/graphics/mesa/src/util/u_thread.h`
- Purpose: Thread abstraction header, TLS model macros, barriers, semaphores.
- Important symbols/config: `__THREAD_INITIAL_EXEC`, `util_barrier` type/ops, inline `util_semaphore_*`.
- Dependencies: C11 threads, `detect_os.h`, errno/std headers.
- Integration role: Common threading contract across C/C++ Mesa components.
- Risks/study notes: TLS model differs by platform/loader behavior; semaphore/barrier are simple primitives without timeout/cancellation features.

### `sources/graphics/mesa/src/util/u_tristate.h`
- Purpose: Small tri-state helper (`unset/no/yes`) with consistency-setting operations.
- Important symbols/config: `enum u_tristate`, `u_tristate_make`, `u_tristate_set`, `u_tristate_invert`.
- Dependencies: `util/macros.h` (`UNREACHABLE`), stdbool.
- Integration role: Encodes “unknown/locked boolean” states in config/analysis logic.
- Risks/study notes: Invalid enum values are treated as unreachable programmer errors.

### `sources/graphics/mesa/src/util/u_vector.c`
- Purpose: Dynamically growable circular queue storing fixed-size elements.
- Important symbols/config: `u_vector_init_pow2`, `u_vector_add`, `u_vector_remove`; head/tail free-running indices and power-of-two size mask math.
- Dependencies: `u_math.h` alignment helper, `u_vector.h`, libc alloc/memcpy.
- Integration role: Lightweight queue structure for internal producer/consumer-style storage.
- Risks/study notes: Not thread-safe; relies on power-of-two invariants; long-running index wraparound behavior depends on unsigned arithmetic assumptions.

### `sources/graphics/mesa/src/util/u_vector.h`
- Purpose: Public API/inlines/macros for `u_vector`.
- Important symbols/config: `u_vector_init` (rounds counts/sizes to next power of two), `u_vector_length/head/tail/finish`, `u_vector_foreach`.
- Dependencies: `u_math.h`, `macros.h`.
- Integration role: Reusable queue-like vector container in util/client code.
- Risks/study notes: Foreach macro assumes exact type and stable queue state during iteration.

### `sources/graphics/mesa/src/util/u_worklist.c`
- Purpose: Unique-entry deque implementation with O(1) push/pop at both ends.
- Important symbols/config: `u_worklist_push/pop/peek_{head,tail}_index`, `present` bitset dedup enforcement.
- Dependencies: `u_worklist.h`, `ralloc`.
- Integration role: Work scheduling for compiler/analysis passes where duplicates must be suppressed.
- Risks/study notes: Index pointers must remain valid while enqueued; bounds correctness depends on caller-provided index domain.

### `sources/graphics/mesa/src/util/u_worklist.h`
- Purpose: Worklist structure/API and container macros.
- Important symbols/config: `u_worklist` fields (`size/count/start/present/entries`), `u_worklist_push_*`, `u_worklist_pop_*`, container-of helper macros.
- Dependencies: `util/bitset.h`.
- Integration role: Header-level interface for queueing unique IR/compiler items.
- Risks/study notes: API design ties entry identity to mutable index fields; realloc/moves of backing objects can invalidate queue entries.

### `sources/graphics/mesa/src/util/u_ycbcr.h`
- Purpose: Inline YCbCr<->RGB matrix/range utilities with standard coefficient sets.
- Important symbols/config: BT.601/709/2020/SMPTE240M coefficient arrays; range coeff builders (full/narrow/identity); matrix adjustment helpers.
- Dependencies: none beyond C math types.
- Integration role: Shared color-space conversion math for video/render paths.
- Risks/study notes: Floating-point precision and bit-depth assumptions matter; comments list “BT.701” but symbols use BT709.

### `sources/graphics/mesa/src/util/vl_bitstream.h`
- Purpose: Inline bitstream encoder for video payload generation (including start-code prevention and Exp-Golomb coding).
- Important symbols/config: `vl_bitstream_encoder` state, `vl_bitstream_put_bits`, `vl_bitstream_flush`, `vl_bitstream_exp_golomb_*`, overflow tracking.
- Dependencies: util math (`util_logbase2`), stdlib/memset/assert.
- Integration role: Used in video encode/control data assembly (NAL/RBSP-like output).
- Risks/study notes: External buffer mode requires correct limit/offset management by caller; overflow becomes sticky; byte write order logic is performance-oriented and easy to misuse.

### `sources/graphics/mesa/src/util/vl_rbsp.h`
- Purpose: RBSP reader layered over `vl_vlc`, handling emulation-prevention-byte removal.
- Important symbols/config: `struct vl_rbsp`, `vl_rbsp_init/fillbits/u/ue/se/more_data`.
- Dependencies: `vl_vlc.h`.
- Integration role: H.264/H.26x parser utility for consuming NAL payload bits safely.
- Risks/study notes: Correctness depends on emulation-byte handling path and bitstream validity; heavily assert-driven.

### `sources/graphics/mesa/src/util/vl_vlc.h`
- Purpose: High-performance variable-length code bit reader across one or multiple input buffers.
- Important symbols/config: `struct vl_vlc`, bit-buffer ops (`fillbits`, `peek/eat/get`), table decode (`vl_vlc_get_vlclbf`), search/remove/limit helpers.
- Dependencies: `u_math.h` (byte-swap/log2), endian macros.
- Integration role: Core building block for codec parsing and VLC decoding.
- Risks/study notes: Caller must maintain alignment/bit-count invariants; release builds may not catch malformed-stream misuse where asserts are compiled out.

### `sources/graphics/mesa/src/util/vl_zscan_data.c`
- Purpose: Static zig-zag/alternate scan tables for block transform coefficient ordering.
- Important symbols/config: `vl_zscan_normal_16`, `vl_zscan_linear`, `vl_zscan_normal`, `vl_zscan_alternate`, H.265 up-right diagonal tables.
- Dependencies: header export only.
- Integration role: Shared constants for video decode/encode transform parsing.
- Risks/study notes: Pure data file; correctness is table integrity.

### `sources/graphics/mesa/src/util/vl_zscan_data.h`
- Purpose: Declarations for z-scan table constants.
- Important symbols/config: extern declarations matching `vl_zscan_data.c`.
- Dependencies: C linkage only.
- Integration role: Include point for codec modules needing scan orders.
- Risks/study notes: Mismatch between declarations/definitions would break ABI quickly; otherwise low risk.

### `sources/graphics/mesa/src/util/vma.c`
- Purpose: Virtual memory area allocator managing free “holes” in 64-bit address space.
- Important symbols/config: `util_vma_heap_{init,alloc,alloc_addr,free,finish}`, `alloc_high` policy, `nospan_shift` constraint, debug validator.
- Dependencies: `vma.h`, `u_math.h`, util list/macros.
- Integration role: Address-space suballocator for GPU virtual memory managers.
- Risks/study notes: Offset `0` reserved as allocation-failure sentinel; linear hole scans can fragment/perf degrade; no internal locking.

### `sources/graphics/mesa/src/util/vma.h`
- Purpose: Public heap struct and VMA allocator API.
- Important symbols/config: `struct util_vma_heap` (`holes`, `free_size`, `alloc_high`, `nospan_shift`) and allocator/query/print functions.
- Dependencies: stdint/stdio, `list.h`.
- Integration role: Stable external interface for address-space allocation policies.
- Risks/study notes: Caller must provide synchronization and consistent total-size accounting when reporting/printing.

