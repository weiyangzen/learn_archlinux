# Research: sources/desktop/mutter/src/tests/cogl/conform/test-pipeline-cache-unrefs-texture.c

Source group: `group-011667-ed42646d638d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/cogl/conform/meson.build`
- **Purpose:** Declares/compiles Cogl conformance test executables and registers each test for both `gl3` and `gles2` drivers.
- **Important symbols/config:** `cogl_tests` list (test name + known-failure variants), `cogl_test_variants`, `test_env` (`COGL_DRIVER`, `COGL_DEBUG=winsys`, `GSETTINGS_SCHEMA_DIR`, etc.), `should_fail` registration for known failures.
- **Dependencies:** `libmutter_test_dep`, shared include dirs (`tests_includepath`, `cogl_includepath`), `cogl_test_utils`.
- **Integration role:** Central harness wiring for this directory; defines suites `cogl` and `cogl/conform`, and `cogl/conform/failing`.
- **Risks:** Known-failure handling can mask regressions if list gets stale; non-parallel execution increases runtime but avoids shared-GPU-state flakiness.
- **Study notes:** `test-multitexture` and `test-readpixels` appear in commented `unported`, so these files exist but are not in active Meson test list.

## `sources/desktop/mutter/src/tests/cogl/conform/test-alpha-test.c`
- **Purpose:** Verifies pipeline alpha-test clipping (`GEQUAL`) against premultiplied RGBA texture data.
- **Important symbols/config:** `create_texture()`, `cogl_pipeline_set_alpha_test_function(..., GEQUAL, 254/255.0f)`, full-screen rectangle draw, two region checks (red kept, blue clear color where clipped).
- **Dependencies:** Cogl texture/pipeline/framebuffer APIs; `test_ctx`, `test_fb`, `test_utils_check_region`.
- **Integration role:** Conformance guard for fixed-function-like alpha test behavior and threshold correctness.
- **Risks:** Alpha-test behavior is legacy-ish and backend-sensitive; precision/rounding differences could cause fragile thresholds.
- **Study notes:** Texture has one fully opaque texel and one near-opaque texel (`0xfa`) to exercise strict threshold.

## `sources/desktop/mutter/src/tests/cogl/conform/test-alpha-textures.c`
- **Purpose:** Tests alpha-only (`A_8`) textures, combine string behavior, and `set_region` updates.
- **Important symbols/config:** `create_pipeline()` sets `RGBA = MODULATE (PREVIOUS, TEXTURE[A])`; second texture mutates bottom-right alpha texel via `cogl_texture_set_region`.
- **Dependencies:** Cogl layer combine/wrap/filter APIs; pixel assertions via `test_utils_check_pixel`.
- **Integration role:** Validates text-rendering-like alpha mask pipeline semantics and texture upload/update path.
- **Risks:** Assumes combine-string parser and A_8 sampling are stable across drivers.
- **Study notes:** Expected grayscale outputs mirror alpha values because prior color is default white.

## `sources/desktop/mutter/src/tests/cogl/conform/test-atlas-migration.c`
- **Purpose:** Stress-tests texture atlas migration/reuse to detect stale/garbage blending or data corruption.
- **Important symbols/config:** `N_TEXTURES=128`, repeated create/destroy cycles, `OPACITY_FOR_ROW`, premultiplied data generation, full readback verification via `cogl_texture_get_data`.
- **Dependencies:** Cogl texture allocation/readback; helper `test_utils_texture_new_from_data`.
- **Integration role:** Regression coverage for allocator/atlas lifecycle bugs under churn.
- **Risks:** High runtime/memory; can be flaky if driver readback has oddities.
- **Study notes:** Color is keyed by size modulo 3, making mismatched atlas content easier to detect.

## `sources/desktop/mutter/src/tests/cogl/conform/test-backface-culling.c`
- **Purpose:** Validates front-face winding and cull-mode combinations for rectangles and primitives, onscreen and offscreen.
- **Important symbols/config:** `FRONT_WINDING(draw_num)`, `CULL_FACE_MODE(draw_num)`, draws 8 mode combinations, validates visibility matrix per cell.
- **Dependencies:** Cogl pipeline culling APIs, primitive APIs, offscreen framebuffer path.
- **Integration role:** Ensures rasterization state correctness and parity between direct and offscreen rendering.
- **Risks:** Uses bitfield macros that are easy to misread; behavior differs if texture slicing occurs (special branch).
- **Study notes:** Also checks state restoration by copying offscreen result back to `test_fb` and re-validating.

## `sources/desktop/mutter/src/tests/cogl/conform/test-blend-strings.c`
- **Purpose:** Exhaustively checks blend-string and layer-combine-string parser/execution with constants and arithmetic ops.
- **Important symbols/config:** `test_blend_paint()`, `test_tex_combine()`, macros for channel extraction, multiple equation strings (`ADD`, `MODULATE`, `INTERPOLATE`, `DOT3_RGBA`, etc.).
- **Dependencies:** Cogl blend/texture-combine APIs and error reporting (`GError`) for unsupported expressions.
- **Integration role:** Conformance coverage for Cogl’s string-based fixed-function emulation layer.
- **Risks:** Many cases skip on unsupported hardware; coverage quality depends on GPU capabilities.
- **Study notes:** Includes disabled block for `TEXTURE_N` case marked broken historically.

## `sources/desktop/mutter/src/tests/cogl/conform/test-blend.c`
- **Purpose:** Verifies blend enablement toggles correctly when switching from opaque primitive to per-vertex alpha primitive on same pipeline.
- **Important symbols/config:** Two triangle primitives (`P2` then `P2C4` with alpha `0x80`), final pixel expected `0x80808080`.
- **Dependencies:** Cogl primitive draw path, shared pipeline state machine.
- **Integration role:** Regression test for pipeline-state transition bugs around blending.
- **Risks:** Minimal; mostly sensitive to blend-state caching bugs.
- **Study notes:** Specifically checks second draw is blended, not incorrectly rendered with blending disabled.

## `sources/desktop/mutter/src/tests/cogl/conform/test-color.c`
- **Purpose:** Tests color conversion/parsing/formatting (`HSL` roundtrips, `from_string` valid/invalid forms, `to_string`).
- **Important symbols/config:** `TEST_CASE_EPSILON`, `cogl_color_to_hsl`, `cogl_color_init_from_hsl`, many parser inputs (`#rgba`, `rgb()`, `hsl()`, `hsla()`).
- **Dependencies:** Cogl color utility APIs, GLib test assertions.
- **Integration role:** API-level correctness for color math and CSS-like parser acceptance/rejection.
- **Risks:** Float tolerance sensitivity; parser behavior differences would break many assertions.
- **Study notes:** Includes regression marker `g_test_bug("662818")`.

## `sources/desktop/mutter/src/tests/cogl/conform/test-copy-replace-texture.c`
- **Purpose:** Ensures copied pipeline ancestry prunes redundant texture references after layer replacement.
- **Important symbols/config:** `alive_texture_mask`, `PIPELINE_LAYER_MASK`, `g_object_set_qdata_full` destructor callback to track texture lifetime.
- **Dependencies:** Cogl pipeline copy/layer APIs; GObject qdata lifecycle hooks.
- **Integration role:** Memory/lifetime regression guard for pipeline authority-tree pruning.
- **Risks:** Bitmask logic is nontrivial; assumptions about retained first-pipeline textures are documented and fragile.
- **Study notes:** Assertion allows first-pipeline mask due known authority retention behavior.

## `sources/desktop/mutter/src/tests/cogl/conform/test-custom-attributes.c`
- **Purpose:** Validates custom vertex attributes across float/byte/short types, normalized vs unnormalized, and custom shader attribute naming.
- **Important symbols/config:** `FloatVert/ByteVert/ShortVert`, `cogl_attribute_set_normalized`, vertex snippet writing `cogl_color_out = color`.
- **Dependencies:** Cogl attribute buffer/primitive APIs, snippets, matrix transforms.
- **Integration role:** Coverage for vertex format decoding and shader attribute plumbing.
- **Risks:** Type conversion edge cases and backend differences (legacy GL vs GLSL path workaround included).
- **Study notes:** Second short test intentionally forces GLSL backend with snippet hack.

## `sources/desktop/mutter/src/tests/cogl/conform/test-depth-test.c`
- **Purpose:** Exercises depth test function, depth write toggles (pipeline + framebuffer), and depth range mapping.
- **Important symbols/config:** `TestDepthState`, `cogl_depth_state_set_*`, three-rectangle composition per case.
- **Dependencies:** Cogl depth state APIs, framebuffer transforms for z positioning.
- **Integration role:** Core z-buffer correctness for ordering and state flush behavior.
- **Risks:** Skips silently for unsupported depth-state setup (`draw_rectangle` returns `FALSE`).
- **Study notes:** Includes explicit “re-enable FB depth writing” case to catch stale state.

## `sources/desktop/mutter/src/tests/cogl/conform/test-framebuffer-cycles.c`
- **Purpose:** Ensures dependency-cycle detection between offscreen framebuffers/textures triggers expected critical log.
- **Important symbols/config:** Two offscreens sampling each other; `g_test_expect_message(... "!find_cycle*")`.
- **Dependencies:** Cogl offscreen/pipeline draw/flush and internal dependency graph behavior.
- **Integration role:** Safety regression check for render graph cycle handling.
- **Risks:** Relies on critical log text pattern; internal log wording changes can break test.
- **Study notes:** Runs again in non-cycle sequence to confirm normal operation still works.

## `sources/desktop/mutter/src/tests/cogl/conform/test-framebuffer-get-bits.c`
- **Purpose:** Verifies per-channel bit-depth reporting for alpha-only vs RGBA offscreen framebuffers.
- **Important symbols/config:** GL3-only guard, `cogl_texture_set_components(...A)`, checks `get_red_bits/get_alpha_bits`.
- **Dependencies:** Cogl renderer driver-id, offscreen allocation.
- **Integration role:** API contract check for framebuffer format introspection.
- **Risks:** Explicitly skips non-GL3, so coverage limited to that backend.
- **Study notes:** Confirms alpha-only target reports no RGB bits.

## `sources/desktop/mutter/src/tests/cogl/conform/test-journal.c`
- **Purpose:** Confirms queued journal operations flush correctly even when offscreen framebuffer is unreffed before readback.
- **Important symbols/config:** Weak pointer on offscreen, draw then `g_object_unref(offscreen)`, `cogl_texture_get_data` comparison to expected bytes.
- **Dependencies:** Cogl journal/flush behavior, driver vendor helper.
- **Integration role:** Regression for deferred rendering lifetime hazards.
- **Risks:** AMD-specific known issue handled via `g_test_incomplete`; baseline expected bytes assume exact 0.2 color quantization.
- **Study notes:** Height increased on AMD workaround path to avoid 1px bug trigger.

## `sources/desktop/mutter/src/tests/cogl/conform/test-just-vertex-shader.c`
- **Purpose:** Checks adding a user vertex shader that preserves fixed-function outputs does not alter fragment result.
- **Important symbols/config:** Deprecated shader/program APIs (`CoglShader`, `CoglProgram`), two draws (without/with program), both expected green.
- **Dependencies:** Cogl legacy programmable pipeline APIs and layer combine logic.
- **Integration role:** Backward-compat coverage for “vertex shader only” augmentation path.
- **Risks:** Uses deprecated APIs; future removals could invalidate test.
- **Study notes:** Dummy texture combine overrides primary red with green, making comparison clear.

## `sources/desktop/mutter/src/tests/cogl/conform/test-layer-remove.c`
- **Purpose:** Tests removing/overriding pipeline layers across copies and ensuring inheritance/isolation correctness.
- **Important symbols/config:** `create_two_layer_pipeline()`, layer combine constants (red + green), 8 scenarios with copy/remove/mutate.
- **Dependencies:** Cogl pipeline copy/remove-layer/combine APIs.
- **Integration role:** Validates pipeline DAG mutation semantics.
- **Risks:** Heavy reliance on layer index behavior; regressions can be subtle.
- **Study notes:** Good map of expected authority behavior for parent/child pipelines.

## `sources/desktop/mutter/src/tests/cogl/conform/test-map-buffer-range.c`
- **Purpose:** Verifies partial mapped writes to attribute buffer (`map_range`) correctly update vertex data used for rendering.
- **Important symbols/config:** Feature guard `COGL_FEATURE_ID_MAP_BUFFER_FOR_WRITE`; edits third vertex texcoord to sample green texel.
- **Dependencies:** Cogl buffer map/unmap, attribute setup, textured primitive draw.
- **Integration role:** Covers dynamic VBO update path and discard-range hint behavior.
- **Risks:** Depends on map-range support; skipped otherwise.
- **Study notes:** Triangle strip with one altered texcoord makes top-left corner uniquely green.

## `sources/desktop/mutter/src/tests/cogl/conform/test-multitexture.c`
- **Purpose:** Legacy Clutter-era multitexture combine test drawing with multitexture coords.
- **Important symbols/config:** `make_texture(ref)`, layer0 replace + layer1 add combine, region assert expecting `0x55` channels.
- **Dependencies:** Clutter stage paint loop, old Cogl immediate-mode APIs (`cogl_set_source`, `cogl_rectangle_with_multitexture_coords`).
- **Integration role:** Historical/compat test; not active in current Meson `cogl_tests` list.
- **Risks:** Contains apparent typos/API drift (`cogl_pipekine_set_blend`, `cogl_pipeline_set_layer` signature), likely unmaintained.
- **Study notes:** Treat as reference for older API behavior, not current conformance baseline.

## `sources/desktop/mutter/src/tests/cogl/conform/test-no-gl-header.c`
- **Purpose:** Compile-time guard that including `cogl/cogl.h` does not pull in GL headers.
- **Important symbols/config:** `#ifdef GL_TRUE #error ...`.
- **Dependencies:** Header inclusion behavior only.
- **Integration role:** Prevents public-header dependency leakage.
- **Risks:** None at runtime; purely compile conformance.
- **Study notes:** Minimal executable returning success.

## `sources/desktop/mutter/src/tests/cogl/conform/test-npot-texture.c`
- **Purpose:** Validates NPOT texture sampling correctness across quadrants.
- **Important symbols/config:** `TEXTURE_SIZE=384`, color quadrant generation, expectation `cogl_texture_is_sliced()==FALSE`, 4 textured sub-rect draws.
- **Dependencies:** Cogl texture upload/sampling and region checks.
- **Integration role:** Regression test for NPOT handling without unintended slicing artifacts.
- **Risks:** Assertion assumes modern NPOT support; could fail on constrained backends.
- **Study notes:** Comments mention slicing history, but test enforces unsliced behavior.

## `sources/desktop/mutter/src/tests/cogl/conform/test-offscreen-texture-formats.c`
- **Purpose:** Deep conformance matrix for offscreen texture storage and paint/readback across 8-bit, 16-bit int, fp16, and 10:10:10:2 formats.
- **Important symbols/config:** Multiple subtests (`store-*`, `paint-*`), channel reorder handling, `COGL_A_BIT` alpha semantics, tolerance checks for float.
- **Dependencies:** Cogl format APIs, feature guards (`TEXTURE_HALF_FLOAT`, `TEXTURE_RGBA1010102`), half-float helpers.
- **Integration role:** High-value validation of format conversion correctness and backend interoperability.
- **Risks:** Large combinatorial runtime; precision/tolerance differences across drivers.
- **Study notes:** Uses 2x2 textures intentionally to avoid fast paths and exercise general code.

## `sources/desktop/mutter/src/tests/cogl/conform/test-offscreen.c`
- **Purpose:** Tests offscreen rendering correctness, matrix/state restoration, and implicit flush behavior across read paths.
- **Important symbols/config:** `test_paint()` draws 4-color grid offscreen then texture-blits with transformed `test_fb`; `test_flush()` checks readback/texture-get-data/screen-draw flushes.
- **Dependencies:** Cogl offscreen/framebuffer matrix and readback APIs.
- **Integration role:** Core regression coverage for render-to-texture lifecycle and state stack integrity.
- **Risks:** Matrix assumptions and coordinate conventions can be backend-sensitive.
- **Study notes:** Explicitly verifies transformed quadrant mapping after restoring window framebuffer state.

## `sources/desktop/mutter/src/tests/cogl/conform/test-pipeline-cache-unrefs-texture.c`
- **Purpose:** Confirms pipeline cache does not hold stale refs to layer textures after pipeline destruction.
- **Important symbols/config:** `destroyed_texture_count`, `N_TEXTURES=3`, qdata destructor increments count.
- **Dependencies:** Cogl pipeline cache behavior, framebuffer draw/finish to force cache usage.
- **Integration role:** Memory-lifetime regression guard around cached shader/pipeline state.
- **Risks:** Assumes deterministic destruction timing after unref.
- **Study notes:** Draws with second simple pipeline to ensure prior textures are not current bindings.

## `sources/desktop/mutter/src/tests/cogl/conform/test-pipeline-shader-state.c`
- **Purpose:** Validates cached vertex shader state invalidation when ancestor pipeline’s vertex-affecting state changes.
- **Important symbols/config:** `base_pipeline` with layer 1, derived pipeline with fragment snippet; mutate base by adding layer 0, derive again and expect new output.
- **Dependencies:** Cogl pipeline inheritance, snippet hooks, shader-state cache internals.
- **Integration role:** Prevents stale shader-state reuse bugs across pipeline ancestry.
- **Risks:** Relies on internal caching strategy assumptions.
- **Study notes:** First draw writes greenish, second should overwrite to blue; final region check asserts second result.

## `sources/desktop/mutter/src/tests/cogl/conform/test-pipeline-uniforms.c`
- **Purpose:** Broad test for uniform setting/inheritance across pipeline copies and uniform types (float, int, vector arrays, matrix arrays, long arrays).
- **Important symbols/config:** Multiple GLSL fragments (`color_source`, `matrix_source`, `vector_source`, `int_source`, `long_source`), `LONG_ARRAY_SIZE=128`.
- **Dependencies:** Deprecated Cogl shader/program uniform APIs, graphene matrix math, pipeline copy semantics.
- **Integration role:** Regression coverage for uniform override bitmasking and inherited state resolution.
- **Risks:** Uses deprecated APIs; matrix transpose semantics are easy to regress.
- **Study notes:** Long-uniform pass explicitly targets bitmask overflow/allocation path.

## `sources/desktop/mutter/src/tests/cogl/conform/test-pipeline-user-matrix.c`
- **Purpose:** Verifies per-layer user matrices transform texture coordinates correctly and combine outputs as intended.
- **Important symbols/config:** Two 2x2 RGB textures, layer1 combine `ADD(PREVIOUS, TEXTURE)`, opposite mirror matrices on layer0/1.
- **Dependencies:** Cogl layer matrix APIs, framebuffer readback.
- **Integration role:** Conformance for texture coordinate transform pipeline stage.
- **Risks:** Full-frame strict white assertion can be sensitive to filtering/rounding; nearest filtering mitigates.
- **Study notes:** Designed so correctly transformed additions sum to white everywhere.

## `sources/desktop/mutter/src/tests/cogl/conform/test-pixel-buffer.c`
- **Purpose:** Tests pixel-buffer-backed bitmap workflows: mapped writes, direct set-data writes, and sub-region upload into texture.
- **Important symbols/config:** `BITMAP_SIZE=256`, quadrant color generator, `create_bitmap()` ensures buffer type and update hint behavior.
- **Dependencies:** CoglBitmap/CoglPixelBuffer APIs, texture upload and region set APIs.
- **Integration role:** Coverage for CPU->GPU upload paths and pixel buffer object semantics.
- **Risks:** Large buffers increase runtime/memory but logic is straightforward.
- **Study notes:** `test_pixel_buffer_sub_region` copies only one quadrant into white texture to validate source/destination addressing.

## `sources/desktop/mutter/src/tests/cogl/conform/test-point-size-attribute.c`
- **Purpose:** Verifies per-vertex point size via standard attribute and custom attribute through point-size snippet hook.
- **Important symbols/config:** `PointVertex {x,y,point_size}`, `cogl_pipeline_set_per_vertex_point_size(TRUE)`, snippet hook `COGL_SNIPPET_HOOK_POINT_SIZE`.
- **Dependencies:** Cogl points primitive, attribute buffers, snippet pipeline.
- **Integration role:** Ensures point-size attribute plumbing works in fixed and custom shader paths.
- **Risks:** Assumes max supported size >= 16.
- **Study notes:** Validation probes inner/outer sample points around each rendered point to infer effective size.

## `sources/desktop/mutter/src/tests/cogl/conform/test-point-size.c`
- **Purpose:** Checks fixed pipeline point-size setting renders expected screen coverage for sizes 16, 8, 4.
- **Important symbols/config:** `cogl_pipeline_set_point_size`, iterative point draw and geometric verification helper.
- **Dependencies:** Cogl point rendering and framebuffer pixel checks.
- **Integration role:** Baseline regression for point rasterization size control.
- **Risks:** Hardware-dependent max point size assumption.
- **Study notes:** Uses red clear and green points for high-contrast boundary checks.

## `sources/desktop/mutter/src/tests/cogl/conform/test-point-sprite-known-failure.c`
- **Purpose:** Same core as point-sprite test but intentionally marked known-failing in normal mode.
- **Important symbols/config:** `do_test(check_orientation,use_glsl)`, conditional `g_test_skip_printf("well known failure")` unless undefined mode.
- **Dependencies:** Point sprite coords enable API or GLSL snippet using `cogl_point_coord`.
- **Integration role:** Tracks unresolved point-sprite issues while preserving optional strict checks.
- **Risks:** Risk of silent long-term failure acceptance.
- **Study notes:** Also verifies disabling point-sprite coords makes sampled texcoord collapse to `0,0`.

## `sources/desktop/mutter/src/tests/cogl/conform/test-point-sprite.c`
- **Purpose:** Validates point sprite sampling and optional GLSL-based point coordinate path.
- **Important symbols/config:** Two tests (`/basic`, `/glsl`), 2x(1 or 2)-texture pattern encodes corner colors, checks sampled quadrants.
- **Dependencies:** Cogl point rendering, layer point-sprite coord enable, snippet hook for texture lookup.
- **Integration role:** Functional point-sprite conformance for standard and shader-driven implementations.
- **Risks:** Orientation-specific checks disabled here (`check_orientation=FALSE`) to reduce backend variance.
- **Study notes:** Includes control draw with sprites disabled to verify non-sprite behavior.

## `sources/desktop/mutter/src/tests/cogl/conform/test-premult.c`
- **Purpose:** Verifies premultiplied/unpremultiplied texture handling during creation and `set_region` updates.
- **Important symbols/config:** `MakeTextureFlags`, `cogl_texture_set_premultiplied`, many expected color pairs (`0xff00ff80` vs premult `0x80008080`).
- **Dependencies:** Cogl bitmap upload, pixel-format conversions, layer combine replace path.
- **Integration role:** Regression guard for alpha math correctness in upload/conversion code paths.
- **Risks:** Assumes deterministic conversion rounding; platform differences could surface.
- **Study notes:** Covers both internal-format decisions and incremental updates via `set_region`.

## `sources/desktop/mutter/src/tests/cogl/conform/test-primitive-and-journal.c`
- **Purpose:** Tests interaction between primitive draws and journaled rectangle draws, including modelview/clip restoration.
- **Important symbols/config:** Orthographic modelview in model matrix, two primitive strips, middle rectangle via journal, clip to bottom half.
- **Dependencies:** Cogl primitive APIs, clip stack, matrix state restoration around journal flush.
- **Integration role:** Ensures mixed draw paths preserve render state and ordering.
- **Risks:** Sensitive to clip/matrix restore bugs.
- **Study notes:** Final checks confirm three colored bands and clipped top half black.

## `sources/desktop/mutter/src/tests/cogl/conform/test-primitive.c`
- **Purpose:** Validates multiple primitive constructors (`p2`, `p3`, `p2c4`, `p2t2`, `p3t2`) and default attribute behavior.
- **Important symbols/config:** `test_prim_funcs[]`, expected color switches based on vertex color/texcoord usage.
- **Dependencies:** Cogl primitive creation variants, texture sampling defaults, pipeline color/texture layering.
- **Integration role:** API conformance for primitive constructors and attribute interpretation.
- **Risks:** Implicit default texcoord assumptions are backend-sensitive.
- **Study notes:** 2-pixel texture intentionally makes `s=1` sample a distinct texel color.

## `sources/desktop/mutter/src/tests/cogl/conform/test-read-texture-formats.c`
- **Purpose:** Tests `cogl_texture_get_data` conversions from RGBA8888 texture to many target pixel formats.
- **Important symbols/config:** Data-driven subtests via `g_test_add_data_func_full`, helpers for byte/short/int packing expectations.
- **Dependencies:** Cogl pixel format conversion and format string API.
- **Integration role:** Conversion correctness coverage for readback API.
- **Risks:** Contains known-failure logic for some `*_1010102` reads depending on vendor/undefined mode.
- **Study notes:** Uses one canonical texel `0x12,0x34,0x56,0x78` to make channel ordering errors obvious.

## `sources/desktop/mutter/src/tests/cogl/conform/test-readpixels.c`
- **Purpose:** Legacy Clutter-based readback test for offscreen and onscreen framebuffers plus BGR read format.
- **Important symbols/config:** Stage `after-paint` callback, identity projection/modelview override, grid color draws, `cogl_read_pixels` assertions.
- **Dependencies:** Clutter stage loop and old Cogl immediate-mode APIs.
- **Integration role:** Historical compatibility test; likely outside active Meson conformance list.
- **Risks:** Legacy API surface, async stage timing, and continuous redraw loop complexity.
- **Study notes:** Explicitly checks offscreen upside-down handling and restores saved viewport/matrices before exit.

