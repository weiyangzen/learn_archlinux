## CHUNK Notes: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clce97.h` (bytes `262144-474577`, chunk `00002/00002`)

### Purpose
Defines a large late-section register/method map for NVIDIA `NVCE97` graphics class (Blackwell-era header naming), used by Nouveau/Mesa to encode GPU command stream state and draw commands.

### Important symbols/configuration (this chunk)
- **Blend/stencil/depth/raster state**
  - `NVCE97_SET_BLEND_*`, `NVCE97_SET_BLEND_PER_TARGET_*`
  - `NVCE97_SET_STENCIL_*`, `NVCE97_SET_BACK_STENCIL_*`, `NVCE97_SET_DEPTH_BIAS*`
  - `NVCE97_SET_ANTI_ALIAS*`, `NVCE97_SET_SRGB_WRITE`, `NVCE97_SET_LOGIC_OP*`, `NVCE97_SET_CT_WRITE(i)`
- **Draw/topology/indexing**
  - `NVCE97_BEGIN`, `NVCE97_END`, `NVCE97_SET_PRIMITIVE_TOPOLOGY*`
  - `NVCE97_SET_INDEX_BUFFER_*`, `NVCE97_DRAW_INDEX_BUFFER*`, inline index methods
  - Instancing/ID control: `NVCE97_SET_GLOBAL_BASE_INSTANCE_INDEX`, `NVCE97_SET_VERTEX_STREAM_INSTANCE_*`, primitive restart methods
- **Shader/pipeline binding**
  - `NVCE97_SET_PIPELINE_SHADER(j)` block (type/enable/register count/binding/program address/prefetch)
  - Constant buffer selection/load: `NVCE97_SET_CONSTANT_BUFFER_SELECTOR_*`, `NVCE97_LOAD_CONSTANT_BUFFER*`
  - Bind groups: `NVCE97_BIND_GROUP_CONSTANT_BUFFER(j)`
- **Cache/control/synchronization**
  - Texture/sampler invalidations (`*_NO_WFI`, `*_BY_TAG`)
  - `NVCE97_SET_REPORT_SEMAPHORE_*` (release/acquire/report/trap/reduction options)
  - `NVCE97_PIPE_NOP`, `NVCE97_ZCULL_SYNC`, `NVCE97_INVALIDATE_ZCULL`
- **ZCULL/clip/viewport**
  - `NVCE97_SET_ZCULL*`, region format/offset/layer/active region
  - `NVCE97_SET_VIEWPORT_CLIP_CONTROL`, user clip enable/op, window clip controls
- **Performance/profiling**
  - Shader performance snapshot/counter control/start/stop block (`0x32f4+`)
- **Modern features**
  - Variable pixel rate shading tables: `NVCE97_SET_VARIABLE_PIXEL_RATE_SHADING_*`
- **Opaque/reserved areas**
  - `NVCE97_SET_FALCON00..31`, multiple `RESERVED_*` fields

### Dependencies
- Consumed by Nouveau command emission code (pushbuffer builders) and state trackers translating GL/Vulkan/D3D-like semantics.
- Depends on shared bitfield packing conventions (`FIELD 31:0`, indexed macros `(base + i*stride)`), and strict method ordering rules in command submission paths.

### Integration role
This chunk is the low-level contract between high-level pipeline state and hardware methods: raster/depth/blend setup, shader program binding, indexed draw launch, cache flush/invalidate, and GPU-side reporting/synchronization.

### Risks
- **Enum-domain mismatch:** many fields expose both OGL and D3D encodings; wrong domain value can silently misconfigure state.
- **Bitfield packing hazards:** dense multi-bit controls (notably report semaphore and viewport clip control) are easy to mispack.
- **Ordering/sync sensitivity:** invalidates (`NO_WFI` vs normal), semaphore acquire/release location, and begin/end/topology sequencing are correctness-critical.
- **Reserved/opaque registers:** `FALCON*` and reserved fields should not be touched without chipset-specific validation.
- **Feature gating ambiguity:** advanced blocks (VRS, perf counters) may require capability checks elsewhere; this header alone does not encode those guards.

### Study notes
- Build a per-block map by offset ranges (`0x13xx`, `0x15xx`, `0x17xx`, `0x1e00+`, `0x2000+`, `0x2a00+`, `0x33xx+`) to speed reverse lookup from traces.
- Cross-reference each macro family with actual emit sites in Nouveau to learn required ordering and default values.
- Pay special attention to repeated pattern families (global blend vs per-target blend) and indexed stride formulas to avoid off-by-stride bugs.
