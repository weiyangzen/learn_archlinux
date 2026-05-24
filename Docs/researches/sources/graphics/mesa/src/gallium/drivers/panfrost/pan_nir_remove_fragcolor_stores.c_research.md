# Research: sources/graphics/mesa/src/gallium/drivers/panfrost/pan_nir_remove_fragcolor_stores.c

Source group: `group-021094-91343dea3b01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_nir_lower_res_indices.c`

- **Purpose:** NIR lowering pass that rewrites resource indices/handles to Panfrost ABI-specific descriptor tables, with split behavior for Midgard/Bifrost (`arch <= 7/8`) vs Valhall+ (`arch >= 9`).
- **Important symbols/config:**
  - `panfrost_nir_lower_res_indices()` dispatches to `va_lower_res_indices` (Valhall path) or `mid_lower_res_indices` (legacy path).
  - `mid_image_offset()` and `mid_texel_buffer_offset()` compute attribute-table offsets for vertex-stage images/texel buffers.
  - `va_lower_tex()/va_lower_image_intrin()/va_lower_*` rewrite texture/sampler/image/UBO/SSBO handles with `pan_res_handle`/`pan_nir_res_handle`.
- **Dependencies:** NIR builder/instruction pass APIs; Panfrost resource-table helpers from `pan_nir.h`/`pan_shader.h`; architecture gating via `pan_arch(gpu_id)`.
- **Integration role:** Runs in shader compile pipeline before sysval lowering/back-end compile so backend sees ABI-correct resource addressing.
- **Risks/limits:**
  - Explicit TODOs: query ops (`image_size/samples`, non-`txf` tex ops) intentionally not index-adjusted on legacy path.
  - Legacy path relies on static assumptions about attribute packing and shader stage.
- **Study notes:** Compare this with descriptor setup code to confirm table numbering contracts (`PAN_TABLE_*`) and verify query-path TODO coverage.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_nir_lower_sysvals.c`

- **Purpose:** Replaces selected intrinsics/texture-size queries with loads from a dedicated sysval UBO slot, while building a compact sysval table (`panfrost_sysvals`).
- **Important symbols/config:**
  - `sysval_for_intrinsic()` maps NIR intrinsics to packed sysval IDs (`PAN_SYSVAL(...)`), with per-arch exclusions (`load_ssbo_address`/`load_draw_id` on newer arch).
  - `lookup_sysval()` deduplicates sysvals via `_mesa_hash_table_u64`.
  - `remap_load_ubo()` shifts UBO indices to insert sysval UBO at `PAN_UBO_SYSVALS + 1`.
  - `uses_sysvals()` fast precheck; fragment shaders always treated as needing sysvals (blend constants reservation).
- **Dependencies:** NIR optimization/lowering passes (`nir_opt_*`, instruction pass); Mesa hash table; Panfrost sysval encoding macros/constants.
- **Integration role:** Core ABI bridge between high-level NIR intrinsics and runtime-provided sysval buffer consumed by generated shaders.
- **Risks/limits:**
  - Commented known issue: `txs` lowering is broken for dynamic indexing.
  - Heavily depends on constant folding before lowering; non-constant paths may escape or assert.
  - Assumes default UBO model (`first_ubo_is_default_ubo`) in related pipeline.
- **Study notes:** Track where `panfrost_sysvals` gets uploaded/populated to confirm offsets (`vec4_index*16 + offset`) match runtime layout.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_nir_remove_fragcolor_stores.c`

- **Purpose:** Drops fragment `store_output` writes targeting color attachments beyond `nr_cbufs`.
- **Important symbols/config:** `pass()` checks `FRAG_RESULT_DATA0 + i` against runtime `nr_cbufs`.
- **Dependencies:** NIR intrinsic pass helper; Gallium fragment output location enums.
- **Integration role:** Prevents unnecessary/invalid MRT writes after `gl_FragColor` lowering and dynamic RT count selection.
- **Risks/limits:** Only affects `store_output`; assumes location mapping follows contiguous `FRAG_RESULT_DATA*`.
- **Study notes:** Used from FS compile key path (`nr_cbufs_for_fragcolor`) in `pan_shader.c`.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_precomp.c`

- **Purpose:** Manages precompiled compute-kernel cache and launch path for libpan precompiled shaders across JM (`arch<=9`) and CSF (`arch>=10`) execution models.
- **Important symbols/config:**
  - `GENX(panfrost_precomp_cache_init/cleanup)` allocates cache, pools, program table.
  - `panfrost_precomp_shader_create()` uploads kernel binary and builds shader state descriptor (`RENDERER_STATE` or `SHADER_PROGRAM`).
  - `emit_tls()` allocates/initializes TLS/WLS descriptors and backing BOs.
  - `GENX(panfrost_launch_precomp)()` builds dispatch jobs or CS commands, push uniforms/sysvals, and barrier handling.
  - `panfrost_ftz_mode()` maps shader FTZ flags to HW enum (arch>=9 path).
- **Dependencies:** Pan pools/descriptors, libpan precompiled kernel metadata, per-arch GenXML packers, command submission helpers (`pan_jc_add_job`, CS builder).
- **Integration role:** Fast-path runtime for internal compute operations without full frontend compilation.
- **Risks/limits:**
  - `panfrost_precomp_shader_destroy()` is a stub (`XXX`) so lifetime cleanup relies on pool lifetime semantics.
  - Multiple arch-specific codepaths increase divergence risk.
  - Uses asserts for allocation/assumptions in launch path.
- **Study notes:** Verify all `libpan_shaders_program` indices are bounds-safe and synchronized with generated program table.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_precomp.h`

- **Purpose:** Public interface and data structures for precompiled-kernel cache and launch.
- **Important symbols/config:**
  - `struct panfrost_precomp_shader` stores `pan_shader_info`, local size, code/state GPU pointers.
  - `struct panfrost_precomp_cache` holds lock, pools, program table, per-program cached shader pointers.
  - `GENX(...)` prototypes and `MESA_DISPATCH_PRECOMP` alias.
- **Dependencies:** `PAN_ARCH` compile-time define, screen/pool/job/libpan headers.
- **Integration role:** Shared contract between screen/device init code and runtime dispatch sites.
- **Risks/limits:** Cache array is fixed to `LIBPAN_SHADERS_NUM_PROGRAMS`; requires enum/table consistency.
- **Study notes:** Check which component owns `precomp_cache` on `panfrost_device` and cleanup ordering with pool teardown.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_public.h`

- **Purpose:** Minimal external entry-point declaration for creating Panfrost pipe screen.
- **Important symbols/config:** `panfrost_create_screen(int fd, const pipe_screen_config*, struct renderonly*)`.
- **Dependencies:** Gallium `pipe_screen` forward decls and `renderonly`.
- **Integration role:** Driver-facing C API boundary used by loader/frontends.
- **Risks/limits:** Very thin header; ABI stability depends on function signature remaining fixed.
- **Study notes:** Pair with `pan_screen.c` implementation for creation flow and failure paths.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_resource.c`

- **Purpose:** Central resource subsystem: creation/import/export, modifier/layout selection, CPU mapping, staging blits, damage tracking, AFBC/AFRC/MTK handling, format legalization, and AFBC progressive packing (AFBC-P).
- **Important symbols/config:**
  - **Layout/modifier decisions:** `panfrost_best_modifier`, `panfrost_should_afbc/afrc/tile`, `strict_import`, `panfrost_resource_try_setup`.
  - **Create/import/export:** `panfrost_resource_create_with_modifier`, `panfrost_resource_from_handle`, `panfrost_resource_get_handle`.
  - **Mapping path:** `panfrost_ptr_map/unmap`, staging for AFBC/AFRC, BO shadowing/discard logic, tiled software load/store helpers.
  - **Compatibility/legalization:** `pan_legalize_format`, `pan_resource_modifier_convert`, `panfrost_resource_change_format/restore_format`.
  - **AFBC-P pipeline:** `pan_resource_afbcp_*` functions implementing async multi-step payload-size, layout, pack, commit flow.
  - **Damage tracking:** `panfrost_resource_set_damage_region` with tile-map optimization on arch 5.
- **Dependencies:** Pan image/layout APIs, BO management, blitter paths, renderonly, dma-buf/DRM modifiers, transfer helper, vtable hooks (`afbc_size`, `afbc_pack`, `mtk_detile`), util range/bitset/format helpers.
- **Integration role:** Backbone of memory/image management across Gallium resource API and Panfrost GPU-specific layout/compression constraints.
- **Risks/limits:**
  - High complexity with many arch/modifier branches; regression-prone.
  - Several TODO/heuristic paths (`flush_resource TODO`, linear-convert thresholds, AFBC-P ratio heuristics).
  - Dynamic shadow/BO replacement has synchronization correctness requirements.
  - Known tradeoffs around imported/shared BOs limiting migration optimizations.
- **Study notes:** Prioritize tracing map/unmap synchronization + modifier conversion state transitions; this is the highest correctness risk surface.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_resource.h`

- **Purpose:** Resource-layer structure definitions and APIs shared across driver modules.
- **Important symbols/config:**
  - `struct panfrost_resource` tracks Gallium base resource, pan image/layout, BO, validity bits, modifier mutability, damage, stencil/index cache, AFBC-P state.
  - `struct pan_afbcp` state machine data for progressive packing.
  - Constants: `LAYOUT_CONVERT_THRESHOLD`, `PAN_BIND_SHARED_MASK`.
  - Inline helpers: `pan_resource()`, `pan_resource_plane_index()`, `pan_resource_update_access()`.
- **Dependencies:** DRM, Gallium/resource utilities, pan screen/minmax.
- **Integration role:** Canonical state contract used by resource, blit, context, and command submission code.
- **Risks/limits:** Mixed ownership/lifetime fields (`shadow_image`, `owns_label`, `afbcp`) require strict discipline to avoid leaks/UAF.
- **Study notes:** Keep this header in sync with all mutation points in `pan_resource.c`; many invariants are implicit.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_screen.c`

- **Purpose:** Screen/device initialization and capability reporting for Gallium `pipe_screen`.
- **Important symbols/config:**
  - Debug flags table `panfrost_debug_options`.
  - Capability initializers: `panfrost_init_shader_caps`, `panfrost_init_compute_caps`, `panfrost_init_screen_caps`.
  - Format/modifier support: `panfrost_is_format_supported`, dmabuf/compression modifier query helpers, YUV lowering strategy.
  - Screen creation/destruction: `panfrost_create_screen`, `panfrost_destroy_screen`.
- **Dependencies:** Kernel/device props (`pan_kmod`), format tables, modifier test APIs, resource/fence/context init, DRI options/debug env.
- **Integration role:** Top-level driver bootstrap that wires vtables, feature flags, memory pools, NIR options, and per-arch cmdstream backends.
- **Risks/limits:**
  - Capability correctness directly impacts conformance and app behavior.
  - Many architecture- and revision-specific conditionals; fragile without broad coverage.
  - YUV lowering fallback matrix is extensive and easy to desync from actual format support.
- **Study notes:** Cross-check exposed caps with lowerings actually implemented in NIR/resource paths to catch feature over-advertising.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_screen.h`

- **Purpose:** Screen-level structs, vtable contracts, and helper macros for Panfrost.
- **Important symbols/config:**
  - `struct panfrost_vtable` defines per-arch hooks (shader prep/compile, batch submit, AFBC size/pack, detile, conversion descriptor, etc.).
  - `struct panfrost_screen` carries device, mempools, disk cache, AFBC/AFRC policy knobs, core masks, CSF heap settings.
  - Debug macros `perf_debug` / `afbcp_debug`.
- **Dependencies:** Gallium screen interfaces, pan device/mempool and utility headers.
- **Integration role:** Central polymorphic interface enabling shared logic to call arch-specific implementations.
- **Risks/limits:** Missing/uninitialized vtable hooks can break runtime paths late; requires strict init per architecture in `pan_screen.c`.
- **Study notes:** For any feature bug, first verify relevant vtable function is set for target arch.

---

## `sources/graphics/mesa/src/gallium/drivers/panfrost/pan_shader.c`

- **Purpose:** Shader object lifecycle, variant keying, NIR preprocessing/lowering, compilation, cache integration, and bind/link logic for graphics + compute.
- **Important symbols/config:**
  - Allocation/variant infra: `panfrost_alloc_shader`, `panfrost_alloc_variant`, per-shader variant dynarray and lock.
  - Compile path: `panfrost_shader_compile` (calls preprocess/lower passes including `panfrost_nir_lower_res_indices`, `panfrost_nir_lower_sysvals`, stage-specific lowerings).
  - Disk cache integration: `panfrost_shader_get` retrieve/store via serialized NIR hash.
  - Key builders: `panfrost_build_vs_key`, `panfrost_build_fs_key`, `panfrost_build_key`.
  - State wiring: create/bind/delete VS/FS/CS, `panfrost_update_shader_variant`, `panfrost_link_shader`.
- **Dependencies:** NIR/TGSI conversion and passes, Pan compiler backends via `screen->vtbl.compile_shader`, BO pools, resource/key data from context/framebuffer/rasterizer state.
- **Integration role:** Main bridge from Gallium shader states to architecture-specific machine code + descriptors, with runtime variant selection.
- **Risks/limits:**
  - Key completeness is critical; missing state in keys causes wrong-shader reuse.
  - Multiple stage-specific transformations must remain ordered (e.g., fragcolor lowering before I/O lowering).
  - Compute path frees NIR after compilation by design; accidental later use would be invalid.
- **Study notes:** Good file for tracing end-to-end compile pipeline and where each NIR pass from this work item is invoked.

