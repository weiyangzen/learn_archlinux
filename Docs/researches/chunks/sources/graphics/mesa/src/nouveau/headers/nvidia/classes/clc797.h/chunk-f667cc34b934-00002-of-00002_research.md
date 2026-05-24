## CHUNK Notes — `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc797.h` (chunk `f667cc34b934-00002-of-00002`)

### Purpose
This chunk defines a large mid/late portion of the **NVC797 class method/register ABI** (Ampere-era NVIDIA 3D engine) as C preprocessor constants. It is a hardware command interface map: method offsets, bitfields, and enum values for encoding pushbuffer commands.

### Important Symbols / Configuration Areas
- **Blend state (global + per-RT)**  
  - `NVC797_SET_BLEND_*`, `NVC797_SET_BLEND_PER_TARGET_*` families.  
  - Includes OGL-style and D3D-style enum aliases for ops and coefficients.
- **Stencil/depth/ROP/logic state**  
  - `NVC797_SET_STENCIL_*`, `NVC797_SET_BACK_STENCIL_*`, `NVC797_SET_DEPTH_BIAS*`, `NVC797_SET_DEPTH_BOUNDS_TEST`, `NVC797_SET_LOGIC_OP*`, `NVC797_SET_SINGLE_ROP_CONTROL`.
- **MSAA / AA / rasterization controls**  
  - `NVC797_SET_ANTI_ALIAS*`, `NVC797_SET_ALPHA_TO_COVERAGE_OVERRIDE`, line/point smoothing, stipple, cull/front-face, viewport clip control.
- **Draw submission paths**  
  - Immediate/indexed draw methods: `NVC797_BEGIN/END`, `NVC797_DRAW_INLINE_INDEX*`, `NVC797_DRAW_INDEX_BUFFER*`, topology selectors.
- **Vertex/index input configuration**  
  - `NVC797_SET_VERTEX_STREAM_[AB]_*`, instancing flags/frequency, index buffer address/size selectors.
- **Shader/pipeline program binding**  
  - `NVC797_SET_PIPELINE_SHADER`, program address/prefetch/register count, bind-group constant buffer selectors.
- **Synchronization/reporting/perf**  
  - `NVC797_SET_REPORT_SEMAPHORE_*` (release/acquire/report/trap/reduction semantics), shader perf counter/snapshot control.
- **Cache/Zcull/surface controls**  
  - sampler/header cache invalidation, `SET_ZCULL*`, color/z compression toggles, clear controls.
- **VRS-like control**  
  - `NVC797_SET_VARIABLE_PIXEL_RATE_SHADING_*` maps rate indices to raster pixel groupings.
- **MME/Falcon hooks**  
  - `SET_FALCONxx`, `CALL_MME_MACRO/DATA`, shadow scratch registers.

### Dependencies
- Depends on callers that build pushbuffers using these raw constants (likely Nouveau command submission/state emit code).
- Semantic dependency on NVIDIA class `NVC797` firmware/hardware behavior; values must match silicon spec.
- Cross-file dependency likely with other class headers and helper macros that pack fields/method words.

### Integration Role
- Serves as a **single source of numeric truth** for low-level GPU state emission in Mesa/Nouveau.
- Bridges high-level API state translation (GL/VK-like concepts) to exact hardware method IDs/encodings.
- Enables both fixed-function/raster state setup and programmable pipeline program binding in one class namespace.

### Risks
- **Enum namespace ambiguity**: OGL/D3D aliases coexist; wrong family choice can silently program invalid semantics.
- **Bitfield packing errors**: many overlapping multi-bit controls; off-by-one or wrong mask can cause rendering corruption/hangs.
- **State ordering/synchronization hazards**: semaphore/report ops and cache invalidations are timing-sensitive.
- **Hardware-generation coupling**: using these constants on wrong class/GPU generation is unsafe.
- **Reserved fields misuse**: multiple `RESERVED` registers suggest undefined behavior risk if written incorrectly.

### Study Notes
- Group methods mentally by offset bands (blend/stencil/raster/draw/pipeline/perf) to navigate quickly.
- Treat this header as declarative ABI; behavioral meaning must be validated in emitter code and class docs.
- For debugging, trace emitted method offset + payload back to these defines first, then inspect state translation layer.
- VRS and semaphore/report sections are high-value for performance/debug tooling and should be cross-read with runtime usage sites.
