# Research: sources/graphics/mesa/src/intel/vulkan_hasvk/anv_android_stubs.c

Source group: `group-021573-699339834655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_allocator.c`

- **Purpose**: Core memory allocation layer for hasvk Intel Vulkan: lock-free-ish state/object allocators, block pools, BO pooling, scratch BO caching, and BO import/export/map/release lifecycle.
- **Important symbols/config**:
  - `anv_state_table_*`: index table for `anv_state` metadata, grows by remapping memfd-backed storage.
  - `anv_block_pool_*`: front/back-growing pool with optional relocation mode (`use_relocations`) and center-offset logic for two-sided growth.
  - `anv_state_pool_*`, `anv_state_stream_*`, `anv_state_reserved_pool_*`: fixed-size bucket allocator, transient stream allocator, and reserved prealloc pool.
  - `anv_bo_pool_*`, `anv_scratch_pool_*`, `anv_bo_cache_*`, `anv_device_alloc/import/export/release_bo`: BO reuse and kernel-handle ownership model.
  - Flags pipeline: `anv_bo_alloc_flags_to_bo_flags()` maps ANV flags to i915 exec flags (`EXEC_OBJECT_*`).
- **Dependencies**: `anv_private.h`; Mesa util primitives (`u_vector`, `util_dynarray`, sparse array free-lists, futex helpers); Linux primitives (`mmap`, memfd via `os_create_anonymous_file`, GEM ioctls through ANV wrappers); optional Valgrind instrumentation.
- **Integration role**: Feeds nearly all higher-level Vulkan objects and command recording paths with CPU/GPU-visible memory and stable offsets; batch submission logic depends on BO metadata/offset validity maintained here.
- **Risks/edge cases**:
  - Intentional mmap “leak-until-destroy” during pool growth trades memory for lockless fast path.
  - Heavy reliance on legacy `__sync_*` atomics and futex ordering; subtle races are possible if assumptions change.
  - BO import paths merge/reject conflicting flags/addressing; correctness depends on strict handle-cache invariants.
  - 32-bit address constraints for some state buffers are workaround-driven and architecture-sensitive.
- **Study notes**: Read in layers: state table -> block pool growth math -> state pool splitting/return strategy -> BO cache refcount/import/export semantics. Track `center_bo_offset` carefully; many relocation/address calculations assume it.

---

### FILE: `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_android.c`

- **Purpose**: Android interop implementation for AHardwareBuffer/gralloc in hasvk, including memory import/export semantics and image setup from native buffers.
- **Important symbols/config**:
  - API-gated blocks: `#if ANDROID_API_LEVEL >= 26`.
  - Format mapping: `vk_format_from_android()`, `anv_ahb_format_for_vk_format()`.
  - Property query: `anv_GetAndroidHardwareBufferPropertiesANDROID()` + helper `get_ahw_buffer_format_properties2()`.
  - Memory bridge: `anv_import_ahw_memory()`, `anv_create_ahw_memory()`, `anv_GetMemoryAndroidHardwareBufferANDROID()`.
  - Gralloc image paths: `anv_image_init_from_gralloc()`, `anv_image_bind_from_gralloc()`.
- **Dependencies**: Android NDK/VNDK AHB APIs, native handle dma-buf fd, Vulkan Android extension structs, ANV BO import/tiling/image init functions.
- **Integration role**: Connects Vulkan external memory/image usage with Android producer/consumer buffers; translates Android usage/format metadata into Vulkan-compatible image/memory setup.
- **Risks/edge cases**:
  - Assumes usable fd in native handle (`handle->data[0]`); multi-fd/multi-plane handling is intentionally simplified.
  - AHB format-feature suggestions are partly heuristic/defaulted (YCbCr model/range/chroma).
  - **Potential logic issue** in `anv_image_bind_from_gralloc()`: size check appears inverted (`if (img_size < bo->size)` emits “too small” error), likely intended `bo->size < img_size`.
  - Error paths must preserve BO flag/cache consistency, so imports defer certain effects until success.
- **Study notes**: Compare gralloc init-vs-bind flow and memory-size checks side-by-side; verify against Vulkan external memory requirements and ANV BO cache behavior.

---

### FILE: `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_android.h`

- **Purpose**: Public header for Android-specific hasvk interop hooks.
- **Important symbols/config**:
  - Conditional AHB include only for Android API 26+.
  - Declarations for gralloc image init/bind, AHB format mapping, AHB memory import/create.
- **Dependencies**: `util/detect_os.h`, Vulkan core + Android extension headers.
- **Integration role**: Compile-time interface boundary consumed by common ANV code; paired with real implementation (`anv_android.c`) or stubs (`anv_android_stubs.c`).
- **Risks/edge cases**: Build portability depends on correct platform macros (`DETECT_OS_ANDROID`, `ANDROID_API_LEVEL`).
- **Study notes**: Minimal file; key is understanding dual-implementation strategy (real vs stub) chosen at build time.

---

### FILE: `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_android_stubs.c`

- **Purpose**: Non-Android / unsupported-API fallback implementation.
- **Important symbols/config**:
  - All Android interop entry points return `VK_ERROR_EXTENSION_NOT_PRESENT` (or `0` for format mapping).
- **Dependencies**: `anv_android.h` declarations only.
- **Integration role**: Keeps symbol resolution/linking intact when Android interop is unavailable.
- **Risks/edge cases**:
  - Callers must correctly gate feature usage; otherwise runtime extension-not-present failures.
  - `anv_ahb_format_for_vk_format()` returning `0` is sentinel-like and should not be used without capability checks.
- **Study notes**: Useful for tracing platform feature guards and expected failure behavior in upper layers.

---

### FILE: `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_batch_chain.c`

- **Purpose**: Command buffer batch BO lifecycle, relocation tracking/application, command-buffer chaining/copying modes, and i915 `execbuffer2` submission setup/execution.
- **Important symbols/config**:
  - Reloc machinery: `anv_reloc_list_*`, deps bitset, append/clone/grow.
  - Batch BO operations: create/clone/grow/link/destroy and chain management in `anv_cmd_buffer_*`.
  - Exec assembly: `struct anv_execbuf`, `setup_execbuf_for_cmd_buffers()`, syncobj/timeline fence wiring.
  - Submission path: `anv_queue_submit()` -> locked submit/exec -> optional utrace and perf query preamble submits.
  - Relocation policy: kernel reloc fallback vs userspace reloc (`HASVK_USERSPACE_RELOCS`, `I915_EXEC_NO_RELOC`).
- **Dependencies**: i915 DRM UAPI structs/flags, ANV allocator/BO model, Intel gen pack headers, perf infrastructure, Mesa utilities (`u_vector`, bitsets, debug), queue/sync framework.
- **Integration role**: Central bridge from recorded Vulkan command buffers to executable GPU submissions, including BO validation lists, reloc correctness, synchronization, and batch chaining optimization.
- **Risks/edge cases**:
  - Relocation correctness is highly stateful (`presumed_offset`, BO offsets updated post-submit); stale assumptions can corrupt GPU addresses.
  - Shared surface-state BO requires strict locking and special relocation handling.
  - Multiple execution modes for secondary CBs (`EMIT`, `CHAIN`, `COPY_AND_CHAIN`, `CALL_AND_RETURN`) increase control-flow complexity and regression surface.
  - Object reordering requirement (“batch BO must be last”) must remain consistent with relocation index fixups.
- **Study notes**: Best read along submission phases: record-time batch construction -> mode selection at end-record -> submit-time execbuf assembly -> reloc strategy decision -> post-submit BO offset reconciliation. Track where softpin vs reloc mode diverges; many branches are mode-dependent.

