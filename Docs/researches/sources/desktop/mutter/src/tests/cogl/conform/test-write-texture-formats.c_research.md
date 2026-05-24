# Research: sources/desktop/mutter/src/tests/cogl/conform/test-write-texture-formats.c

Source group: `group-011668-9eb951cf3197`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/cogl/conform/test-snippets.c`

- **Purpose**: Conformance coverage for Cogl shader snippet hooks across vertex/fragment/layer/texture stages, including `pre/post/replace`, uniform plumbing, ordering, global declarations, and pipeline shader caching behavior.
- **Important symbols/config**
  - `TestState { fb_width, fb_height }` used for normalized draw in global-hook tests.
  - `create_texture_pipeline()` builds a 2x2 RGBA test texture with nearest filtering.
  - `tests[]` enumerates 21 snippet scenarios; `run_tests()` clears framebuffer before each.
  - Uses many hooks: `COGL_SNIPPET_HOOK_FRAGMENT`, `VERTEX`, `TEXTURE_LOOKUP`, `LAYER_FRAGMENT`, `TEXTURE_COORD_TRANSFORM`, `VERTEX_TRANSFORM`, `*_GLOBALS`.
- **Dependencies**
  - Cogl pipeline/snippet/framebuffer APIs.
  - `tests/cogl-test-utils.h` globals (`test_ctx`, `test_fb`) and pixel assertions.
  - GLib/GObject lifetime helpers and assertions.
- **Integration role**: High-value regression net for Cogl shader codegen/composition inside Mutter; validates generated shader semantics rather than only API success.
- **Risks**
  - Very sensitive to color rounding/precision and premultiplied formats.
  - Some checks rely on implementation behavior (e.g., caching visibility via `COGL_DEBUG=show-source`) rather than hard assertions.
  - Hook ordering assumptions are explicit and could break with shader compiler changes.
- **Study notes**
  - Good map of hook execution semantics (`pre` reverse-order, `post` insertion-order).
  - Demonstrates sparse/high-number sampler naming (`cogl_sampler100` etc.).
  - Includes property-level API sanity checks for snippet mutators/getters.

## `sources/desktop/mutter/src/tests/cogl/conform/test-sparse-pipeline.c`

- **Purpose**: Verifies sparse layer indices in combine expressions map by layer number (`TEXTURE_50`, `TEXTURE_100`) rather than contiguous hardware unit IDs.
- **Important symbols/config**
  - `test_sparse_layer_combine()` assigns textures to layers 50/100 and combine on layer 200.
  - Expected blended pixel: yellow (`0xffff00ff`) from red + green textures.
- **Dependencies**
  - Cogl layer combine parser/execution.
  - Test-utils texture creation and pixel assertion helpers.
- **Integration role**: Guards sparse-layer bookkeeping and parser/runtime mapping, relevant for complex material graphs.
- **Risks**
  - Minimal scope; file itself notes missing broader sparse-pipeline coverage (attributes, texcoord paths).
- **Study notes**
  - Small but targeted parser/runtime invariant test.

## `sources/desktop/mutter/src/tests/cogl/conform/test-sub-texture.c`

- **Purpose**: Validates sub-texture creation, nested sub-textures, rendering correctness, readback, and region updates propagating to parent texture.
- **Important symbols/config**
  - Source texture: `32x32`, 2x2 colored quadrants (`corner_colors`).
  - `paint()` exercises:
    - bottom-right quarter sub-texture draw,
    - repeated draw of top-half sub-texture (documented undefined, but tested against current impl),
    - sub-texture-of-sub-texture sampling from synthetic 256x256 gradient texture.
  - `validate_result()` checks framebuffer regions, read-pixels gradient values, `cogl_texture_get_data()`, and `cogl_texture_set_region()` behavior through a centered sub-view.
- **Dependencies**
  - Cogl texture2d/sub-texture/get-data/set-region/read-pixels APIs.
  - GLib memory/assertions; test-utils region/pixel helpers.
- **Integration role**: Core correctness test for texture view offsets/scales and parent-child data synchronization.
- **Risks**
  - Includes one intentionally undefined-behavior path (repeating sub-texture outside nominal coords), so portability across backend changes may vary.
  - Heavy readback assertions may be slow or backend-sensitive.
- **Study notes**
  - Strong reference for coordinate mapping math across nested texture views.
  - Useful for debugging subresource update bugs.

## `sources/desktop/mutter/src/tests/cogl/conform/test-texture-get-set-data.c`

- **Purpose**: Exercises `cogl_texture_set_region()` + `cogl_texture_get_data()` correctness under conversions, atlasing, and large/sliced dimensions.
- **Important symbols/config**
  - `check_texture(width,height,flags)` creates deterministic RGBA pattern (`r=x, g=y, b=128, a=x^y`).
  - Mutates bottom-right quarter with bitwise-negated channels, uploads via `set_region`.
  - Validates:
    - size query path (`get_data(..., rowstride=0, data=NULL)`),
    - RGB readback conversion,
    - RGBA readback preserving expected premult semantics.
  - Runs for non-atlased, atlased, tall-sliced (`4x5128`), wide-sliced (`5128x4`) textures.
- **Dependencies**
  - Cogl bitmap and texture upload/readback APIs.
  - Test-utils texture constructors.
- **Integration role**: Regression coverage for backend upload/download pathways and atlas/sub-texture abstractions.
- **Risks**
  - Assumes deterministic channel conversion behavior across drivers.
  - Large dimensions may stress backend limits/perf.
- **Study notes**
  - Good template for byte-level texture roundtrip tests with partial updates.

## `sources/desktop/mutter/src/tests/cogl/conform/test-texture-mipmaps.c`

- **Purpose**: Checks mipmap filtering effect by comparing 1x1 sampling result with and without mipmaps.
- **Important symbols/config**
  - `make_texture()` creates RGB texture with equal R/G/B population.
  - `on_paint()` draws two 1x1 quads:
    - nearest/no-mipmap should return pure R or G or B,
    - nearest mipmap should approximate average (`~255/3` each channel, tolerance `<=3`).
  - Uses Clutter stage paint loop and `cogl_read_pixels`.
- **Dependencies**
  - Clutter event/render loop (`clutter_test_main`, paint signal).
  - Legacy Cogl immediate-style APIs (`cogl_set_source`, `cogl_rectangle`, `cogl_read_pixels`).
- **Integration role**: Validates mip chain generation/use in runtime filtering, integrated with frame lifecycle.
- **Risks**
  - Frame-timing/event-loop dependence can make failures noisy.
  - Numeric tolerance may still be backend-specific.
- **Study notes**
  - Focused semantic test for mipmap averaging, not broad texture correctness.

## `sources/desktop/mutter/src/tests/cogl/conform/test-texture-rg.c`

- **Purpose**: Ensures 2-channel `RG` texture support and sampling semantics.
- **Important symbols/config**
  - Feature gate: `COGL_FEATURE_ID_TEXTURE_RG`; test skips if absent.
  - `make_texture()` uploads `COGL_PIXEL_FORMAT_RG_88` gradient (R by x, G by y).
  - Fullscreen draw then per-cell pixel checks expect blue `0`.
  - Asserts `cogl_texture_get_components(tex) == COGL_TEXTURE_COMPONENTS_RG`.
- **Dependencies**
  - Cogl feature querying, texture upload, pipeline filtering, framebuffer read assertions.
- **Integration role**: Hardware-capability-gated conformance check for non-RGBA formats used by shaders/pipelines.
- **Risks**
  - Skip path can hide regressions on CI lacking RG support.
- **Study notes**
  - Clear example of feature-conditional test design with deterministic sampling checks.

## `sources/desktop/mutter/src/tests/cogl/conform/test-viewport.c`

- **Purpose**: Comprehensive viewport/clip/projection behavior validation on onscreen and offscreen framebuffers, including state save/restore across framebuffer stack transitions.
- **Important symbols/config**
  - Fixed framebuffer dimensions `640x480`.
  - Helpers:
    - `assert_region_color()`
    - `assert_rectangle_color_and_black_border()`
  - `on_after_paint()` runs multiple scenarios:
    - viewport offsets/sizes (smaller/larger/negative origin),
    - window-space clip vs model-space clip,
    - offscreen framebuffer equivalents,
    - viewport restoration after `cogl_push_framebuffer()/pop`.
- **Dependencies**
  - Clutter stage `after-paint` signal and redraw loop.
  - Cogl matrix stack, clip stack, offscreen texture framebuffer APIs, readback.
- **Integration role**: High-confidence guard for transform/viewport state correctness and state isolation between render targets.
- **Risks**
  - Large monolithic test; failures may be hard to localize quickly.
  - Pixel-exact assertions can be brittle under subtle backend changes.
- **Study notes**
  - Valuable reference for expected interaction between viewport, NDC mapping, and clip spaces.

## `sources/desktop/mutter/src/tests/cogl/conform/test-wrap-modes.c`

- **Purpose**: Verifies wrap mode behavior (`REPEAT`, `CLAMP_TO_EDGE`, combos) for textured rectangles and `CoglPrimitive` geometry, including batching split expectations.
- **Important symbols/config**
  - `create_texture()` builds 4x4 checker in G/B channels.
  - `wrap_modes[]` pairs S/T modes for four cases.
  - `draw_tests()` uses `draw_textured_rectangle`; `draw_tests_polygon()` uses `CoglPrimitive`.
  - `validate_set()` computes expected edge behavior per wrap mode and checks readback pixels.
  - Atlased rectangle validation is partially disabled (`#if 0`), marked non-working.
- **Dependencies**
  - Cogl pipeline wrap/filter APIs, framebuffer readback, primitive drawing.
  - Test-utils texture creation.
- **Integration role**: Protects sampler addressing semantics and backend handling consistency across draw paths.
- **Risks**
  - Disabled atlas validation indicates known gap.
  - Relies on nearest filtering + exact pattern sampling assumptions.
- **Study notes**
  - Good comparative harness between rectangle convenience path and explicit primitive path.

## `sources/desktop/mutter/src/tests/cogl/conform/test-write-texture-formats.c`

- **Purpose**: Confirms writing to RGBA textures via many source pixel formats and verifying canonical RGBA readback.
- **Important symbols/config**
  - Helpers by input width/type:
    - `test_write_byte`, `test_write_short`, `test_write_bytes`, `test_write_int`.
  - `test_write_int()` packs channel values according to bit widths (for 10:10:10:2 / 2:10:10:10 families).
  - Uses `test_utils_create_color_texture()` as destination and `test_color()` readback validator.
  - One `R_8` test disabled due to Mesa/NVIDIA disagreement.
- **Dependencies**
  - Cogl texture set-region/get-data pixel-format conversion paths.
  - GLib endian helpers and varargs handling.
- **Integration role**: Format conversion conformance net for upload path correctness across packed/byte-order variants.
- **Risks**
  - Known cross-driver ambiguity (disabled `R_8` assertion).
  - Endianness/packing assumptions are subtle; backend regressions can be platform-specific.
- **Study notes**
  - Strong reference for expected per-format channel mapping and premultiplied variants.

