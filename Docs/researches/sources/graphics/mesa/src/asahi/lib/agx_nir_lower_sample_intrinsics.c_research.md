# Research: sources/graphics/mesa/src/asahi/lib/agx_nir_lower_sample_intrinsics.c

Source group: `group-020803-702c121e60d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/asahi/lib/agx_abi.h`
- **Purpose:** Central ABI slot/address constants shared between AGX shader parts (VS/FS prolog/epilog, uniforms, exports) and robustness helper mappings.
- **Important symbols/config:** `AGX_ABI_VIN_*`, `AGX_ABI_FOUT_*`, `AGX_ABI_VUNI_*`, `AGX_ABI_FUNI_*`; fixed VA constants `AGX_ZERO_PAGE_ADDRESS`, `AGX_SCRATCH_PAGE_ADDRESS`.
- **Dependencies:** Used by compiler/lowering/linking/device setup code; assumes `ALIGN_POT` and 16-bit register slot conventions.
- **Integration role:** Contract layer between NIR lowering + binary linking + runtime command submission.
- **Risks:** Any slot drift silently corrupts dataflow across shader stages; fixed-address assumptions must match VM reservation logic.
- **Study notes:** Cross-check all `AGX_ABI_*` reads/writes in `agx_nir_prolog_epilog.c`, `agx_linker.c`, `agx_device.c`.

## `sources/graphics/mesa/src/asahi/lib/agx_bg_eot.c`
- **Purpose:** Builds/caches internal background and end-of-tile shaders (NIR generation + compile + upload), including precompiled helper program upload.
- **Important symbols/config:** `agx_get_bg_eot_shader`, `agx_build_background_shader`, `agx_build_end_of_tile_shader`, `agx_get_precompiled`; cache + pool + hash table + lock.
- **Dependencies:** NIR passes (`agx_nir_lower_tilebuffer`, MSAA lowering, texture lowering), compiler (`agx_compile_shader_nir`), pool upload, `libagx_programs`.
- **Integration role:** Supplies internal render passes for tile load/store and helper kernels required by render pipeline control flow.
- **Risks:** Threading correctness relies on atomic publish + mutex; skipped spilled RTs in EOT path can cause feature gaps for blits.
- **Study notes:** Track key fields (`reserved_preamble`, `tib`, ops) from callers to understand cache hit behavior and shader variants.

## `sources/graphics/mesa/src/asahi/lib/agx_bg_eot.h`
- **Purpose:** Public interface/types for background/EOT shader cache and precompiled helper shader access.
- **Important symbols/config:** `agx_bg_eot_cache`, `agx_bg_eot_key`, `agx_bg_eot_op`, `agx_precompiled_shader`.
- **Dependencies:** `agx_device`, `agx_tilebuffer`, `pool`, `libagx_shaders` enums.
- **Integration role:** Shared contract between render code and internal shader generation/cache implementation.
- **Risks:** Key structure stability is critical for hash correctness and cache reuse.
- **Study notes:** Follow where `agx_bg_eot_key` is populated to see which render-state changes trigger recompilation.

## `sources/graphics/mesa/src/asahi/lib/agx_bo.c`
- **Purpose:** BO lifetime management with cache buckets/LRU, refcounting, periodic debug dump, and allocation fallback behavior.
- **Important symbols/config:** `agx_bo_cache_fetch/put/evict_all`, `agx_bo_create`, `agx_bo_unreference`, cache stale threshold (~1–2s).
- **Dependencies:** device ops (`bo_alloc`), atomic ops, mutexes, decode hooks, util hash/list/ralloc.
- **Integration role:** Core memory object allocator/recycler used by all shader, command, and resource paths.
- **Risks:** Concurrency around import/unreference is subtle; cache policy may cause fragmentation or oversized reuse misses.
- **Study notes:** Inspect interaction with `agx_device.c` `agx_bo_alloc/free/import/export` for complete BO lifecycle.

## `sources/graphics/mesa/src/asahi/lib/agx_bo.h`
- **Purpose:** BO data model + flags + exported APIs for creation/refcount/import/export/cache.
- **Important symbols/config:** `enum agx_bo_flags`, `struct agx_bo`, writer packing helpers, `agx_bo_create/unreference/import/export`.
- **Dependencies:** Used by device, scratch, pool, decoder, submission paths.
- **Integration role:** Shared ABI for GPU memory objects and synchronization ownership metadata.
- **Risks:** Flag misuse (shared/shareable/readonly/exec/low_va) can break binding, caching, or security assumptions.
- **Study notes:** Track `writer` semantics through queue submission and implicit sync paths.

## `sources/graphics/mesa/src/asahi/lib/agx_border.c`
- **Purpose:** Packs sampler border color according to texture format-specific encoding rules.
- **Important symbols/config:** `get_channel_info`, `pack_channel`, `agx_pack_border`; special-case compressed/sRGB layouts.
- **Dependencies:** util format descriptions/conversion helpers, AGX pack structs.
- **Integration role:** Ensures border colors match hardware descriptor interpretation and Vulkan swizzle expectations.
- **Risks:** Missing compressed-format cases or bad sRGB handling causes sampling mismatches.
- **Study notes:** Compare with sampler descriptor creation callsites to confirm swizzle/order assumptions end-to-end.

## `sources/graphics/mesa/src/asahi/lib/agx_device.c`
- **Purpose:** Device bring-up/teardown, DRM/virtio op selection, VA layout, queue management, BO helpers, UUID/timestamp utilities.
- **Important symbols/config:** `agx_open_device`, `agx_close_device`, debug flags table, fixed reservations (robustness + printf + zero/scratch pages), `agx_device_drm_ops`.
- **Dependencies:** DRM ioctls, virtio fallback, VMA heaps, BO layer, decode, libagx shader tables, GLSL singleton.
- **Integration role:** Central runtime backbone that initializes all low-level resources for command submission and shader execution.
- **Risks:** Hardcoded VA/heap layout assumptions; failures in bind/reservation can break robustness/precompiled shader expectations.
- **Study notes:** Verify invariants linking `AGX_ZERO_PAGE_ADDRESS`/`LIBAGX_PRINTF_BUFFER_ADDRESS` with `agx_abi.h` and shader codegen.

## `sources/graphics/mesa/src/asahi/lib/agx_device.h`
- **Purpose:** Defines `agx_device` state, ops vtable, debug bits, and key inline helpers.
- **Important symbols/config:** `struct agx_device`, `agx_device_ops_t`, `AGX_DBG_*`, BO cache bucket constants, sparse RO address helpers.
- **Dependencies:** DRM UAPI structs, BO/VMA/printf/decode headers.
- **Integration role:** Shared platform abstraction for both native DRM and virtio paths.
- **Risks:** Large shared struct increases coupling; layout/field semantics must remain consistent across many modules.
- **Study notes:** Map who writes/reads `sparse_ro_offset`, `txf_sampler`, `queue_id`, and `bo_cache` fields.

## `sources/graphics/mesa/src/asahi/lib/agx_device_virtio.c`
- **Purpose:** Virtio implementation of device ops: ioctl proxying, BO create/bind/map, params query, submit packing.
- **Important symbols/config:** `agx_virtio_simple_ioctl`, `agx_virtio_bo_alloc`, `agx_virtio_submit`, `agx_virtio_device_ops`.
- **Dependencies:** `vdrm` protocol, `asahi_proto.h`, virtgpu blob APIs.
- **Integration role:** Drop-in backend for remote/virtualized Asahi context while preserving driver-level interfaces.
- **Risks:** Manual request sizing/serialization errors can desync guest/host protocol; unbind returns `0` even on request error path.
- **Study notes:** Compare request/response struct usage with `asahi_proto.h` definitions for strict wire compatibility.

## `sources/graphics/mesa/src/asahi/lib/agx_device_virtio.h`
- **Purpose:** Thin declarations for virtio helpers.
- **Important symbols/config:** `agx_virtio_simple_ioctl`, `agx_virtio_open_device`.
- **Dependencies:** `agx_device.h`.
- **Integration role:** Enables `agx_device.c` to switch backend at runtime.
- **Risks:** Minimal; mostly interface consistency.
- **Study notes:** Keep aligned with ops table changes in `agx_device.h`.

## `sources/graphics/mesa/src/asahi/lib/agx_helpers.h`
- **Purpose:** Shared packing/translation helpers for sampler state, swizzles, layouts, ZLS, null descriptors, robustness math, decompress args.
- **Important symbols/config:** `agx_pack_txf_sampler`, `agx_set_null_texture`, `agx_set_null_pbe`, `agx_calculate_vbo_clamp`, `libagx_decompress` macro wrapper.
- **Dependencies:** AGX pack enums, ABI constants, format/layout helpers, libagx shader args.
- **Integration role:** Utility glue reducing repeated low-level encoding logic across render/compile paths.
- **Risks:** Hidden assumptions (sample counts, tiling validity, null texture semantics) can propagate broad bugs.
- **Study notes:** Validate all helper preconditions against callsites (especially robustness and null resource setup).

## `sources/graphics/mesa/src/asahi/lib/agx_linker.c`
- **Purpose:** Fast binary linker for shader parts (prolog/main/epilog), including optional per-sample loop patching.
- **Important symbols/config:** `agx_fast_link`, hardcoded loop bytecode (`sample_loop_header/footer`), patched branch/sample-count offsets.
- **Dependencies:** BO alloc/map, ABI slot expectations, shader part metadata, scratch bucket mapping.
- **Integration role:** Runtime assembly step to compose monolithic executable variants cheaply.
- **Risks:** Binary patch offsets are fragile to ISA/encoding assumptions; incorrect metadata aggregation affects pass type and varyings.
- **Study notes:** Audit invariants around `nr_samples_shaded`, `tag_write_disable`, and CF binding merge logic.

## `sources/graphics/mesa/src/asahi/lib/agx_linker.h`
- **Purpose:** Public linker-side structs/keys and lowering entrypoints for VS/FS prolog/epilog workflows.
- **Important symbols/config:** `agx_linked_shader`, `agx_vs_prolog_key`, `agx_fs_prolog_key`, `agx_fs_epilog_key`, blend key pack/unpack helpers.
- **Dependencies:** compile structs, NIR blend/lowering interfaces, VBO robustness definitions.
- **Integration role:** Canonical key schema connecting pipeline state to generated shader-part binaries.
- **Risks:** Packed-bitfield structs require strict ABI stability; key mismatch can cause wrong shader cache hits.
- **Study notes:** Cross-check key fields with cache lookup/generation sites for completeness and determinism.

## `sources/graphics/mesa/src/asahi/lib/agx_nir_format_helpers.h`
- **Purpose:** Small helper to sign-extend loaded integer vectors for pure signed formats.
- **Important symbols/config:** `nir_sign_extend_if_sint`.
- **Dependencies:** util format description + NIR format conversion utility.
- **Integration role:** Used by tilebuffer/VBO lowering to keep signed integer semantics correct.
- **Risks:** Assumes format channel metadata consistency; limited scope.
- **Study notes:** Verify where called to ensure all signed load paths pass through it.

## `sources/graphics/mesa/src/asahi/lib/agx_nir_lower_msaa.c`
- **Purpose:** NIR lowering for monolithic MSAA/sample-shading behavior (per-sample loops and active sample masking).
- **Important symbols/config:** `agx_nir_lower_to_per_sample`, `agx_nir_wrap_per_sample_loop`, `agx_nir_lower_monolithic_msaa`.
- **Dependencies:** AGX-specific intrinsics (`load_active_samples_agx`, local pixel IO), generic NIR control-flow transforms.
- **Integration role:** Converts abstract sample intrinsics into execution model compatible with AGX monolithic fragment paths.
- **Risks:** Loop/control-flow rewrites are delicate; typo-level issues can duplicate/skip per-sample work.
- **Study notes:** Pair with epilog path in `agx_nir_prolog_epilog.c` to understand monolithic vs non-monolithic divergence.

## `sources/graphics/mesa/src/asahi/lib/agx_nir_lower_sample_intrinsics.c`
- **Purpose:** Lowers sample-related FS intrinsics to AGX-friendly forms without depending on fixed sample count.
- **Important symbols/config:** `agx_nir_lower_sample_intrinsics`, handling for sample positions, sample mask in, helper invocation, barycentrics, sample-mask output.
- **Dependencies:** AGX tilebuffer intrinsics, NIR builders/opcodes.
- **Integration role:** Compile-time canonicalization step before later sample-count-specific lowerings.
- **Risks:** OpenGL/Vulkan semantic split (`ignore_sample_mask_without_msaa`) is easy to mishandle.
- **Study notes:** Validate ordering assumptions with subsequent MSAA lowering passes.

## `sources/graphics/mesa/src/asahi/lib/agx_nir_lower_tilebuffer.c`
- **Purpose:** Rewrites FS load/store outputs to tilebuffer ops or spilled memory image ops; tracks translucency/masks.
- **Important symbols/config:** `agx_nir_lower_tilebuffer`, `store_tilebuffer/load_tilebuffer`, spill handle scheme (`bindless_base + 2*rt + pbe`), interlock+fence logic.
- **Dependencies:** tilebuffer layout, format helpers, AGX intrinsics, texture lowering.
- **Integration role:** Core pass mapping API framebuffer semantics onto AGX tile memory model.
- **Risks:** Spill path complexity (bounds/interlock/sample coverage) and mask handling can impact correctness/perf.
- **Study notes:** Trace how `translucent` and `bindless_base` outputs feed pass-type decisions and descriptor allocation.

## `sources/graphics/mesa/src/asahi/lib/agx_nir_lower_uvs.c`
- **Purpose:** Lowers VS outputs to UVS memory layout, computes unlinked layout, and links varying slots by interpolation class.
- **Important symbols/config:** `agx_nir_lower_uvs`, `agx_assign_uvs`, `agx_link_varyings_vs_fs`, `agx_unlinked_uvs_layout` population.
- **Dependencies:** NIR output intrinsics, AGX pack structs, shader varying enums, poly helper for primitives.
- **Integration role:** Bridges VS-produced varyings and FS coefficient binding setup.
- **Risks:** Slot/component accounting errors can misbind varyings; layer/viewport special handling is subtle.
- **Study notes:** Inspect interactions with FS binding generation and sprite/provoking-vertex rules.

## `sources/graphics/mesa/src/asahi/lib/agx_nir_lower_vbo.c`
- **Purpose:** Lowers VS `load_input` into AGX vertex buffer loads with robustness, format conversion, swizzle, and instancing logic.
- **Important symbols/config:** `agx_nir_lower_vbo`, `agx_vbo_internal_format`, robust OOB handling (`GL` vs `D3D`, soft-fault path), dynamic stride support.
- **Dependencies:** util format descriptions/converters, AGX intrinsics for VBO base/clamp/stride.
- **Integration role:** Key frontend pass for vertex fetch correctness/performance across many formats.
- **Risks:** Format edge cases (RGB10A2, fixed-point, normalization) and robustness branches are high-risk for subtle data corruption.
- **Study notes:** Focus on OOB strategy differences and which paths rely on reserved low-address carveout.

## `sources/graphics/mesa/src/asahi/lib/agx_nir_lower_vbo.h`
- **Purpose:** Declares VBO lowering API and robustness model enums.
- **Important symbols/config:** `enum agx_robustness_level`, `struct agx_robustness`, `AGX_MAX_ATTRIBS/VBUFS`.
- **Dependencies:** NIR and util format types.
- **Integration role:** Shared contract between prolog generation and vertex input lowering.
- **Risks:** Robustness level semantics must stay synchronized with lowering implementation.
- **Study notes:** Check where robustness level is chosen per API/profile.

## `sources/graphics/mesa/src/asahi/lib/agx_nir_prolog_epilog.c`
- **Purpose:** Generates and lowers VS/FS prolog/epilog shader parts, maps non-monolithic uniforms/exports to ABI, handles blend/depth/stipple/statistics logic.
- **Important symbols/config:** `agx_nir_vs_prolog`, `agx_nir_fs_prolog`, `agx_nir_fs_epilog`, `agx_nir_lower_fs_output_to_epilog`, uniform mapping to `AGX_ABI_*`.
- **Dependencies:** many passes (`agx_nir_lower_*`, `nir_lower_blend`, poly helpers), tilebuffer layout, linker key structs.
- **Integration role:** Central shader-part construction pipeline for non-monolithic linking strategy.
- **Risks:** Extremely stateful ordering of passes and ABI export/import; mistakes can break sample shading, early tests, or blending correctness.
- **Study notes:** Build a pass-order matrix (prolog/main/epilog, monolithic vs linked) to reason about correctness.

## `sources/graphics/mesa/src/asahi/lib/agx_ppp.h`
- **Purpose:** PPP update packing helpers/macros, size computation, validation, merge support, final command emission.
- **Important symbols/config:** `agx_ppp_update_size`, `agx_new_ppp_update`, `agx_ppp_push*`, `agx_ppp_fini`.
- **Dependencies:** generated AGX pack structs, BO pointer wrapper.
- **Integration role:** Encodes render pipeline state blocks for VDM command streams.
- **Risks:** Header-present bits and size accounting must match exactly; debug-only checks hide release-mode overruns.
- **Study notes:** Validate all present-bit producers against `agx_ppp_update_size` cases.

## `sources/graphics/mesa/src/asahi/lib/agx_scratch.c`
- **Purpose:** Manages global scratch/spill buffer allocation layout per core/subgroup and debug accounting.
- **Important symbols/config:** `agx_scratch_alloc`, `agx_scratch_realloc`, spill size bucketing (`log4_bsize`, `count`), helper header/blocklist initialization.
- **Dependencies:** BO alloc/map, libagx helper structs, device core topology.
- **Integration role:** Provides backing memory for register spills across compute/graphics kernels.
- **Risks:** Complex sizing math and core mask iteration; wrong blocklist encoding can cause hard-to-debug GPU faults.
- **Study notes:** Compare spill bucket computation with compiler-reported `scratch_size` usage in linker/USC packing.

## `sources/graphics/mesa/src/asahi/lib/agx_scratch.h`
- **Purpose:** Scratch allocator state and public APIs.
- **Important symbols/config:** `struct agx_scratch`, debug fields under `SCRATCH_DEBUG`, lifecycle/debug functions.
- **Dependencies:** `agx_device.h`, pack structs.
- **Integration role:** Shared interface for subsystems requesting spill capacity.
- **Risks:** Debug/non-debug field divergence requires careful conditional usage.
- **Study notes:** Confirm all users call `agx_scratch_init/fini` exactly once per device context.

## `sources/graphics/mesa/src/asahi/lib/agx_tilebuffer.c`
- **Purpose:** Builds tilebuffer layout (RT ordering, spill decision, sample/tile sizing) and USC shared config.
- **Important symbols/config:** `agx_build_tilebuffer_layout`, spill thresholds (`MAX_BYTES_PER_SAMPLE`, `MAX_BYTES_PER_TILE`), `agx_tilebuffer_pack_usc`.
- **Dependencies:** util format metadata, AIL renderable format mapping.
- **Integration role:** Governs render target placement in tile memory vs spill, impacting many FS lowering and pass-type decisions.
- **Risks:** Heuristic thresholds and format-size assumptions directly affect correctness/perf/memory usage.
- **Study notes:** Compare with tests (`test-tilebuffer.cpp`) and verify multisample/attachmentless update path.

## `sources/graphics/mesa/src/asahi/lib/agx_tilebuffer.h`
- **Purpose:** Tilebuffer layout struct + APIs for layout creation, MSAA/sample lowerings, and format/mask queries.
- **Important symbols/config:** `struct agx_tilebuffer_layout`, `AGX_MAX_RENDER_TARGETS`, inline accessors (`agx_tilebuffer_offset_B`, `agx_tilebuffer_spills`).
- **Dependencies:** DRM render cmd struct, pack formats, NIR forward decls.
- **Integration role:** Shared contract between render setup and NIR lowering passes.
- **Risks:** Accessor preconditions (non-spilled offset) are assertion-based.
- **Study notes:** Track who mutates `nr_samples` and when `agx_tilebuffer_pack_usc` is re-run.

## `sources/graphics/mesa/src/asahi/lib/agx_usc.h`
- **Purpose:** Helper utilities for building USC control streams (size math, shared config, immediate uniform emission).
- **Important symbols/config:** `agx_usc_size`, `agx_usc_shared`, `agx_usc_immediates`, `agx_usc_shared_non_fragment`.
- **Dependencies:** AGX pack definitions, compiler rodata metadata.
- **Integration role:** Common USC encoding logic used by shader upload/link/precompiled kernel setup.
- **Risks:** Shared-memory mode selection (imageblock/local/none) has strict hardware expectations.
- **Study notes:** Compare callsites in compile/link/precompiled paths for consistency of register counts and shared config.

## `sources/graphics/mesa/src/asahi/lib/agx_uvs.h`
- **Purpose:** UVS layout/varying-link data structures and public APIs.
- **Important symbols/config:** `enum uvs_group`, `struct agx_unlinked_uvs_layout`, `struct agx_varyings_vs`, `agx_assign_uvs`, `agx_link_varyings_vs_fs`.
- **Dependencies:** AGX pack structs, shader enums, NIR type.
- **Integration role:** Type-level contract for VS/FS varying linking and packed VDM/OUTPUT_SELECT setup.
- **Risks:** Packed struct size invariants (`static_assert`) must match consumers.
- **Study notes:** Correlate with `agx_nir_lower_uvs.c` to understand each field’s lifecycle.

## `sources/graphics/mesa/src/asahi/lib/agx_va.c`
- **Purpose:** VA allocator wrapper over util_vma_heap with guard-page policy and optional fixed-address mapping.
- **Important symbols/config:** `agx_va_alloc`, `agx_va_free`, heap selection by `AGX_VA_USC`, unconditional `guard_size` addition.
- **Dependencies:** device VMA heaps/lock, optional unbind via `agx_bo_bind`.
- **Integration role:** Underpins BO virtual address placement and robustness overread protection.
- **Risks:** Guard-page always-on affects accounting; fixed-address failure handling is simple boolean.
- **Study notes:** Verify size/alignment expectations at BO bind/unbind boundaries.

## `sources/graphics/mesa/src/asahi/lib/asahi_proto.h`
- **Purpose:** Virtio command protocol structs/enums shared by guest driver and host.
- **Important symbols/config:** `enum asahi_ccmd`, `ASAHI_CCMD` macro, request/response payload layouts for ioctl/get_params/gem/vm_bind/submit.
- **Dependencies:** DRM Asahi UAPI + vdrm base types/macros.
- **Integration role:** Wire-format contract for `agx_device_virtio.c`.
- **Risks:** Any field packing drift is protocol-breaking; flexible payloads require strict length computation.
- **Study notes:** Keep host implementation and this header version-locked.

## `sources/graphics/mesa/src/asahi/lib/decode.c`
- **Purpose:** Command stream/USC/PPP decoder and disassembler integration for debugging/tracing.
- **Important symbols/config:** stateful decoders (`agxdecode_vdm/cdm/usc`), tracked mapped BO set, dump stream/file rotation, libagxdecode API wrappers.
- **Dependencies:** AGX pack unpack/print, disassembler, util dynarray/hexdump, BO mappings.
- **Integration role:** Diagnostic tooling for command and shader stream introspection.
- **Risks:** Heavy reliance on asserts; malformed streams can abort rather than recover.
- **Study notes:** Use alongside `AGX_DBG_TRACE` and BO tracking paths to debug runtime faults.

## `sources/graphics/mesa/src/asahi/lib/decode.h`
- **Purpose:** Public decode API declarations for driver and external library usage.
- **Important symbols/config:** context lifecycle, cmdstream decode entrypoints, BO track hooks, `libagxdecode_config`.
- **Dependencies:** BO type, DRM params, util dynarray forward decl.
- **Integration role:** Interface boundary between runtime and debug decoding subsystem.
- **Risks:** API assumes caller tracks BO allocation/free events accurately.
- **Study notes:** Validate all allocation sites pair `agxdecode_track_alloc/free` under trace mode.

## `sources/graphics/mesa/src/asahi/lib/dyld_interpose.h`
- **Purpose:** Macro helper for macOS dyld symbol interposition.
- **Important symbols/config:** `DYLD_INTERPOSE`.
- **Dependencies:** Mach-O section naming conventions.
- **Integration role:** Utility for wrapper tooling (not core Linux execution path).
- **Risks:** Platform-specific behavior; misuse can cause hard-to-debug symbol replacement issues.
- **Study notes:** Confirm only enabled in macOS-specific builds/usages.

## `sources/graphics/mesa/src/asahi/lib/meson.build`
- **Purpose:** Build graph for `asahi_lib`, decode libs/tools, generated `libagx_shaders`, tests, and optional macOS wrapper.
- **Important symbols/config:** `libasahi_lib_files`, `libasahi_decode(_shared)`, `custom_target(libagx_shaders)`, conditional tests/tools.
- **Dependencies:** `libvdrm`, `libpoly_nir`, `agx_pack`, libdrm, mesautil/NIR/libagx deps.
- **Integration role:** Assembles all source units in this group into static/shared artifacts and test binaries.
- **Risks:** Feature gating (`with_tools`, `dep_iokit`, `with_tests`) can hide breakage in less-used build variants.
- **Study notes:** For research runs, map this file to understand which sources are shipping vs tool-only/debug-only paths.

