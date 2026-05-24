# Research: sources/graphics/mesa/src/panfrost/lib/pan_earlyzs.c

Source group: `group-021737-9404c9a089d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/lib/.gitignore`
- **Purpose:** Ignore local build artifact `panloader`.
- **Important config:** Single entry `panloader`.
- **Integration role:** Prevents accidental VCS tracking of a generated/tool binary in `lib/`.
- **Risks:** If other generated binaries appear, they may still get tracked unless added.
- **Study note:** Good indicator there is (or was) a local helper executable tied to this subtree.

### `sources/graphics/mesa/src/panfrost/lib/meson.build`
- **Purpose:** Defines Panfrost `lib` build graph: per-arch static libs, shared dependency objects, and tests.
- **Important symbols/config:**
  - `pixel_format_versions` and arch loops build `pan-format-v*` and `pan-arch-v*` with `-DPAN_ARCH=<ver>`.
  - `libpanfrost_lib` aggregates core sources and links per-arch/per-format libs + `libpankmod_lib`.
  - `libpanfrost_dep` is the exported Meson dependency bundle.
  - `with_tests` gates unit/gtests (`test-attribute`, `test-blend`, `test-clear`, `test-earlyzs`, `test-layout`).
- **Dependencies:** `dep_libdrm`, `idep_nir`, `idep_mesautil`, `libpanfrost_model_dep`, `dep_valgrind`, `idep_pan_packers`, `idep_gtest`.
- **Integration role:** Central link/composition point for panfrost helper libraries consumed by driver/compiler components.
- **Risks:** Arch/version list drift can silently omit support paths; static linking order issues can surface only on specific arch sets.
- **Study note:** The dual loop model (`format` + `arch`) reflects heavy compile-time specialization.

### `sources/graphics/mesa/src/panfrost/lib/pan_afbc.c`
- **Purpose:** Computes packed AFBC payload extents (size/offset per superblock), optimized with NEON where possible.
- **Important symbols/config:**
  - `pan_afbc_payload_layout_packed(...)` main API.
  - AArch64 path uses vector table/shifts/sums (`vqtbl*`, `vaddlvq_u8`).
  - A32 path conditionally uses NEON at runtime (`util_get_cpu_caps()->has_neon`), else generic fallback.
  - Solid-color shortcut: if first subblock size is zero (arch >= 7), payload is zero.
- **Dependencies:** `pan_afbc.h` for format/size helpers, `pan_trace.h`, CPU/arch detection headers, NEON intrinsics.
- **Integration role:** Used by AFBC layout/packing flows when constructing body payload metadata efficiently.
- **Risks:** SIMD bit-extraction logic is subtle; any header layout assumption mismatch can corrupt offsets. Runtime NEON gate correctness is critical on ARM32.
- **Study note:** Compare generic `pan_afbc_payload_size()` behavior with SIMD fast paths for validation strategy.

### `sources/graphics/mesa/src/panfrost/lib/pan_afbc.h`
- **Purpose:** AFBC policy/format/layout utility header for Panfrost.
- **Important symbols/config:**
  - Core structs: `pan_afbc_headerblock`, `pan_afbc_payload_extent`.
  - Mode enum: `enum pan_afbc_mode` including RGB/YUV/16-bit modes and invalid sentinel.
  - Layout helpers: superblock/renderblock/tile/stride/alignment/body offset.
  - Format mapping/validation: `pan_afbc_format`, `pan_afbc_supports_format`, `pan_afbc_check_params`.
  - Arch-conditional hardware mapping: `pan_afbc_compression_mode`, `pan_afbc_decompression_mode` for `PAN_ARCH >= 9`.
- **Dependencies:** `pan_format.h`, `pan_layout.h`, DRM FOURCC AFBC modifier bits, util_format helpers.
- **Integration role:** Shared AFBC contract used by image layout, descriptor emission, and modifier negotiation.
- **Risks:** Large arch- and format-dependent switch logic is regression-prone; several assertions imply undefined behavior if caller passes unsupported modifiers/formats.
- **Study note:** Keep a matrix of `arch x format x modifier flags` when reasoning about support/validation.

### `sources/graphics/mesa/src/panfrost/lib/pan_afrc.h`
- **Purpose:** AFRC (fixed-rate compression) capability, modifier, and layout helpers.
- **Important symbols/config:**
  - `pan_afrc_rate`, `pan_afrc_interchange_format`, `pan_afrc_format_info`.
  - Format qualification: `pan_afrc_get_format_info`, `pan_afrc_supports_format`.
  - Rate/modifier APIs: `pan_afrc_query_rates`, `pan_afrc_get_modifiers`, `pan_afrc_get_rate`.
  - Geometry/layout helpers: clump size, tile size, row stride, buffer alignment.
  - Arch mapping (`PAN_ARCH >= 10`): `pan_afrc_format`, `pan_afrc_block_size`.
- **Dependencies:** `pan_format.h`, `pan_layout.h`, util_format descriptors, DRM AFRC modifier macros.
- **Integration role:** Enables AFRC-aware render target setup and modifier negotiation logic.
- **Risks:** Current code explicitly excludes compressed/ZS/YUV in base support path; future enablement may require broad call-site audits.
- **Study note:** `PAN_AFRC_RATE_DEFAULT` currently hardcodes CU size 24 variants (scan + rot).

### `sources/graphics/mesa/src/panfrost/lib/pan_blend.c`
- **Purpose:** Blend equation analysis/optimization and fixed-function or shader-path generation (arch-dependent).
- **Important symbols/config:**
  - FF capability checks: `pan_blend_can_fixed_function`, helpers for factor/function support.
  - Optimization: `pan_blend_optimize_equation`, opaque/nop/store detection.
  - Packing: `pan_blend_to_fixed_function_equation`, `pan_pack_blend`.
  - Shader generation path (`#ifdef PAN_ARCH`): `GENX(pan_blend_create_shader)` with NIR builder and tile loads/stores.
- **Dependencies:** Gallium blend/util APIs, NIR and pan compiler utilities, arch-specific mali enums/macros.
- **Integration role:** Decides whether blending runs in fixed function or generated NIR blend shaders; feeds descriptor encoding.
- **Risks:** Many format/type edge cases, especially float/NaN assumptions and per-arch limitations; behavior depends on exact factor canonicalization.
- **Study note:** Distinguish non-`PAN_ARCH` generic blend math helpers vs `PAN_ARCH` codegen branch.

### `sources/graphics/mesa/src/panfrost/lib/pan_blend.h`
- **Purpose:** Public blend state/key structs and API declarations.
- **Important symbols/config:**
  - State structs: `pan_blend_equation`, `pan_blend_rt_state`, `pan_blend_state`, `pan_blend_shader_key`.
  - Capability helpers: `pan_blend_supports_constant`, `pan_blend_supports_2src`.
  - APIs for optimization, FF conversion, packing, shader helpers (`GENX(...)`).
- **Dependencies:** genxml macros, NIR type enums, Gallium blend/format headers.
- **Integration role:** Contract between pipeline state assembly and blend compiler/descriptor emit paths.
- **Risks:** Bitfield packing in keys/equation can be fragile across ABI/compiler differences.
- **Study note:** `PAN_ARCH` guards expose significantly different API surface per architecture.

### `sources/graphics/mesa/src/panfrost/lib/pan_buffer.c`
- **Purpose:** Emits buffer-as-texture descriptors for different Mali generations.
- **Important symbols/config:**
  - Single entry point: `GENX(pan_buffer_texture_emit)` with 3 signatures by arch:
    - `PAN_ARCH >= 9`: `BUFFER` descriptor with conversion metadata.
    - `6 <= PAN_ARCH < 9`: attribute buffer + attribute pair, with base/offset split.
    - `< 6`: texture descriptor + surface payload.
- **Dependencies:** `pan_desc.h`, `pan_format.h`, `pan_texture.h`, genxml pack macros.
- **Integration role:** Bridges `pan_buffer_view` into hardware descriptors for sampling/attribute access.
- **Risks:** Size/offset arithmetic (especially low 6-bit offset split path) can overflow/misalign if callers pass inconsistent widths/bases.
- **Study note:** Good example of architecture-driven ABI divergence hidden behind `GENX`.

### `sources/graphics/mesa/src/panfrost/lib/pan_buffer.h`
- **Purpose:** Declares `pan_buffer_texture_emit` interface variants and forward types.
- **Important symbols/config:** Requires `PAN_ARCH`; forward declares output packed descriptor types selected by arch.
- **Dependencies:** `genxml/gen_macros.h`.
- **Integration role:** Compile-time API shim to keep call sites arch-generic.
- **Risks:** Signature mismatch across translation units if `PAN_ARCH` definition is inconsistent.
- **Study note:** Strong compile-time guard (`#error "PAN_ARCH must be defined"`).

### `sources/graphics/mesa/src/panfrost/lib/pan_clear.c`
- **Purpose:** Packs clear colors into tilebuffer/internal representations (raw or blendable formats, with dithering-aware fixed-point).
- **Important symbols/config:**
  - `pan_pack_color(...)` main API.
  - `tib_layouts[]` maps internal tilebuffer formats to integer/fractional channel bit layouts.
  - `float_to_fixed(...)` implements round-to-even scaling for dithered/non-dithered paths.
  - `pan_pack_raw(...)` handles non-blendable/float/raw-value formats.
- **Dependencies:** format/sRGB packing utilities, blendable format table from caller, pan format utilities.
- **Integration role:** Used for render target clear value encoding in framebuffer descriptors.
- **Risks:** Layout table must stay in sync with hardware internal formats; wrong fractional handling yields subtle clear mismatches.
- **Study note:** Converts sRGB in float domain before quantization, then packs to internal fixed-point bitfields.

### `sources/graphics/mesa/src/panfrost/lib/pan_desc.c`
- **Purpose:** Major descriptor emission implementation for framebuffer attachments, TLS/WLS, tiler settings, CRC, tile sizing, and FBD assembly.
- **Important symbols/config:**
  - Attachment emitters: linear/U-interleaved/AFBC/AFRC for color and Z/S (`GENX(...)` variants).
  - Tile/CRC logic: `pan_select_crc_rt`, `pan_prepare_crc`, `pan_emit_zs_crc_ext`.
  - Tile sizing: `GENX(pan_select_tile_size)`.
  - FBD emit: `GENX(pan_emit_fbd)` (split paths for arch ranges, including v14+ behavior changes).
  - Hierarchy mask helper: `GENX(pan_select_tiler_hierarchy_mask)` for `PAN_ARCH >= 6`.
- **Dependencies:** AFBC/AFRC helpers, image/modifier handlers, genxml pack/merge APIs, format utilities, pan props/trace.
- **Integration role:** Core low-level backend translating abstract framebuffer/image state into hardware descriptor binaries.
- **Risks:** Very high conditional complexity across `PAN_ARCH` generations and modifiers; clean-tile/AFBC ordering rules are correctness-critical.
- **Study note:** `mod_handler` indirection is central: modifier-specific attachment emission is delegated per image.

### `sources/graphics/mesa/src/panfrost/lib/pan_desc.h`
- **Purpose:** Shared descriptor/input state definitions and APIs for framebuffer/tiler/TLS/WLS operations.
- **Important symbols/config:**
  - Data models: `pan_fb_info`, attachment structs, `pan_tiler_context`, `pan_tls_info`, `pan_buffer_view`.
  - Utility math: WLS sizing/instances, sample patterns, tile block sizing.
  - Public APIs for descriptor emission and selection (`GENX(pan_emit_fbd)`, tile/CRC/attachment emit helpers).
- **Dependencies:** `pan_image.h`, `pan_pool.h`, `kmod/pan_kmod.h`, genxml macros.
- **Integration role:** Main interface between higher-level driver scheduling/state and descriptor builder code.
- **Risks:** Mixed runtime and compile-time arch behavior; callers must maintain invariants (sample counts, layer bounds, formats).
- **Study note:** `pan_fix_frame_shader_mode` documents TSIX-2033 workaround, important for performance/correctness analysis.

### `sources/graphics/mesa/src/panfrost/lib/pan_earlyzs.c`
- **Purpose:** Builds early-ZS decision LUT from shader metadata + API-state dimensions.
- **Important symbols/config:**
  - `analyze(...)` core policy combining shader writes/discard/coverage/side-effects and ZS tilebuf read mode.
  - `pan_earlyzs_analyze(...)` emits 4D LUT over `{writes_zs_or_oq, alpha_to_coverage, zs_always_passes, zs_read}`.
  - v11+ rule: force-early update (no weak-early update mode).
  - v10-only optimization path: shader read-only ZS optimization.
- **Dependencies:** `pan_earlyzs.h`, `pan_shader_info` from compiler.
- **Integration role:** Precomputes hot-path draw-time early/late kill/update decisions.
- **Risks:** Policy comments note uncertain hardware semantics (alpha-to-coverage behavior); wrong LUT policy can cause subtle rendering or perf regressions.
- **Study note:** LUT approach keeps draw-time logic trivial (`pan_earlyzs_get` indexed fetch).

### `sources/graphics/mesa/src/panfrost/lib/pan_earlyzs.h`
- **Purpose:** Declares compact early-ZS state representation, read-mode enum, LUT type, and lookup API.
- **Important symbols/config:** `pan_earlyzs_state` bitfields, `pan_earlyzs_zs_tilebuf_read`, inline `pan_earlyzs_get(...)`.
- **Dependencies:** Minimal (`stdbool.h` + forward decl for `pan_shader_info`).
- **Integration role:** Lightweight interface used in draw hot path and shader analysis pipeline.
- **Risks:** Bitfield packing assumptions; enum/state ordering must remain synchronized with LUT generation logic.
- **Study note:** Header explicitly treats LUT internals as opaque outside `get/analyze`.

### `sources/graphics/mesa/src/panfrost/lib/pan_encoder.h`
- **Purpose:** Cross-cutting encoding/math helpers for tiler sizing, stack sizing, invocation packing, format conversion, and misc descriptor helpers.
- **Important symbols/config:**
  - Tiler size APIs: `pan_tiler_header_size/full_size/choose_hierarchy_mask`.
  - Vertex/instance encoding helpers for Midgard.
  - Workgroup invocation bit-packing (`pan_pack_work_groups_compute`) for pre-v9.
  - `pan_get_z_internal_format`, `pan_make_resource_table`.
- **Dependencies:** util macros/format/pool headers, genxml macros, optional OpenCL path.
- **Integration role:** Shared low-level utility layer consumed by descriptor emitters and pipeline setup.
- **Risks:** Several routines encode hardware bitfields directly; wrong assumptions propagate broadly.
- **Study note:** Heavily `PAN_ARCH`-specialized; reading with arch context is essential.

### `sources/graphics/mesa/src/panfrost/lib/pan_fb.c`
- **Purpose:** Newer framebuffer abstraction logic: tile-size selection, tiling-area alignment, resolve/store folding, and framebuffer descriptor population.
- **Important symbols/config:**
  - Layout tuning: `GENX(pan_select_fb_tile_size)`.
  - Modifier-aware area alignment: `GENX(pan_align_fb_tiling_area)` (AFBC renderblock / AFRC clump alignment).
  - Resolve optimization: `GENX(pan_fb_fold_resolve_into_store)`.
  - Bridging old/new struct: `GENX(pan_fill_fb_info)`.
  - Descriptor emission: `GENX(pan_emit_fb_desc)` with v14+/older split.
- **Dependencies:** AFBC/AFRC, descriptor/image/format helpers, props/util.
- **Integration role:** High-level framebuffer pass planner feeding low-level descriptor writer.
- **Risks:**
  - In `fold_resolve_into_store_target`, `fold_sample_0_image_load` is called twice on `resolve->in_bounds` (likely second intended for `border`).
  - In `pan_fill_fb_info`, `.allow_hsr_prepass = info->provoking_vertex_first` looks suspicious vs available `allow_hsr_prepass` field.
- **Study note:** This file appears to be part of a newer API layer coexisting with legacy `pan_desc` framebuffer structures.

### `sources/graphics/mesa/src/panfrost/lib/pan_fb.h`
- **Purpose:** Framebuffer abstraction types and helper APIs (layout, load/store/resolve semantics, shader keys, descriptor emission hooks).
- **Important symbols/config:**
  - Core model: `pan_fb_layout`, `pan_fb_bbox`, load/store/resolve target structs.
  - MSAA copy semantics: `enum pan_fb_msaa_copy_op`.
  - Shader interface: `pan_fb_shader_key`, per-target packed key fields, shader op enums.
  - Descriptor bridge structs/functions (`pan_fb_desc_info`, `pan_emit_fb_desc`, etc.).
- **Dependencies:** genxml macros, format enums, shader enums, and pan types under `PAN_ARCH`.
- **Integration role:** Contract between renderpass-like logic, framebuffer shaders, and hardware descriptor emission.
- **Risks:**
  - `pan_fb_bbox_clamp` assertion checks `a` twice (`is_valid(a) && is_valid(a)`), likely intended to validate `b` too.
  - Many bitfield-packed key structs; any enum growth beyond asserted widths would break ABI.
- **Study note:** Provides a clearer semantic layer than older direct `pan_fb_info` usage; useful starting point for modern PanVK/Panfrost FB flow understanding.

