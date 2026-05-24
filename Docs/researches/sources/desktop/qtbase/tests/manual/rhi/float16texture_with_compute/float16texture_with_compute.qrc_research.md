# Research: sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/float16texture_with_compute.qrc

Source group: `group-017286-fc8edad1e1a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/CMakeLists.txt`
- Purpose: Defines the Qt internal manual test target `float16texture_with_compute` for CMake-based builds.
- Important symbols/configuration: `qt_internal_add_manual_test(...)` with `GUI`, source `float16texture_with_compute.cpp`, and link libs `Qt::Gui` + `Qt::GuiPrivate`; `qt_internal_add_resource(...)` bundles PNG + precompiled shader assets.
- Dependencies: Qt internal CMake API, `Qt::GuiPrivate`, shared assets from `../shared`, local `.qsb` compute shaders.
- Integration role: Primary build definition for the manual RHI test in Qt’s CMake flow.
- Risks: Build assumes `.qsb` files already exist; relative paths to `../shared` can break if moved.
- Study notes: Mirrors `.pro`/`.qrc` intent for qmake compatibility; resource aliases normalize runtime paths.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/buildshaders.bat`
- Purpose: Compiles compute GLSL shaders into Qt shader packs (`.qsb`).
- Important symbols/configuration: `qsb --glsl "430,310 es" --hlsl 50 --msl 12 ...` for cross-API targets.
- Dependencies: `qsb` tool, `load.comp`, `prefilter.comp`.
- Integration role: Regeneration step for shader binaries consumed by C++/resource system.
- Risks: Windows-only script; stale `.qsb` if script is not rerun after shader edits.
- Study notes: Target set implies intended portability across desktop GL, GLES, D3D11-style HLSL, and Metal.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/float16texture_with_compute.cpp`
- Purpose: Manual QRhi test that converts RGBA8 texture data to RGBA16F via compute, generates mip chain via compute prefiltering, then renders textured quad to validate results.
- Important symbols/configuration: global state struct `d`; `MAX_MIP_LEVELS`; `recordUploadThenFilterFloat16TextureWithCompute`; `customInit/customRender/customRelease`; compute resources (`computeUBuf_*`, `computeBindings_*`, `computePipeline_*`); graphics resources (`vbuf/ibuf/ubuf/srb/ps/sampler`).
- Dependencies: `../shared/examplefw.h` framework (`Window`, `m_r`, `m_sc`, `m_rp`), QRhi APIs, resource shaders (`:/load.comp.qsb`, `:/prefilter.comp.qsb`, shared texture shaders), resource image `:/qt256.png`.
- Integration role: End-to-end exercise of QRhi compute + graphics interop and implicit synchronization/barrier correctness.
- Risks: Assumes compute + `RGBA16F` support (`qFatal` otherwise); fixed `MAX_MIP_LEVELS` guard; dispatch sizing is fragile (load path assumes dimensions divisible by 16, prefilter path appears heavily over-dispatched and relies on shader bounds checks).
- Study notes: Scale animation intentionally forces sampling across mip levels, making mip-generation artifacts visible.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/float16texture_with_compute.pro`
- Purpose: qmake project definition for the same manual test.
- Important symbols/configuration: `QT += gui-private`, source list, `RESOURCES = float16texture_with_compute.qrc`.
- Dependencies: qmake build system, Qt GUI private module.
- Integration role: Legacy/alternate build path parallel to CMake.
- Risks: Must stay consistent with CMake resource/source lists.
- Study notes: Minimal wrapper; most behavior lives in C++ and shaders.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/float16texture_with_compute.qrc`
- Purpose: Embeds shader binaries and image into Qt resource system.
- Important symbols/configuration: `<file>` entries for `load.comp.qsb`, `prefilter.comp.qsb`; aliases for shared shaders/image.
- Dependencies: Generated `.qsb` files and shared resource files.
- Integration role: Enables runtime `:/...` lookups used in `customInit`.
- Risks: Resource alias/path mismatch will fail shader/image loads at runtime.
- Study notes: Alias names match C++ lookup strings exactly.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/load.comp`
- Purpose: Compute shader for base-level texture conversion/copy from `rgba8` input image to `rgba16f` output image.
- Important symbols/configuration: `local_size_x/y = 16`; bindings: `0` UBO (`uvec3 numWorkGroups`), `1` input `image2D rgba8`, `2` output `image2D rgba16f`.
- Dependencies: Correct descriptor bindings from C++, `qsb` cross-compilation.
- Integration role: First compute stage populating mip level 0 of float16 texture.
- Risks: Correctness depends on host-provided bounds in UBO; dispatch-grid/size mismatch can skip work or overrun without guard.
- Study notes: UBO workaround exists because `gl_NumWorkGroups` is not portable to HLSL backend.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/load.comp.qsb`
- Purpose: Precompiled Qt shader package for `load.comp`.
- Important symbols/configuration: Binary artifact (not human-readable in source form).
- Dependencies: Produced by `qsb`; consumed by `getShader(":/load.comp.qsb")`.
- Integration role: Runtime shader payload used by `computePipeline_load`.
- Risks: Drift from `load.comp` if not regenerated; opaque diffs hinder review.
- Study notes: Treat as generated artifact; review source `.comp` for logic.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/prefilter.comp`
- Purpose: Compute shader that generates lower mip levels from previous level using a wrapped 5x5 filter.
- Important symbols/configuration: `wrapMod`, `getWrappedCoords`, 25-tap accumulation loop, same UBO pattern (`numWorkGroups`) and image load/store bindings.
- Dependencies: C++ must bind previous mip as input and current mip as output per dispatch.
- Integration role: Iterative mip-chain construction for float16 texture.
- Risks: Performance-heavy kernel; wrapping math is nontrivial and easy to regress; relies on host dispatch/UBO coherence.
- Study notes: Filter PDF uses `1/(1+2*r^2)` scaled by `1/4.71238898`; appears adapted from Qt Quick 3D prefilter logic.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/float16texture_with_compute/prefilter.comp.qsb`
- Purpose: Precompiled Qt shader package for `prefilter.comp`.
- Important symbols/configuration: Binary generated output.
- Dependencies: `qsb` toolchain and source shader.
- Integration role: Runtime payload for `computePipeline_prefilter`.
- Risks: Same generated-artifact drift risk as `load.comp.qsb`.
- Study notes: Any behavioral investigation should start from `prefilter.comp`, not this binary blob.

