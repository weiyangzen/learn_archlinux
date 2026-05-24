# Research: sources/desktop/qtbase/tests/manual/rhi/shared/bwqt224_64_nomips.dds

Source group: `group-017305-85a5f65a30af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/REUSE.toml`
- **Purpose:** REUSE license metadata for this shared test folder.
- **Important symbols/config:** `version = 1`; one `[[annotations]]` entry targets `cube.h` with `precedence = "closest"`, Apache-2.0, and Khronos/Valve/LunarG copyright lines.
- **Dependencies:** REUSE/SPDX tooling.
- **Integration role:** Ensures license scanners classify `cube.h` correctly despite being third-party-origin geometry data.
- **Risks:** If `cube.h` changes path/name, annotation may no longer match.
- **Study notes:** This file is compliance-only; no runtime effect.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/buildshaders.bat`
- **Purpose:** Windows batch script to compile GLSL sources into Qt shader packs (`.qsb`).
- **Important symbols/config:** Uses `qsb` with target sets: GLSL (`100 es,120,150` or `310 es,150`), HLSL 5.0, MSL 1.2; compiles `color`, `texture`, `texture_ms4`, `texture_arr`.
- **Dependencies:** Qt Shader Baker (`qsb`) in PATH; source `.vert/.frag` files.
- **Integration role:** Produces cross-API shader artifacts consumed by QRhi examples/tests.
- **Risks:** Stale `.qsb` files if sources change without rerunning script.
- **Study notes:** `texture_ms4.frag` needs newer GLSL target (`310 es`) due multisample texture APIs.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/bwqt224_64.png`
- **Purpose:** PNG texture asset (likely grayscale/alpha test image).
- **Important symbols/config:** Embedded metadata shows paint.net origin; dimensions appear 224x64.
- **Dependencies:** Loaded via Qt image IO when uncompressed texture path is tested.
- **Integration role:** Baseline image counterpart to DDS compressed variant.
- **Risks:** Binary asset; visual regressions are hard to diff in code review.
- **Study notes:** Useful for comparing compressed BC1 output vs original PNG rendering.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/bwqt224_64_nomips.dds`
- **Purpose:** BC1/DXT1 compressed DDS texture without mipmaps.
- **Important symbols/config:** DDS header indicates `DXT1`; naming suggests 224x64, `nomips` implies single level.
- **Dependencies:** Parsed by `loadBC1()` in `dds_bc1.h`.
- **Integration role:** Validates BC1 upload path for non-mipped textures.
- **Risks:** If loader assumes mip count >0, single-level edge handling matters.
- **Study notes:** Pair with `bc1size()` math to verify expected byte length.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/color.frag`
- **Purpose:** Fragment shader for vertex-colored geometry with global opacity.
- **Important symbols/config:** `layout(location=0) in vec3 v_color`; UBO `buf` contains `mat4 mvp`, `float opacity`; output premultiplied alpha `vec4(v_color * opacity, opacity)`.
- **Dependencies:** Matching vertex shader output and UBO layout.
- **Integration role:** Minimal color pipeline test across backends.
- **Risks:** Premultiplied output requires matching blend state assumptions.
- **Study notes:** UBO includes `mvp` though fragment stage only uses `opacity` (layout compatibility across stages).

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/color.frag.qsb`
- **Purpose:** Serialized Qt shader package generated from `color.frag`.
- **Important symbols/config:** Binary container produced by `qsb` for multiple backends/languages.
- **Dependencies:** Loaded through `QShader::fromSerialized()` (`getShader()` in framework).
- **Integration role:** Runtime shader input for QRhi pipelines.
- **Risks:** Can get out of sync with GLSL source.
- **Study notes:** Treat as build artifact; regenerate instead of hand-editing.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/color.vert`
- **Purpose:** Vertex shader for colored geometry transform.
- **Important symbols/config:** Inputs `position` (loc 0), `color` (loc 1); outputs `v_color`; UBO `buf { mat4 mvp; float opacity; }`.
- **Dependencies:** Vertex buffer layout and same UBO definition as fragment shader.
- **Integration role:** Common transform/color stage in simple RHI samples.
- **Risks:** Attribute location mismatches break rendering silently.
- **Study notes:** `opacity` is unused here but kept for shared block layout consistency.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/color.vert.qsb`
- **Purpose:** Serialized shader package for `color.vert`.
- **Important symbols/config:** Multi-target compiled artifact from `qsb`.
- **Dependencies:** QRhi pipeline shader stage loading.
- **Integration role:** Backend-neutral vertex stage asset.
- **Risks:** Stale artifact if source changes.
- **Study notes:** Rebuilt by `buildshaders.bat`.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/cube.h`
- **Purpose:** Static cube mesh data used by manual RHI tests.
- **Important symbols/config:** `static const float cube[]` includes positions (6 faces × 2 triangles), UVs, and normals; comment notes normals added by Qt.
- **Dependencies:** Consumer code must know packing/order (positions then UVs then normals).
- **Integration role:** Shared geometry source for textured/lighted cube demos.
- **Risks:** Easy to misinterpret stride/offsets since data is monolithic flat array.
- **Study notes:** License provenance is external (Khronos sample lineage), tracked in `REUSE.toml`.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/dds_bc1.h`
- **Purpose:** Minimal DDS BC1 loader utility for manual tests.
- **Important symbols/config:** `DDS_MAGIC`, `DDS_PIXELFORMAT`, `DDS_HEADER`, `FOURCC`, `bc1size()`, `loadBC1()`.
- **Dependencies:** QtCore/QtGui types (`QFile`, `QSize`, `QByteArrayList`, `qWarning`, `qMax`).
- **Integration role:** Reads BC1 mip chains into per-level byte arrays for QRhi texture uploads.
- **Risks:** Limited validation (no robust short-read checks, no endian handling, assumes valid `mipMapCount`); only supports `DXT1`.
- **Study notes:** `bc1size()` block math is the key for level byte sizes (4x4 blocks, 8 bytes each).

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/examplefw.h`
- **Purpose:** Shared manual-test framework wrapping QRhi window lifecycle, backend selection, and render loop.
- **Important symbols/config:** `GraphicsApi` enum/global flags; `Window` class with `customInit/customRender/customRelease`; CLI options for backend, software adapter, transparent surface, core GL profile, self-destruct; optional macros (`EXAMPLEFW_IMGUI`, `EXAMPLEFW_BEFORE_FRAME`, etc.).
- **Dependencies:** Qt GUI stack, `rhi/qrhi.h`, optional Vulkan/Metal/D3D/OpenGL support, optional ImGui bridge.
- **Integration role:** Core harness used by multiple manual RHI samples so each sample only implements custom rendering logic.
- **Risks:** Global mutable config; backend-specific behavior divergence; resize/expose/swapchain edge cases; frame loop depends on `requestUpdate()`/NoVSync path.
- **Study notes:** Critical lifecycle points are `init()`, `resizeSwapChain()`, `render()`, `releaseSwapChain()`, and final cleanup after `app.exec()`.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/qt256.png`
- **Purpose:** 256x256 PNG texture asset.
- **Important symbols/config:** Contains Adobe metadata; likely source image for compressed DDS variant.
- **Dependencies:** Qt image loaders.
- **Integration role:** Uncompressed texture reference for comparison/testing.
- **Risks:** Binary-only diffs; metadata noise can change without visual change.
- **Study notes:** Good baseline for validating BC1 quality/mipmap behavior.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/qt256_bc1_9mips.dds`
- **Purpose:** BC1/DXT1 DDS texture with mip chain.
- **Important symbols/config:** Name and header indicate 256x256 with 9 mip levels.
- **Dependencies:** `loadBC1()` and downstream QRhi texture upload code.
- **Integration role:** Exercises compressed texture + mipmapped sampling path.
- **Risks:** Loader relies on correct `mipMapCount`; malformed files may partially load silently.
- **Study notes:** Useful for mip transition and LOD behavior tests.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture.frag`
- **Purpose:** Fragment shader for 2D texture sampling.
- **Important symbols/config:** UBO `buf { mat4 mvp; int flip; }`; sampler `sampler2D tex`; outputs premultiplied alpha `vec4(c.rgb * c.a, c.a)`.
- **Dependencies:** `texture.vert` varyings and matching binding slots (`UBO=0`, sampler=1).
- **Integration role:** Standard textured rendering path for manual tests.
- **Risks:** Premultiplied output requires consistent blending setup.
- **Study notes:** `mvp/flip` are declared for block compatibility though unused in fragment stage.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture.frag.qsb`
- **Purpose:** Serialized shader package for `texture.frag`.
- **Important symbols/config:** Generated multi-backend binary.
- **Dependencies:** `QShader::fromSerialized`.
- **Integration role:** Runtime fragment stage asset.
- **Risks:** Source/artifact drift.
- **Study notes:** Regenerate via `qsb` when GLSL changes.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture.vert`
- **Purpose:** Vertex shader for textured geometry with optional Y flip.
- **Important symbols/config:** Inputs `position`, `texcoord`; UBO includes `mvp`, `flip`; if `flip != 0`, inverts `v_texcoord.y`.
- **Dependencies:** Matching UBO layout and vertex attribute bindings.
- **Integration role:** Handles coordinate convention differences across sources/backends.
- **Risks:** Incorrect `flip` usage causes upside-down textures.
- **Study notes:** Explicit copy `vec2(texcoord.x, texcoord.y)` keeps data flow obvious for debugging.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture.vert.qsb`
- **Purpose:** Serialized shader package for `texture.vert`.
- **Important symbols/config:** Multi-target compiled artifact.
- **Dependencies:** QRhi shader stage loading.
- **Integration role:** Cross-API vertex stage distribution.
- **Risks:** Stale artifact if not rebuilt.
- **Study notes:** Tied to `buildshaders.bat` configuration.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture_arr.frag`
- **Purpose:** Fragment shader sampling from a texture array layer.
- **Important symbols/config:** UBO fields `mvp`, `flip`, `array_index`; samples `sampler2DArray texArr` with `vec3(v_texcoord, float(array_index))`; premultiplied-alpha output.
- **Dependencies:** `texture_arr.vert` varying/UBO compatibility; array texture bound at slot 1.
- **Integration role:** Tests array-texture support in QRhi backends.
- **Risks:** Out-of-range `array_index` handling depends on API/driver behavior.
- **Study notes:** Uses anonymous uniform block (members are global names).

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture_arr.frag.qsb`
- **Purpose:** Serialized shader package for `texture_arr.frag`.
- **Important symbols/config:** Generated binary for multiple graphics APIs.
- **Dependencies:** Runtime `QShader` loading.
- **Integration role:** Array-texture fragment stage artifact.
- **Risks:** Drift vs source.
- **Study notes:** Must be regenerated if block layout or bindings change.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture_arr.vert`
- **Purpose:** Vertex shader companion for array-texture rendering.
- **Important symbols/config:** UBO has `mvp`, `flip`, `array_index`; applies optional Y flip and transforms position.
- **Dependencies:** Vertex attributes and uniform layout matching fragment shader/CPU-side UBO.
- **Integration role:** Supplies coordinates and transform for array-layer sampling pipeline.
- **Risks:** `std140` packing for mixed `mat4` + `int`s must match host struct alignment.
- **Study notes:** Anonymous block style differs from `texture.vert` but is functionally equivalent.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture_arr.vert.qsb`
- **Purpose:** Serialized shader package for `texture_arr.vert`.
- **Important symbols/config:** qsb-generated binary artifact.
- **Dependencies:** QRhi pipeline creation and shader loading path.
- **Integration role:** Backend-independent vertex stage for array-texture tests.
- **Risks:** Stale generated file.
- **Study notes:** Rebuild with same target matrix as other shaders.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture_ms4.frag`
- **Purpose:** Fragment shader for manual resolve of 4x multisample texture.
- **Important symbols/config:** Uses `sampler2DMS tex`; computes integer texel coord from `textureSize(tex) * v_texcoord`; averages samples 0..3; outputs premultiplied alpha.
- **Dependencies:** MSAA texture with exactly 4 samples; compatible vertex stage/UBO.
- **Integration role:** Tests multisample texture fetch path independent of fixed-function resolve.
- **Risks:** Assumes 4 samples hard-coded; coordinate edge behavior depends on `floor` and input UVs.
- **Study notes:** Explains why build script uses higher GLSL targets for this shader.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/texture_ms4.frag.qsb`
- **Purpose:** Serialized shader package for `texture_ms4.frag`.
- **Important symbols/config:** qsb-generated multi-backend artifact, with feature set for MS textures.
- **Dependencies:** QShader loading and backend support for equivalent MS fetch ops.
- **Integration role:** Runtime shader for MSAA sampling test.
- **Risks:** Backend translation limits can differ (especially older/mobile targets).
- **Study notes:** Keep synchronized with `texture_ms4.frag` and its target profile requirements.

