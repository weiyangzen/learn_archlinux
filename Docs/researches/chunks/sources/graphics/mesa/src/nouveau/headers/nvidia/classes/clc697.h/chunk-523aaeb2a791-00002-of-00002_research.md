## Chunk Notes: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc697.h` (partial, bytes 262144-460376)

### Purpose
This chunk is a register/method definition block for NVIDIA class `NVC697` (Ampere-era 3D engine interface). It provides numeric method offsets, bitfields, and enum values used to build GPU command streams.

### Important Symbols / Configuration
- Raster/OM state:
  - Blend controls (`NVC697_SET_BLEND*`, `NVC697_SET_BLEND_PER_TARGET_*`)
  - Stencil/depth controls (`NVC697_SET_STENCIL_*`, `NVC697_SET_BACK_STENCIL_*`, `NVC697_SET_DEPTH_BIAS*`, `NVC697_SET_DEPTH_BOUNDS_TEST`)
  - Logic ops, sRGB, color/depth compression (`NVC697_SET_LOGIC_OP*`, `NVC697_SET_SRGB_WRITE`, `NVC697_SET_COLOR_COMPRESSION`, `NVC697_SET_Z_COMPRESSION`)
- Draw/primitive flow:
  - Begin/end and topology (`NVC697_BEGIN`, `NVC697_END`, `NVC697_SET_PRIMITIVE_TOPOLOGY*`)
  - Inline/indexed draws (`NVC697_DRAW_INLINE_INDEX*`, `NVC697_DRAW_INDEX_BUFFER*`)
  - Primitive restart and IDs (`NVC697_SET_DA_PRIMITIVE_RESTART*`, `NVC697_ADD_TO_PRIMITIVE_ID`, `NVC697_LOAD_PRIMITIVE_ID`)
- Vertex/input setup:
  - Vertex stream A/B formats, locations, frequency (`NVC697_SET_VERTEX_STREAM_*`)
  - Instancing toggles (`NVC697_SET_VERTEX_STREAM_INSTANCE_A/B`)
  - Global base offsets/indices (`NVC697_SET_GLOBAL_BASE_VERTEX_INDEX`, `NVC697_SET_VERTEX_GLOBAL_BASE_OFFSET_*`)
- Shader/pipeline setup:
  - Pipeline shader slots + program addresses (`NVC697_SET_PIPELINE_SHADER`, `...PROGRAM_ADDRESS_*`, register count/binding)
  - Shader behavior flags (`NVC697_SET_SHADER_CONTROL`, `NVC697_SET_SHADER_BASED_CULL`)
  - Constant buffer selector/load/bind group (`NVC697_SET_CONSTANT_BUFFER_SELECTOR_*`, `NVC697_LOAD_CONSTANT_BUFFER*`, `NVC697_BIND_GROUP_CONSTANT_BUFFER`)
- Sync/reporting:
  - Semaphore/report method family (`NVC697_SET_REPORT_SEMAPHORE_*`) with acquire/release/trap/report/reduction modes
  - Cache invalidation methods and ZCULL sync (`NVC697_INVALIDATE_*`, `NVC697_ZCULL_SYNC`)
- Advanced features:
  - Variable rate shading tables (`NVC697_SET_VARIABLE_PIXEL_RATE_SHADING_*`)
  - Shader performance counters/snapshots (`NVC697_SET_SHADER_PERFORMANCE_*`, start/stop/enable/disable)
  - Macro engine calls (`NVC697_CALL_MME_MACRO`, `NVC697_CALL_MME_DATA`)

### Dependencies
- Depends on command submission code that packs method words for class `NVC697`.
- Enum naming shows dual API mapping (OGL-style and D3D-style values), so upper layers must choose consistent encoding.
- No executable logic here; this header is consumed by driver code generating pushbuffers.

### Integration Role
This file is the hardware contract layer: higher-level Mesa/nouveau state trackers translate API state into these constants, then emit them in proper ordering to the GPU command stream.

### Risks
- OGL vs D3D enum mix-ups can produce silent rendering errors.
- Bitfield misuse (wrong masks/shifts or writing reserved fields) can cause undefined GPU behavior.
- Ordering-sensitive methods (begin/end, cache invalidations, semaphore acquire/release, zcull operations) are easy to misuse.
- Complex packed tables (per-target blend, VRS index maps, perf counter control) are high-risk for off-by-one/indexing bugs.

### Study Notes
- Best read by address-region clusters:
  - `0x13xx-0x1axx`: fixed-function state + draw control
  - `0x1bxx`: semaphore/reporting
  - `0x1cxx-0x1exx`: vertex streams and MRT blend-per-target
  - `0x2000+`: pipeline shader descriptors
  - `0x2a00+`: variable pixel rate shading
  - `0x33xx+`: shader performance counters
- Repeated patterns (`(base + i*stride)`, `(base + j*stride)`) indicate arrayed hardware slots; verify index bounds in caller code.
