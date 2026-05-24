# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_state_validate.c

Source group: `group-021082-6e11778e2378`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_screen.c`
- **Purpose:** Screen/device bring-up for NV3x/NV4x Gallium driver: chipset class selection, capability tables, object allocation, notifier/fence setup, and initial GPU state programming.
- **Important symbols/config:** `nv30_screen_create`, `nv30_init_shader_caps`, `nv30_init_screen_caps`, `nv30_screen_is_format_supported`, `nv30_base_compiler_options`, `NV30_MAX_MSAA` env override, `FAIL_SCREEN_INIT`.
- **Dependencies:** Nouveau winsys/object APIs (`nouveau_object_new`, pushbuf, heaps, notifier BO map), Gallium `pipe_screen` caps/shader caps, nv30 format/resource/context modules, generated XML register defs.
- **Integration role:** Root constructor for `nv30_screen`; wires `pipe_screen` callbacks, fence backend, NIR options, and allocates 3D/M2MF/SURF/SIFM engines consumed by state, transfer, and draw paths.
- **Risks:** Large static caps matrix can drift from real HW behavior; fallback path sets `context_create=NULL` and returns partially initialized screen; MSAA default disabled to avoid VRAM exhaustion/freezes.
- **Study notes:** Read alongside `nouveau_screen_init` lifecycle and later state validation to see how initial register programming assumptions are relied on.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_screen.h`
- **Purpose:** Defines `struct nv30_screen` shared state for the driver.
- **Important symbols/config:** Holds core objects (`eng3d`, `m2mf`, `surf2d`, `swzsurf`, `sifm`), notifier/fence/query objects, VP code/data heaps, FS compiler options, `max_sample_count`.
- **Dependencies:** `nouveau_screen`, `nouveau_heap`, NIR compiler options, resource/context headers.
- **Integration role:** Central cross-module container accessed by context/state/transfer/shader code.
- **Risks:** Lifetime ordering is critical; many pointers are optional depending on init phase.
- **Study notes:** Use as index of what `nv30_screen_create/destroy` must allocate/free.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_state.c`
- **Purpose:** Creates/binds/deletes fixed-function Gallium CSOs and mutable state setters; converts Gallium state into cached push command streams.
- **Important symbols/config:** `nv30_blend_state_create`, `nv30_rasterizer_state_create`, `nv30_zsa_state_create`, `nv30_set_constant_buffer`, `nv30_set_framebuffer_state`, `nv30_state_init`, `NV30_NEW_*` dirty flags.
- **Dependencies:** Gallium helpers (`util_copy_framebuffer_state`, `util_set_vertex_buffers_count`), nouveau user-buffer upload path, register macros from XML and `nv30_state.h`.
- **Integration role:** Front half of state pipeline: records desired state and marks dirties; `nv30_state_validate.c` emits actual HW commands.
- **Risks:** Hardware quirks handled by silent fallback (dropping ZS buffer on mismatch); constant buffer user memory wrapping can hide upload costs.
- **Study notes:** Track each setter’s dirty bit and find corresponding validate function.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_state.h`
- **Purpose:** Shared state object types/macros for NV30 driver.
- **Important symbols/config:** Push stream builders (`SB_MTHD30/35/40`), CSO cache structs, sampler/view structs, shader IR structs (`nv30_vertprog`, `nv30_fragprog`), vertex layout object.
- **Dependencies:** Gallium state/tgsi info, util dynarray, XML method constants.
- **Integration role:** ABI between creation code (`nv30_state.c`) and validators/draw/shader modules.
- **Risks:** Fixed-size command arrays (`data[16/32/36]`) require careful upper-bound discipline.
- **Study notes:** Useful map of all per-shader/per-sampler metadata fields consumed later.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_state_validate.c`
- **Purpose:** Dirty-state validator that emits pushbuf commands for framebuffer, raster, shaders, textures, and draw bindings.
- **Important symbols/config:** `nv30_state_validate`, `hwtnl_validate_list`, `swtnl_validate_list`, `NV30_SWTNL_MASK`, per-state `nv30_validate_*` functions.
- **Dependencies:** Pushbuf/bufctx, format utilities, shader validation hooks (`nv30_vertprog_validate`, `nv30_fragprog_validate`), VBO/texture validators.
- **Integration role:** Core command submission staging before draw; also updates per-resource fence/status bookkeeping.
- **Risks:** Context-switch state copy (`nv30_state_context_switch`) can propagate stale cached state; many hardcoded register sequences labeled `/*XXX*/`.
- **Study notes:** This file is the execution order authority for state dirties; debugging rendering bugs usually starts here.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_texture.c`
- **Purpose:** Sampler state and sampler view translation from Gallium abstractions into NV3x/NV4x texture register fields.
- **Important symbols/config:** `wrap_mode`, `filter_mode`, `compare_mode`, `nv30_sampler_state_create`, `nv30_sampler_view_create`, per-format swizzle/filter masks.
- **Dependencies:** `nv30_texfmt` tables, miptree metadata (`uniform_pitch`, dimensions), Gallium sampler/view APIs.
- **Integration role:** Produces compact per-sampler/view hardware descriptors consumed by fragtex/verttex validate paths.
- **Risks:** Multiple hardware workarounds (1D T wrap override, float32 filter force-nearest, NV30/NV40 divergence) can cause subtle format-dependent behavior.
- **Study notes:** Compare with `nv30_format` tables to understand fmt/wrap/swizzle composition.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_transfer.c`
- **Purpose:** Rectangle/data transfer backend choosing among M2MF, SIFM, 3D blit, or CPU copy based on constraints.
- **Important symbols/config:** `nv30_transfer_rect`, method order (`m2mf` -> `sifm` -> `blit` -> `rect`), `nv30_transfer_rect_blit/sifm/m2mf/cpu`, swizzle address helpers.
- **Dependencies:** Multiple engines (`m2mf`, `surf2d/swzsurf`, `sifm`, 3D engine), pushbuf refs, BO mapping, util math/log2.
- **Integration role:** Shared copy path for texture/resource uploads and blits when direct mapping or one engine is unsuitable.
- **Risks:** Heavy hardware-specific constraints; fallback order affects performance and correctness; `push_data` unimplemented.
- **Study notes:** Key for understanding why some copies are unexpectedly CPU-bound.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_transfer.h`
- **Purpose:** Transfer API and rectangle descriptor.
- **Important symbols/config:** `struct nv30_rect`, `enum nv30_transfer_filter`, `nv30_transfer_rect`, `nv30_transfer_copy_data`, `nv30_transfer_push_data`.
- **Dependencies:** `nv30_context`/`nouveau_context` types and BO objects.
- **Integration role:** Thin contract between resource code and transfer implementation.
- **Risks:** Callers must fill rect fields consistently (pitch/cpp/domain/coords) or backend selection can misfire.
- **Study notes:** Read before tracing any copy path to know expected rectangle semantics.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_vbo.c`
- **Purpose:** Vertex/index draw submission path, including vertex format setup, user-buffer handling, and indexed/non-indexed emit.
- **Important symbols/config:** `nv30_vbo_validate`, `nv30_draw_vbo`, `nv30_draw_arrays`, `nv30_draw_elements`, `nv30_vertex_state_create`, `vbo_push_hint`, `vbo_user`, `draw_flags`.
- **Dependencies:** Gallium draw helpers, format unpack, translate module, nouveau resource migration/upload/fence, state validator.
- **Integration role:** Final assembly and issuance of draw packets after state validation.
- **Risks:** Multiple execution modes (HW TnL, SW fallback, push path, inline indices) increase edge-case surface; primitive restart and 32->16 index shortening logic is sensitive.
- **Study notes:** Follow `nv30_draw_vbo` branches to understand performance behavior and fallbacks.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_vertprog.c`
- **Purpose:** Vertex shader state lifecycle and runtime validation/upload for translated VP microcode plus constants.
- **Important symbols/config:** `nv30_vertprog_validate`, `_nvfx_vertprog_translate` call, heap allocation for code/data, branch/const relocation patching, `VP_START_FROM_ID`.
- **Dependencies:** draw module integration, TGSI/NIR conversion, `nvfx` translator, pushbuf uploads, heap allocators from screen.
- **Integration role:** Bridges high-level shader tokens to resident hardware VP code and runtime constant updates.
- **Risks:** Heap pressure triggers eviction/soft fallback to software draw (`draw_flags`); constant upload assumes mapped constbuf data availability.
- **Study notes:** Pair with `nvfx_vertprog.c` to understand relocation fields patched here.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_vertprog.h`
- **Purpose:** NV30 vertex program ISA bitfield definitions and opcode/register encoding constants.
- **Important symbols/config:** `NV30_VP_INST_*`, source register masks, destination enums (`DEST_POS`, `DEST_TC(n)`, `DEST_CLP(n)`).
- **Dependencies:** Shared by nvfx translator and any manual VP emission logic.
- **Integration role:** Low-level encoding contract used during shader compilation/relocation.
- **Risks:** Comments mark several fields as “guess”; wrong assumptions here produce silent rendering corruption.
- **Study notes:** Use alongside NV40 header to compare encoding differences handled by macroized translator code.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv30_winsys.h`
- **Purpose:** NV30/NV40 pushbuf helper layer and subchannel/method macros.
- **Important symbols/config:** `PUSH_MTHD*`, `PUSH_RESRC`, `PUSH_RESET`, `SUBC_*` assignments, custom method constants (`VTX_CACHE_INVALIDATE_1710`, prim restart regs).
- **Dependencies:** nouveau pushbuf/bufctx internals and `nv30_context`.
- **Integration role:** Central utility used by most NV30 modules for reloc-aware command emission.
- **Risks:** Helpers encode policy (VRAM/GART select, bufctx tracking); misuse can break relocation validation.
- **Study notes:** Understanding these wrappers is essential for reading all emitted command streams.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv40_vertprog.h`
- **Purpose:** NV40 vertex program ISA bitfield definitions.
- **Important symbols/config:** `NV40_VP_INST_*`, `NV40_VP_SRC_*`, expanded temp/register masks, branch address split fields.
- **Dependencies:** Used by shared nvfx vertex translator via `NVFX_VP(...)` macro indirection.
- **Integration role:** Enables one translator path to target NV30 and NV40 encoding variants.
- **Risks:** Many fields documented as uncertain; encoding bugs likely to manifest only on specific opcodes/features.
- **Study notes:** Focus on places where bit positions differ from NV30; those drive translation branches.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nv40_verttex.c`
- **Purpose:** NV40 vertex-texture sampler/view binding and (minimal) validation path.
- **Important symbols/config:** `nv40_verttex_sampler_states_bind`, `nv40_verttex_set_sampler_views`, `nv40_verttex_validate`.
- **Dependencies:** Reuses `nv30_sampler_state/view` structs, pipe sampler refs, bufctx resets.
- **Integration role:** Hooks vertex-stage texture state into dirty/validate flow for NV40-class hardware.
- **Risks:** `nv40_verttex_validate` currently only disables units when missing state; active programming path is effectively empty.
- **Study notes:** Likely incomplete/legacy area; verify where actual VTXTEX registers are emitted.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nvfx_fragprog.c`
- **Purpose:** TGSI-to-NV3x/NV4x fragment program compiler with instruction lowering, temp allocation, constants/immediates embedding, and limited control-flow support.
- **Important symbols/config:** `_nvfx_fragprog_translate`, `nvfx_fragprog_parse_instruction`, `nv40_fp_if/cal/rep/ret/brk`, `fp_control`, `coord_conventions`, `label_relocs`.
- **Dependencies:** TGSI parser/dumper, dynarrays, nvfx opcode helpers, register bitfield defs from `nvfx_shader.h`.
- **Integration role:** Produces `nv30_fragprog` machine code consumed by fragment validate/upload stage.
- **Risks:** NV3x control flow is not truly supported and is ignored with warnings; many instruction workarounds and temp constraints can change shader semantics in edge cases.
- **Study notes:** This is the main correctness hotspot for shader compatibility; inspect warnings and fallback transforms first when fragment output is wrong.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nvfx_shader.h`
- **Purpose:** Common NVFX shader IR helpers plus NV30/NV40 FP/VP opcode/bitfield constants and small constructors.
- **Important symbols/config:** `NVFX_VP` indirection macro, `NVFX_FP_OP_*`, register type enums (`NVFXSR_*`), mask/swizzle helpers, `nvfx_insn/nvfx_src/nvfx_reg`.
- **Dependencies:** Included by both nvfx frag and vert translators.
- **Integration role:** Shared low-level language for emitting both VP and FP machine code.
- **Risks:** Combines inferred hardware docs and code assumptions; cross-file dependency means mistakes propagate broadly.
- **Study notes:** Best reference for understanding translator-emitted dword layouts.

## FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/nv30/nvfx_vertprog.c`
- **Purpose:** TGSI-to-NV3x/NV4x vertex program compiler with temp/const allocation, instruction lowering, label/loop relocation, and clip-plane epilogue generation.
- **Important symbols/config:** `_nvfx_vertprog_translate`, `nvfx_vertprog_parse_instruction`, `emit_src/dst`, `branch_relocs`, `const_relocs`, user clip plane handling (`DEST_CLP` writes).
- **Dependencies:** TGSI parser, dynarray utilities, ISA headers (`nv30_vertprog.h`, `nv40_vertprog.h`), shared nvfx helpers.
- **Integration role:** Produces `nv30_vertprog` binary + relocation metadata later patched/uploaded by `nv30_vertprog_validate`.
- **Risks:** Complex control-flow translation and partial feature support (documented TODOs) can fail on advanced shaders; resource limits differ strongly between NV30 and NV40.
- **Study notes:** Read with `nv30_vertprog.c` to see split responsibilities: compile-time generation here, runtime placement/patching there.

