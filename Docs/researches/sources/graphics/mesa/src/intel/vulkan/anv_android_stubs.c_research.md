# Research: sources/graphics/mesa/src/intel/vulkan/anv_android_stubs.c

Source group: `group-021551-b89e5dca9f65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/anv_allocator.c`
- **Purpose:** Core memory allocation layer for ANV: state-table indexing, block pools, state pools/streams, reserved pools, BO pools/cache, scratch BO management, and BO import/export/map/bind/release paths.
- **Important symbols/config:** `ANV_FREE_LIST_EMPTY_VAL`, `ANV_STATE_ENTRY_SIZE`, `PAGE_SIZE`, `ANV_BO_ALLOC_*` flags, size/alignment heuristics (4K/64K/2MB), device-feature gates (`verx10`, `has_local_mem`, `kmd_type`), Valgrind helper macros.
- **Key APIs:** `anv_state_table_*`, `anv_block_pool_*`, `anv_state_pool_*`, `anv_state_stream_*`, `anv_bo_pool_*`, `anv_scratch_pool_*`, `anv_device_alloc_bo`, `anv_device_map_bo`, `anv_device_import_bo*`, `anv_device_release_bo`.
- **Dependencies:** `anv_private.h`, `anv_slab_bo.h`, `intel_aux_map`, futex + atomics (`__sync_*`), `mmap/munmap`, sparse-array free lists, KMD backend hooks (`gem_create`, `vm_bind_bo`, `gem_mmap`, `gem_close`).
- **Integration role:** Foundational allocator used by command buffer state emission, descriptor/surface/dynamic state allocation, scratch setup, and external-memory Vulkan paths.
- **Concurrency model:** Lock-free fast paths for suballocation/free-lists + futex waits; explicit device mutex during pool growth and cache-critical BO lifetime transitions.
- **Risks:** Subtle race/ordering bugs in CAS/futex paths; intentional map “leak until finish” behavior increases VA usage; complex alignment/placement policy can regress perf or fragment VA if tuned incorrectly; host-pointer import behavior differs for XE path.
- **Study notes:** Trace two main call chains: `anv_state_pool_alloc_no_vg -> fixed_size alloc/split/return` and `anv_device_alloc_bo -> slab fallback -> gem create/map/vma/bind`; also review release path (`atomic_dec_not_one` + mutex) for lifetime guarantees.

## `sources/graphics/mesa/src/intel/vulkan/anv_android.c`
- **Purpose:** Android external-memory bridge for importing gralloc/AHardwareBuffer into ANV BOs and initializing Vulkan images from those imports.
- **Important symbols/config:** `ANV_BO_ALLOC_EXTERNAL`; conditional compressed/scanout flags for Xe2-style modifiers (`ver >= 20` + `isl_drm_modifier_has_aux`); `ANDROID_API_LEVEL >= 26` gating in AHB path.
- **Key APIs:** `anv_android_import_from_handle`, `anv_import_ahb_memory`, `anv_android_get_tiling`, `anv_image_init_from_gralloc`.
- **Dependencies:** Android native handles/AHB helpers (`vk_android_get_ahb_layout`, `AHardwareBuffer_getNativeHandle`), modifier/tiling metadata (`isl_drm_modifier_get_info`), BO import (`anv_device_import_bo`), image init/requirements queries.
- **Integration role:** Used from memory/image creation flows for Android-native external buffers (`VkNativeBufferANDROID`, imported AHB memory).
- **Risks:** Assumes first FD in handle; modifier/tiling fallback path divergence; strict BO-size check against aligned image requirement can reject borderline producer buffers; flag updates are intentionally deferred to avoid mutating cached BOs on failure.
- **Study notes:** Validate modifier-present vs modifier-invalid paths separately; confirm YUV/multi-plane logical behavior when single dma-buf backs all planes.

## `sources/graphics/mesa/src/intel/vulkan/anv_android.h`
- **Purpose:** Android interop interface declaration layer for ANV.
- **Important symbols/config:** OS/API guards (`DETECT_OS_ANDROID`, `ANDROID_API_LEVEL >= 26`), forward declarations for ANV and gralloc types.
- **Key APIs declared:** `anv_android_import_from_handle`, `anv_android_get_tiling`, `anv_image_init_from_gralloc`, `anv_import_ahb_memory`.
- **Dependencies:** Vulkan Android headers (`vulkan_android.h`, `vk_android_native_buffer.h`) and optional `hardware_buffer.h`.
- **Integration role:** Shared contract between Android implementation and stubs.
- **Risks:** Build-time macro mismatches can select wrong implementation unit.
- **Study notes:** Pair with `anv_android_stubs.c` to understand non-Android fallback behavior.

## `sources/graphics/mesa/src/intel/vulkan/anv_android_stubs.c`
- **Purpose:** Non-Android (or unsupported API-level) fallback implementations.
- **Behavior:** All Android interop entrypoints return `VK_ERROR_EXTENSION_NOT_PRESENT`.
- **Dependencies:** Only `anv_android.h`.
- **Integration role:** Keeps symbol set/linking stable across builds without Android support.
- **Risks:** Callers must correctly propagate/handle extension-not-present errors.
- **Study notes:** Useful for confirming expected failure semantics in portability builds/tests.

## `sources/graphics/mesa/src/intel/vulkan/anv_api_version.h`
- **Purpose:** Compile-time Vulkan API version policy for ANV.
- **Important symbols/config:** `ANV_USE_WSI_PLATFORM` based on Wayland/X11/Display macros; `ANV_API_VERSION` selected by `ANDROID_STRICT` + `ANDROID_API_LEVEL`.
- **Version policy:** Android strict mode caps advertised version by API level (`1.1`/`1.3`/`1.4`), otherwise defaults to Vulkan `1.4` with current header version.
- **Integration role:** Central macro used by driver capability reporting/compile-time feature gating.
- **Risks:** Incorrect platform/API defines at build time can over/under-advertise Vulkan version.
- **Study notes:** Cross-check with runtime extension/feature exposure to ensure consistency.

## `sources/graphics/mesa/src/intel/vulkan/anv_astc_emu.c`
- **Purpose:** Compute-based ASTC handling path: either ASTC LDR decode emulation or void-extent denorm flushing, processed per image slice.
- **Important symbols/config:** `device->physical->emu_astc_ldr`, `flush_astc_ldr_void_extent_denorms`; lazy-created compute pipeline objects in `device->astc_emu`.
- **Key APIs:** `anv_astc_emu_process`, `anv_device_init_astc_emu`, `anv_device_finish_astc_emu`; internal helpers for view setup, push descriptors, NIR shader build, slice dispatch.
- **Dependencies:** NIR builder, Vulkan compute pipeline creation, push descriptors, `vk_texcompress_astc` helper library, cmd-buffer state save/restore.
- **Integration role:** Invoked during command recording/execution to transform compressed ASTC content into emulated/normalized representation as needed by hardware/driver policy.
- **Risks:** Lazy pipeline init synchronization is mutex-protected but still error-sensitive; per-slice path may have notable command overhead; two shader paths use different coordinate/block semantics and must stay consistent with formats/layouts.
- **Study notes:** Track dispatch math differences (`8x8` for denorm flush, `2x2` block traversal for decode path) and verify descriptor/view formats used on each path.

## `sources/graphics/mesa/src/intel/vulkan/anv_batch_chain.c`
- **Purpose:** Command-buffer batch BO lifecycle and chaining system, relocation dependency tracking, submit-time chaining modes, sparse submit path, and async submit utilities.
- **Important symbols/config:** `anv_reloc_list`, `anv_batch`, `anv_batch_bo`, command-buffer exec modes (`EMIT`, `CHAIN`, `COPY_AND_CHAIN`, `CALL_AND_RETURN`), MI command emit/link helpers, `ANV_*_CMD_BUFFER_BATCH_SIZE`.
- **Key APIs:** batch growth/emit helpers, batch-BO create/clone/link/destroy, `anv_cmd_buffer_*batch_bo_chain*`, `anv_cmd_buffer_end_batch_buffer`, `anv_cmd_buffer_add_secondary`, `anv_queue_submit`, `anv_async_submit_*`.
- **Dependencies:** BO pools/cache, genxml packers (`MI_BATCH_BUFFER_START/END`), queue/KMD backend `queue_exec_locked`, sparse bind helpers, tracing/perf instrumentation (`u_trace`, perfetto hooks), debug decode tools.
- **Integration role:** Central submission plumbing from recorded command buffers to kernel submission, including multi-CB chaining and secondary CB integration semantics.
- **Concurrency/locking:** Device mutex guards critical submit window (commented rationale: pool resize races + BO list consistency + app misuse hardening).
- **Risks:** High complexity in mode transitions and patching jump targets; failure handling in clone/append paths can leak partial work if not carefully unwound; chaining assumptions depend on command-buffer “chainable” constraints and query-pool compatibility.
- **Study notes:** Build an execution matrix for secondary CB modes and when each is selected; trace `anv_queue_submit -> ..._cmd_buffers_locked -> anv_queue_exec_locked` and companion-RCS sync behavior.

