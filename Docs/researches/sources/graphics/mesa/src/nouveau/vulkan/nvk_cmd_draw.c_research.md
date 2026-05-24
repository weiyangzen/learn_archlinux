# Research: sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_draw.c

Source group: `group-021704-a0c07e191190`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_draw.c`

**Purpose**
- Core NVK graphics command emission unit for draw-time behavior.
- Bridges Vulkan graphics commands/dynamic state to NVIDIA pushbuffer methods (`NV9097`, `NVC597`, etc.) and MME macros.
- Owns render-begin/end setup, draw/indirect draw submission, shader/cbuf/vertex/index binding, multisample/FSR/tessellation/raster/depth-stencil/color state flush.

**Important symbols and configuration**
- Device-class gates: `nvk_cmd_buffer_3d_cls`, many `if (cls_eng3d >= X)` branches (Fermi→Blackwell/Hopper paths).
- Initialization: `nvk_push_draw_state_init` sets default 3D state, uploads all MME programs, seeds scratch registers, configures compression/cache/viewport/raster defaults.
- Render pass equivalents:
  - `nvk_CmdBeginRendering` configures color/ZS targets, sample layout, zcull region, FSR attachment, load/clear behavior.
  - `nvk_CmdEndRendering2KHR` handles zcull store, linear-shadow copy-back, resolve metadata path (`nvk_meta_resolve_rendering`).
- Dynamic-state flush pipeline:
  - `nvk_cmd_flush_gfx_dynamic_state` dispatches `nvk_flush_*` (`vi/ia/ts/vp/dr/rs/fsr/ms/ds/cb`).
  - Uses Mesa Vulkan dirty bits (`MESA_VK_DYNAMIC_*`) heavily.
- MME macro entrypoints (selected):
  - Private reg and conservative raster: `nvk_mme_set_priv_reg`, `nvk_mme_set_conservative_raster_state`
  - Tessellation: `nvk_mme_set_tess_params`
  - Anti-alias/sample masks: `nvk_mme_set_anti_alias`
  - Shading-rate control: `nvk_mme_set_shading_rate_control`
  - Buffer binding: `nvk_mme_bind_cbuf_desc`, `nvk_mme_bind_ib`, `nvk_mme_bind_vb`
  - Draw execution: `nvk_mme_draw*`, indirect/count variants, XFB draw.
- Root descriptor plumbing:
  - `nvk_cmd_flush_gfx_root_desc` writes either HW root tables (Turing+) or CB0 fallback.
  - CB0 synchronization helpers (`nvk_mme_set_cb0_*`) keep scratch/method state and root data coherent.

**Dependencies**
- Internal NVK subsystems: cmd buffer/device/physical device/shader/image/image view/buffer/descriptor/mme.
- Mesa/Vulkan helpers: dynamic state tracking, rendering inheritance, sample locations, format conversions.
- NVIDIA method headers (`nv_push_cl*.h`, `cl*.h`) for packet/method definitions.
- NIL image metadata/layout utilities for tiling, sample layout, ZCULL layout construction.

**Integration role**
- Sits on the hot path between Vulkan API entrypoints (`vkCmdDraw*`, `vkCmdBegin/EndRendering`, conditional rendering, transform feedback) and GPU method streams.
- Coordinates state coherency across:
  - Vulkan dynamic state model
  - NVK descriptor/cbuf model
  - Hardware class-specific programming model
  - MME scratch/register shadowing
- Implements multiple compatibility shims (pre-Turing/pre-Volta behavior, linear-render shadowing, legacy indirect push fallback).

**Risks / fragile points**
- Heavy architecture branching increases regression risk across generations.
- Several behavior choices are explicitly heuristic/blob-derived (comments note unknown semantics), especially conservative raster/variable pixel-rate/sample order/priv-reg tweaks.
- Extensive reliance on `assert` for invariants (formats/layout/sample consistency); bad upstream state can hard-fail debug builds.
- Linear-image render shadow path adds extra copies and synchronization complexity.
- ZCULL handling is partial (`TODO: zcull for depth-stencil`) and conditional on attachment/load-op patterns.
- Pre-Turing indirect/count feature asymmetry (`assert`/TODO for some paths) can create capability gaps.

**Study notes**
- Read this file as layered modules: init defaults → render target programming → dynamic state flushers → bind paths → draw/indirect execution.
- Track the scratch-register contract (`NVK_MME_SCRATCH_*`) to understand cross-macro state sharing.
- For debugging incorrect draws, inspect in order: render setup (`CmdBeginRendering`), `nvk_cmd_flush_gfx_state`, then specific MME draw macro selected by command variant.
- Pay attention to root-table vs CB0 split; many subtle data paths depend on `nvk_use_hw_root_table(...)`.

