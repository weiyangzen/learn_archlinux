## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9297.h` (Chunk 2/2)

### Purpose
This chunk defines a large set of `#define` register/method constants for NVIDIA class `NV9297` (Fermi-era 3D pipeline control), used by Nouveau/Mesa to emit GPU command stream methods with correct offsets, bitfields, and enum values.

### Important Symbols / Configuration Areas
- Raster/state control:
  - Line and polygon controls (`SET_LINE_STIPPLE*`, `SET_POLYGON_STIPPLE*`, `SET_LINE_SMOOTH_EDGE_TABLE`).
  - Culling/front-face and viewport/clip (`OGL_SET_CULL*`, `SET_VIEWPORT_*`, `SET_USER_CLIP_OP`, `SET_WINDOW_CLIP_*`).
- Shader behavior/version gating:
  - `SET_SHADER_CONTROL` (NaN/F2I behavior, zero-times-anything behavior).
  - Class/component version checks (`CHECK_FERMI_CLASS_VERSION`, `SET/CHECK_SPH_VERSION`, `SET/CHECK_AAM_VERSION`).
- Draw/IB path:
  - Index buffer base/limit/format (`SET_INDEX_BUFFER_A..F`).
  - Indexed draw methods for 8/16/32-bit indices, first/subsequent packets, with per-method topology enums.
  - Separate topology state (`SET_PRIMITIVE_TOPOLOGY`, `SET_PRIMITIVE_TOPOLOGY_CONTROL`).
- Depth/stencil/compression:
  - `SET_ZCULL*`, `INVALIDATE_ZCULL`, `SET_Z_COMPRESSION`, `SET_DEPTH_BOUNDS_TEST`, `CLEAR_SURFACE`.
- Blending and logic ops:
  - Per-target blend ops/factors (`SET_BLEND_PER_TARGET_*`) with both OGL and D3D enum encodings.
  - Logic op enable/function (`SET_LOGIC_OP*`).
- Vertex input:
  - Vertex stream A/B format, address, frequency, limits, instancing flags.
- Pipeline/program binding:
  - `SET_PIPELINE_SHADER`, `SET_PIPELINE_PROGRAM`, register count, binding group.
  - Texture/sampler/header/group bindings and constant-buffer group binding.
- Memory/synchronization/reporting:
  - Report semaphore programming (`SET_REPORT_SEMAPHORE_A..D`) with acquire/release/trap/report counters.
  - Constant buffer selector/load methods.
- Surface load/store targets:
  - `SET_SU_LD_ST_TARGET_*` including address/size/layout/block-size and extensive color/zeta format enums.
- Instrumentation/microcode:
  - Shader perf counter registers, MME macro call/data, shadow scratch.
- Reserved/opaque fields:
  - Multiple `RESERVED_*`, `SPARE*`, `FALCON*` registers indicate undocumented or internal controls.

### Dependencies
- Depends on command submission code that packs bitfields and writes method words to pushbuffers.
- Consumed by Nouveau driver components that translate GL/Vulkan/Gallium state into NV9297 method writes.
- Relies on shared conventions in similar class headers (same pattern: method offset + bit slices + symbolic enums).

### Integration Role
This is a hardware interface contract layer: higher-level driver code should not hardcode numbers, but use these macros for:
- Correct register offsets.
- Correct bit positions.
- API-to-hardware enum mapping (notably OGL/D3D blend/topology encodings).
It enables consistent state emission across draw, pipeline, memory sync, and perf instrumentation paths.

### Risks
- Topology confusion: both draw-method topology fields and `SET_PRIMITIVE_TOPOLOGY` exist; mismatch can cause wrong primitive interpretation.
- Enum-family mixups: OGL and D3D encodings coexist in same blend fields; selecting wrong family yields silent rendering errors.
- Synchronization hazards: incorrect semaphore `OPERATION`/`PIPELINE_LOCATION`/acquire-release bits can deadlock or produce stale reads.
- Address split bugs: many resources use upper/lower register pairs; truncation or wrong ordering can corrupt GPU memory access.
- Reserved fields: writing nonzero to `RESERVED_*`/`SPARE*`/`FALCON*` without documentation is risky.

### Study Notes
- Read in functional clusters, not linearly: draw, vertex input, blending, sync/reporting, then shader/pipeline binding.
- Track repeated method schemas (`*_A/B/C/D`, indexed `(i)/(j)` methods) to understand expected programming sequence.
- Build a mapping table from GL/Gallium states to the exact NV9297 methods touched, especially for blend/topology/clip/depth paths.
- For debugging, prioritize validating method ordering around:
  - index buffer setup before draw,
  - topology override behavior,
  - semaphore/report operations around pipeline boundaries.
