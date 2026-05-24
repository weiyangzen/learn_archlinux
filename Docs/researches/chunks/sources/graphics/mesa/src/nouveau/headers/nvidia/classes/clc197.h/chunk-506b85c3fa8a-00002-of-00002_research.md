### CHUNK: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc197.h` (bytes 262144–412796)

**Purpose**
- This chunk is a generated-style register/method map for NVIDIA class `NVC197` (Pascal 3D engine path in Nouveau), defining method offsets plus bitfield encodings used to build pushbuffer commands.
- It is declarative only (`#define` constants), ending with `#endif /* _cl_pascal_b_h_ */`.

**Important symbols / configuration blocks**
- **Draw setup and indexing**
  - `NVC197_BEGIN`/`NVC197_END`, `NVC197_SET_PRIMITIVE_TOPOLOGY`, legacy + modern topology enums.
  - Indexed draw path: `SET_INDEX_BUFFER_{A..F}`, `DRAW_INDEX_BUFFER*` (8/16/32-bit, first/subsequent instance variants).
  - Inline index path: `DRAW_INLINE_INDEX`, `DRAW_INLINE_INDEX2X16`.
- **Vertex/instance input**
  - Base offsets and instance IDs: `SET_GLOBAL_BASE_VERTEX_INDEX`, `SET_GLOBAL_BASE_INSTANCE_INDEX`, `SET_VERTEX_GLOBAL_BASE_OFFSET_*`.
  - Vertex streams: `SET_VERTEX_STREAM_{A,B}_FORMAT/LOCATION/FREQUENCY`, limits, instancing toggles.
- **Raster/depth/stencil/clip**
  - Z-cull/z-compression: `SET_ZCULL*`, `LOAD_ZCULL`, `STORE_ZCULL`, `INVALIDATE_ZCULL`, `ZCULL_SYNC`.
  - Depth/stencil state: back-face stencil ops/func, depth bias + clamp, depth bounds.
  - Viewport/clip control: `SET_VIEWPORT_CLIP_CONTROL`, user clip enable/op, window clip mode.
- **MSAA and point/line/polygon behavior**
  - `SET_ANTI_ALIAS*`, alpha-to-coverage controls, line smooth/stipple tables, point sprite selection, polygon stipple pattern table.
- **Color/blend/output**
  - MRT/per-target blend matrices at `0x1e00+`: separate alpha enable, color/alpha ops and src/dst coeffs (OGL and D3D encodings).
  - Write masks and compression: `SET_CT_WRITE(i)`, `SET_COLOR_COMPRESSION(i)`, logic op, color clamp.
  - Clear path: `CLEAR_SURFACE`, `CLEAR_CLIP_ID_SURFACE`.
- **Shader/pipeline/program binding**
  - Pipeline shader slots: `SET_PIPELINE_SHADER(j)` + program offset/register count/binding group.
  - Constant buffer select/load and bind-group constant buffer validity.
  - Shader control/exception behavior and class/SPH/AAM version check methods.
- **Sync/reporting/perf**
  - Rich semaphore/report op at `SET_REPORT_SEMAPHORE_{A..D}` with acquire/release, pipeline location, report type, reduction ops.
  - Query/report resets: `CLEAR_REPORT_VALUE`.
  - Shader performance counters (`0x333c+`) and start/stop control.
- **MME/Falcon hooks**
  - `SET_FALCON00..31`, `SET_MME_SHADOW_SCRATCH(i)`, `CALL_MME_MACRO/DATA`.

**Dependencies**
- Compile-time: C preprocessor only.
- Runtime semantic dependencies:
  - Nouveau pushbuffer emission code that writes these method IDs/field values.
  - Correct class/version handshake via `SET/CHECK_*_VERSION`.
  - GPU microcode/MME behavior for macro calls and falcon-related registers.

**Integration role**
- Acts as the canonical ABI contract between Mesa Nouveau state-tracking/emission code and Pascal-class hardware command processor.
- Higher-level GL/VK state translation layers map API state to these enums/bitfields before command submission.

**Risks / pitfalls**
- **Enum domain confusion**: many fields expose both OGL-style and D3D-style numeric encodings; mixing families can silently misprogram state.
- **Ordering hazards**: semaphore/report methods and ZCULL invalidate/sync require strict sequencing to avoid stale counters or data hazards.
- **Reserved fields**: numerous `RESERVED_*` and `SPARE*`; writing non-zero may trigger undefined behavior.
- **Topology mismatch**: multiple topology control paths (`BEGIN` vs separate topology override) can diverge if both are touched.
- **Address split bugs**: many addresses are split upper/lower; incorrect packing or limit programming can cause memory faults.

**Study notes**
- Read by functional ranges rather than linearly (draw, input assembly, raster/depth, blend/output, sync/report, perf).
- Track common register patterns:
  - `_A/_B` for upper/lower address words.
  - `*_ENABLE_FALSE/TRUE` boolean idiom.
  - Per-target/per-stream arrays using `(base + i*stride)`.
- For follow-up, correlate these constants with Nouveau command emission callsites to see real programming order and required barriers.
