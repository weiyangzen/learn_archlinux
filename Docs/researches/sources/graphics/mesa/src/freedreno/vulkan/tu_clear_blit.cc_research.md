# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_clear_blit.cc

Source group: `group-020955-9181c47b09c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_clear_blit.cc`

**Purpose**
- Core implementation of freedreno Vulkan clear/blit/copy/resolve paths across:
  - CP 2D blit engine (`r2d_*`, `CP_BLIT`)
  - 3D shader-based path (`r3d_*`, generated NIR + IR3 variants)
  - Event-based generic clear/resolve on newer chips (A7XX+)
  - CPU host-image-copy fallbacks (`*_to_memory`, `*_to_image`, `*_to_image_cpu`)
- Implements Vulkan commands like `CmdBlitImage2`, `CmdCopy*`, `CmdFillBuffer`, `CmdClear*`, `CmdResolveImage2`, plus renderpass GMEM load/store helpers.

**Important symbols/configuration**
- Path abstraction:
  - `struct blit_ops`, with `r2d_ops<CHIP>` and `r3d_ops<CHIP>` dispatch tables.
- Format/packing logic:
  - `format_to_ifmt`, `blit_format_texture`, `blit_base_format`, `copy_format`.
  - D24/S8 and D32S8 special handling (`fixup_src_format`, `fixup_dst_format`).
  - Clear value conversion: `r2d_clear_value`, `r3d_clear_value`, `pack_blit_event_clear_value`.
- Shader lifecycle:
  - NIR builders (`build_*_shader`), `compile_shader`, `tu_init_clear_blit_shaders`, `tu_destroy_clear_blit_shaders`.
- Chip-generation templating and quirks:
  - `template <chip CHIP>` throughout; branches for A6XX/A7XX/A8XX.
  - Explicit workarounds: UBWC/coherency, WFI quirks, D24S8 GMEM behavior, unaligned buffer store handling.
- Renderpass/GMEM machinery:
  - `tu_load_gmem_attachment`, `tu_store_gmem_attachment`, `tu_choose_gmem_layout`.
  - Resolve grouping (`tu_resolve_group_include_buffer`, `tu_emit_resolve_group`).
  - FDM patchpoint callbacks (`fdm_apply_*`) for per-bin/per-view coordinate/scissor rewrite.

**Dependencies**
- Heavy coupling to freedreno internals:
  - command stream emit helpers (`tu_cs_emit_*`, packet/register macros)
  - image/view/layout logic (`fdl6_view_*`, `fdl_layout`, UBWC metadata)
  - cache/sync/event infrastructure (`tu_emit_event_write`, cache flush flags, CCU/UCHE handling)
  - IR3 compiler pipeline (`ir3_*`, NIR lowering/finalization)
- Uses Vulkan format helpers and Mesa util format packing/conversion utilities.

**Integration role**
- Sits at the boundary between Vulkan API commands and low-level GPU packet programming.
- Centralizes all non-draw transfer/clear behavior and renderpass attachment load/store transitions.
- Critical for correctness/perf of:
  - format reinterpretation copies,
  - MSAA resolves,
  - GMEM<->sysmem transitions,
  - host image copy extensions.

**Risks / fragile areas**
- High complexity with many cross-cutting conditionals (format + tiling + UBWC + chip gen + renderpass mode).
- Cache coherence hazards are explicitly managed; regressions likely if flush/WFI ordering changes.
- D24/D32S8 paths are special-cased in many places; easy to break partial-aspect clears/copies.
- FDM/subsampled coordinate patching is subtle and can corrupt edges or scissor behavior if mismatched.
- Staging-blit fallback path in reinterpret copies is correctness-critical but expensive and easy to desync.
- Generic clear/event-blit and CP/3D path coexistence increases state-management risk.

**Study notes**
- Read in this order:
  1. `blit_ops` + `r2d_setup/r3d_setup` + `r2d_run/r3d_run`
  2. format fixups (`copy_format`, `fixup_*`, D24S8 handling)
  3. Vulkan command entrypoints (`tu_Cmd*`)
  4. renderpass GMEM load/store (`tu_load_gmem_attachment`, `tu_store_gmem_attachment`)
  5. host-copy CPU fallbacks.
- Track invariants:
  - aspect mask interpretation for DS formats,
  - when destination is GMEM vs sysmem,
  - when unaligned buffer access forces special sync.
- Keep a mental matrix: `{A6XX,A7XX,A8XX} x {2D,3D,event} x {color,depth,stencil}`.

---

## `sources/graphics/mesa/src/freedreno/vulkan/tu_clear_blit.h`

**Purpose**
- Public/local interface for clear/blit subsystem used by other Vulkan driver units.
- Declares shader init/destroy, sysmem resolve, GMEM load/store/clear helpers, buffer fill-by-address, subsampled apron blit, and GMEM layout selection.

**Important symbols/configuration**
- `struct tu_resolve_group`:
  - tracks color buffer id allocation and `pending_resolves` batching state.
- Templated APIs by chip generation:
  - `tu6_clear_lrz`, `tu6_dirty_lrz_fc`
  - `tu_resolve_sysmem`
  - `tu_emit_resolve_group`
  - `tu_clear_sysmem_attachment`, `tu_clear_gmem_attachment`
  - `tu_load_gmem_attachment`, `tu_store_gmem_attachment`
  - `tu_blit_subsampled_apron`
- Non-templated entry points:
  - `tu_init_clear_blit_shaders`, `tu_destroy_clear_blit_shaders`
  - `tu7_generic_clear_attachment`
  - `tu_choose_gmem_layout`
  - `tu_cmd_fill_buffer_addr`

**Dependencies**
- Depends on core Vulkan types and freedreno chip typing (`chip` template from `fd_hw_common.h`).
- Relies on forward-declared driver structs (`tu_cmd_buffer`, `tu_cs`, `tu_image_view`, etc.) defined elsewhere.

**Integration role**
- Contract surface between renderpass/cmd-buffer orchestration code and concrete clear/blit implementation in `tu_clear_blit.cc`.
- Encodes which operations are chip-specialized vs universally callable.

**Risks / notes**
- Header is thin; risk is mostly API misuse:
  - wrong `CHIP` instantiation,
  - inconsistent resolve-group lifecycle,
  - invoking GMEM helpers without matching layout/state assumptions.

**Study notes**
- Use this header as an index into `tu_clear_blit.cc`; each declaration maps to a substantial path with strict state/sync assumptions.


