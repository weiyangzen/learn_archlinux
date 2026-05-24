# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clce97.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clce97.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clce97.h/chunk-add00939b872-00001-of-00002_research.md` |
| 2 | 262144-474577 | `Docs/researches/chunks/sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clce97.h/chunk-add00939b872-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-add00939b872-00001-of-00002`

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clce97.h` (CHUNK `00001/00002`)

### Purpose
- Auto-generated NVIDIA class header for `BLACKWELL_B` (`0xCE97`) in Nouveau/Mesa.
- Defines method offsets and bitfield enums used to program the GPU front-end/3D class via pushbuffer commands.
- Not implementation logic itself; it is a hardware interface contract (register/method map).

### Important symbols and configuration
- Class/object setup and control:
- `BLACKWELL_B`, `NVCE97_SET_OBJECT`, `NVCE97_NO_OPERATION`, `NVCE97_WAIT_FOR_IDLE`, `NVCE97_SEND_GO_IDLE`.
- Sync/reporting primitives:
- `NVCE97_SET_NOTIFY_*`, `NVCE97_REPORT_SEMAPHORE_*`, `NVCE97_PEER_SEMAPHORE_*`, `NVCE97_INCREMENT_SYNC_POINT`.
- DMA/data movement:
- `NVCE97_LINE_*`, `NVCE97_OFFSET_OUT*`, `NVCE97_PITCH_OUT`, `NVCE97_LAUNCH_DMA`, `NVCE97_LOAD_INLINE_DATA`.
- Draw/primitive control:
- `NVCE97_SET_DRAW_CONTROL_A/B`, draw begin/end methods, restart settings, topology enums.
- Raster/viewport/scissor/clip state:
- `NVCE97_SET_VIEWPORT_*`, `NVCE97_SET_SCISSOR_*`, `NVCE97_SET_WINDOW_CLIP_*`, `NVCE97_SET_CONSERVATIVE_RASTER*`.
- Render target / depth-stencil surface state:
- `NVCE97_SET_COLOR_TARGET_*`, `NVCE97_SET_ZT_*`, `NVCE97_SET_ST_*`, format/block-size/layout enums.
- Shader/cache and performance controls:
- `NVCE97_INVALIDATE_SHADER_CACHES*`, texture/sampler cache invalidates, multiple `SET_L2_CACHE_CONTROL_*`.
- Modern pipeline features visible in this chunk:
- Mesh-related controls (`NVCE97_SET_MESH_CONTROL`, `NVCE97_SET_MESH_SHADER_*`, `NVCE97_SET_MESH_INIT_SHADER`).
- Variable rate shading surfaces and table selection (`NVCE97_SET_SHADING_RATE_INDEX_SURFACE_*`, VPRS methods).
- Blend/depth/alpha/cull state methods with both OGL- and D3D-style enum values.

### Dependencies
- Direct include: `nvtypes.h`.
- Implicit dependency on Nouveau’s method-packing/emission code that interprets this header’s field conventions (e.g., `31:0` style field descriptors).

### Integration role
- Central constant source used by low-level Nouveau command submission for Blackwell-B graphics class.
- Bridges API state translation (Gallium/Vulkan/OpenGL paths) to exact hardware method IDs and field values.
- Likely consumed alongside sibling class headers for other GPU generations/classes to keep per-arch method maps isolated.

### Risks and gotchas
- File is marked auto-generated: manual edits are fragile and likely overwritten.
- Bitfield syntax (`hi:lo`) is nonstandard C expression style and assumes existing helper macros/tooling patterns.
- Large enum surface area increases risk of wrong enum selection (especially OGL vs D3D variants for similar states).
- Many `RESERVED`/`SPARE_NOOP` methods: accidental use may trigger undefined behavior.
- Cache/flush/semaphore controls are order-sensitive; misuse can cause subtle sync and visibility bugs.
- Chunk is partial (`00001/00002`) and ends mid-definition (`NVCE97_SET_BLEND_COLOR_DEST...`), so full blend-state map is incomplete in this view.

### Study notes
- Read this header as grouped state domains rather than linearly; method blocks are clustered by functional area.
- Cross-reference method names with command emission sites in Nouveau (`PUSH_DATA`/method write paths) to understand real usage patterns.
- For debugging state programming issues, focus first on:
- draw control/topology,
- color+ZT surface definitions,
- cache invalidation and semaphore sequencing,
- per-stage feature toggles (mesh/VRS/conservative raster).

### Chunk 2: `chunk-add00939b872-00002-of-00002`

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
