# Research: sources/desktop/gtk/gsk/gpu/shaders/gskgpucomponenttransfer.glsl

Source group: `group-010504-04b7069a7e8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gsk/gpu/shaders/blendmode.glsl`
- **Purpose:** Implements blend-mode math for two RGBA inputs and dispatches by numeric mode ID.
- **Key symbols/config:** `composite()`, per-mode funcs (`multiply`, `screen`, `soft_light`, etc.), `blend_mode(bottom_color, top_color, u_mode)`.
- **Dependencies:** Pure GLSL math; relies on caller to provide colors in expected alpha/color space.
- **Integration role:** Shared include used by blend shader (`gskgpublendmode.glsl`) to map `GskBlendMode` variation to pixel combine logic.
- **Risks/study notes:** `composite()` divides by `ao`; if both alphas are 0 this can produce undefined values. Unknown mode returns magenta sentinel.

### `sources/desktop/gtk/gsk/gpu/shaders/color.glsl`
- **Purpose:** Central color-space and premultiplied/straight alpha conversion layer.
- **Key symbols/config:** `GSK_COLOR_STATES` bit layout macros, `convert_color()`, `apply_eotf/oetf`, Rec.2020↔sRGB matrices.
- **Dependencies:** `GDK_COLOR_STATE_ID_*` constants from `enums.glsl`; compile-time constants (`GSK_COLOR_STATES`).
- **Integration role:** Used by most shaders through `common.glsl` for consistent input/output color handling.
- **Risks/study notes:** Unsupported conversions return sentinel colors; conversion path assumes only listed spaces are valid.

### `sources/desktop/gtk/gsk/gpu/shaders/common-gl.glsl`
- **Purpose:** OpenGL/GLES backend glue (uniform blocks, texture bindings, output targets, optional clip mask).
- **Key symbols/config:** `PushConstants` UBO, `IN/PASS` macros, `gsk_clip_mask_coverage()`, `gsk_set_output_color/mask`.
- **Dependencies:** `rect.glsl`; external texture extension path (`samplerExternalOES`).
- **Integration role:** Backend-specific base included by `common.glsl` when not `VULKAN`.
- **Risks/study notes:** External-texture path manually premultiplies sampled RGB; correctness depends on source texture semantics.

### `sources/desktop/gtk/gsk/gpu/shaders/common-vulkan.glsl`
- **Purpose:** Vulkan backend glue (push constants, specialization constants, descriptor-set texture bindings).
- **Key symbols/config:** `layout(constant_id=...)` for `GSK_FLAGS/GSK_COLOR_STATES/GSK_VARIATION`, texture arrays, clip-mask sampling.
- **Dependencies:** `enums.glsl`, `rect.glsl`.
- **Integration role:** Backend-specific base included by `common.glsl` when `VULKAN` is defined.
- **Risks/study notes:** Binding/set layout is fixed and must match pipeline layout exactly.

### `sources/desktop/gtk/gsk/gpu/shaders/common.glsl`
- **Purpose:** Cross-backend shared shader framework for vertex/fragment entrypoints, clipping, texture sampling ops.
- **Key symbols/config:** `GSK_SHADER_CLIP`, `gsk_texture0/1()` sample-op switch, `main_clip_*()`, `rect_get_position()`, `border_get_position()`.
- **Dependencies:** `common-gl.glsl` or `common-vulkan.glsl`, `enums.glsl`, `color.glsl`, `rect.glsl`, `roundedrect.glsl`.
- **Integration role:** Core runtime harness every generated shader compiles against.
- **Risks/study notes:** Sample-op branches have no final default return in helpers; assumed valid `GSK_TEXTURE*_SAMPLE_OP`.

### `sources/desktop/gtk/gsk/gpu/shaders/ellipse.glsl`
- **Purpose:** Signed distance to ellipse (circle fast path + iterative general ellipse approximation).
- **Key symbols/config:** `Ellipse` struct, `ellipse_distance()`.
- **Dependencies:** None beyond GLSL intrinsics.
- **Integration role:** Used by rounded-rect distance/coverage in `roundedrect.glsl`.
- **Risks/study notes:** Iterative approximation uses 3 iterations (quality/perf tradeoff).

### `sources/desktop/gtk/gsk/gpu/shaders/enums.glsl`
- **Purpose:** Shared numeric constants for shader modes, clip types, pattern ops, blend modes, color states, repeats, etc.
- **Key symbols/config:** `GSK_GPU_SHADER_CLIP_*`, `GSK_GPU_PATTERN_*`, `GSK_PORTER_DUFF_*`, `GDK_COLOR_STATE_ID_*`, `GSK_REPEAT_*`.
- **Dependencies:** None.
- **Integration role:** Contract between C-side enum packing and shader-side decoding.
- **Risks/study notes:** Any mismatch with C enum values breaks behavior silently.

### `sources/desktop/gtk/gsk/gpu/shaders/generate-glsl-interface.py`
- **Purpose:** Code generator parsing `#ifdef GSK_PREAMBLE` blocks and emitting GLSL instance headers plus C op/header/source scaffolding.
- **Key symbols/config:** `Premultiplied`, `Type/VarType`, `VariationType`, `read_file()`, `generate_attributes()`, emitters (`print_*`).
- **Dependencies:** Python stdlib; expects specific preamble syntax.
- **Integration role:** Build-time bridge that keeps shader declarations, vertex formats, and C invocation APIs in sync.
- **Risks/study notes:** Parser is regex-driven and strict; malformed/novel syntax fails generation. Attribute packing capped at 16 locations.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuarithmetic.glsl`
- **Purpose:** Two-texture arithmetic compositing (`k1*i1*i2 + k2*i1 + k3*i2 + k4`).
- **Key symbols/config:** preamble factors `k1..k4`, `arithmetic()` clamp, `_factors`, rect coverage.
- **Dependencies:** generated instance include, `common.glsl` transitively for rect/color helpers.
- **Integration role:** Implements arithmetic filter stage with alternate/output color-space conversion.
- **Risks/study notes:** Clamps to `min(1, result.a)` for RGB, coupling channel max to alpha.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpublendmode.glsl`
- **Purpose:** Applies selectable blend mode between bottom/top textures.
- **Key symbols/config:** variation `blend_mode`, includes `blendmode.glsl`, rect/coord passes.
- **Dependencies:** `blendmode.glsl`, generated instance include.
- **Integration role:** Filter stage for CSS-like blend operations.
- **Risks/study notes:** Coverage applied per source rect before blend; global bounds coverage is not separately applied here.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpublur.glsl`
- **Purpose:** One-dimensional gaussian blur (directional) with optional colorize mode.
- **Key symbols/config:** variation `colorize`, `_samples_per_side`, incremental gaussian coefficients.
- **Dependencies:** one input texture, `PI` from common include.
- **Integration role:** Blur stage used for effects and masks.
- **Risks/study notes:** Comment says blur radius 0 must be filtered before shader; otherwise sigma/division issues.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuborder.glsl`
- **Purpose:** Renders rounded border ring with per-side colors via sliced geometry.
- **Key symbols/config:** `instances = 48`, `compute_color()` by triangle/slice index, rounded-rect inside/outside coverage delta.
- **Dependencies:** `roundedrect.glsl` helpers through common path.
- **Integration role:** Primitive renderer for CSS-like borders.
- **Risks/study notes:** Color selection around corners depends on zero-width side handling branches.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuboxshadow.glsl`
- **Purpose:** Box-shadow rendering (inset/outset) using analytic gaussian approximations over rounded rect.
- **Key symbols/config:** variation `inset`, `GAUSSIAN_SCALE_FACTOR`, `gauss`, `erf`, `blur_rounded_rect`.
- **Dependencies:** rounded-rect geometry/coverage helpers.
- **Integration role:** Shadow effect primitive without texture input.
- **Risks/study notes:** Multiple approximations and fixed-step integration loops can trade precision for speed.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpucolor.glsl`
- **Purpose:** Solid color fill over rectangular bounds.
- **Key symbols/config:** `_color = output_color_from_alt(in_color)`, fragment `rect_coverage`.
- **Dependencies:** generated instance include + common rect/color helpers.
- **Integration role:** Basic fill primitive.
- **Risks/study notes:** No unusual branch/range risks; relies on coverage AA from `rect_coverage`.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpucolorize.glsl`
- **Purpose:** Applies uniform color using sampled alpha from texture.
- **Key symbols/config:** alpha from `texture(...).a * rect_coverage`, constant RGB from input color.
- **Dependencies:** one texture + rect mapping.
- **Integration role:** Mask/tint operation.
- **Risks/study notes:** Assumes alpha channel is intended mask source; ignores sampled RGB.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpucolormatrix.glsl`
- **Purpose:** Applies 4x4 color matrix + offset to sampled texture.
- **Key symbols/config:** optional opacity folded into matrix alpha row, clamp to `[0,1]`.
- **Dependencies:** one texture; alt/output color conversion.
- **Integration role:** Generic color filter stage.
- **Risks/study notes:** Hard clamp may clip intended HDR/out-of-gamut intermediates.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpucomponenttransfer.glsl`
- **Purpose:** Per-channel transfer functions (identity, levels, linear, gamma, discrete, table).
- **Key symbols/config:** transfer kind constants, packed params/tables across `_table0..7`.
- **Dependencies:** one texture, `color.glsl`, generated instance fields.
- **Integration role:** SVG/filter-like component transfer stage.
- **Risks/study notes:** Table indexing logic relies on caller-provided valid `n/base`; loops are small but branch-heavy.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpucomposite.glsl`
- **Purpose:** Porter-Duff compositing with dual-source blending outputs.
- **Key symbols/config:** `dual_blend = true`, variation `operator`, `get_dest_alpha()/get_source_alpha()`.
- **Dependencies:** two textures, dual-blend pipeline support.
- **Integration role:** Feeds source and blend-mask outputs for fixed-function dual blending.
- **Risks/study notes:** Correctness depends on backend dual-blend state matching shader’s alpha-factor encoding.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuconicgradient.glsl`
- **Purpose:** Conic gradient renderer with up to 7 color stops, hints, optional supersampling.
- **Key symbols/config:** variations `supersampling`, `premultiplied`; `compute_c()`, `get_gradient_color()`.
- **Dependencies:** gradient stop arrays from generated instance + common color helpers.
- **Integration role:** Gradient primitive for paint stack.
- **Risks/study notes:** Stop/hint ordering validity is assumed; divisions by stop deltas require non-equal adjacent offsets.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuconvert.glsl`
- **Purpose:** Generic one-texture conversion pass between alt/output color states with optional source premul argument.
- **Key symbols/config:** `ccs_premultiplied = argument`, `output_color_from_alt`.
- **Dependencies:** `gsk_texture0()` sample-op path from `common.glsl`.
- **Integration role:** Color-state normalization/conversion node.
- **Risks/study notes:** Behavior depends on correctly provided per-op premul flag and packed color states.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuconvertbuiltin.glsl`
- **Purpose:** Conversion between linear sRGB and built-in perceptual spaces (OKLab/OKLCH), forward/reverse.
- **Key symbols/config:** variations `color_space`, `premultiply`, `reverse`; matrix transforms and hue normalization.
- **Dependencies:** one texture, `color.glsl`, enum IDs.
- **Integration role:** Specialized color-space conversion shader for built-in state IDs.
- **Risks/study notes:** In `run()`, `if (VARIATION_PREMULTIPLY) color_premultiply(color);` result is not assigned, so premultiply flag appears ineffective.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuconvertcicp.glsl`
- **Purpose:** CICP-driven conversion (primaries, transfer function, matrix coefficients, range) including YUV/RGB paths and reverse mode.
- **Key symbols/config:** variations `premultiply`, `reverse`; large matrix tables; `apply_cicp_eotf/oetf`.
- **Dependencies:** `color.glsl`, one texture, enums/constants for alt color space.
- **Integration role:** Video-oriented color conversion shader (e.g., CICP metadata handling).
- **Risks/study notes:** Unsupported IDs fall back to identity/zero/sentinel-like behavior; correctness sensitive to metadata validity and range flag.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpucrossfade.glsl`
- **Purpose:** Cross-fades two textures with shared bounds and progress.
- **Key symbols/config:** `_start_opacity = opacity*(1-progress)`, `_end_opacity = opacity*progress`, additive combine.
- **Dependencies:** two textures, rect coverage.
- **Integration role:** Transition effect primitive.
- **Risks/study notes:** No explicit clamp on `progress`; assumes caller supplies expected range.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpudisplacement.glsl`
- **Purpose:** Displacement-map effect sampling child texture with offset derived from another texture channels.
- **Key symbols/config:** selectable `x_channel/y_channel`, `displace_scale/offset/max`, clamped displacement.
- **Dependencies:** two textures, rect coordinate helpers.
- **Integration role:** Filter effect stage for geometric distortion.
- **Risks/study notes:** Channel indices are runtime inputs; correctness assumes indices map valid components.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpulineargradient.glsl`
- **Purpose:** Linear gradient with 7 stops, hints, repeat modes, optional supersampling.
- **Key symbols/config:** variations `supersampling`, `premultiplied`, `repeat`; `get_gradient_color_at()` handles repeat semantics.
- **Dependencies:** `enums.glsl` for repeat constants; common color helpers.
- **Integration role:** Gradient paint primitive.
- **Risks/study notes:** Computes `_offset` via line-length denominator; zero-length start/end would be problematic unless blocked upstream.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpumask.glsl`
- **Purpose:** Applies mask texture to source using alpha or luminance variants.
- **Key symbols/config:** variation `mask_mode`, uses `luminance(mask.rgb)` from `color.glsl`.
- **Dependencies:** two textures; rect coverage for both source and mask.
- **Integration role:** Mask composition stage.
- **Risks/study notes:** Inverted-luminance mode uses `mask.a - luminance(mask.rgb)`, which can go negative before final alpha multiply path.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuradialgradient.glsl`
- **Purpose:** Radial gradient renderer supporting concentric/non-concentric circles, repeat modes, supersampling.
- **Key symbols/config:** variations `supersampling`, `concentric`, `premultiplied`, `repeat`; quadratic solve for non-concentric case.
- **Dependencies:** `enums.glsl`, common color helpers.
- **Integration role:** Gradient paint primitive for radial fills.
- **Risks/study notes:** Non-concentric solver has degenerate/negative-discriminant branches; invalid geometry yields transparent fallback.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgpuroundedcolor.glsl`
- **Purpose:** Solid fill clipped to rounded-rect outline.
- **Key symbols/config:** outline input (`GskRoundedRect`), `rounded_rect_coverage`.
- **Dependencies:** generated instance include, common/roundedrect helpers.
- **Integration role:** Primitive for rounded solid backgrounds.
- **Risks/study notes:** Includes `common.glsl` directly after instance include; consistent with other shader structure but worth noting redundancy sensitivity.

### `sources/desktop/gtk/gsk/gpu/shaders/gskgputexture.glsl`
- **Purpose:** Basic textured quad shader with rect coverage AA.
- **Key symbols/config:** preamble sets `opacity = false`; samples `texture(GSK_TEXTURE0, _tex_coord)`.
- **Dependencies:** one texture, rect helpers.
- **Integration role:** Base texture draw primitive.
- **Risks/study notes:** No color conversion calls here; relies on pipeline color-state setup (`acs_equals_ccs=true`, premul true).

### `sources/desktop/gtk/gsk/gpu/shaders/meson.build`
- **Purpose:** Build orchestration for shader generation, include processing, and optional Vulkan SPIR-V compilation.
- **Key symbols/config:** `gsk_private_gpu_include_shaders`, shader list, custom targets with `generate-glsl-interface.py` and `process-glsl-includes.py`.
- **Dependencies:** Meson fs APIs, `glslc` when `have_vulkan`.
- **Integration role:** Produces generated C/headers/GLSL and backend shader binaries consumed by GTK GPU renderer.
- **Risks/study notes:** Shader lists are explicit; adding/removing shaders requires updating this file.

### `sources/desktop/gtk/gsk/gpu/shaders/process-glsl-includes.py`
- **Purpose:** Flattens GLSL includes with simple conditional-handling for `VULKAN` and `GSK_PREAMBLE`.
- **Key symbols/config:** `loaded_files` de-dup, `check_defines`, recursive `load()`.
- **Dependencies:** Python stdlib; assumes `#endif /* NAME */` style.
- **Integration role:** Build-time preprocessor before GL shader packaging.
- **Risks/study notes:** Intentionally “dumb” parser; non-matching preprocessor styles may mis-handle conditional blocks.

### `sources/desktop/gtk/gsk/gpu/shaders/rect.glsl`
- **Purpose:** Rect type and geometry/coverage utilities with snapping and coordinate mapping.
- **Key symbols/config:** `Rect` alias (`vec4[1]`), `rect_from_gsk`, `rect_intersect/union`, `rect_coverage`.
- **Dependencies:** `snap.glsl`, global scale macro from common backend layer.
- **Integration role:** Fundamental geometry utility used by nearly all shaders.
- **Risks/study notes:** `rect_get_coord` divides by rect size; degenerate rects can cause invalid coords.

### `sources/desktop/gtk/gsk/gpu/shaders/roundedrect.glsl`
- **Purpose:** Rounded-rect representation, distance/coverage, shrink/scale/offset, and border slicing utilities.
- **Key symbols/config:** `RoundedRect` alias (`vec4[3]`), `rounded_rect_distance`, `rounded_rect_intersection_slice`.
- **Dependencies:** `ellipse.glsl`, `rect.glsl`.
- **Integration role:** Core for rounded primitives, borders, clipping, and shadows.
- **Risks/study notes:** Complex slice logic with fallback path; geometric edge cases handled but correctness is branch-sensitive.

### `sources/desktop/gtk/gsk/gpu/shaders/snap.glsl`
- **Purpose:** Scalar snapping helper (floor/ceil/round/none) keyed by enum-like direction.
- **Key symbols/config:** `gsk_snap(value, snap)`.
- **Dependencies:** `GSK_SNAP_*` constants from `enums.glsl` (through includes).
- **Integration role:** Used by rect/rounded-rect snap workflows for pixel-aligned rasterization.
- **Risks/study notes:** Minimal; default falls through to no snap for unknown values.

