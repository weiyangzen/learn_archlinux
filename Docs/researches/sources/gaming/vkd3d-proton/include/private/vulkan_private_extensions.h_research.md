# Research: sources/gaming/vkd3d-proton/include/private/vulkan_private_extensions.h

Source group: `group-018320-ea54a5963ee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/include/private/config_flag_decl.h`
- Purpose: X-macro declaration list for runtime/debug config flags.
- Important symbols/configuration: `VKD3D_DECL_CONFIG("string", ENUM_NAME)` and `VKD3D_DECL_CONFIG_PLAIN(ENUM_NAME)` entries define the canonical flag inventory.
- Dependencies: Requires includer-defined macros (`VKD3D_DECL_CONFIG*`); intentionally multi-include.
- Integration role: Single source of truth reused to generate bitfields, parsers, and option tables.
- Risks/study notes: String-keyed options and plain options are mixed; any reorder/addition affects packed layout users.

### `sources/gaming/vkd3d-proton/include/private/config_flags.h`
- Purpose: Packed bitflag container and helpers for all VKD3D config toggles.
- Important symbols/configuration: `struct vkd3d_config_flags_bitfield`, `union vkd3d_config_flags` with `words[3]`, `STATIC_ASSERT(sizeof(...) == 12)`, init macros (`VKD3D_CONFIG_FLAG*`), global `vkd3d_config_flags`.
- Dependencies: `config_flag_decl.h`, `ARRAY_SIZE`, `vkd3d_popcount`, `STATIC_ASSERT`.
- Integration role: Central API for checking/merging/removing config bits across runtime systems.
- Risks/study notes: Layout is capacity-sensitive; added flags can break size assumptions unless reserved bits/word count is adjusted.

### `sources/gaming/vkd3d-proton/include/private/copy_utils.h`
- Purpose: Small aligned memcpy primitives, with SSE2 optimized paths.
- Important symbols/configuration: `_mm_load_si128`, `_mm_store/stream_si128`, non-temporal barrier `_mm_sfence()`, fallback to `memcpy`.
- Dependencies: SSE2 intrinsics (`<emmintrin.h>`), `stdint.h`, `memory.h`.
- Integration role: Fast-path data movement (likely upload/staging paths) with explicit cached vs streaming variants.
- Risks/study notes: SSE2 paths require 16-byte alignment and size multiples expected by callers; misuse can fault or degrade performance.

### `sources/gaming/vkd3d-proton/include/private/dxcore_interface.h`
- Purpose: Local DXCore COM interface definitions for adapter enumeration/query.
- Important symbols/configuration: enums (`DXCoreAdapterProperty`, `DXCoreAdapterState`, etc.), GUIDs, interfaces `IDXCoreAdapter`, `IDXCoreAdapterList`, `IDXCoreAdapterFactory`, callback typedef.
- Dependencies: COM/OLE headers (`ole2.h`), C/C++ interface macro style.
- Integration role: Lets VKD3D query adapter properties/budgets/features without external DXCore SDK dependency.
- Risks/study notes: ABI correctness is critical; struct/enum/interface drift from real DXCore breaks COM calls.

### `sources/gaming/vkd3d-proton/include/private/hashmap.h`
- Purpose: Header-only intrusive open-addressing hash map implementation.
- Important symbols/configuration: `struct hash_map_entry`, `struct hash_map`, callbacks (`hash_func`, `compare_func`, iterator), growth policy (`old*2+5`, initial 37), load factor threshold 0.7.
- Dependencies: `vkd3d_memory.h`, `void_ptr_offset()` from common utilities.
- Integration role: Generic container for fast key→entry lookup in subsystems like caches/maps.
- Risks/study notes: No delete/tombstone API, no built-in thread safety, and `hash_data()` hashes only full 32-bit chunks (trailing bytes ignored).

### `sources/gaming/vkd3d-proton/include/private/list.h`
- Purpose: Intrusive doubly-linked circular list utilities/macros (Wine-style).
- Important symbols/configuration: `struct list`, mutation helpers (`list_add_*`, `list_remove`, `list_move_*`), iteration macros (`LIST_FOR_EACH*`), `LIST_ENTRY`.
- Dependencies: `stddef.h` for `offsetof`.
- Integration role: Lightweight allocation-free list management for object registries/queues.
- Risks/study notes: Caller must maintain element lifetime and ensure nodes are not inserted twice without removal.

### `sources/gaming/vkd3d-proton/include/private/nvShaderExtnEnums.h`
- Purpose: NVIDIA shader extension opcode/constants header shared by HLSL/C++.
- Important symbols/configuration: `NV_EXTN_OP_*` opcode IDs, warp constants, texture-type constants, special opcodes, ray tracing/micro-map/megageometry/LSS identifiers.
- Dependencies: None beyond preprocessor use.
- Integration role: Numeric contract between shaders and runtime when emitting/decoding NV extension operations.
- Risks/study notes: Vendor-specific and version-sensitive (`NV_SHADER_EXTN_VERSION 1`); unsupported opcode use must be runtime-gated.

### `sources/gaming/vkd3d-proton/include/private/rbtree.h`
- Purpose: Header-only intrusive red-black tree implementation.
- Important symbols/configuration: `struct rb_entry`, `struct rb_tree`, insert/remove/search/traversal helpers, color flag `RB_FLAG_RED`.
- Dependencies: `offsetof` and caller-supplied compare callback.
- Integration role: Ordered map/set behavior where deterministic traversal or range-like ordering is needed.
- Risks/study notes: Macro naming appears inconsistent (`RB_ENTRY_VALUE` vs `rb_ENTRY_VALUE`) and entry-iteration macros are delicate; verify real build usage and macro correctness.

### `sources/gaming/vkd3d-proton/include/private/renderdoc_app.h`
- Purpose: Embedded RenderDoc in-application API header (function-pointer interface).
- Important symbols/configuration: capture options/buttons/overlay enums, version enum through `1.4.1`, `RENDERDOC_API_1_4_1` function table, `pRENDERDOC_GetAPI`.
- Dependencies: platform calling convention macros, stdint, optional C++ linkage.
- Integration role: Optional debugging/capture integration without hard link-time dependency.
- Risks/study notes: API obtained dynamically and version-negotiated; calling capture controls at wrong time can cause undefined behavior per header docs.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_atomic.h`
- Purpose: Cross-compiler/platform atomic abstraction for 32/64-bit scalars and pointers.
- Important symbols/configuration: `vkd3d_memory_order`, `vkd3d_atomic_uint{32,64}_*`, compare-exchange semantics returning previous value, pointer-width adapters.
- Dependencies: MSVC intrinsics (`Interlocked*`) or GCC/Clang `__atomic*` builtins.
- Integration role: Foundation for spinlocks, profiling latch, counters, and lock-free state transitions.
- Risks/study notes: Memory-order correctness depends on caller; compare-exchange API returns old value (not bool), so misuse is easy.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_common.h`
- Purpose: Core common helpers/macros used project-wide.
- Important symbols/configuration: `ARRAY_SIZE`, `STATIC_ASSERT`, alignment helpers, popcount/bit scans/bitmask iteration, `vkd3d_log2i*`, ASCII helpers, version parsing, timing (`vkd3d_get_current_time_*`), branch prediction macros.
- Dependencies: `vkd3d_windows.h`, spinlock/profiling headers, CRT headers.
- Integration role: Utility backbone for math/bit operations, timing, portability primitives.
- Risks/study notes: Several helpers have preconditions (e.g., power-of-two alignment, `vkd3d_log2i(x!=0)`); violating assumptions can cause UB/asserts.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_d3dkmt.h`
- Purpose: Windows D3DKMT interop declarations, including undocumented runtime data layouts.
- Important symbols/configuration: many `D3DKMT_*` structs, escape types, `d3dkmt_dxgi/d3d9/d3d11/d3d12_desc`, API imports (`D3DKMTOpen*`, `D3DKMTQuery*`, etc.), helper prototypes for open/close KMT integration.
- Dependencies: `_WIN32`, Windows/D3D9/D3D11/D3D12 types, `vkd3d_windows.h`.
- Integration role: Low-level shared resource/fence/open-handle workflows and metadata queries.
- Risks/study notes: Undocumented descriptor fields/versions are brittle and OS-driver dependent; strict struct sizes are asserted.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_debug.h`
- Purpose: Structured logging/debug option parsing layer.
- Important symbols/configuration: log levels/channels, macros `TRACE/WARN/FIXME/ERR/INFO`, `VKD3D_DBG_CHANNEL` requirement, debug buffer helpers, config option parser types.
- Dependencies: `vkd3d_common.h`, `config_flags.h`, variadic formatting.
- Integration role: Uniform diagnostics and runtime debug-config interpretation across modules.
- Risks/study notes: Compile-time macro flags can silently disable classes of logs; channel define is mandatory before include.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_descriptor_qa_data.h`
- Purpose: Shared CPU/GPU data layout for descriptor QA/instruction QA instrumentation.
- Important symbols/configuration: descriptor type bitmask enum, fault type enum, `vkd3d_descriptor_qa_global_buffer_data`, heap buffer/cookie structures, member-name tables for reflection/debug.
- Dependencies: `stdint.h`; `VKD3D_UNUSED` expected from common headers in includers.
- Integration role: ABI contract for shader backend-emitted validation reads/writes.
- Risks/study notes: Struct layout/order must stay in sync with shader code; typo in enum name (`HEAP_OF_OF_RANGE`) indicates care needed during tooling/report parsing.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_file_utils.h`
- Purpose: File/mmap utility API declarations.
- Important symbols/configuration: `vkd3d_memory_mapped_file`, map/unmap, rename (overwrite/no-replace), delete, exclusive-write open.
- Dependencies: stdio/stdbool/stddef.
- Integration role: Common persistence helpers likely used by caches and pipeline artifacts.
- Risks/study notes: Only declarations here; semantics like atomicity and cross-platform behavior depend on `.c` implementation.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_memory.h`
- Purpose: Allocation wrappers with consistent OOM logging and aligned alloc helpers.
- Important symbols/configuration: `vkd3d_malloc/realloc/calloc/free`, `vkd3d_array_reserve` decl, `vkd3d_malloc_aligned`.
- Dependencies: `vkd3d_common.h`, `vkd3d_debug.h`, CRT alloc APIs.
- Integration role: Central memory API so failures are diagnosable and platform differences are abstracted.
- Risks/study notes: Wrappers log OOM but return `NULL`; callers still need null checks and cleanup discipline.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_native_sync_handle.h`
- Purpose: Cross-platform abstraction over native event/semaphore synchronization handles.
- Important symbols/configuration: `vkd3d_native_sync_handle` type, handle `type` enum, create/destroy/acquire/release/signal helpers.
- Dependencies: Win32 sync APIs or Linux `eventfd/poll/read/write`.
- Integration role: Unifies synchronization plumbing for shared fences/present paths across OSes.
- Risks/study notes: Linux path treats fd `0` as invalid by convention; concurrent reader behavior is noted as a caveat.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_platform.h`
- Purpose: Small platform abstraction surface for dynamic loading and environment/process info.
- Important symbols/configuration: `vkd3d_dlopen/dlsym/dlclose/dlerror`, env var getter, program name, Linux kernel version query, `VKD3D_PATH_MAX`.
- Dependencies: `vkd3d_common.h`, OS loader facilities in implementation.
- Integration role: Decouples runtime probing/loading behavior from platform APIs.
- Risks/study notes: Linux-kernel query helper implies feature-gating logic elsewhere; verify callsites for fallback behavior.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_profiling.h`
- Purpose: Optional profiling instrumentation API and region macros.
- Important symbols/configuration: gated by `VKD3D_ENABLE_PROFILING`; `VKD3D_REGION_DECL/BEGIN/END*`; registration/latch and work notification functions.
- Dependencies: `vkd3d_windows.h`, spinlock/atomic/common helpers.
- Integration role: Lightweight conditional profiling hooks without overhead when disabled.
- Risks/study notes: Macro-based locals require careful scope/use; correctness depends on latch initialization and atomic ordering.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_rw_spinlock.h`
- Purpose: Reader-writer spinlock built on a single atomic counter/bitmask.
- Important symbols/configuration: `VKD3D_RW_SPINLOCK_WRITE=1`, `READ=2`; read acquires via add+wait, write acquires via CAS on idle.
- Dependencies: `vkd3d_spinlock.h` and underlying atomics.
- Integration role: Very low-overhead synchronization for read-heavy structures.
- Risks/study notes: Busy-wait lock can starve writers/readers under contention; no fairness guarantees.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_spinlock.h`
- Purpose: Minimal spinlock abstraction.
- Important symbols/configuration: `spinlock_t` (`uint32_t`), try-lock/exchange macros, acquire/release functions, `vkd3d_pause`.
- Dependencies: `vkd3d_atomic.h`, optional SSE2 pause intrinsic.
- Integration role: Base lock primitive used by higher-level synchronization/profiling utilities.
- Risks/study notes: Pure spinning can burn CPU if used in long critical sections.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_string.h`
- Purpose: String utility declarations and inline comparison/copy helpers.
- Important symbols/configuration: strdup variants (char/WCHAR), export-name compare helpers, compare modes (`EXACT`, `STARTS_WITH`, `HASH_EQUAL`, etc.), `vkd3d_strlcpy/strlcat`.
- Dependencies: `vkd3d_common.h`, `hashmap.h` for FNV hash helpers.
- Integration role: Shared naming/filter/matching behavior for exports, option matching, and diagnostics.
- Risks/study notes: `HASH_EQUAL` expects hex comparator input; `strlcat` assumes destination is already NUL-terminated.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_test.h`
- Purpose: Internal test framework macros/runtime state for VKD3D tests.
- Important symbols/configuration: `START_TEST`, `ok/assert_that/skip/trace`, todo/bug scopes, env-driven filtering (`VKD3D_TEST_FILTER`, etc.), optional `main/wmain`.
- Dependencies: common/debug headers, C stdlib/stdio, platform APIs on Windows.
- Integration role: Provides consistent reporting, todo/bug accounting, and platform-sensitive expectations.
- Risks/study notes: Global mutable test state is not thread-safe; behavior differs for Windows vs Wine via platform checks.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_threads.h`
- Purpose: Cross-platform thread/sync abstraction with pthread-like API on Windows.
- Important symbols/configuration: Windows `pthread_t` wrapper struct, `pthread_*` shims, `rwlock_t`, relative-time condvar API, thread naming, `pthread_once`, thread-id helper.
- Dependencies: `vkd3d_memory.h`, Windows threading APIs or POSIX pthread/time APIs.
- Integration role: Normalizes threading primitives across Win/Linux for higher-level code.
- Risks/study notes: Windows shim includes module-refcount workaround for `d3d12core.dll`/`dxgi.dll` unload races; this is a critical lifecycle coupling point.

### `sources/gaming/vkd3d-proton/include/private/vkd3d_utf8.h`
- Purpose: Declaration for UTF-16/WCHAR to UTF-8 duplication utility.
- Important symbols/configuration: `vkd3d_strdup_w_utf8(const WCHAR *wstr, size_t max_elements)`.
- Dependencies: `vkd3d_common.h` (`WCHAR`).
- Integration role: Boundary conversion helper for logging, filenames, or exported names.
- Risks/study notes: `max_elements` semantics are subtle (0 means only NUL terminator behavior); verify implementation for truncation/termination guarantees.

### `sources/gaming/vkd3d-proton/include/private/vulkan_private_extensions.h`
- Purpose: Placeholder header for private Vulkan extension hacks.
- Important symbols/configuration: currently empty except include guard/comment.
- Dependencies: none.
- Integration role: Reserved integration point for project-local Vulkan workaround defines.
- Risks/study notes: Empty by design now; if populated later, ensure isolation from upstream/public Vulkan headers.

