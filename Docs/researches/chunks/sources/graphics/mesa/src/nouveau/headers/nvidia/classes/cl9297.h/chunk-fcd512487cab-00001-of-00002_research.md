## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl9297.h` (chunk 1/2)

**Purpose**
- Auto-generated hardware class header defining method addresses, bitfields, and enum values for NVIDIA `FERMI_C` 3D engine class (`0x9297`).
- Acts as a register/method map used by command stream builders; no executable logic, only constants.

**Important symbols / configuration surfaces**
- Class/object setup and sync: `NV9297_SET_OBJECT`, `NV9297_SET_NOTIFY_*`, `NV9297_WAIT_FOR_IDLE`, `NV9297_NO_OPERATION`.
- Microcode/control path: `NV9297_LOAD_MME_*`, `NV9297_SET_MME_SHADOW_RAM_CONTROL`.
- Render gating/conditional execution: `NV9297_SET_GLOBAL_RENDER_ENABLE_*`, `NV9297_SET_RENDER_ENABLE_*`.
- Cache/flush/invalidate controls: `NV9297_INVALIDATE_SHADER_CACHES`, `NV9297_INVALIDATE_TEXTURE_*`, `NV9297_INVALIDATE_SAMPLER_*`, `NV9297_FLUSH_PENDING_WRITES`.
- Vertex/input setup: `NV9297_SET_VERTEX_ATTRIBUTE_A/B(i)`, `NV9297_SET_VAB_*`, `NV9297_SET_VERTEX_ARRAY_START`, `NV9297_DRAW_VERTEX_ARRAY`.
- Stream-out / transform feedback: `NV9297_SET_STREAM_OUT_BUFFER_*`, `NV9297_SET_STREAM_OUTPUT`, `NV9297_DRAW_AUTO`.
- Render target and Z/stencil state: `NV9297_SET_COLOR_TARGET_*`, `NV9297_SET_ZT_*`, `NV9297_SET_DEPTH_*`, `NV9297_SET_STENCIL_*`, `NV9297_SET_BLEND_*`.
- Raster/viewport/scissor: `NV9297_SET_VIEWPORT_*`, `NV9297_SET_SCISSOR_*`, `NV9297_SET_WINDOW_CLIP_*`.
- Draw topology and primitive flow: `NV9297_BEGIN`, `NV9297_END`, `NV9297_DRAW_INLINE_INDEX*`, primitive restart controls.
- ZCULL/perf/reporting counters: many `NV9297_SET_ZCULL_*`, `NV9297_SET_STATISTICS_COUNTER`, `NV9297_CLEAR_REPORT_VALUE`.

**Dependencies**
- Direct include dependency: `nvtypes.h`.
- Implicit dependency: pushbuffer/method-packet encoding code elsewhere in Nouveau/Mesa that consumes these macros.

**Integration role**
- Canonical ABI contract between Nouveau userspace command emission and NVIDIA class `0x9297` firmware/hardware interface.
- Used to program full 3D pipeline state (vertex fetch through ROP/blend/depth/stencil) and issue draw calls.

**Risks / gotchas**
- `AUTO GENERATED FILE -- DO NOT EDIT`: local edits are fragile and likely overwritten by generator output.
- Mixed API token namespaces (OpenGL-like and D3D-like enums in same methods) can cause invalid state if wrong value family is used.
- Heavy bitfield use (`31:0`, etc.) has no type safety; packing errors are easy and often silent.
- Many reserved/placeholder symbols (`RESERVED_*`, `SPARE_NOOP*`, `X_X_X_*`) indicate undefined or internal behavior; avoid relying on them.
- This chunk is partial (ends mid-definition), so full class surface and any trailing comments/definitions are not yet visible.

**Study notes**
- For auditing command emission, group methods by subsystem (sync/cache, IA/VS, raster, RT/Z, draw) rather than scanning linearly.
- Cross-check method writes against callsites that use `FERMI_C` class ID to confirm state ordering and required barriers.
- Continue with chunk 2/2 to capture missing tail definitions and confirm no additional draw/state methods alter interpretation.
