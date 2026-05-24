## CHUNK: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc097.h` (bytes 262144-407540)

### Purpose
- Defines `NVC097_*` method IDs, bitfields, and enum values for the NVIDIA Pascal 3D engine class command stream.
- This chunk is register-interface data only (preprocessor macros), not executable logic.

### Important symbols/configuration in this chunk
- Raster/clip/depth state: `SET_USER_CLIP_*`, `SET_VIEWPORT_*`, `SET_ZCULL*`, `SET_Z_COMPRESSION`, `SET_DEPTH_BIAS*`, `SET_DEPTH_BOUNDS_TEST`.
- Primitive control and draws: `BEGIN/END`, `SET_PRIMITIVE_TOPOLOGY*`, inline index methods, indexed draw methods for 8/16/32-bit (`DRAW_INDEX_BUFFER*`).
- Stencil/cull/front-face variants: `SET_BACK_STENCIL_*`, `OGL_SET_CULL*`, `OGL_SET_FRONT_FACE`, `OGL_SET_CULL_FACE`.
- MSAA/AA controls: `SET_ANTI_ALIAS*`, `SET_ALPHA_TO_COVERAGE_OVERRIDE`, `SET_POINT_SPRITE*`, `SET_ANTI_ALIASED_LINE/POINT`.
- Vertex input setup: `SET_VERTEX_STREAM_{A,B}_FORMAT/LOCATION/FREQUENCY`, stream limits, instancing toggles.
- Shader/pipeline binding: `SET_PIPELINE_SHADER`, `SET_PIPELINE_PROGRAM`, register count/bind group, constant buffer selector/load/bind group macros.
- Blend per RT target: `SET_BLEND_PER_TARGET_*` (separate alpha enable, color/alpha ops, src/dst coeffs with OGL and D3D enums).
- Sync/reporting: `SET_REPORT_SEMAPHORE_{A..D}` with operation/acquire/release/pipeline-location/report/reduction controls.
- Performance/debug plumbing: shader perf counters (`SET/START/STOP_SHADER_PERFORMANCE_COUNTER*`), `SET_TRAP_HANDLER`, `SET_FALCON*`, `CALL_MME_*`, `SET_MME_SHADOW_SCRATCH`.

### Dependencies
- Consumed by Nouveau command submission code that emits method/value pairs into pushbuffers.
- Depends on shared convention for bitfield encoding (`high:low`) and engine-class method addressing.
- Requires matching GPU class version behavior (`SET/CHECK_CLASS_VERSION`, `SET/CHECK_SPH_VERSION`, `SET/CHECK_AAM_VERSION` macros indicate ABI/version coupling).

### Integration role
- Serves as the low-level ABI contract between Mesa/Nouveau state-tracking logic and Pascal hardware command parser.
- Higher-level GL/VK/D3D-like state translation layers map API state into these constants before pushbuffer emission.
- Synchronization/reporting macros tie graphics pipeline progress to memory semaphores/counters for CPU-GPU and queue coordination.

### Risks
- High risk of silent rendering bugs from wrong bitfields or wrong enum family (many states provide both OGL and D3D numeric spaces).
- Many “reserved/spare” fields exist; writing nonzero values may trigger undefined hardware behavior.
- Partial-chunk context: this view starts mid-file, so global class-level comments/types from earlier bytes are missing.
- Duplication-heavy macro sets (per-target, per-index-size, per-instance phase) increase copy/paste error risk in callers.

### Study notes
- Read by functional blocks: draw dispatch (`BEGIN/TOPOLOGY/DRAW_*`), vertex fetch setup, raster/depth/stencil, blending, sync/reporting, then perf/debug.
- Track method offsets as address-space regions (`0x15xx` state setup, `0x17xx` index draws, `0x1cxx/1dxx` vertex streams, `0x1exx` blending, `0x2000+` pipeline shader binds, `0x33xx` perf counters).
- Treat `SET_REPORT_SEMAPHORE_D` as a key “control word”: it multiplexes op type, memory ordering, pipeline stage, report type, and reduction mode.
