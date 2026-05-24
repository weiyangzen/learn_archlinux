# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectlumatocurve.h

Source group: `group-024725-ae7fc7793ee7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectblur.c`
- **Purpose:** Implements a separable Gaussian blur effect (horizontal pass then vertical pass).
- **Important symbols/config:** `gst_gl_effects_blur()`, lazy kernel init via `GOnce` (`gst_gl_effects_blur_kernel()`), `fill_gaussian_kernel(kernel, 7, 3.f)`, uniforms `gauss_width`, `gauss_height`, `kernel`.
- **Dependencies:** `gstgleffects.h`, shader sources `hconv7_fragment_source_gles2` / `vconv7_fragment_source_gles2`, GL filter/shader APIs.
- **Integration role:** Two-pass render chain: `intexture -> midtexture[0] -> outtexture`.
- **Risks:** Allocates 9 floats but fills/uses 7 (waste/inconsistency); kernel is fixed (comment notes missing runtime property).
- **Study notes:** Good example of shader cache + separable convolution orchestration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectbulge.c`
- **Purpose:** Single-pass bulge distortion.
- **Important symbols/config:** `gst_gl_effects_bulge()`, shader key `"bulge"`, source `bulge_fragment_source_gles2`.
- **Dependencies:** Shared effects API and shader source registry.
- **Integration role:** Direct `intexture -> outtexture` pass.
- **Risks:** No runtime tunables here; effect intensity is baked in GLSL.
- **Study notes:** Minimal wrapper pattern used by many geometric effects.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectfisheye.c`
- **Purpose:** Single-pass fisheye warp.
- **Important symbols/config:** `gst_gl_effects_fisheye()`, shader `"fisheye"`.
- **Dependencies:** `gstgleffects.h`, `fisheye_fragment_source_gles2`.
- **Integration role:** One-pass transform from input to output.
- **Risks:** Hardcoded distortion profile in shader.
- **Study notes:** Same control-flow shape as bulge/mirror/twirl/etc.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectglow.c`
- **Purpose:** Glow pipeline: luma threshold -> Gaussian blur -> additive blend with original.
- **Important symbols/config:** static `gauss_kernel[7]` with `sigma=10.0`; shaders `"luma_threshold"`, `"hconv7"`, `"vconv7"`, `"sum"`; blend weights `alpha=1.0`, `beta=1/3.5`.
- **Dependencies:** GL vtable texture-unit operations, multiple intermediate textures.
- **Integration role:** Multi-pass compositing effect using `midtexture[0..2]`.
- **Risks:** `kernel_ready` is non-atomic static; fixed thresholds/weights; assumes texture unit usage (1/2) won’t conflict.
- **Study notes:** Demonstrates explicit multitexture binding plus shader uniform wiring.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectidentity.c`
- **Purpose:** Identity/no-op rendering pass with default shader.
- **Important symbols/config:** `gst_gl_effects_identity()`, lookup key `"identity0"`, fallback `gst_gl_shader_new_default()`, `GST_ELEMENT_ERROR` on failure.
- **Dependencies:** GL context, shader hash table (`effects->shaderstable`).
- **Integration role:** Baseline pass-through effect and fallback behavior reference.
- **Risks:** Depends on hash-table lifecycle for shader cleanup (not shown here).
- **Study notes:** Only file here with explicit shader creation error path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectlaplacian.c`
- **Purpose:** Edge detection via 3x3 Laplacian convolution.
- **Important symbols/config:** static `kernel[9]` (center `4`, cross `-1`), shader `"conv0"` (`conv9_fragment_source_gles2`), uniforms `width`, `height`, `invert`.
- **Dependencies:** Generic 9-tap convolution shader.
- **Integration role:** Single-pass filter with configurable inversion from `effects->invert`.
- **Risks:** Kernel is fixed compile-time constant.
- **Study notes:** Clean example of using a generic convolution shader with custom kernel.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectlumatocurve.c`
- **Purpose:** LUT-based tone mapping from luma to curve texture; also exposes `heat`, `sepia`, `luma_xpro`.
- **Important symbols/config:** `gst_gl_effects_luma_to_curve(...)`; lazy GL texture creation in `effects->curve[curve_index]`; GL texture params set to `NEAREST` + `CLAMP_TO_EDGE`.
- **Dependencies:** `gstgleffectlumatocurve.h`, curve data (`gstgleffectscurves.h`), shader `luma_to_curve_fragment_source_gles2`.
- **Integration role:** Reusable building block for multiple color-look effects.
- **Risks:** Curve texture is created once and never refreshed if underlying curve changes; OpenGL matrix reset branch is legacy-path specific.
- **Study notes:** Shows pattern for uploading 1D LUTs as `GL_TEXTURE_2D` with height 1.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectlumatocurve.h`
- **Purpose:** Public declaration of luma-to-curve helper API.
- **Important symbols/config:** `gst_gl_effects_luma_to_curve(...)` signature with explicit `curve_index` and in/out textures.
- **Dependencies:** `gstgleffectscurves.h`.
- **Integration role:** Contract used by xray/heat/sepia/luma_xpro paths.
- **Risks:** None in header itself.
- **Study notes:** API exposes enough knobs to reuse helper for arbitrary curves/targets.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectmirror.c`
- **Purpose:** Single-pass mirror effect.
- **Important symbols/config:** `gst_gl_effects_mirror()`, shader `"mirror"`.
- **Dependencies:** `mirror_fragment_source_gles2`.
- **Integration role:** Direct geometric transform pass.
- **Risks:** Fixed mirror axis behavior in GLSL.
- **Study notes:** Another minimal wrapper over shared shader registry.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectrgbtocurve.c`
- **Purpose:** LUT-based per-channel RGB remap; currently used for `xpro`.
- **Important symbols/config:** internal `gst_gl_effects_rgb_to_curve(...)`, lazy curve texture creation, shader `"rgb_to_curve"`.
- **Dependencies:** `gstgleffectscurves.h`, GL vtable APIs.
- **Integration role:** Color grading path complementary to luma-based LUT mapping.
- **Risks:** Same cached-texture staleness risk as luma-to-curve helper.
- **Study notes:** Per-channel lookup (`r/g/b` sampled independently) differs from luma remap semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectscurves.c`
- **Purpose:** Defines baked LUT datasets (`xpro`, `luma_xpro`, `heat`, `sepia`, `xray`).
- **Important symbols/config:** each `GstGLEffectsCurve` has `width=256`, `height=1`, `bytes_per_pixel=3`, raw RGB string payload.
- **Dependencies:** `gstgleffectscurves.h`.
- **Integration role:** Data source for LUT-upload effects.
- **Risks:** Large opaque embedded literals are hard to audit/modify; malformed payload size would be difficult to detect by inspection.
- **Study notes:** Central file for visual “look” tuning independent from shader logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectscurves.h`
- **Purpose:** Curve data struct + extern declarations.
- **Important symbols/config:** `struct _GstGLEffectsCurve` with fixed buffer `pixel_data[256 * 1 * 3 + 1]`; externs for all predefined curves.
- **Dependencies:** GLib types.
- **Integration role:** Shared ABI between LUT data providers and effect implementations.
- **Risks:** Fixed-size buffer implicitly assumes 256x1xRGB curves.
- **Study notes:** Header guard name references “textures” (historical naming mismatch).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectsin.c`
- **Purpose:** Applies hue/luma-based “sin” stylization shader.
- **Important symbols/config:** `gst_gl_effects_sin()`, shader `"sin"`.
- **Dependencies:** `sin_fragment_source_gles2`.
- **Integration role:** Single-pass color transform.
- **Risks:** Effect behavior tightly coupled to shader heuristics; no runtime parameters.
- **Study notes:** Wrapper is simple; most logic is in shader source file.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectsobel.c`
- **Purpose:** Sobel edge extraction pipeline (desaturate -> hconv -> vconv -> gradient length).
- **Important symbols/config:** uses shaders `desaturate`, `sep_sobel_hconv3`, `sep_sobel_vconv3`, `sep_sobel_length`; respects `effects->invert` in final pass.
- **Dependencies:** multiple intermediate textures and separable Sobel shaders.
- **Integration role:** Multi-pass edge detector reusable for stylization.
- **Risks:** Uniform names appear swapped: hconv shader expects `width` but code sets `height`; vconv expects `height` but code sets `width`.
- **Study notes:** Good place to verify correctness via rendered output/tests due to potential width/height mismatch.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectsquare.c`
- **Purpose:** Single-pass square-ish warp/zoom effect.
- **Important symbols/config:** `gst_gl_effects_square()`, shader `"square"`.
- **Dependencies:** `square_fragment_source_gles2`.
- **Integration role:** Direct distortion pass.
- **Risks:** Fixed effect intensity; relies on shader behavior near edges.
- **Study notes:** Wrapper-only file; inspect shader for visual math.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectsqueeze.c`
- **Purpose:** Single-pass squeeze distortion.
- **Important symbols/config:** `gst_gl_effects_squeeze()`, shader `"squeeze"`.
- **Dependencies:** `squeeze_fragment_source_gles2`.
- **Integration role:** Simple geometric transform stage.
- **Risks:** Hardcoded constants in shader (`pow` exponent/scale).
- **Study notes:** Similar structure to stretch/tunnel/twirl wrappers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectssources.c`
- **Purpose:** Central repository of GLSL fragment sources + gaussian kernel generator.
- **Important symbols/config:** `fill_gaussian_kernel(float *kernel, int size, float sigma)` (odd-size assertion, normalized weights); many shader source strings for geometric, convolution, blend, LUT, and difference effects.
- **Dependencies:** `math.h` (`expf`, `pow`), GL config headers, declarations in `gstgleffectssources.h`.
- **Integration role:** Shared shader text backend used by per-effect wrapper files through `gst_gl_effects_get_fragment_shader(...)`.
- **Risks:** Monolithic string-based shader definitions are hard to maintain/test; comments note intent to move to separate `.frag`/`.vert` assets.
- **Study notes:** Key “hub” file for understanding effect math and uniform contracts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectssources.h`
- **Purpose:** Extern declarations for all shared shader sources and gaussian kernel helper.
- **Important symbols/config:** exported `const gchar *..._fragment_source...` symbols; `fill_gaussian_kernel(...)`.
- **Dependencies:** consumed by effect wrapper modules.
- **Integration role:** Interface boundary separating shader text definitions from effect pipelines.
- **Risks:** No compile-time enforcement that wrappers use matching uniform names/counts.
- **Study notes:** Useful checklist when tracing shader symbol linkage.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectstretch.c`
- **Purpose:** Single-pass stretch distortion.
- **Important symbols/config:** `gst_gl_effects_stretch()`, shader `"stretch"`.
- **Dependencies:** `stretch_fragment_source_gles2`.
- **Integration role:** Direct in/out transform pass.
- **Risks:** Fixed shader parameters only.
- **Study notes:** Thin adaptor around shared shader infrastructure.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffecttunnel.c`
- **Purpose:** Single-pass tunnel-like radial clamp distortion.
- **Important symbols/config:** `gst_gl_effects_tunnel()`, shader `"tunnel"`.
- **Dependencies:** `tunnel_fragment_source_gles2`.
- **Integration role:** One-pass effect module.
- **Risks:** Visual behavior depends on hardcoded radius clamp.
- **Study notes:** Geometry computed in normalized centered coordinates.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffecttwirl.c`
- **Purpose:** Single-pass twirl rotation distortion.
- **Important symbols/config:** `gst_gl_effects_twirl()`, shader `"twirl"`.
- **Dependencies:** `twirl_fragment_source_gles2`.
- **Integration role:** Direct warp effect.
- **Risks:** Fixed twist profile; no external control.
- **Study notes:** Shader includes radial falloff for rotation angle.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/effects/gstgleffectxray.c`
- **Purpose:** Composite x-ray stylization: luma LUT -> blur -> Sobel edges -> multiply blend.
- **Important symbols/config:** static Gaussian kernel (`sigma=1.5`), curve `xray_curve`, Sobel stages, final `multiply` with `alpha=0.5`.
- **Dependencies:** `gstgleffectscurves.h`, `gstgleffectlumatocurve.h`, shared blur/sobel/multiply shaders, GL multitexture binding.
- **Integration role:** Most complex pipeline in this group, combining LUT, convolution, edge detection, and blend.
- **Risks:** Kernel uniform count appears inconsistent (`gst_gl_shader_set_uniform_1fv(..., 9, gauss_kernel)` while shader declares `kernel[7]`); static `kernel_ready` not synchronized; fixed constants may amplify noise (comment acknowledges this).
- **Study notes:** Strong reference pipeline for multi-stage artistic effects, but worth validating uniform-size correctness.

