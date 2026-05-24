# Research: sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_texture_state.c

Source group: `group-021034-b797e2f320ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_screen.c`
- **Purpose:** Implements `pipe_screen` bring-up/teardown, hardware capability derivation, format/modifier support checks, and top-level Etnaviv screen object initialization.
- **Important symbols/config:** `etna_screen_create/destroy`, `etna_get_specs`, `etna_init_screen_caps`, `etna_init_shader_caps`, `etna_screen_is_format_supported`, DMA-BUF modifier query/support helpers, `etna_mesa_debug` + `ETNA_MESA_DEBUG` flags.
- **Dependencies & integration role:** Central integration point across compiler (`etna_shader_screen_init`), resources, queries, fences, ML/NPU, DRM device/pipe objects, and Gallium screen callbacks.
- **Risks/study notes:** Capability gating is heavily feature-bit and debug-flag dependent; several “educated guess”/workaround paths (HALTI generations, TS/fast-clear constraints, MRT/float RT reservation) are regression-prone on new cores.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_screen.h`
- **Purpose:** Declares `struct etna_screen` and screen-level helpers/APIs.
- **Important symbols/config:** `etna_screen` fields (GPU/NPU/dev/pipes/specs/compiler queues, dummy BO/RT/descriptor relocs), `VIV_FEATURE`, `etna_screen_get_tile_size`.
- **Dependencies & integration role:** Shared state contract used by context, shader, texture, transfer, query, and ML codepaths.
- **Risks/study notes:** Many subsystems depend on `screen->specs` correctness; small mistakes in `info/specs` propagation can misprogram large parts of the driver.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_shader.c`
- **Purpose:** Manages shader object lifecycle, variant compilation/caching, VS/FS link-time state assembly, and parallel compile queue integration.
- **Important symbols/config:** `etna_link_shaders`, `etna_shader_variant`, `create_variant`, `etna_shader_update_vs_inputs`, ICACHE upload path (`etna_icache_upload_shader`), async initial variant jobs.
- **Dependencies & integration role:** Bridges compiler output to hardware register programming (`compiled_shader_state`), consumes framebuffer remap info, and coordinates with disk cache/debug infrastructure.
- **Risks/study notes:** Link logic is hardware-sensitive (varying packing, MSAA input/temp deltas, uniform-space fit checks); ICACHE fallback behavior and draw-time recompiles are key performance/debug touchpoints.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_shader.h`
- **Purpose:** Declares shader key, shader container object, and shader API surface.
- **Important symbols/config:** `struct etna_shader_key` (global bitfield + texture compare/swizzle arrays), `etna_shader_key_equal` fast/slow comparison path, `struct etna_shader`.
- **Dependencies & integration role:** Defines cache identity and variant lookup contract between context state, compiler, and disk-cache layers.
- **Risks/study notes:** Key equality shortcut (`global` only unless tex-compare path) is intentional; extending key semantics must preserve collision safety.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_state.c`
- **Purpose:** Implements Gallium state setters and derived-state update pipeline (framebuffer, zsa, clipping, streamout, shader-link trigger paths).
- **Important symbols/config:** `etna_set_framebuffer_state`, `etna_update_ts_config`, `etna_update_zsa`, `etna_update_hwxfb`, `etna_state_updates[]`, `etna_state_update`.
- **Dependencies & integration role:** Core state orchestration layer tying rasterizer/blend/ZSA/shader/streamout/TS behavior to dirty bits and register-ready compiled structures.
- **Risks/study notes:** Complex TS/MSAA/single-buffer interactions; first-RT assumptions and hardware-specific constants in centroid/sample tables deserve careful validation when changing MRT/MSAA paths.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_state.h`
- **Purpose:** Declares state update/init entrypoints and small policy helpers.
- **Important symbols/config:** `etna_use_ts_for_mrt` (HALTI-based TS policy), `etna_depth_enabled`, `etna_stencil_enabled`.
- **Dependencies & integration role:** Lightweight shared helpers used by emit/update code.
- **Risks/study notes:** `etna_use_ts_for_mrt` encodes a hardware generation policy that affects resolve/clear correctness and performance.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_texture.c`
- **Purpose:** Owns sampler/sampler-view binding, sampler-TS eligibility/configuration, texture barrier, and texture backend selection (descriptor vs state).
- **Important symbols/config:** `etna_bind_sampler_states`, `etna_set_sampler_views`, `etna_update_sampler_source`, `etna_can_use_sampler_ts`, `etna_texture_handle_incompatible`, `active_samplers_bits`.
- **Dependencies & integration role:** Synchronizes texture/render alias resources (`render`/`texture` shadow resources), drives texture cache dirtying, and hooks context’s texture implementation mode.
- **Risks/study notes:** Shared-resource/native-order handling + TS resolve decisions are subtle; wrong branch can produce stale sampling or unnecessary resolves.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_texture.h`
- **Purpose:** Declares texture subsystem API and sampler-TS state struct.
- **Important symbols/config:** `struct etna_sampler_ts`, `etna_update_sampler_source`, `etna_texture_handle_incompatible`.
- **Dependencies & integration role:** Common interface consumed by both descriptor and state-based texturing backends.
- **Risks/study notes:** `etna_sampler_ts` fields map directly to hardware state; any ABI/layout drift across users would break TS emission.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_texture_desc.c`
- **Purpose:** HALTI5+ descriptor-based texture path: sampler state/view creation, descriptor memory packing, and descriptor register emission.
- **Important symbols/config:** `TEXTURE_DESC_SIZE`, `etna_sampler_state_desc`, `etna_sampler_view_desc`, `DESC_ADDR[]` variants (seamless + RB_SWAP-native), `etna_emit_texture_desc`.
- **Dependencies & integration role:** Uses `u_suballocator` for descriptor storage, integrates with TS state, and emits NTE descriptor registers/invalidations.
- **Risks/study notes:** Descriptor layout/register field correctness is critical; RB_SWAP dual-format handling and shared-native-order switching are high-risk for cross-process/shared resources.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_texture_desc.h`
- **Purpose:** Declares descriptor-based texture initialization entrypoint.
- **Important symbols/config:** `etna_texture_desc_init`.
- **Dependencies & integration role:** Switch point from generic texture init into descriptor backend.
- **Risks/study notes:** Minimal header; risk mainly from incorrect backend selection logic elsewhere.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_texture_state.c`
- **Purpose:** Legacy/plain state-based texturing backend (non-descriptor): sampler/view setup and TE/NTE register emission.
- **Important symbols/config:** `struct etna_sampler_state`, `struct etna_sampler_view`, `etna_emit_texture_state`, `etna_emit_new_texture_state`, `etna_emit_ts_state`.
- **Dependencies & integration role:** Alternative to descriptor path; reused TS handling and shared-resource RB_SWAP-native selection.
- **Risks/study notes:** Two emission variants (pre-HALTI1 vs HALTI1+) increase maintenance burden; must keep parity with descriptor backend behavior and sampler dirty tracking.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_texture_state.h`
- **Purpose:** Declares plain/state-based texture backend init.
- **Important symbols/config:** `etna_texture_state_init`.
- **Dependencies & integration role:** Backend selection target from `etna_texture_init`.
- **Risks/study notes:** Low complexity; correctness depends on implementation file.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_tiling.c`
- **Purpose:** CPU-side tile/untile helpers for 4x4 tiled surfaces, including special 2-layer path for 128-bit RGBA32F handling.
- **Important symbols/config:** `DO_TILE/DO_UNTILE` macros, `etna_texture_tile[_rgba32f]`, `etna_texture_untile[_rgba32f]`.
- **Dependencies & integration role:** Used by transfer paths when direct linear mapping is unavailable/undesirable.
- **Risks/study notes:** Macro arithmetic/stride conversions are easy to break; fallback `printf` on unknown element size indicates non-fatal but lossy failure mode.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_tiling.h`
- **Purpose:** Declares tiling APIs and layout enum bit definitions.
- **Important symbols/config:** `enum etna_surface_layout` flags (`TILE`, `SUPER`, `MULTI`, composites).
- **Dependencies & integration role:** Shared layout vocabulary across resource/texture/transfer/state code.
- **Risks/study notes:** Layout flags are foundational; inconsistent interpretation across modules causes severe rendering/copy issues.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_transfer.c`
- **Purpose:** Implements CPU map/unmap for buffers/textures, including synchronization, staging blits, TS resolve behavior, tiling swizzle/unswizzle, and ETC2 patch/unpatch.
- **Important symbols/config:** `etna_buffer_map/unmap`, `etna_texture_map/unmap`, `ETNA_PIPE_MAP_DISCARD_LEVEL`, staging resource path (`trans->rsc`), software staging (`trans->staging`), ETC2 patch helpers.
- **Dependencies & integration role:** Critical CPU<->GPU data bridge; interacts with clear/blit, RS/BLT, resource age tracking, dirty cache flags, and slab transfer pool.
- **Risks/study notes:** Very high complexity around map flags and resource alias age (`render` vs `texture` vs base); sync mistakes can cause corruption/stalls; ETC2 in-place patching adds hidden write semantics to read maps.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_transfer.h`
- **Purpose:** Declares transfer subsystem init function.
- **Important symbols/config:** `etna_transfer_init`.
- **Dependencies & integration role:** Hook installer for map/unmap callbacks.
- **Risks/study notes:** Thin header; behavior risk resides in `.c`.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_translate.h`
- **Purpose:** Inline translation layer from Gallium enums/formats/states to Vivante hardware encodings.
- **Important symbols/config:** `ETNA_NO_MATCH`; translators for blend/stencil/filters/wrap/depth/RT formats/BLT-RS formats/index/draw modes/MSAA scaling/output mode/texture target/compare.
- **Dependencies & integration role:** Core utility used throughout state, screen capability checks, texture setup, and clear paths.
- **Risks/study notes:** Single-source mapping authority; wrong mapping silently misprograms hardware. Several TODO/approximate mappings (e.g., wrap modes) imply behavioral gaps vs full API semantics.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_uniforms.c`
- **Purpose:** Emits compiled shader uniforms into command stream, including dynamic uniforms derived from bound textures/samplers/UBOs.
- **Important symbols/config:** `etna_uniforms_write`, `get_texrect_scale`, `get_texture_size`, `get_sampler_lod`, `ETNA_UNIFORM_*` content switch, `etna_set_shader_uniforms_dirty_flags`.
- **Dependencies & integration role:** Connects compiler-produced uniform metadata to runtime state objects (`sampler_view`, `sampler`, constbufs) and unified/non-unified uniform layout.
- **Risks/study notes:** Assumes valid bindings for referenced indices; UBO relocation path depends on cb array indexing correctness; dirty-bit derivation is key for avoiding stale derived uniforms.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_uniforms.h`
- **Purpose:** Declares uniform emission and dirty-flag derivation APIs.
- **Important symbols/config:** `etna_uniforms_write`, `etna_set_shader_uniforms_dirty_flags`.
- **Dependencies & integration role:** Interface between draw emission and shader compiler metadata.
- **Risks/study notes:** Low complexity; API misuse can produce wrong uniforms at draw time.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_util.h`
- **Purpose:** Small common helpers/macros for conditional bit assembly and float-to-fixed/log2 conversions.
- **Important symbols/config:** `COND`, `etna_float_to_fixp55/88`, `etna_log2_fixp55/88`, `etna_f32_to_fixp16`.
- **Dependencies & integration role:** Widely used in state and texture programming paths.
- **Risks/study notes:** Conversion precision/rounding affects register programming; changes have broad blast radius.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_yuv.c`
- **Purpose:** YUV-specific helpers: plane emission and specialized NV12->YUYV blit path via YUV tiler state.
- **Important symbols/config:** `etna_yuv_emit_plane`, `etna_try_yuv_blit`, `struct etna_yuv_config`, cache flush/stall sequence before tiler state emission.
- **Dependencies & integration role:** Hooks into blit path for format conversions not handled as normal RGB texture blits.
- **Risks/study notes:** Currently narrow format support (`PIPE_FORMAT_NV12` source only); must preserve flush/stall ordering for correctness.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_yuv.h`
- **Purpose:** Declares YUV config, utility predicate, and YUV blit APIs.
- **Important symbols/config:** `etna_format_needs_yuv_tiler` (currently NV12-only), `etna_try_yuv_blit`.
- **Dependencies & integration role:** Used by format support and blit decision code.
- **Risks/study notes:** Predicate scope is explicit and narrow; adding formats requires touching capability and conversion paths.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_zsa.c`
- **Purpose:** Builds compiled depth/stencil/alpha state object from Gallium ZSA state, including hardware-specific stencil/alpha handling.
- **Important symbols/config:** `etna_zsa_state_create`, `cs->z_test_enabled/z_write_enabled/stencil_*`, `PE_ALPHA_OP`, `PE_STENCIL_OP`, `PE_STENCIL_CONFIG[_EXT2]`.
- **Dependencies & integration role:** Feeds `etna_update_zsa` in state update pipeline; uses feature flags like `ETNA_FEATURE_HALF_FLOAT` and `correct_stencil_valuemask`.
- **Risks/study notes:** Two-sided stencil/back-mask logic has hardware-conditional behavior; subtle mistakes can break early-z decisions and stencil correctness.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_zsa.h`
- **Purpose:** Defines compiled ZSA state struct and create API.
- **Important symbols/config:** `struct etna_zsa_state` register fields + boolean capability flags.
- **Dependencies & integration role:** Shared compiled-state container used by bind/update/emit paths.
- **Risks/study notes:** Packed booleans drive derived depth mode decisions; must stay aligned with `etnaviv_state.c` logic.

## `sources/graphics/mesa/src/gallium/drivers/etnaviv/meson.build`
- **Purpose:** Build manifest for the Etnaviv Gallium driver static library, dependency wiring, and optional test target.
- **Important symbols/config:** `files_etnaviv`, `libetnaviv` static library, `driver_etnaviv` dependency export, `with_tests` guard for `nir_lower_ubo_test`.
- **Dependencies & integration role:** Defines full compilation unit set and links against DRM/NIR/util/common Etnaviv libs.
- **Risks/study notes:** File list is explicit; missing additions here cause silent non-compilation of new sources. Test coverage shown is limited to one compiler-focused test target.

