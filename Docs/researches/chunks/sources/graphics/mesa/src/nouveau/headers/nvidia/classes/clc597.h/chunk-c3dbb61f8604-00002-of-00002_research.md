## CHUNK Notes: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc597.h` (bytes `262144-460376`)

### Purpose
This chunk is a register/method definition block for NVIDIA class `NVC597` (graphics pipeline control). It maps method offsets and bitfields to symbolic names used to build pushbuffer commands for rasterization, depth/stencil, blending, draw submission, shader binding, synchronization/reporting, and performance counters.

### Important symbols/configuration
- **Fixed-function render state**
  - Blend/stencil/depth/logic-op: `SET_BLEND*`, `SET_STENCIL_*`, `SET_BACK_STENCIL_*`, `SET_DEPTH_BIAS*`, `SET_LOGIC_OP*`, `SET_Z_COMPRESSION`, `CLEAR_SURFACE`.
  - AA and coverage: `SET_ANTI_ALIAS*`, `SET_ALPHA_TO_COVERAGE_OVERRIDE`, line/point AA controls.
- **Geometry and draw control**
  - Primitive lifecycle: `BEGIN`, `END`, `SET_PRIMITIVE_TOPOLOGY`, `SET_PRIMITIVE_TOPOLOGY_CONTROL`.
  - Indexed draws: `SET_INDEX_BUFFER_*`, `DRAW_INDEX_BUFFER*` (8/16/32-bit variants, first/subsequent instance forms).
  - Vertex stream setup: `SET_VERTEX_STREAM_A/B_*`, instancing flags/frequencies.
- **Viewport/clipping/culling**
  - `SET_VIEWPORT_CLIP_CONTROL`, `SET_USER_CLIP_ENABLE/OP`, `SET_WINDOW_CLIP_*`, OpenGL cull/front-face methods.
- **Shader/pipeline binding**
  - `SET_PIPELINE_SHADER(j)` and program address/register count/binding fields.
  - Constant buffers: selector/load/bind-group methods.
- **Synchronization/reporting**
  - Cache invalidates, `INVALIDATE_ZCULL`, `ZCULL_SYNC`, `SET_REPORT_SEMAPHORE_*` (release/acquire/report/trap/reduction modes).
- **Advanced/diagnostic**
  - Variable pixel-rate shading tables (`SET_VARIABLE_PIXEL_RATE_SHADING_*`).
  - Shader performance snapshot/counter controls (`0x32f4+` onward).
  - `CALL_MME_MACRO/CALL_MME_DATA` for macro engine calls.

### Dependencies
- Depends on caller-side command encoding logic to pack these fields correctly into GPU method words.
- Consumed by Nouveau/Mesa GPU state emission and draw paths that target class `NVC597`.
- Relies on external understanding of:
  - Per-method array bounds (`(i)`, `(j)` macros).
  - GPU virtual addresses for shader/index/constant buffer locations.
  - Correct ordering relative to sync/cache invalidation methods.

### Integration role
This header is a low-level ABI contract: upper layers translate API state (GL/Vulkan-like concepts) into these exact method writes. It is not behavior code itself; it defines the authoritative numeric interface that emission code uses.

### Risks
- **Enum-domain confusion**: many fields expose both `OGL_*` and `D3D_*` values; wrong domain can silently misconfigure state.
- **Ordering hazards**: semaphore/report ops, cache invalidations, and ZCULL controls are sequence-sensitive.
- **Index/topology mismatches**: wrong `INDEX_SIZE`, topology, or begin/end mode can corrupt draws.
- **Version/compatibility pitfalls**: class/SPH/AAM check/set methods imply generation/version gating requirements.
- **Reserved/spare/falcon fields**: writing undocumented fields may be unsafe.

### Study notes
- Treat this chunk as a **state-map reference**, grouped by offset ranges (render state, draw, shader bind, sync/report, perf).
- For onboarding/debugging, track one draw path end-to-end:
  1. Vertex/index stream setup
  2. Topology + begin/draw method
  3. Blend/depth/stencil state
  4. Optional report semaphore/perf counters
- Build a quick crosswalk table of frequent methods (offset, purpose, required companion methods) to reduce command-stream mistakes.
