# Research: sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/metal_enabled_tessellation_v7.tese.qsb

Source group: `group-016267-ef787ec3badd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/color_all_v5.vert.qsb`
- **Purpose**: Version-5 vertex shader pack used to test multi-backend variant generation, especially batchable vertex variants.
- **Important symbols/config**: In `tst_qshader::genVariants()`, expected `qsbVersion == 5`, `availableShaders().size() == 12` (`6` backends x normal+batchable variants). Batchable GLSL variants must contain `_qt_order * ` in shader source.
- **Dependencies**: Consumed by `QShader::fromSerialized`; assertions live in `tst_qshader.cpp`. Likely derived from `data_src/color.vert`.
- **Integration role**: Regression guard for `QShaderKey::sourceVariant()` behavior and backend coverage (SPIR-V, GLSL variants, HLSL, MSL).
- **Risks**: Binary fixture is opaque; backend codegen changes can break expectations even if runtime rendering is fine.
- **Study notes**: Pair with `color_spirv_v5.vert.qsb` to separate “single-target metadata correctness” from “cross-target variant matrix correctness”.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/color_spirv_v5.vert.qsb`
- **Purpose**: Minimal v5 SPIR-V-only vertex fixture for compile-check and description/introspection tests.
- **Important symbols/config**: Tests assert `entryPoint == "main"`, inputs `(location 0: position vec4, location 1: color vec3)`, output `(location 0: v_color vec3)`, uniform block `buf/ubuf` at binding/set `0`, members `mvp(mat4, offset 0, size 64)` and `opacity(float, offset 64, size 4)`.
- **Dependencies**: Used by `simpleCompileCheckResults()`, implicit-sharing tests, and comparison paths in `tst_qshader.cpp`.
- **Integration role**: Canonical metadata baseline for v5 serialization/deserialization and `QShaderDescription` consistency.
- **Risks**: Any layout/offset drift in reflection output causes hard test failures; tightly coupled to std140-style packing assumptions.
- **Study notes**: Closely matches `data_src/color.vert` semantics and is a good reference for expected reflected uniform layout.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/metal_enabled_tessellation_v7.frag.qsb`
- **Purpose**: Fragment-stage companion fixture for v7 “Metal-enabled tessellation” pack.
- **Important symbols/config**: `tst_qshader::loadV7()` verifies validity and `qsbVersion == 7` for this file.
- **Dependencies**: Part of the same tessellation test group as `.vert/.tesc/.tese`.
- **Integration role**: Ensures fragment stage can coexist in the v7 tessellation-era serialization format.
- **Risks**: Coverage for this file is shallow (validity/version only), so semantic regressions in fragment I/O/resources may go undetected.
- **Study notes**: Treat as completeness fixture in the tessellation suite rather than deep reflection fixture.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/metal_enabled_tessellation_v7.tesc.qsb`
- **Purpose**: Tessellation control shader fixture validating v7 tessellation metadata and Metal-specific extras.
- **Important symbols/config**: Expected `availableShaders().size() == 5`, `tessellationOutputVertexCount == 3`; builtin ordering checks for input (`Position`, `InvocationId`) and output (`Position`, `TessLevelOuter`, `TessLevelInner`); output vars include `outColor` (per-vertex), `stuff` and `more_stuff` (per-patch). For MSL, `nativeShaderInfo(...).extraBufferBindings.size() == 5`.
- **Dependencies**: `tst_qshader::loadV7()` plus native-shader-info reflection paths.
- **Integration role**: Critical regression guard for tessellation reflection and Metal backend binding augmentation.
- **Risks**: Builtin sort/order assumptions are strict; backend reflection implementation changes can break tests.
- **Study notes**: This is the densest tessellation metadata fixture in the group; use it as the primary reference for TCS reflection expectations.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/metal_enabled_tessellation_v7.tese.qsb`
- **Purpose**: Tessellation evaluation shader fixture for v7 tessellation mode/winding/partitioning and resource mapping checks.
- **Important symbols/config**: Expected `availableShaders().size() == 5`; tessellation config: `Triangles`, `Ccw`, `FractionalOdd`; input builtins order includes `Position`, `TessLevelOuter`, `TessLevelInner`, `TessCoord`. MSL native map expected size `1` with binding `0 -> (0, -1)`.
- **Dependencies**: `tst_qshader::loadV7()` and native resource binding mapping logic.
- **Integration role**: Verifies TE-stage reflection fidelity and MSL binding translation behavior in v7.
- **Risks**: Resource map tuple semantics are backend-specific; fragile across backend translator updates.
- **Study notes**: Good companion to `.tesc` for understanding how per-stage tessellation metadata differs.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/metal_enabled_tessellation_v7.vert.qsb`
- **Purpose**: Vertex-stage fixture for v7 tessellation pipeline with Metal “vertex-as-compute” variants.
- **Important symbols/config**: Expected `availableShaders().size() == 8`; description has `2` inputs, position builtin output, and user output `v_color`. MSL variant presence includes normal plus `NonIndexedVertexAsComputeShader`, `UInt16IndexedVertexAsComputeShader`, and `UInt32IndexedVertexAsComputeShader` (all non-empty).
- **Dependencies**: `tst_qshader::loadV7()` variant and description checks.
- **Integration role**: Guards new v7 variant dimensions used by Metal/tessellation-related vertex processing paths.
- **Risks**: Variant-key matrix is easy to regress when adding/removing backend permutations.
- **Study notes**: This file is the key evidence that v7 adds more than simple backend/version combinations.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/storage_buffer_info_v8.comp.qsb`
- **Purpose**: Compute-stage v8 fixture focused on storage-buffer reflection metadata.
- **Important symbols/config**: Expected backend keys: SPIR-V, MSL 1.2, HLSL 5.0, GLSL ES 3.10, GLSL 4.30 (`5` total). Reflection checks: one storage block, `runtimeArrayStride == 4`, qualifiers include `WriteOnly | Restrict`.
- **Dependencies**: `tst_qshader::loadV8()` and `QShaderDescription::storageBlocks()`.
- **Integration role**: Regression guard for v8 serialization additions around storage-buffer qualifiers/stride.
- **Risks**: High sensitivity to reflection/qualifier flag handling across compilers and backends.
- **Study notes**: Use this as the primary fixture for post-v7 (`qsbVersion 8`) metadata evolution.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/texture_all_v4.frag.qsb`
- **Purpose**: Legacy v4 fragment fixture with broad backend coverage and rich metadata checks.
- **Important symbols/config**: Expected `availableShaders().size() == 7`: SPIR-V, MSL12, HLSL50, GLSL ES100, GLSL120/150/330. Description checks: input `qt_TexCoord` vec2, output `fragColor` vec4, uniform block `buf/ubuf` with `qt_Matrix` + `opacity`. MSL resource mapping expected (`binding 0 -> buffer0`, `binding 1 -> texture0/sampler0`), GLSL map empty.
- **Dependencies**: Used across many tests: serialization/deserialization, key sorting, comparison, description serialization, resource mapping.
- **Integration role**: Core regression anchor for old-format (`qsbVersion 4`) compatibility and reflection stability.
- **Risks**: Because this single fixture drives many assertions, subtle format/backend changes can create broad test fallout.
- **Study notes**: Semantics align with `data_src/texture.frag`; this is the most cross-cutting fixture in the suite.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data/texture_sep_v6.frag.qsb`
- **Purpose**: v6 fragment fixture testing separate textures/samplers and per-backend combination mapping behavior.
- **Important symbols/config**: Expected `availableShaders().size() == 6` (SPIR-V, MSL12, HLSL50, GLSL ES100/120/150). Native resource maps for HLSL/MSL each size `4` with empty separate-to-combined list. For GLSL variants, separate-to-combined mapping list size `2`.
- **Dependencies**: `tst_qshader::loadV6WithSeparateImagesAndSamplers()`; source analog exists in `data_src/texture_sep.frag` (bindings 1..4).
- **Integration role**: Guards translation of separate image/sampler models across backend APIs with different binding models.
- **Risks**: Backend-specific sampler binding semantics are fragile; easy regression point when updating translators.
- **Study notes**: Compare against `texture_all_v4.frag.qsb` to see evolution from combined sampler model (v4) to separate-resource-aware model (v6).

