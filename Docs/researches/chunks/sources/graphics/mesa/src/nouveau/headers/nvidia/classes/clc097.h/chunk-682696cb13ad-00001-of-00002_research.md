## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc097.h` (CHUNK 1/2)

### Purpose
Auto-generated hardware class header for NVIDIA Pascal 3D engine class `PASCAL_A` (`0xC097`).  
It defines MMIO/pushbuffer method offsets, bitfields, and enum values used by Nouveau/Mesa to program GPU state.

### Important symbols/configuration in this chunk
- Class identity and object setup:
  - `PASCAL_A`, `NVC097_SET_OBJECT`, `CLASS_ID`, `ENGINE_ID`.
- Command/control and synchronization:
  - `NVC097_NOTIFY*`, `WAIT_FOR_IDLE`, `PM_TRIGGER*`, semaphore methods, sync points, cache invalidation methods.
- Copy/launch path:
  - `NVC097_LAUNCH_DMA` plus reduction/flush/interrupt options.
- Render target / depth-stencil state:
  - `SET_COLOR_TARGET_*`, `SET_ZT_*`, format enums, block-linear/pitch layout fields, compression/clear controls.
- Rasterization and geometry pipeline:
  - viewport/scissor/clip methods, tessellation params, polygon/fill/cull/shade modes, conservative raster, line settings.
- Blending/stencil/depth/alpha test:
  - extensive `SET_BLEND_*`, `SET_STENCIL_*`, `SET_DEPTH_*`, `SET_ALPHA_*` enums (both OGL-style and D3D-style encodings).
- Vertex input and draw dispatch:
  - `SET_VERTEX_ATTRIBUTE_A/B(i)` format/type fields, `DRAW_VERTEX_ARRAY*`, inline index draw methods.
- ZCULL/compression/perf knobs:
  - many `SET_ZCULL_*`, decompress/store/load controls, cache policy knobs, watermarks.

### Dependencies
- Direct include: `nvtypes.h`.
- Indirect dependency: command submission/state emission code that consumes these macros to build GPU pushbuffer packets.

### Integration role
This file is a low-level contract layer between Nouveau driver code and Pascal hardware method encoding.  
Higher-level Gallium/Nouveau state emitters reference these constants instead of hardcoding offsets/bit masks.

### Risks / gotchas
- Auto-generated (`DO NOT EDIT`): local manual changes are fragile and likely overwritten.
- Bitfield misuse risk is high (wrong mask/shift silently programs wrong hardware state).
- API dual-encoding (OGL + D3D enum values) can cause semantic mismatch if wrong constant family is used.
- Indexed methods (`(i)`, `(j)`) require strict bounds/order discipline in emitters.
- This is a partial chunk; it ends mid-definition at `NVC097_SET_USER_CLIP_ENABLE_PLANE3_TRUE`, so complete context requires chunk 2.

### Study notes
- Read macros as: `METHOD offset` + `FIELD bitrange` + `FIELD_ENUM value`.
- Group by offset ranges to understand pipeline stages (front-end setup, RT/ZS config, draw/dispatch, post-processing).
- For debugging, trace emitted pushbuffer words back to `NVC097_*` method offsets and enum constants first.
