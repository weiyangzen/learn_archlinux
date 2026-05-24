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
