# Research: sources/gaming/vkd3d-proton/tests/shaders/copy/ps_resolve_setup_stencil.ps_5_0.hlsl

Source group: `group-018364-9c57aa695a7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/vkd3d-proton/tests/shaders/copy/ps_copy_sample_float.ps_5_0.hlsl`
- **Purpose**: Pixel shader test helper that fetches a single-channel float texel at the current pixel position and outputs it.
- **Important symbols/config**:
  - `Texture2D<float> t;` typed resource (float channel).
  - `SV_Position` input used as integer texel coords via `int2(position.x, position.y)`.
  - `SV_Target` float output.
- **Dependencies**: HLSL SM5.0 pixel stage semantics and typed texture load/indexing behavior.
- **Integration role**: Validates copy/readback paths for float textures in the test suite (likely checking exact sample fetch behavior).
- **Risks**:
  - Implicit float→int truncation for position coordinates.
  - Assumes position maps directly to texel space; viewport offsets/MSAA path differences could affect expectations.
- **Study notes**: This is a minimal “typed load by pixel coord” case; compare with uint variant to understand conversion expectations.

### FILE: `sources/gaming/vkd3d-proton/tests/shaders/copy/ps_copy_sample_uint.ps_5_0.hlsl`
- **Purpose**: Same pattern as float variant, but reads from `Texture2D<uint>` and converts to float output.
- **Important symbols/config**:
  - `Texture2D<uint> t;`
  - Explicit cast: `float(t[int2(...)])`.
  - `SV_Position` → integer coordinate indexing.
- **Dependencies**: Typed integer texture fetch and integer→float conversion rules in HLSL SM5.0.
- **Integration role**: Exercises copy/resolve correctness for unsigned integer texture data when routed through float render-target output.
- **Risks**:
  - Precision limits when uint values exceed exact float integer range.
  - Same coordinate truncation assumptions as float shader.
- **Study notes**: Useful for catching backend differences in typed uint sampling and numeric conversion.

### FILE: `sources/gaming/vkd3d-proton/tests/shaders/copy/ps_resolve_setup_rt.ps_5_0.hlsl`
- **Purpose**: Builds deterministic per-sample/per-pixel values across depth + multiple RT formats for resolve/copy validation.
- **Important symbols/config**:
  - `out_t` writes:
    - `SV_DEPTH` (`d`)
    - `SV_TARGET0` float (`f`)
    - `SV_TARGET1` uint (`u`)
    - `SV_TARGET2` int (`s`)
  - `SV_SampleIndex` drives per-sample variation.
  - Value formula: `(sample_id ^ 1) + 4 * uint(pos.x) + 16 * uint(pos.y)`.
- **Dependencies**: MSAA sample-index semantic, MRT/depth export in PS 5.0, integer/float conversions.
- **Integration role**: Canonical fixture generator so tests can verify resolve behavior consistently across depth/float/uint/sint outputs.
- **Risks**:
  - Relies on exact sample index behavior (`^ 1` toggling).
  - Position-to-integer assumptions may be sensitive to rasterization conventions.
- **Study notes**: The arithmetic encoding separates x/y/sample contributions, making mismatch diagnosis straightforward.

### FILE: `sources/gaming/vkd3d-proton/tests/shaders/copy/ps_resolve_setup_simple.ps_5_0.hlsl`
- **Purpose**: Minimal MSAA sample-based color pattern generator.
- **Important symbols/config**:
  - Input `SV_SampleIndex`.
  - Output `float4(sample_id / 2, sample_id / 2, sample_id / 2, 1.0f)`.
- **Dependencies**: Integer division semantics before float construction; MSAA sample index availability in pixel shader.
- **Integration role**: Simple resolve setup case for validating sample contribution behavior without MRT/depth complexity.
- **Risks**:
  - `sample_id / 2` is integer division (stepwise values), which may be misread as normalized float math.
- **Study notes**: Good baseline for checking that sample ID plumbing works end-to-end.

### FILE: `sources/gaming/vkd3d-proton/tests/shaders/copy/ps_resolve_setup_stencil.ps_5_0.hlsl`
- **Purpose**: Controls pixel coverage mask output for stencil/coverage-oriented resolve tests.
- **Important symbols/config**:
  - Constant buffer `sample_mask_t` at `register(b0)` with `uint sample_mask`.
  - Shader returns `SV_Coverage` directly from `sample_mask`.
- **Dependencies**: Constant buffer binding correctness and `SV_Coverage` write semantics in SM5.0.
- **Integration role**: Allows test harness to programmatically set coverage bits and validate pipeline handling of per-sample coverage/stencil interactions.
- **Risks**:
  - Incorrect CB binding/register setup will silently produce wrong coverage.
  - Behavior depends on sample count and hardware/API interpretation of coverage bits.
- **Study notes**: This shader is a control surface for sample-mask experiments rather than color/depth data generation.

