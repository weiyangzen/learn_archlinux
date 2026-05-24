# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state.h

Source group: `group-021120-d357b9f04c4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state.c`

- **Purpose**
  - Core graphics/compute state orchestration for `radeonsi`: creates/binds/deletes Gallium CSO states, translates API state to AMD register programming (PM4), emits per-draw/per-context atoms, and wires driver callbacks.
  - Bridges high-level Gallium objects (blend/rasterizer/DSA/framebuffer/samplers/vertex elements) to generation-specific hardware packets (GFX6 through GFX12).

- **Important symbols and configuration**
  - State emission and binding:
    - `si_emit_cb_render_state`, `si_pm4_emit_rasterizer`, `si_pm4_emit_dsa`, `si_emit_db_render_state`, `si_emit_msaa_config`.
    - `si_bind_blend_state`, `si_bind_rs_state`, `si_bind_dsa_state`, `si_set_framebuffer_state`.
  - Creation/translation helpers:
    - Blend/stencil/texture/sampler translators (`si_translate_blend_*`, `si_translate_stencil_op`, `si_tex_*`).
    - Descriptor builders: `si_make_buffer_descriptor`, `si_make_texture_descriptor`, `gfx10_make_texture_descriptor`, `cdna_emu_make_image_descriptor`.
  - Generation-specific framebuffer paths:
    - `gfx6_emit_framebuffer_state`, `gfx11_dgpu_emit_framebuffer_state`, `gfx12_emit_framebuffer_state`.
  - Initialization glue:
    - `si_init_state_functions`, `si_init_state_compute_functions`, `si_init_screen_state_functions`, preamble init (`gfx6/gfx10/gfx12/..._init_gfx_preamble_state`).

- **Dependencies**
  - Heavy reliance on AMD common helpers (`ac_*`): descriptor construction, surface setup, format tables, command buffer utilities.
  - Uses Gallium/util infrastructure (`pipe_*`, `util_format_*`, `util_blend_*`, queue fences, hash tables).
  - Consumes register macro definitions from `sid.h` and tracked-reg mechanisms via PM4 helpers.

- **Integration role**
  - Central state hub in `radeonsi`; almost every draw/dispatch-relevant frontend state change flows through here.
  - Drives shader key invalidation/recompilation triggers (`si_ps_key_update_*`, `si_vs_key_update_inputs`, dirty shader masks).
  - Coordinates metadata/compression behavior (DCC/HTILE/HiZ), query behavior, VRS, out-of-order rasterization, and per-generation workarounds.

- **Risks / fragile areas**
  - Very high branch complexity across GPU generations and feature bits; easy to regress one path while fixing another.
  - Correctness depends on subtle dirty-atom transitions and shader-key updates; missing one invalidation can cause stale state.
  - Hardware workaround logic (DCC MSAA, export conflict, HiZ + stencil, dual-source blend edge cases) is brittle and difficult to validate exhaustively.
  - Border color table has fixed capacity (`SI_MAX_BORDER_COLORS`); overflow degrades behavior to black border.
  - Several assertions encode invariants (sample/layout/format assumptions) that can fail with uncommon frontend usage.

- **Study notes**
  - Read in this order for comprehension: `si_set_framebuffer_state` -> emit paths (`gfx*emit_framebuffer_state`) -> bind functions -> `si_init_state_functions`.
  - Track “state change to dirty atom” chains to understand when registers are re-emitted.
  - Keep a cheat sheet of GFX-level register differences (not just values, also packet grouping style).

---

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_state.h`

- **Purpose**
  - Shared state definitions and interfaces for `si_state.c` and related modules.
  - Encodes the driver’s state model: PM4-backed state objects, atom indexing, descriptor indexing, and public function contracts.

- **Important symbols and configuration**
  - Core state structs:
    - `si_state_blend`, `si_state_rasterizer`, `si_state_dsa`, `si_vertex_elements`.
  - State/atom indexing:
    - `union si_state`, `SI_STATE_IDX`, `SI_STATE_BIT`, `union si_state_atoms`, `SI_ATOM_BIT`.
    - `si_atoms_that_always_roll_context()` marks always-rolling atoms.
  - Descriptor layout model:
    - Descriptor index enums/macros (`SI_DESCS_*`, `si_const_and_shader_buffer_descriptors_idx`, slot mapping helpers).
  - Internal binding slots enum includes streamout rings, internal const buffers, colorbuf image slots, etc.

- **Dependencies**
  - Depends on PM4 abstractions (`si_pm4.h`) and Gallium format/types (`u_format.h`, pipe structs via includes/forward decls).
  - Function prototypes tie into descriptors, shader-state logic, draw emission, MSAA, streamout, and preamble init modules.

- **Integration role**
  - Contract surface across multiple compilation units (`si_descriptors.c`, `si_state.c`, `si_state_shaders.cpp`, `si_state_draw.cpp`, etc.).
  - Provides the canonical bit layouts and helper macros that make state dirtying/emission consistent project-wide.

- **Risks / maintenance concerns**
  - Bitfields and packed masks are performance-oriented but easy to misuse; wrong bit math silently breaks state tracking.
  - Enum/slot aliasing across generations (e.g., reused internal slots) requires careful synchronization with emitter code.
  - Macro-heavy indexing (`offsetof`-based) is concise but can hide coupling to struct layout.

- **Study notes**
  - Treat this file as the “state ABI” for `radeonsi`.
  - When debugging emission issues, first verify the relevant `SI_STATE_BIT`/`SI_ATOM_BIT` and descriptor-slot helpers here before tracing runtime logic.

