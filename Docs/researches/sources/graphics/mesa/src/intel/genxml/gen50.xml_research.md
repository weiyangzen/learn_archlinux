# Research: sources/graphics/mesa/src/intel/genxml/gen50.xml

Source group: `group-021531-9ef3bf81f993`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/genxml/gen45.xml` (CTG, gen4.5)

- **Purpose**: GenXML hardware packet/state schema for Intel Gen4.5 render pipeline; defines command encodings and state structs used to generate pack/unpack helpers.
- **Key symbols**: `CLIP_STATE`, `GS_STATE`, `SF_STATE`, `WM_STATE`, `RENDER_SURFACE_STATE`, `SAMPLER_STATE`; render commands like `3DPRIMITIVE`, `3DSTATE_DEPTH_BUFFER`, `PIPE_CONTROL`, `PIPELINE_SELECT`, `URB_FENCE`.
- **Configuration patterns**: Heavy fixed-function stage state (VS/GS/CLIP/SF/WM-era layout), explicit URB read offsets/lengths, scratch-space pointers, sampler/filter enums, tiled surface controls.
- **Dependencies**: `<import name="gen40.xml" />`; relies on shared enum/type names such as `Texture Coordinate Mode`, `3D_Prim_Topo_Type`, compare/filter enums defined upstream.
- **Integration role**: Baseline CTG generation spec consumed by Mesa Intel genxml tooling; also serves as parent definition for later gen files (notably gen5).
- **Risks/footguns**: Bitfield aliasing and close-packed flags (example: two names on `dword 4 bit 10` in `CLIP_STATE`), address fields with implicit alignment (`bits 31:5`, `31:10`), and stage enable/statistics bits that are easy to mismatch with actual pipeline state.
- **Study notes**: Treat this as the “legacy template” for pre-SNB state programming; useful anchor for diffing how gen5/gen6 split and modernize stage programming.

## `sources/graphics/mesa/src/intel/genxml/gen50.xml` (ILK, gen5)

- **Purpose**: Gen5 incremental schema over gen4.5, adding/overriding structures and commands for Ironlake-era render/MI/blitter capabilities.
- **Key symbols**: Updated `CLIP_STATE`/`GS_STATE`/`SF_STATE`/`WM_STATE`, new `VS_STATE`, `VERTEX_BUFFER_STATE`, `SAMPLER_BORDER_COLOR_STATE`, `MEMORY_OBJECT_CONTROL_STATE`; commands like `3DSTATE_CLEAR_PARAMS`, `3DSTATE_HIER_DEPTH_BUFFER`, `3DSTATE_STENCIL_BUFFER`, `STATE_BASE_ADDRESS`, `MI_STORE_*`, `XY_*_BLT`.
- **Important deltas vs gen4.5**: Kernel pointers frequently switch to `type="offset"`; `WM_STATE` expands to multiple kernel start pointers (`0..3`); `PIPELINE_SELECT` adds `GPGPU`; depth path gets explicit HiZ/stencil toggles.
- **Dependencies**: `<import name="gen45.xml" />`; inherits most legacy enums/instructions and patches selected structures/opcodes.
- **Integration role**: Transitional generation spec bridging older fixed-function encodings to the richer command model used heavily in gen6+.
- **Risks/footguns**: Mixed `address` vs `offset` semantics across fields, engine-specific command routing (`render` vs `blitter`), and behavior-critical clear/resolve bits in depth/WM state that can silently break rendering.
- **Study notes**: Focus on pointer-type and length/opcode changes when porting packers across gen4.5→gen5; many names remain similar while binary meaning shifts.

## `sources/graphics/mesa/src/intel/genxml/gen60.xml` (SNB, gen6)

- **Purpose**: Large Sandy Bridge schema covering render, media/video, MI command streams, and diagnostic registers; effectively a major architectural refresh.
- **Key symbols**: Import with explicit `<exclude>` list replacing older stage blocks; new 3D state model (`3DSTATE_VS/GS/SF/WM`, `3DSTATE_URB`, binding/sampler/viewport pointer packets), expanded `PIPE_CONTROL`/`STATE_BASE_ADDRESS`, rich media/video command families (`MEDIA_*`, `MFX_*`, `MFD_*`, `MFC_*`), and ring/fault/status registers (`RCS_*`, `VCS_*`, `BCS_*`, `INSTDONE_*`).
- **Configuration model**: Moves from monolithic fixed-function structs to granular `3DSTATE_*` packets; introduces explicit MOCS/cacheability in many places; dynamic/variable payloads via `<group count="0">` and long codec-specific command blocks.
- **Dependencies**: `<import name="gen50.xml">` with many exclusions; still relies on shared enum domains while redefining stage/control packets for gen6 behavior.
- **Integration role**: Canonical command/register source for SNB-era Mesa codegen, command submission, tracing, and decode tooling across render/blitter/video engines.
- **Risks/footguns**: Very high complexity and cross-engine opcode space; length/default mismatches on variable packets can corrupt batch parsing; many cacheability/address fields require strict correctness; typo-like field names exist and may propagate into generated APIs.
- **Study notes**: Best read in layers: (1) import/exclude diff from gen50, (2) render `3DSTATE_*` core path, (3) synchronization (`PIPE_CONTROL`/MI), then (4) media/video command families and ring/fault registers.

