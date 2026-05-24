### CHUNK Notes: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9097.h` (chunk `f11d02629fc4-00002-of-00002`)

**Purpose**
- Defines a large block of MMIO/command-method constants and bitfields for NVIDIA class `NV9097` (3D pipeline object), used to encode pushbuffer commands in Nouveau/Mesa.
- This chunk is state-heavy: indexed draw control, raster/depth/blend state, resource binding, shader pipeline descriptors, counters, and MME macro calls.

**Important symbols/configuration**
- Indexed draw path:
  - `NV9097_SET_INDEX_BUFFER_*`, `NV9097_DRAW_INDEX_BUFFER*` families.
  - Separate methods for index width (`8/16/32`), first/subsequent instance forms, and embedded topology enums.
- Primitive/raster/depth control:
  - `NV9097_SET_PRIMITIVE_TOPOLOGY`, `..._TOPOLOGY_CONTROL`, cull/front-face (`OGL_SET_*`), viewport/clip (`SET_VIEWPORT_*`, `SET_USER_CLIP_OP`), depth bounds, zcull (`SET_ZCULL*`, `INVALIDATE_ZCULL`, `ZCULL_SYNC`), depth/color compression toggles.
- Clear/write masks:
  - `NV9097_CLEAR_SURFACE`, `SET_CT_WRITE(i)`, `SET_COLOR_COMPRESSION(i)`, `SET_COLOR_CLAMP`.
- Synchronization/reporting:
  - `SET_REPORT_SEMAPHORE_A/B/C/D` includes release/acquire semantics, pipeline location, comparison mode, report selector, structure size.
- Vertex input streams:
  - Stream A/B format, location, stride/frequency, instancing flags, and stream limits (`SET_VERTEX_STREAM_*`, `SET_VERTEX_STREAM_LIMIT_*`).
- Shader pipeline/binding:
  - `SET_PIPELINE_SHADER/PROGRAM/...` for stage enable/type/program/register count/binding group.
  - Binding groups for texture sampler/header and constant buffers (`BIND_GROUP_*`).
- Surface load/store targets:
  - `SET_SU_LD_ST_TARGET_*` address/extent/layout/format/block-size, with extensive color/zeta format enums.
- Instrumentation/microcode:
  - Shader perf counters (`SET_SHADER_PERFORMANCE_COUNTER_*`), MME scratch and macro invocation (`SET_MME_SHADOW_SCRATCH`, `CALL_MME_*`).

**Dependencies**
- Consumed by Nouveau command emission code that packs fields into method words.
- Implicit dependency on shared bitfield packing conventions/helpers in the driver (this file itself is macro-only and data-less).
- Depends on GPU class compatibility: constants are specific to `NV9097`, not universally valid across classes.

**Integration role**
- Acts as the hardware contract layer between high-level Gallium/NIR pipeline state and low-level pushbuffer method emission.
- Central for translating API state (OpenGL-like and D3D-like blend/topology semantics) into exact class-method writes.

**Risks**
- High risk of silent misconfiguration from wrong enum family (many OGL and D3D-coded values coexist for similar concepts).
- Topology can be sourced from begin methods or separate state (`SET_PRIMITIVE_TOPOLOGY_CONTROL`); mismatch can produce wrong primitive assembly.
- Split-address registers (upper/lower pairs) are easy to program incorrectly.
- Reserved/FALCON/undocumented-looking registers should be treated cautiously; accidental writes may cause undefined behavior.
- Counter/report selectors include near-duplicate semantic names; verify exact selector IDs when wiring query logic.

**Study notes**
- Treat methods as grouped by offset ranges (draw, raster, binding, perf) to reduce cognitive load when tracing command streams.
- When debugging render issues, first verify: index size/topology pair, cull/front-face state, clip control, and render target write masks.
- For query/sync bugs, focus on `SET_REPORT_SEMAPHORE_D` fields (operation + pipeline location + report selector), as most ordering/visibility semantics are encoded there.
