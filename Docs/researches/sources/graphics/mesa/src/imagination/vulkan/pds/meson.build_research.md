# Research: sources/graphics/mesa/src/imagination/vulkan/pds/meson.build

Source group: `group-021448-31ea0aac3513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/imagination/vulkan/pds/meson.build`
- **Purpose:** Builds the Imagination Vulkan PDS support as `libpowervr_pds` (static library).
- **Important symbols/configuration:**  
  - Source set: `pvr_pds.c`, `pvr_pds_disasm.c`, `pvr_pds_printer.c`, `pvr_pipeline_pds.c`.  
  - Include roots: local `.` / parent `..` / `pvr_pds_programs` plus shared include vars (`inc_include`, `inc_src`, `inc_imagination`).  
  - Compile args: `imagination_c_args`, `no_override_init_args`.  
  - `gnu_symbol_visibility: 'hidden'`, `pic: true`.
- **Dependencies:** Relies on Meson variables defined at higher scope (include dirs and c args), so ordering/parent `meson.build` setup matters.
- **Integration role:** Produces a reusable PDS encoding/generation library consumed by the Vulkan driver pipeline setup path.
- **Risks:** Static-library-only linkage can hide missing symbol issues until final link; hidden visibility can break unintended external symbol use.
- **Study notes:** Confirm where this library is linked (likely Imagination Vulkan target) and whether `pvr_pds_programs` headers are generated before this target.

---

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds.c`
- **Purpose:** Core implementation of PDS program generation and low-level instruction/data encoding for graphics/compute tasks (DOUTU/DOUTW/DOUTD/DOUTC, LD/ST, vertex fetch, indirect draw helpers, fences, barriers, stream-out, coefficient loading).
- **Important symbols/configuration:**  
  - Block layout constants: `PVR_PDS_CONSTANTS_BLOCK_*`, `PVR_PDS_TEMPS_BLOCK_*`, alignment rules via `pvr_pds_get_constants()` / `pvr_pds_get_temps()`.  
  - Feature/quirk gates: `PVR_HAS_FEATURE(..., slc_mcu_cache_controls)`, `PVR_HAS_FEATURE(..., pds_ddmadt)`, `PVR_HAS_QUIRK(..., 51210)`, `PVR_NEED_SW_COMPUTE_PDS_BARRIER()`.  
  - Encode helpers: `pvr_pds_encode_ld_src0`, `pvr_pds_encode_st_src0`, `pvr_pds_encode_doutw_src1`, wrappers for `doutu/doutw/doutd/doutc/bra`.  
  - Major generators: `pvr_pds_vertex_shader`, `pvr_pds_compute_shader`, `pvr_pds_vertex_shader_sa`, pixel SA code/data generators, stream-out init/terminate, shared load/store, indirect draw arrays/elements dispatch.
- **Dependencies:**  
  - Hardware definition/encoding headers: `pvr_rogue_pds_defs.h`, `pvr_rogue_pds_encode.h`, `pvr_rogue_pds_disasm.h`.  
  - Device capability source: `pvr_device_info.h`.  
  - Utility/logging: `util/log.h`, `util/macros.h`.  
  - Generated PSC program headers for indirect draw variants (`pvr_draw_indirect_*`).
- **Integration role:** This is the driver’s PDS “assembler/orchestrator”: callers fill program structs, run SIZE/DATA/CODE passes, then upload produced segments into GPU-visible memory for pipeline/task execution.
- **Risks:**  
  - Heavy reliance on `assert()` for bounds/alignment; production behavior depends on caller correctness.  
  - Many branch/`LAST_EN`/predicate edge paths; easy to introduce subtle termination/hazard bugs.  
  - State coupling across passes (`PDS_GENERATE_SIZES` then CODE/DATA) is strict.  
  - `static` function-local `fence_constant_word` in compute shared loading path is non-reentrant/thread-sensitive design.  
  - Complex feature matrix (`pds_ddmadt`, cache controls, quirks) increases regression surface.
- **Study notes:**  
  - Read in layers: allocator helpers -> primitive encoders -> single feature generators -> large vertex/compute generators -> indirect-program dispatch.  
  - Track units carefully (dwords vs 64-bit words vs byte offsets) and where constants are “index in dwords” versus “register addressing domain”.  
  - Validate how callers schedule SIZE/DATA/CODE passes and patch offsets (`stream_patch_offsets`, indirect constants).

---

### `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds.h`
- **Purpose:** Public interface and data model for PDS generation; defines program input/output structs, limits, enums, helper macros, and function declarations.
- **Important symbols/configuration:**  
  - Mode enum: `PDS_GENERATE_SIZES`, `PDS_GENERATE_CODE_SEGMENT`, `PDS_GENERATE_DATA_SEGMENT`, `PDS_GENERATE_CODEDATA_SEGMENTS`.  
  - Capacity limits: `PVR_PDS_MAX_NUM_DMA_KICKS`, stream/element maxima, iterator maxima, descriptor upload size bounds.  
  - Feature macro: `PVR_NEED_SW_COMPUTE_PDS_BARRIER(dev_info)`.  
  - Key structs: program descriptors for pixel/vertex/compute/SA/fence/shared/stream-out/indirect draw; const-map entry packed structs for descriptor upload and vertex primary programs.  
  - Inline init/helper: `pvr_pds_compute_shader_program_init()`, `pvr_set_usc_execution_address64()`.
- **Dependencies:** Pulls in device info, limits, PDS ISA defs, bitset/macros utilities; is central API dependency for multiple Vulkan driver modules.
- **Integration role:** Contract boundary between higher-level pipeline/cmd-buffer code and low-level PDS emission logic in `pvr_pds.c` and related files.
- **Risks:**  
  - Large fixed arrays require strict caller-side count discipline to avoid overflow misuse.  
  - `PVR_PACKED` const-map structs imply potential unaligned access concerns if copied/read incorrectly.  
  - Mixed legacy/new fields (especially in SA program structs) can cause misuse if callers assume all fields are active.
- **Study notes:**  
  - Map each struct to its generator function in `pvr_pds.c`; this clarifies which fields are inputs, outputs, or both.  
  - Distinguish “driver convenience” fields from fields actually consumed by generators (header comments call this out in places).

