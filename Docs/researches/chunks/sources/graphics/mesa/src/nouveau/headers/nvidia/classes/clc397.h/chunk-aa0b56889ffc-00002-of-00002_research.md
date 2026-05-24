## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc397.h` (chunk `...00002-of-00002`)

### Purpose
Defines MMIO method IDs and bitfields for NVIDIA `NVC397` (Volta-class 3D engine object) command submission. This chunk is the back half of the class map: raster/depth/blend state, draw commands, shader/program binding, sync/reporting, perf counters, and MME macro calls.

### Important symbols / configuration groups
- **Raster/depth/stencil/AA state**
  - `NVC397_SET_ANTI_ALIAS*`, `NVC397_SET_POINT_*`, `NVC397_SET_LINE_*`, `NVC397_SET_POLYGON_STIPPLE*`
  - `NVC397_SET_BACK_STENCIL_*`, `NVC397_SET_DEPTH_BIAS*`, `NVC397_SET_DEPTH_BOUNDS_TEST`
  - `NVC397_SET_ZCULL*`, `NVC397_INVALIDATE_ZCULL`, `NVC397_ZCULL_SYNC`
- **Viewport/clip/cull**
  - `NVC397_SET_VIEWPORT_CLIP_CONTROL`, `NVC397_SET_VIEWPORT_PIXEL`, `NVC397_SET_WINDOW_CLIP_*`
  - `NVC397_SET_USER_CLIP_ENABLE`, `NVC397_SET_USER_CLIP_OP`
  - `NVC397_OGL_SET_CULL*`, `NVC397_OGL_SET_FRONT_FACE`
- **Draw submission**
  - Legacy-style `BEGIN/END`: `NVC397_BEGIN`, `NVC397_END`
  - Indexed draw path: `NVC397_SET_INDEX_BUFFER_[A-F]`, `NVC397_DRAW_INDEX_BUFFER*`
  - Primitive topology control: `NVC397_SET_PRIMITIVE_TOPOLOGY*`
- **Vertex input / instancing**
  - Streams A/B descriptors: `NVC397_SET_VERTEX_STREAM_[AB]_*`, limits via `NVC397_SET_VERTEX_STREAM_LIMIT_*`
  - Instancing flags/frequency: `NVC397_SET_VERTEX_STREAM_INSTANCE_*`, `*_FREQUENCY`
- **Shader/pipeline + constants**
  - Per-stage binding: `NVC397_SET_PIPELINE_SHADER(j)` + program address/register count
  - Constants: `NVC397_SET_CONSTANT_BUFFER_SELECTOR_*`, `NVC397_LOAD_CONSTANT_BUFFER*`, bind groups
- **Blend/RT state**
  - Per-target blend equations/factors: `NVC397_SET_BLEND_PER_TARGET_*`
  - Color/depth clears and write masks: `NVC397_CLEAR_SURFACE`, `NVC397_SET_CT_WRITE(i)`, `NVC397_SET_COLOR_COMPRESSION(i)`
- **Sync/report/perf**
  - Semaphore/report op: `NVC397_SET_REPORT_SEMAPHORE_[A-D]` (release/acquire/report/reduction controls)
  - Perf counters: `NVC397_SET_SHADER_PERFORMANCE_COUNTER_*`, start/stop/filters
  - MME/Falcon hooks: `NVC397_CALL_MME_*`, `NVC397_SET_FALCONxx`

### Dependencies
- Header-only macro definitions; consumed by Nouveau command stream emitters (pushbuf builders) that write method/value pairs.
- Relies on surrounding Nouveau helper macros/utilities for bit packing and address split (`UPPER`/`LOWER`) handling.
- API duality is explicit in enums (`*_OGL_*` and `*_D3D_*`) and must match frontend translation layers.

### Integration role
Acts as the authoritative method/bitfield contract between Mesa Nouveau state tracking and GPU hardware command parser for this class. Any draw/state path touching Volta 3D methods maps through these constants.

### Risks
- **Enum mix-up risk:** OGL vs D3D symbolic values share semantic names but differ numerically.
- **Ordering/state coupling:** draw methods depend on prior topology/index/stream/shader state; wrong order can cause silent rendering faults.
- **Address split mistakes:** many resources use upper/lower address pairs; packing errors are catastrophic.
- **Reserved fields/methods:** `RESERVED_*`, `SPARE*`, `FALCON*` are easy to misuse without hardware docs.
- **Sync hazards:** semaphore/report settings (pipeline location, acquire/release mode, reduction format) can deadlock or return stale counters if incorrect.

### Study notes
- Read by **address blocks** (`0x15xx` raster/depth, `0x17xx` indexed draws, `0x1cxx/1dxx` vertex streams, `0x2000+` shader pipeline, `0x33xx` perf).
- Track repeated pattern families (`*_A/B/C...`, `*_BEGIN_END_INSTANCE_*`) to avoid per-symbol memorization.
- For reverse-engineering behavior, pair this file with actual Nouveau emit sites to see legal method sequences and default values.
