# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint-fragment-wgsl.hh

Source group: `group-013965-963a290fa0e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint-fragment-msl.hh`
- **Purpose:** Embedded Metal fragment-shader source string (`hb_gpu_paint_fragment_msl`) used at runtime.
- **Important symbols/config:** `hb_gpu_paint()`, `_hb_gpu_sample_{linear,radial,sweep}`, `_hb_gpu_composite`, `_hb_gpu_layer_coverage`; `HB_GPU_PAINT_GROUP_DEPTH=4`; clip flags `0x100/0x200`.
- **Dependencies:** Assumes `hb-gpu-fragment.msl` + `hb-gpu-draw-fragment.msl` are prepended; uses `hb_gpu_fetch`, `_hb_gpu_slug`, `HB_GPU_INV_UNITS`.
- **Integration role:** Interprets CPU-encoded paint op stream and clip blobs from `hb-gpu-paint.cc` on GPU.
- **Risks/study notes:** Composite mode fallback approximates unsupported modes; strict fixed-point decoding (Q15/Q10/Q14) and epsilon checks can cause edge-case visual differences across GPUs.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint-fragment-wgsl.hh`
- **Purpose:** Embedded WGSL fragment-shader source (`hb_gpu_paint_fragment_wgsl`).
- **Important symbols/config:** Same paint interpreter pipeline as MSL; explicit `ptr<storage,...>` atlas argument and `coverage: ptr<function,f32>`.
- **Dependencies:** Requires shared/draw WGSL helpers; uses WGSL-compliant control flow around `fwidth`.
- **Integration role:** WebGPU backend variant for the same encoded paint blob format.
- **Risks/study notes:** WGSL restrictions shaped implementation (precompute `pixelsPerEm`); backend parity depends on keeping this in sync with GLSL/HLSL/MSL logic.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint-fragment.glsl`
- **Purpose:** Canonical GLSL paint fragment interpreter.
- **Important symbols/config:** Gradient stop sampling in premul space, transform inverse application, layer/group op loop (`LAYER_SOLID`, `LAYER_GRADIENT`, `PUSH_GROUP`, `POP_GROUP`), `HB_GPU_PAINT_GROUP_DEPTH`.
- **Dependencies:** Relies on shared atlas fetch helpers and draw shader (`hb_gpu_draw`/`_hb_gpu_slug`) for clip coverage.
- **Integration role:** Reference implementation for OpenGL/WebGL style backends and template for other language ports.
- **Risks/study notes:** Uses multi-clip intersection by multiplication; unsupported blend modes intentionally collapse to `SRC_OVER` or approximations.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint-fragment.hlsl`
- **Purpose:** HLSL port of paint fragment interpreter.
- **Important symbols/config:** Same op decoding/compositing and gradient math; uses `lerp`, `float4`, SM5-compatible style.
- **Dependencies:** Requires HLSL shared/draw helper sources for atlas fetch and slug coverage.
- **Integration role:** Direct3D backend equivalent of GLSL paint shader behavior.
- **Risks/study notes:** Numeric behavior can differ slightly from GLSL/WGSL at epsilon boundaries (`1e-6`, discriminant checks).

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint-fragment.msl`
- **Purpose:** Human-readable Metal shader source (non-stringized twin of `.hh` content).
- **Important symbols/config:** Same helper stack and op interpreter as other languages; explicit `device const short4*` atlas access.
- **Dependencies:** Shared/draw MSL fragments must be concatenated before this.
- **Integration role:** Source-of-truth style file for Metal logic; mirrored into `.hh` for runtime export.
- **Risks/study notes:** Potential maintenance drift between raw `.msl` and embedded `.hh` copy.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint-fragment.wgsl`
- **Purpose:** Human-readable WGSL paint fragment source (mirrored by `.hh`).
- **Important symbols/config:** Same interpreter with WGSL pointer-based atlas passing and branch-safe derivative usage.
- **Dependencies:** Requires shared/draw WGSL helpers and same encoded blob layout assumptions.
- **Integration role:** WebGPU paint backend implementation source.
- **Risks/study notes:** Dual-file maintenance risk (`.wgsl` vs `.hh`); strict WGSL validation makes control-flow regressions likely if edited casually.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint.cc`
- **Purpose:** CPU-side COLRv0/COLRv1 paint encoder that emits GPU-interpretable RGBA16I blobs.
- **Important symbols/config:** Op tags (`HB_GPU_PAINT_OP_*`), limits (`MAX_OPS`, `MAX_GROUP_DEPTH=4`, `MAX_CLIP_DEPTH=3`), flags (`IS_FOREGROUND`, `HAS_CLIP2/3`), quantizers (`color_to_q15`, `linv_q10`), encode/clear/reset/recycle APIs.
- **Dependencies:** `hb-paint` callbacks, `hb-gpu-draw` encoder for clip/path sub-blobs, HarfBuzz object/blob/vector/map infrastructure, shader source `.hh` includes.
- **Integration role:** Bridges font paint tree traversal to compact GPU data; also exposes `hb_gpu_paint_shader_source()` selector.
- **Risks/study notes:** Marks unsupported for overflow/features (e.g., images, deep stacks); heavy fixed-point packing and offset patching are correctness-critical; comments indicate some intentional fallbacks (e.g., rectangle clips ignored).

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint.hh`
- **Purpose:** Internal state/layout definition for `hb_gpu_paint_t` and extensive blob-format design notes.
- **Important symbols/config:** `hb_gpu_paint_t` fields for persistent config (palette/custom map), transform/clip/group stacks, op/sub-blob accumulators, extents, scratch draw/color-stop buffers.
- **Dependencies:** `hb-gpu.h`, geometry/map/object utilities, `hb_blob_t`/`hb_vector_t`.
- **Integration role:** Contract between paint callbacks in `hb-gpu-paint.cc` and fragment shader interpreter.
- **Risks/study notes:** Large top comment is architectural but may lag implementation details; verify against `hb-gpu-paint.cc` when debugging format issues.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-vertex-glsl.hh`
- **Purpose:** Embedded GLSL vertex helper string for `hb_gpu_dilate`.
- **Important symbols/config:** `hb_gpu_dilate(inout position, inout texcoord, normal, jac, m, viewport)`; perspective-aware half-pixel dilation formula.
- **Dependencies:** Caller-provided MVP matrix, viewport size, and per-vertex `normal`/`jac`.
- **Integration role:** Shared vertex-stage helper returned by `hb_gpu_shader_source()`.
- **Risks/study notes:** Numerical stability guarded by denominator threshold; wrong `jac` encoding breaks texcoord correction.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-vertex-hlsl.hh`
- **Purpose:** Embedded HLSL helper string for same dilation routine.
- **Important symbols/config:** Same math, SM5 syntax (`mul`, `float4x4`).
- **Dependencies:** Same per-vertex attributes/uniforms as GLSL form.
- **Integration role:** D3D backend vertex helper source.
- **Risks/study notes:** Behavioral parity with other backends depends on keeping this formula identical.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-vertex-msl.hh`
- **Purpose:** Embedded Metal helper string for dilation.
- **Important symbols/config:** Same algorithm; Metal reference semantics (`thread float2&`).
- **Dependencies:** Same transform/viewport/jac inputs.
- **Integration role:** Metal vertex helper returned by shared shader-source API.
- **Risks/study notes:** Small backend-specific syntax differences make copy-sync errors possible.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-vertex-wgsl.hh`
- **Purpose:** Embedded WGSL helper string for dilation.
- **Important symbols/config:** `hb_gpu_dilate` returns `array<vec2f,2>` (new position + texcoord) due to WGSL value semantics.
- **Dependencies:** Same geometric inputs and matrix math.
- **Integration role:** WebGPU vertex helper variant.
- **Risks/study notes:** Call-site adaptation required (tuple-like return); easy to misuse compared to inout styles.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-vertex.glsl`
- **Purpose:** Raw GLSL source of the shared dilation helper.
- **Important symbols/config:** Same `hb_gpu_dilate` formula and docs.
- **Dependencies:** Vertex shader must pass proper normals/jac and use same coordinate conventions.
- **Integration role:** Readable source counterpart to embedded `.hh`.
- **Risks/study notes:** If raw and embedded variants diverge, runtime-exported shader may not match edited file.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-vertex.hlsl`
- **Purpose:** Raw HLSL dilation helper.
- **Important symbols/config:** Same signature and algorithm as GLSL.
- **Dependencies:** Shader Model 5.0+.
- **Integration role:** Backend-specific source for D3D paths.
- **Risks/study notes:** Precision behavior around near-singular denominator is sensitive for tiny glyphs/extreme transforms.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-vertex.msl`
- **Purpose:** Raw Metal dilation helper.
- **Important symbols/config:** Same formula and row-major `jac` interpretation.
- **Dependencies:** MSL 2.0 and compatible matrix/vector conventions.
- **Integration role:** Metal backend source mirror.
- **Risks/study notes:** Must stay consistent with other language ports for cross-platform raster match.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-vertex.wgsl`
- **Purpose:** Raw WGSL dilation helper.
- **Important symbols/config:** Return-array form, same math and thresholding.
- **Dependencies:** WGSL/WebGPU environment.
- **Integration role:** WebGPU equivalent of shared vertex dilation primitive.
- **Risks/study notes:** API ergonomics differ from inout-based versions, raising integration mismatch risk.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu.cc`
- **Purpose:** Public shared GPU module docs plus shader-source dispatch for shared helpers.
- **Important symbols/config:** `hb_gpu_shader_source(stage, lang)` returning fragment helpers (`hb_gpu_fragment_*`) and vertex helpers (`hb_gpu_vertex_*`).
- **Dependencies:** Includes all shared shader `.hh` blobs; coordinated with draw/paint renderer-specific sources.
- **Integration role:** Central API entry for client shader concatenation pipeline and usage guidance.
- **Risks/study notes:** Documentation is extensive and valuable but can become stale vs rapidly evolving paint backend behavior.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu.h`
- **Purpose:** Public C API for GPU draw/paint encoders and shader source retrieval.
- **Important symbols/config:** `hb_gpu_shader_lang_t`, `hb_gpu_shader_stage_t`; opaque `hb_gpu_draw_t`/`hb_gpu_paint_t`; lifecycle/config/encode/recycle functions.
- **Dependencies:** Core `hb.h`, optional C++ vtable helpers guarded by `HB_CPLUSPLUS_HH`.
- **Integration role:** Stable ABI boundary for applications embedding HarfBuzz GPU path.
- **Risks/study notes:** Correct ownership discipline is crucial (`*_destroy`, blob recycling); feature behavior depends on runtime caller assembling shader pieces in proper order.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-graphite2.cc`
- **Purpose:** Optional Graphite2 shaper backend implementation (`#ifdef HAVE_GRAPHITE2`).
- **Important symbols/config:** Face table cache (`hb_graphite2_tablelist_t` with atomic head), `_hb_graphite2_shape`, cluster bookkeeping struct, Graphite feature/language handling.
- **Dependencies:** Graphite2 C++ API (`Segment.h`, `gr_*`), HarfBuzz buffer/shape-plan internals, OT layout helpers.
- **Integration role:** Alternative shaping path when Graphite tables (`Silf`) exist and backend is built in.
- **Risks/study notes:** Complex cluster/advance mapping and direction reversal logic are fragile; scratch-buffer sizing loops and manual memory management are error-prone areas.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-graphite2.h`
- **Purpose:** Public Graphite2 integration header.
- **Important symbols/config:** `HB_GRAPHITE2_TAG_SILF`; `hb_graphite2_face_get_gr_face`; deprecated `hb_graphite2_font_get_gr_font`.
- **Dependencies:** `graphite2/Font.h`, HarfBuzz C API.
- **Integration role:** Exposes bridge for clients needing direct Graphite face access.
- **Risks/study notes:** Thin API; availability depends on build-time Graphite2 enablement.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-harfrust.cc`
- **Purpose:** Optional bridge to Rust shaping backend (`HAVE_HARFRUST`) via C FFI trampolines.
- **Important symbols/config:** External `_rs` functions for buffer/face/font/shape-plan lifecycle and shaping; user-data key caching for Rust objects.
- **Dependencies:** HarfBuzz core internals plus Rust-side implementation linked into build.
- **Integration role:** Lets HarfBuzz route shaping through HarfRust while keeping C++ object model and buffer interfaces.
- **Risks/study notes:** FFI boundary correctness (lifetimes, ownership, null handling) is critical; retry loops around user-data attachment suggest contention-safe but subtle behavior.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-icu.cc`
- **Purpose:** ICU-backed Unicode function provider for HarfBuzz (`HAVE_ICU`).
- **Important symbols/config:** Script conversions (`hb_icu_script_to_script`, `hb_icu_script_from_script`), Unicode property callbacks, compose/decompose via `UNormalizer2`, singleton `hb_icu_get_unicode_funcs()`.
- **Dependencies:** ICU (`uchar`, `unorm2`, `uscript`, etc.), HarfBuzz Unicode callback infrastructure.
- **Integration role:** Supplies Unicode data and normalization behavior through `hb_unicode_funcs_t`.
- **Risks/study notes:** Version-specific pragma workarounds indicate toolchain/ICU compatibility sensitivity; decomposition logic relies on bounded temporary buffers.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-icu.h`
- **Purpose:** Public ICU integration header.
- **Important symbols/config:** Declares script conversion helpers and `hb_icu_get_unicode_funcs()`.
- **Dependencies:** ICU `uscript.h`, HarfBuzz core C API.
- **Integration role:** Entry point for applications that want ICU-driven Unicode function tables.
- **Risks/study notes:** Minimal API surface; runtime behavior still gated by compile-time ICU support and linked ICU version.

