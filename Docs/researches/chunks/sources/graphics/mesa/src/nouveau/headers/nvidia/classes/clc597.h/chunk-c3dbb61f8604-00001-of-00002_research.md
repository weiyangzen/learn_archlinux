### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc597.h` (chunk `00001/00002`)

- **Purpose**
  - Auto-generated NVIDIA class header for `TURING_A` (`0xC597`), defining method offsets, bitfields, and enum values used to build GPU pushbuffer commands.
  - This chunk is a large constant map, not executable logic.

- **Important symbols/configuration**
  - Core object/control: `NVC597_SET_OBJECT`, `NVC597_NO_OPERATION`, notify/wait methods, semaphore release, `SET_GLOBAL_RENDER_ENABLE_*`.
  - DMA/MME/control path: `NVC597_LAUNCH_DMA`, inline data, MME RAM/DMA/read/write/reduction/sysmembar methods.
  - Pipeline/raster state: draw topology/control, conservative raster, cull/fill/shade/depth/alpha/stencil methods.
  - Surface/render target setup: color target address/format/layout/array/layer, ZT format/block size/size/storage.
  - Memory/cache controls: multiple `INVALIDATE_*CACHE*` methods and `SET_L2_CACHE_CONTROL_*` policies.
  - Geometry/tessellation/mesh: tessellation params/LODs, GS/stream-out controls, mesh shader controls (`SET_MESH_*`).
  - View transforms/clipping: viewport scale/offset/swizzle, clip/scissor/window-clip methods.
  - Multisampling/VRS/TIR: AA sample positions/masks, shading-rate index surface setup, TIR modulation/control.
  - Blending: global/per-target blend ops and coefficients, constant blend color, iterated blend instruction format.
  - Attribute declarations: `SET_VERTEX_ATTRIBUTE_A/B(i)` stream/format/numeric type/offset.

- **Dependencies**
  - Direct include: `nvtypes.h`.
  - Consumed by Nouveau command emission code that packs method/value words for class `0xC597`.

- **Integration role**
  - Acts as the ABI contract between Mesa Nouveau driver code and Turing 3D hardware command processor.
  - Keeps method encoding centralized and consistent across emit paths.

- **Risks**
  - Bitfield misuse (wrong shift/mask/enum) can silently corrupt rendering or trigger GPU faults/hangs.
  - `RESERVED_*` / `SPARE_*` methods indicate undefined behavior risk if accidentally emitted.
  - Mixed API enum spaces (OpenGL vs D3D constants in same methods) can cause subtle state mismatches.
  - Chunk is partial (`00001/00002`) and ends mid-definition; full interpretation requires chunk 2.

- **Study notes**
  - Read by address range to build mental model (sync/DMA -> pipeline state -> RT/Z -> blend/cache).
  - Track arrayed methods (`(i)`/`(j)`) separately; they encode per-RT, per-viewport, per-stream state.
  - For debugging, map failing pushbuffer addresses back to these `NVC597_*` offsets first, then verify packed field values.
