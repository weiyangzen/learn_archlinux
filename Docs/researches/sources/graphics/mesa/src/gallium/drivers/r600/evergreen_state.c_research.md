# Research: sources/graphics/mesa/src/gallium/drivers/r600/evergreen_state.c

Source group: `group-021104-a85a4c21a526`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/r600/evergreen_state.c`

**Purpose**
- Implements Gallium3D state creation, state emission, and hardware packet programming for the R600 driver’s Evergreen/Cayman generations.
- Translates high-level pipe state (blend, depth/stencil, rasterizer, samplers, framebuffer, shader resources, tessellation, atomics) into GPU register values and PKT3 command stream writes.
- Acts as the central “state glue” between Mesa pipe abstractions and low-level AMD register programming for graphics and compute paths.

**Important symbols and configuration**
- Format/tiling translation helpers: `evergreen_array_mode`, `eg_num_banks`, `eg_tile_split`, `eg_macro_tile_aspect`, `eg_bank_wh`, `r600_tex_dim`, `r600_translate_dbformat`.
- State object creators: `evergreen_create_blend_state_mode`, `evergreen_create_dsa_state`, `evergreen_create_rs_state`, `evergreen_create_sampler_state`, `evergreen_create_sampler_view_custom`.
- Surface/resource setup: `evergreen_set_color_surface_common`, `evergreen_init_color_surface`, `evergreen_init_depth_surface`, `evergreen_fill_tex_resource_words`, `evergreen_fill_buffer_resource_words`.
- Atom emitters (command stream writes): `evergreen_emit_framebuffer_state`, `evergreen_emit_*_sampler_*`, `evergreen_emit_*_constant_buffers`, `evergreen_emit_image_state`, `evergreen_emit_db_*`, `evergreen_emit_shader_stages`, `evergreen_emit_msaa_state`.
- Initialization/registration: `evergreen_init_state_functions`, `evergreen_init_atom_start_cs`, `cayman_init_atom_start_cs`, `evergreen_init_common_regs`.
- Tessellation and shared-stage switching: `evergreen_setup_tess_constants`, `evergreen_get_ls_hs_config`, `evergreen_adjust_gprs`, `evergreen_to_ls_mode`, `evergreen_to_vs_mode`.
- Atomics/image load-store path: `evergreen_set_shader_images`, `evergreen_set_shader_buffers`, `evergreen_emit_atomic_buffer_setup/save`, Cayman variants for EOS/GDS handling.
- Heavy use of register bitfield macros (`S_*`, `V_*`, `R_*`) and GPU-family conditionals (`EVERGREEN` vs `CAYMAN`).

**Dependencies**
- Internal driver headers: `r600_formats.h`, `r600_shader.h`, `r600_query.h`, `r600d_common.h`, `evergreend.h`, `r600_inline.h`, `evergreen_compute.h`.
- Gallium/util helpers: format descriptors, swizzles, framebuffer utilities, dual-blend checks, math/packing/upload helpers.
- Relies on many external routines for buffer lists, resource creation/copies, shader metadata, and atom dirty tracking (`radeon_add_to_buffer_list`, `r600_mark_atom_dirty`, `r600_texture_create`, etc.).

**Integration role**
- Called by pipe-context vtable hooks set in `evergreen_init_state_functions` (`create_*`, `set_*`, `dma_copy`, image/buffer binding, sample position, tess state).
- Produces and updates atom command buffers that are consumed during draw/dispatch submission.
- Coordinates state dependencies across subsystems (framebuffer affects alpha-test/db state; tessellation affects VS/LS routing and GPR mode; image/buffer bindings affect CB target masks and RAT setup).
- Handles both graphics and compute packet modes via `pkt_flags` and stage-specific resource offsets.

**Risks and fragile areas**
- Register emission order is explicitly lockup-sensitive; comments warn reordering atoms can hang GPU.
- Many hardware-specific workarounds and special cases (1x1 Cayman scissor workaround, dynamic GPR/tessellation workaround, FMASK/HTILE behavior, MSAA quirks).
- Multiple assert paths on unsupported formats/enums; invalid upstream states can hard-fail in debug builds.
- Resource relocation correctness is subtle (`skip_mip_address_reloc`, immediate buffers, dual reloc points for CMASK/FMASK).
- Shared-state switching (`VS`↔`LS`, sampler view shared flags) can desynchronize if dirty masks are mishandled.
- Atomic counter path differs significantly between Evergreen and Cayman, increasing regression risk in cross-generation changes.

**Study notes**
- Best reading order: start at `evergreen_init_state_functions` to map all atoms, then inspect each `evergreen_emit_*` block.
- Track data flow from state creation (`create_*`) to emit (`emit_*`) to command packets (`radeon_emit`/PKT3).
- Keep a register map handy (`evergreend.h`) while reading bitfield assembly.
- Treat `EVERGREEN`/`CAYMAN` branches as separate behavioral paths; verify both when modifying logic.
- For debugging, focus first on framebuffer/sampler/image emitters and atom dirty-mask transitions, since most rendering regressions propagate through those paths.

