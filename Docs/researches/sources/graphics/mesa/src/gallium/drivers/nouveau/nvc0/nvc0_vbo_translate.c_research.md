# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_vbo_translate.c

Source group: `group-021089-8de501a39b4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_tex.c`
- **Purpose:** Core texture/sampler/image binding logic for NVC0+ Gallium driver, including TIC/TSC creation, validation, cache flushes, and bindless handle lifecycle.
- **Important symbols/configuration:** `gm107_create_texture_view`, `gf100_create_texture_view`, `nvc0_validate_tic/tsc`, `nve4_validate_tic/tsc`, `nve4_set_surface_info`, `nvc0_validate_suf`, bindless entry invalid masks (`NVE4_TIC_ENTRY_INVALID`, `NVE4_TSC_ENTRY_INVALID`), format maps (`nve4_su_format_map`, aux map, `nve4_suldp_lib_offset`).
- **Dependencies:** `nvc0_context/resource`, generated XML register defs (`gm107_texture`, `g80_texture`, compute XML), util format helpers, screen allocators (`nvc0_screen_tic_alloc`, `nvc0_screen_tsc_alloc`), pushbuf upload helpers.
- **Integration role:** Bridges Gallium `pipe_sampler_view`/`pipe_image_view` to hardware descriptors, updates per-stage bindings (3D + compute aliasing), and maintains residency/bookkeeping for bindless textures/images.
- **Risks:** Heavy architecture split (GF100/NVE4/GM107), many bitfield encodings, aliasing-induced invalidation complexity, hardcoded shader-lib offsets for SULDP, and lifetime sensitivity around bindless refcount/lock/unlock paths.
- **Study notes:** Track two parallel models: legacy bind commands vs NVE4 handle tables in AUX CB. Surface info packing is critical for image ops; compare `nvc0_set_surface_info` vs `nve4_set_surface_info` semantics.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_transfer.c`
- **Purpose:** Memory transfer/mapping subsystem for textures, linear uploads, and constbuf push paths.
- **Important symbols/configuration:** `nvc0_m2mf_transfer_rect`, `nve4_m2mf_transfer_rect`, `nvc0_miptree_transfer_map/unmap`, `nvc0_m2mf_push_linear`, `nve4_p2mf_push_linear`, `nvc0_cb_push`, `nvc0_cb_bo_push`, `nvc0_init_transfer_functions`.
- **Dependencies:** `nv50_m2mf_rect` setup helpers, BO wait/map primitives, nouveau bufctx/pushbuf APIs, util format block/stride math.
- **Integration role:** Selects engine-specific copy/upload implementations by GPU class; used by texture map/unmap and constant buffer updates across the driver.
- **Risks:** CPU fallback copies VRAM→VRAM during BSP resize-like scenarios are expensive; direct-map path depends on staging+non-tiled constraints; write-unmap relies on fence work to avoid freeing upload BO too early.
- **Study notes:** The `PIPE_MAP_DIRECTLY` decision path and `nvc0_mt_sync` are key for performance/debugging stalls. M2MF vs P2MF split mirrors pre-/post-NVE4 hardware paths.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_vbo.c`
- **Purpose:** Vertex state creation/validation and draw submission for arrays, indexed, indirect, stream-output, and multidraw.
- **Important symbols/configuration:** `nvc0_vertex_state_create`, `nvc0_vertex_arrays_validate`, `nvc0_draw_vbo`, `nvc0_draw_single_vbo`, primitive mapping `nvc0_prim_gl`, user-buffer handling (`nvc0_update_user_vbufs*`), `vbo_mode` switching.
- **Dependencies:** translate fallback pipeline (`translate`), hardware query helpers, resource residency lists (`tex_head`, `img_head`), push macros from winsys/XML.
- **Integration role:** Central 3D draw path; coordinates vertex format setup, index buffer binding, state validation, cache barriers, and dispatch selection (native draw vs push-translate fallback).
- **Risks:** Complex mode switching (`vbo_mode` 0/1/3), coherent resource flushing correctness, TU102 register path divergence, and high coupling with dirty-state/bufctx lifetime.
- **Study notes:** Understand the heuristic for pushing vs uploading user VBOs and how `need_conversion`/edgeflag force fallback paths.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_vbo_translate.c`
- **Purpose:** CPU-side vertex translation/push fallback when hardware vertex format/path is unsuitable (e.g., conversion-required inputs).
- **Important symbols/configuration:** `push_context`, `nvc0_push_vbo`, `nvc0_push_vbo_indirect`, `disp_vertices_*`, primitive-restart scanners, edgeflag toggle scanners, `nvc0_push_upload_vertex_ids`.
- **Dependencies:** `translate` module, scratch allocator, mapped VBO/index resources, draw info structures.
- **Integration role:** Alternative draw backend used from `nvc0_vbo.c` when `state.vbo_mode` selects translate/push mode.
- **Risks:** Large CPU overhead, intricate restart+edgeflag segmentation logic, manual state restoration (`EDGEFLAG`, `VERTEX_ID_REPLACE`), and extra mapping/unmapping churn.
- **Study notes:** Follow one full indexed draw through `disp_vertices_i*` to see how translated vertices and emitted index commands stay aligned.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_video.c`
- **Purpose:** Entry point for VP3 video decode object creation and frame pipeline orchestration (BSP→VP→PPP).
- **Important symbols/configuration:** `nvc0_create_decoder`, `nvc0_decoder_begin_frame/decode_bitstream/end_frame`, codec selection (`MPEG12`, `VC1`, `H264`), channel/object setup by chipset (`kepler` split).
- **Dependencies:** `nouveau_vp3_video` common helpers, pushbuf/channel/object allocation APIs, firmware load path for older chipsets.
- **Integration role:** Connects Gallium video codec API to Nouveau VP3 hardware engines and allocates shared decode resources.
- **Risks:** Many allocation/failure branches; firmware dependency for pre-`0xd0`; per-codec scratch sizing and reference limits are hard constraints.
- **Study notes:** The chipset-specific channel/object class setup is foundational; then BSP/VP/PPP files provide stage-specific command streams.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_video.h`
- **Purpose:** Internal interface contract for NVC0 VP3 decode stages.
- **Important symbols/configuration:** Declarations for `nvc0_decoder_bsp_begin/next/end`, `nvc0_decoder_vp`, `nvc0_decoder_ppp`.
- **Dependencies:** `nvc0_context/screen`, `nouveau_vp3_video.h`, Gallium video types.
- **Integration role:** Shared header linking orchestration code (`nvc0_video.c`) with per-stage implementations.
- **Risks:** Minimal; mostly ABI consistency risk if signatures drift.
- **Study notes:** Useful as a map of the decode pipeline stages and data passed across them (`pipe_desc`, refs array, caps).

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_video_bsp.c`
- **Purpose:** BSP (bitstream parser) stage implementation: bitstream buffer prep, growth, and kick commands.
- **Important symbols/configuration:** `nvc0_decoder_bsp_begin/next/end`, dynamic BSP/inter BO reallocation, command programming at `SUBC_BSP` offsets (`0x400`, `0x700` ranges).
- **Dependencies:** VP3 helpers (`nouveau_vp3_bsp_*`, `nouveau_vp3_inter_sizes`, `nouveau_vp3_vp_caps`), pushbuf refs, codec profile handling.
- **Integration role:** First hardware decode stage; prepares parsed/intermediate data for VP stage.
- **Risks:** Reallocation copies VRAM via CPU (`memcpy`) and can be expensive; size calculations must remain correct for slice-heavy streams; many magic register offsets.
- **Study notes:** Follow `bsp_size` growth logic and how addresses are shifted by 8 (`>> 8`) for firmware-facing command format.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_video_ppp.c`
- **Purpose:** PPP post-processing stage commands, including final NV12 surface writes.
- **Important symbols/configuration:** `nvc0_decoder_setup_ppp`, `nvc0_decoder_vc1_ppp`, `nvc0_decoder_ppp`; `low700` mode values (`0x1410/12/13`) per codec.
- **Dependencies:** VP3 address/offset helpers (`nouveau_vp3_video_addr`, `nouveau_vp3_ycbcr_offsets`), target miptree resources.
- **Integration role:** Last decode stage that writes output luma/chroma planes to video buffer resources.
- **Risks:** Strong assumptions on alignment/format (`mb`-based dimensions, assertions), hardware-register magic values with limited inline documentation.
- **Study notes:** Focus on how input reconstructed surfaces and destination planes are paired; this clarifies ref/output memory layout expectations.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_video_vp.c`
- **Purpose:** VP stage implementation (motion compensation/reference handling/intermediate processing).
- **Important symbols/configuration:** `nvc0_decoder_vp`, `nvc0_decoder_kick_ref`, reference address table `pic_addr[17]`, codec-dependent extras (`slice_count`, bucket handling).
- **Dependencies:** VP3 helpers for inter sizes and video addresses, pushbuf refs (inter/ref/bsp/fw BOs), optional debug fence diagnostics.
- **Integration role:** Middle decode stage bridging BSP output to PPP-ready decoded surfaces, managing DPB/reference semantics.
- **Risks:** Reference address fallback logic is subtle (`last_addr`/`null_addr` paths); wrong caps/addresses can corrupt decode; heavy use of undocumented register fields.
- **Study notes:** Track reference slot resolution and `is_ref` handling to understand decode-picture-buffer lifetime behavior.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nvc0_winsys.h`
- **Purpose:** NVC0 winsys utility header with pushbuf packet helpers, subchannel/method macros, and bufctx residency wrappers.
- **Important symbols/configuration:** `BCTX_REFN`, `BEGIN_NVC0/BEGIN_NIC0/BEGIN_1IC0/IMMED_NVC0`, `NVC0_FIFO_PKHDR_*`, `nouveau_bo_memtype`.
- **Dependencies:** `nouveau_winsys`, `nouveau_buffer`, Gallium defines.
- **Integration role:** Low-level command emission and resource reference plumbing used throughout NVC0/NVE4 driver code.
- **Risks:** Macro-heavy API can hide packet-size bugs; compile-time switch `NVC0_PUSH_EXPLICIT_SPACE_CHECKING` changes safety assumptions.
- **Study notes:** This header is essential for decoding command streams in all other files.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nve4_compute.c`
- **Purpose:** NVE4+ compute pipeline setup, state validation, descriptor (QMD) construction, resource binding, and grid launch.
- **Important symbols/configuration:** `nve4_screen_compute_setup`, `nve4_launch_grid`, QMD setup variants (`nve4/gp100/gv100_compute_setup_launch_desc`), CP validate list (`validate_list_cp`), texture/sampler/surface validation for compute.
- **Dependencies:** `nv50_ir_driver`, QMD headers (`cla0c0qmd`, `clc0c0qmd`, `clc3c0qmd`), shared texture/image helpers from `nvc0_tex.c`, generated compute XML defs.
- **Integration role:** Compute-side analog of 3D state upload, including AUX CB population and class-specific launch programming.
- **Risks:** High hardware-generation branching; descriptor field packing errors are catastrophic; alias invalidation between compute and 3D textures/samplers/surfaces is easy to regress.
- **Study notes:** Start with `validate_list_cp` to understand ordering, then inspect one launch path (`nve4_launch_grid`) end-to-end including indirect descriptor patching.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nve4_compute.h`
- **Purpose:** Minimal compute-specific declarations and trap-info structure.
- **Important symbols/configuration:** `struct nve4_mp_trap_info` layout for optional debug trap handler path.
- **Dependencies:** generated `nve4_compute.xml.h`.
- **Integration role:** Supports optional debugging/introspection in `nve4_compute.c`.
- **Risks:** Struct must match firmware/hardware memory layout exactly.
- **Study notes:** Mostly relevant only when `NOUVEAU_NVE4_MP_TRAP_HANDLER` is enabled.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nve4_compute.xml.h`
- **Purpose:** Autogenerated register/method/bitfield definitions for GK104-class compute engine and launch descriptors.
- **Important symbols/configuration:** `NVE4_COMPUTE_*` methods (`UPLOAD_*`, `TIC/TSC_FLUSH`, `LAUNCH_DESC_ADDRESS`, `LAUNCH`), descriptor field masks.
- **Dependencies:** Generated from envytools XML; consumed by compute command code.
- **Integration role:** Authoritative symbolic constants backing compute pushbuf programming.
- **Risks:** Autogenerated snapshot may lag newer hardware behavior; many fields remain unknown (`UNK*`), encouraging magic usage.
- **Study notes:** Use alongside push code to map raw method offsets to semantic actions.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nve4_copy.xml.h`
- **Purpose:** Autogenerated constants for NVE4 copy engine (2D/blocklinear copy operations).
- **Important symbols/configuration:** `NVE4_COPY_EXEC` flags, source/destination layout bits, swizzle config, block dimension/position/size methods.
- **Dependencies:** envytools-generated header; used by copy/transfer code (`nvc0_transfer.c`).
- **Integration role:** Enables symbolic programming of copy engine for linear and tiled transfers.
- **Risks:** Misinterpreting layout flags (`BLOCKLINEAR` vs pitch) causes silent data corruption.
- **Study notes:** Cross-reference with `nve4_m2mf_transfer_rect` to understand exec flag composition.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/nve4_p2mf.xml.h`
- **Purpose:** Autogenerated constants for P2MF upload methods used on NVE4+.
- **Important symbols/configuration:** `NVE4_P2MF_UPLOAD_*` registers and exec bits.
- **Dependencies:** envytools-generated header; consumed by linear upload helpers.
- **Integration role:** Used by `nve4_p2mf_push_linear` and similar descriptor/TIC/TSC upload flows.
- **Risks:** Upload exec flags/packet sizing errors can break command stream integrity.
- **Study notes:** Compare with compute `UPLOAD_*` methods; both share conceptual upload pipeline with different object classes.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nvc0/qmd.h`
- **Purpose:** QMD debug/inspection utilities and enum-printing macros for compute launch descriptors.
- **Important symbols/configuration:** `NVQMD_*` macro family, dump entry points `NVA0C0QmdDump_V00_06`, `NVC0C0QmdDump_V02_01`, `NVC3C0QmdDump_V02_02`.
- **Dependencies:** `drf.h`, `util/u_debug.h`, generated QMD definitions.
- **Integration role:** Optional diagnostics for validating descriptor contents during compute development/debugging.
- **Risks:** Debug-only path but relies on exact field definitions; stale enums can mislead analysis.
- **Study notes:** Useful when `NV50_PROG_DEBUG` is enabled in compute launch path to inspect packed QMD fields.

