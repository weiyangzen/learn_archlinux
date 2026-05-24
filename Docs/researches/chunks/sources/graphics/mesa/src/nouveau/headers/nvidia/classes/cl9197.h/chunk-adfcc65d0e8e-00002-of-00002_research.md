### Chunk Notes: `cl9197.h` (partial, bytes `262144-372672`)
Source: [sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9197.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9197.h)

**Purpose**
Defines a large block of NV9197 class method IDs and bitfield enums for programming NVIDIA 3D pipeline state via pushbuffer commands. This chunk is focused on draw/index submission, fixed-function raster/depth/blend controls, resource binding, shader pipeline descriptors, synchronization/reporting, and macro/perf interfaces.

**Important symbols/configuration**
- Index draw path: `SET_INDEX_BUFFER_*`, `DRAW_INDEX_BUFFER*` (8/16/32-bit index variants), per-call topology encoding, first/count packing.
- Primitive/raster control: `SET_PRIMITIVE_TOPOLOGY*`, cull/front-face, viewport clip/pixel modes, user clip op, render override.
- Depth/Zcull: `INVALIDATE_ZCULL`, `SET_ZCULL`, `SET_ZCULL_BOUNDS`, `SET_DEPTH_BOUNDS_TEST`, `SET_Z_COMPRESSION`, `ZCULL_SYNC`.
- Render target/blend/write masks: `SET_COLOR_COMPRESSION(i)`, `SET_CT_WRITE(i)`, `SET_BLEND_PER_TARGET_*` with OGL and D3D opcode families.
- Sync/reporting: `SET_REPORT_SEMAPHORE_[A-D]` includes release/acquire semantics, pipeline location, comparison, and many report counter selectors.
- Vertex input/instanceing: `SET_VERTEX_STREAM_[A/B]_*`, `SET_VERTEX_STREAM_INSTANCE_*`, stream limits.
- Shader pipeline/bindings: `SET_PIPELINE_SHADER/PROGRAM/...`, texture/header/sampler bind groups, constant buffer selector/load.
- Image/surface load-store targets: `SET_SU_LD_ST_TARGET_*` with address/size/layout plus extensive color/zeta format enums.
- Diagnostics/microcode interfaces: shader performance counters, `SET_MME_SHADOW_SCRATCH`, `CALL_MME_*`, plus reserved/falcon register blocks.

**Dependencies**
- Pure macro header dependency (C preprocessor); no runtime logic here.
- Consumed by Nouveau command emission code that writes method/value packets to GPU FIFO.
- Semantics depend on hardware class NV9197 and surrounding driver code that maps Gallium/OpenGL/Vulkan state to these constants.

**Integration role**
Acts as a hardware contract layer: higher-level state trackers and draw code translate API state into these method writes. Correct ordering with cache invalidations, zcull sync, and semaphore operations is essential for correctness across pipeline stages and CPU/GPU synchronization.

**Risks**
- High risk of bitfield/value misuse due to dense packed fields and repeated 8/16/32 variants.
- Mixed API naming (`OGL_*`, `D3D_*`) can cause wrong enum family selection.
- Address split fields (`UPPER`/`LOWER`) and limit programming are easy to mis-pack.
- Numerous `RESERVED_*` / `FALCON*` methods suggest unknown or sensitive behavior.
- Synchronization/report controls (`REPORT_SEMAPHORE_D`) are complex; incorrect flags can cause stalls, missing visibility, or invalid counters.

**Study notes**
- Build a grouped map by subsystem (draw, raster, depth, blend, binding, sync) rather than scanning linearly.
- Validate topology/index-size combinations against caller-side draw code paths.
- Trace where each method is emitted in Nouveau to understand ordering constraints.
- Treat reserved/falcon fields as write-avoid unless a proven callsite requires them.
