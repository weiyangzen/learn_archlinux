## Chunk `chunk-c03716ca8bda-00002-of-00002` (`clc997.h`, partial)

### Purpose
This chunk is a large register/method definition block for NVIDIA class `NVC997` (3D engine command interface). It maps method offsets and bitfields to symbolic names so Nouveau/Mesa can emit correct pushbuffer commands without hardcoding raw numbers.

### Important symbols / configuration surfaces
- **Blend/ROP/logic state**
  - Global and per-target blend ops/coefs: `NVC997_SET_BLEND_*`, `NVC997_SET_BLEND_PER_TARGET_*`.
  - Logic ops and color write masks: `NVC997_SET_LOGIC_OP*`, `NVC997_SET_CT_WRITE(i)`.
- **Depth/stencil/ZCULL**
  - Front/back stencil ops/functions: `NVC997_SET_STENCIL_*`, `NVC997_SET_BACK_STENCIL_*`.
  - Z-cull/compression/bounds: `NVC997_SET_ZCULL*`, `NVC997_INVALIDATE_ZCULL`, `NVC997_ZCULL_SYNC`, `NVC997_SET_Z_COMPRESSION`.
- **Rasterization/AA/viewport/clip**
  - AA and alpha-to-coverage: `NVC997_SET_ANTI_ALIAS*`, `NVC997_SET_ALPHA_TO_COVERAGE_OVERRIDE`.
  - Viewport clip policy: `NVC997_SET_VIEWPORT_CLIP_CONTROL`.
  - Point/line/polygon behavior: `NVC997_SET_POINT_*`, `NVC997_SET_LINE_*`, `NVC997_SET_POLYGON_STIPPLE*`.
- **Draw dispatch**
  - Begin/end and topology: `NVC997_BEGIN`, `NVC997_END`, `NVC997_SET_PRIMITIVE_TOPOLOGY`.
  - Indexed draws and index buffer setup: `NVC997_SET_INDEX_BUFFER_*`, `NVC997_DRAW_INDEX_BUFFER*`.
- **Shader/pipeline/resource binding**
  - Pipeline shader slots/program addresses: `NVC997_SET_PIPELINE_SHADER(j)`, `...PROGRAM_ADDRESS_A/B`.
  - Constant buffers/group binding: `NVC997_SET_CONSTANT_BUFFER_SELECTOR_*`, `NVC997_BIND_GROUP_CONSTANT_BUFFER`.
  - Vertex stream formats/locations/frequency: `NVC997_SET_VERTEX_STREAM_[AB]_*`.
- **Sync/reporting/perf**
  - Semaphore/report methods: `NVC997_SET_REPORT_SEMAPHORE_*` (acquire/release/report/trap/reduction fields).
  - Shader perf counters/snapshots: `NVC997_SET_SHADER_PERFORMANCE_COUNTER_*`, `START/STOP_*`.
- **Modern features**
  - Variable pixel rate shading tables: `NVC997_SET_VARIABLE_PIXEL_RATE_SHADING_*`.

### Dependencies
- Depends on GPU firmware/hardware contract for class `0xC997` encoding.
- Consumed by Nouveau command submission code that builds method/data streams.
- Shares semantic mapping with GL/D3D frontends (`_OGL_*` and `_D3D_*` enum variants).

### Integration role
This header is the low-level ABI layer between high-level pipeline state tracking and actual GPU method writes. Any state object (blend, depth/stencil, raster, shader binding, draw call encoding, query/reporting) ultimately resolves to constants from this file.

### Risks
- **Bitfield misuse risk:** Many fields overlap within the same method word; wrong packing silently corrupts state.
- **API semantic mismatch:** OGL vs D3D enum values differ; selecting wrong family can produce invalid behavior.
- **Version coupling:** Methods like `SET/CHECK_*_VERSION` imply class/SPH/AAM compatibility constraints.
- **Ordering hazards:** Cache invalidates, semaphore ops, and ZCULL sync methods are sensitive to command ordering.

### Study notes
- Treat this as generated/spec data, not logic.
- Group learning by subsystem (blend, stencil, draw, shader bind, sync) rather than reading linearly.
- When tracing a rendering bug, map runtime state changes to these method IDs and verify bitfield packing + enum family choice.
