### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clcd97.h` (chunk `00002/00002`)

- **Purpose**: Auto-generated hardware class header defining method offsets and bitfield enums for `NVCD97` 3D engine command programming (pushbuffer/MMIO-style state packets). This chunk is the latter half and ends at `#endif`.
- **Scope in this chunk**: Continues from blend-state constants into broad fixed-function + draw + sync + shader/pipeline control + perf instrumentation registers.

- **Important symbol groups**:
- Blending and logic: `SET_BLEND_*`, per-target blend blocks at `0x1e00+`, `SET_LOGIC_OP*`, `SET_CT_WRITE(i)`.
- Stencil/depth/raster: `SET_STENCIL_*`, `SET_BACK_STENCIL_*`, `SET_DEPTH_BIAS*`, `SET_Z_COMPRESSION`, `SET_DEPTH_BOUNDS_TEST`, line/point smoothing and stipple.
- Viewport/clip/cull: `SET_WINDOW_ORIGIN`, `SET_VIEWPORT_CLIP_CONTROL`, `SET_USER_CLIP_*`, `OGL_SET_CULL*`, `OGL_SET_FRONT_FACE`.
- Draw/indexing/topology: `BEGIN/END`, `DRAW_INLINE_INDEX*`, index buffer setup (`SET_INDEX_BUFFER_*`), indexed draw opcodes (`DRAW_INDEX_BUFFER*`), `SET_PRIMITIVE_TOPOLOGY*`.
- ZCULL/clear/compression: `SET_ZCULL*`, `INVALIDATE_ZCULL`, `STORE_ZCULL/LOAD_ZCULL`, `CLEAR_SURFACE`, `SET_COLOR_COMPRESSION(i)`.
- Shader pipeline/program binding: `SET_PIPELINE_SHADER(j)`, program address/prefetch/register count, constant buffer selector/load/bind group registers.
- Sync/reporting: `SET_REPORT_SEMAPHORE_{A..D}` with acquire/release, pipeline location, comparisons, reduction ops, and report selectors.
- Advanced features: variable pixel-rate shading tables (`0x2a00+`), shader performance counters/snapshots (`0x32f4+`), MME macro calls (`CALL_MME_*`).

- **Configuration model**: Register-style macros define:
- Method address (`#define ... 0x####`).
- Field bit ranges (`X:Y`).
- Enumerants for alternate API semantics (many `*_OGL_*` and `*_D3D_*` values on same field).

- **Dependencies**:
- Pure preprocessor definitions; no code logic here.
- Consumed by Nouveau command emitters that pack method/data words.
- Tied to hardware class versioning via `SET_CLASS_VERSION`, `CHECK_CLASS_VERSION`, `SET/CHECK_*_VERSION`.

- **Integration role**:
- Canonical low-level contract between Mesa/Nouveau state trackers and NVIDIA class `CD97` command stream.
- Enables mapping high-level GL/VK/D3D-like state to exact hardware method writes.

- **Risks / gotchas**:
- Mixing OGL vs D3D enum families on a field can silently produce invalid behavior.
- `RESERVED`/`SPARE` registers are present; writing them incorrectly is hazardous.
- Indexed macro blocks (`(base + i*stride)`) are error-prone for bounds/slot math.
- Chunk starts mid-definition, so some earlier context is outside this view.
- Newer features (VRS, perf counters) may require class/firmware support gating beyond this header.

- **Study notes**:
- Treat this as a reference map, not implementation; behavior comes from caller code.
- Best next pass is caller tracing: find `NVCD97_` usages in Nouveau emit paths to see real sequencing and required barriers.
- Pay special attention to semaphore/report programming and topology/draw packets; these usually encode ordering and correctness-critical behavior.
