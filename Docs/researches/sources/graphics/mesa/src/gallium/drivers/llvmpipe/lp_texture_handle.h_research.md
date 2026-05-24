# Research: sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_texture_handle.h

Source group: `group-021069-056def69d389`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_texture.c`

**Purpose**
- Core llvmpipe resource implementation: texture/buffer creation, layout, mapping/unmapping, import/export handles, sparse backing, memory-FD paths, and Gallium `pipe_screen` / `pipe_context` resource hooks.

**Important symbols/configuration**
- Layout/allocation:
  - `llvmpipe_texture_layout()`, `llvmpipe_displaytarget_layout()`
  - honors flags like `PIPE_RESOURCE_FLAG_SPARSE`, `PIPE_RESOURCE_FLAG_MAP_PERSISTENT`, `PIPE_RESOURCE_FLAG_DONT_OVER_ALLOCATE`
- Resource lifecycle:
  - `llvmpipe_resource_create_all()`, `llvmpipe_resource_destroy()`
  - import paths: `llvmpipe_resource_from_handle()`, `llvmpipe_resource_from_memobj()`, `llvmpipe_resource_from_user_memory()`
- Transfer path:
  - `llvmpipe_transfer_map_ms()`, `llvmpipe_transfer_unmap()`
  - sparse textures use staging copy + `llvmpipe_get_texel_offset()`
- FD/memory object support:
  - `llvmpipe_allocate_memory_fd()`, `llvmpipe_import_memory_fd()`, `llvmpipe_free_memory_fd()`
  - Linux `udmabuf` path when `HAVE_LIBDRM` + `HAVE_LINUX_UDMABUF_H`
- Integration setup:
  - `llvmpipe_init_screen_resource_funcs()`
  - `llvmpipe_init_context_resource_funcs()`

**Dependencies**
- Gallium interfaces: `pipe/p_context.h`, `pipe/p_screen.h`, `util/u_transfer.h`, etc.
- Winsys interop via `frontend/sw_winsys.h` displaytarget APIs.
- Linux-specific mmap/udmabuf/drm-fourcc paths under compile-time guards.
- llvmpipe subsystems: flush/state/setup/raster linkage (`lp_flush.h`, `lp_setup.h`, etc.).

**Integration role**
- Acts as the memory and resource boundary between Gallium frontend state tracking and llvmpipe CPU raster/LLVM execution.
- Provides cross-process/resource-sharing hooks (FD/KMS/shared handles), sparse binding hooks, and CPU-visible mappings used by transfer and rendering code.

**Risks**
- Complex ownership matrix (`tex_data`/`data`/`dt`/imported memobj/dmabuf/sparse mmaps) is error-prone for leaks/double-free/regression.
- Sparse paths depend heavily on page/tile alignment and platform behavior.
- Some behavior is Linux-only; feature parity differs across OS.
- `resource_size()` relies on `total_alloc_size` for textures; ensure this field is consistently maintained by all creation paths.

**Study notes**
- Trace one full path each for: regular texture, displaytarget texture, sparse texture, and imported FD resource.
- Focus on how `pipe_resource.flags` alter both layout and teardown semantics.
- Review interaction between `llvmpipe_flush_resource()` and map flags (`UNSYNCHRONIZED`, `DONTBLOCK`) for CPU/GPU ordering guarantees.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_texture.h`

**Purpose**
- Declares llvmpipe resource/transfer/memory-allocation data structures and resource-related API surface used across the driver.

**Important symbols/configuration**
- Core structs:
  - `struct llvmpipe_resource`
  - `struct llvmpipe_transfer`
  - `struct llvmpipe_memory_allocation`
  - `struct llvmpipe_memory_object`
- Enums:
  - `lp_texture_usage`
  - `llvmpipe_memory_fd_type`
- Helpers:
  - `llvmpipe_resource_is_texture()`, `llvmpipe_resource_is_1d()`
  - stride/sample helpers and cast wrappers.
- Public entry points for map/unmap, transfer-map-ms, texel offset, resource reference query.

**Dependencies**
- Gallium `pipe_resource` types, Mesa util bitset/list/debug utilities, llvmpipe limits.

**Integration role**
- Shared contract between resource management (`lp_texture.c`) and higher-level code using llvmpipe resources/sampler behavior.

**Risks**
- ABI-like coupling inside driver: changing struct layout/field semantics impacts many call sites.
- Inline target classification helpers are critical; unexpected target values assert.

**Study notes**
- Treat this file as the canonical ownership/metadata model for llvmpipe resources before reading implementation details.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_texture_handle.c`

**Purpose**
- Implements bindless-style texture/image handle support in llvmpipe by generating, caching, and dispatching JIT LLVM functions for sample/fetch/size/image ops.

**Important symbols/configuration**
- Handle APIs wired into `pipe_context`:
  - `llvmpipe_create_texture_handle()`, `llvmpipe_create_image_handle()`, delete counterparts.
- Sampler matrix lifecycle:
  - `llvmpipe_init_sampler_matrix()`, `llvmpipe_sampler_matrix_destroy()`
- JIT compilers:
  - `compile_sample_function()`, `compile_image_function()`, `compile_size_function()`
  - trampoline JITs: `compile_jit_sample_function()`, `compile_jit_fetch_function()`, `compile_jit_size_function()`
- Runtime caches:
  - `get_sample_function()/get_fetch_function()/get_size_function()`
  - `lp_function_cache` with atomic “latest cache” + clone/swap (“RCU-style”) updates.
- Shader-driven pre-registration:
  - `llvmpipe_register_shader()` scans NIR instructions, records needed sample keys/image ops.

**Dependencies**
- NIR (`nir_builder`, instruction walkers), Gallivm/LLVM builder APIs, Mesa hash tables/dynarrays/atomics, disk shader cache (`lp_disk_cache_*`).

**Integration role**
- Bridges shader IR needs to concrete callable CPU JIT functions, minimizing up-front compile cost via lazy per-key compilation and caching.
- Central for texture sampling/image operation performance in llvmpipe compute/fragment execution paths.

**Risks**
- Concurrency complexity: atomic cache pointer + lock + deferred cache destruction requires strict lifetime discipline.
- Potential compile latency spikes on first-use keys/ops.
- Memory growth risk until `llvmpipe_clear_sample_functions_cache()` compacts promoted entries and clears trash caches.
- Correctness relies on stable struct-state hashing and memcmp-based deduplication.

**Study notes**
- Follow the two-stage dispatch model: “jit trampoline function” -> cache lookup/compile -> specialized function call.
- Compare sampled texture vs storage image registration paths (`sampled` vs `storage` flags on `lp_texture_functions`).

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/lp_texture_handle.h`

**Purpose**
- Declares sampler-matrix data model and public APIs for texture/image handle JIT management.

**Important symbols/configuration**
- `struct lp_function_cache`: atomic latest hash table + deferred trash list.
- `enum lp_function_cache_type`: sample/fetch/size cache partitions.
- `struct lp_sampler_matrix`:
  - registered textures/samplers
  - active sample keys/image ops bitsets
  - JIT trampoline arrays and compile callbacks
  - lock, shared LLVM context ref, gallivm ownership list.
- API: init/destroy/register_shader/clear_cache.

**Dependencies**
- util bitset/atomic/dynarray/mutex, gallivm sample/jit headers.

**Integration role**
- Shared definition layer between llvmpipe context and `lp_texture_handle.c` runtime JIT/caching logic.

**Risks**
- Matrix fields are highly stateful; partial initialization/teardown errors can cause stale function pointers or leaks.

**Study notes**
- Keep mental model of three cache tiers: global jit trampolines, per-texture function sets, hash-table compile caches.

---

## FILE: `sources/graphics/mesa/src/gallium/drivers/llvmpipe/meson.build`

**Purpose**
- Build manifest for the llvmpipe static library, dependency wiring, and llvmpipe unit tests.

**Important symbols/configuration**
- `files_llvmpipe` includes both `lp_texture*` and `lp_texture_handle*` sources.
- `libllvmpipe = static_library(...)` with dependencies:
  - mandatory LLVM/NIR/mesautil
  - `dep_libdrm` linked in this target.
- `driver_llvmpipe = declare_dependency(...)` exports compile/link deps.
- `with_tests` block builds several llvmpipe test executables.

**Dependencies**
- Meson build vars from higher-level Mesa build (`dep_llvm`, `idep_nir_headers`, `inc_*`, `sha1_h`, etc.).

**Integration role**
- Ensures texture/resource and texture-handle JIT code are part of llvmpipe and available to gallium driver linkage/tests.

**Risks**
- Feature code guarded by C preprocessor macros still compiles into target; runtime behavior differs by platform/libs.
- Missing external deps (LLVM/libdrm) would affect build availability of llvmpipe paths.

**Study notes**
- Use this file to quickly confirm whether a source participates in llvmpipe and whether test coverage exists in this driver subtree.

