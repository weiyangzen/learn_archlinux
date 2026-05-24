# Research: sources/gaming/vkd3d-proton/tests/shaders/vrs/headers/vrs_depth_ps_fixed.h

Source group: `group-018409-5586fe6b5ad6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/shaders/vrs/headers/vrs.h`
- **Purpose:** Embeds a precompiled DXBC shader blob for VRS tests as `vrs_dxbc`.
- **Important symbols/config:** `vrs_code_dxbc[]`, `vrs_dxbc`, and the `UNUSED_ARRAY_ATTR` (`__GNUC__`-guarded) to suppress unused warnings.
- **Observed shader interface:** Blob strings show `SV_POSITION` input and `SV_Target` output; no resources/samplers are visible in this header.
- **Dependencies:** `DWORD`, `D3D12_SHADER_BYTECODE`, C compiler support for GCC attributes.
- **Integration role:** Included by test code to pass bytecode directly into D3D12 pipeline creation without runtime compilation.
- **Risks:** Opaque binary (hard to review), easy to desync from original HLSL, no inline provenance (compiler flags/profile/date absent).
- **Study notes:** If behavior is unclear, disassemble DXBC and annotate semantic/register mapping near this header.

## `sources/gaming/vkd3d-proton/tests/shaders/vrs/headers/vrs_depth_ps.h`
- **Purpose:** Depth-test pixel shader variants for VRS paths, with both DXBC and DXIL payloads.
- **Important symbols/config:** `vrs_depth_ps_code_dxbc[]`, `vrs_depth_ps_dxbc`, `vrs_depth_ps_code_dxil[]`, `vrs_depth_ps_dxil`.
- **Observed shader interface:** Semantic strings include `SV_Target` and `SV_Depth` outputs (depth-writing PS case).
- **Dependencies:** Same base D3D12 types; DXIL-capable runtime path additionally required for `*_dxil`.
- **Integration role:** Lets tests exercise both legacy (DXBC) and modern (DXIL) compilation/runtime paths for depth-writing fragment behavior.
- **Risks:** Depth export can change VRS behavior in drivers/runtimes; dual blobs increase maintenance burden.
- **Study notes:** Compare PSV/OSG metadata between DXBC and DXIL to ensure semantic parity.

## `sources/gaming/vkd3d-proton/tests/shaders/vrs/headers/vrs_depth_ps_fixed.h`
- **Purpose:** “Fixed” depth pixel shader variant, also provided in DXBC and DXIL.
- **Important symbols/config:** `vrs_depth_ps_fixed_code_dxbc[]`, `vrs_depth_ps_fixed_dxbc`, `vrs_depth_ps_fixed_code_dxil[]`, `vrs_depth_ps_fixed_dxil`.
- **Observed shader interface:** Output metadata shows `SV_Target`; unlike `vrs_depth_ps.h`, this variant does not expose `SV_Depth` output.
- **Dependencies:** D3D12 bytecode structures and compiler attribute guards.
- **Integration role:** Control/comparison shader for tests that need “no PS depth write” behavior versus explicit `SV_Depth` export.
- **Risks:** Easy to confuse with non-fixed variant due to similar naming and largely similar blobs.
- **Study notes:** Keep a small table in test docs: `depth_ps` (writes depth) vs `depth_ps_fixed` (no depth export).

## `sources/gaming/vkd3d-proton/tests/shaders/vrs/headers/vrs_depth_vs.h`
- **Purpose:** Vertex shader bytecode (DXBC + DXIL) used with depth-related VRS test pipelines.
- **Important symbols/config:** `vrs_depth_vs_code_dxbc[]`, `vrs_depth_vs_dxbc`, `vrs_depth_vs_code_dxil[]`, `vrs_depth_vs_dxil`.
- **Observed shader interface:** Includes `SV_VertexID` input and `SV_Position`-style output semantics; no resource bindings visible.
- **Dependencies:** D3D12 shader bytecode consumption and SM support for provided blobs.
- **Integration role:** Likely procedural geometry generation (from `SV_VertexID`) for deterministic test rasterization.
- **Risks:** Without source HLSL, intent of constants/math is non-obvious; regressions are hard to reason about from hex alone.
- **Study notes:** Disassemble and label vertex-id math (fullscreen tri/quad pattern, position/depth shaping) for future debugging.

## `sources/gaming/vkd3d-proton/tests/shaders/vrs/headers/vrs_image.h`
- **Purpose:** DXBC-only embedded shader for an image-oriented VRS test path.
- **Important symbols/config:** `vrs_image_code_dxbc[]`, `vrs_image_dxbc`, same `UNUSED_ARRAY_ATTR` pattern.
- **Observed shader interface:** Same visible semantic pattern as `vrs.h` (`SV_POSITION` -> `SV_Target`).
- **Dependencies:** Standard D3D12 shader bytecode typedefs.
- **Integration role:** Separate named include for image-related test cases, even though payload appears equivalent to another header.
- **Risks:** Apparent duplication with `vrs.h` can drift silently if one blob is updated and the other is not.
- **Study notes:** Consider tracking hash equality across these headers in CI to detect accidental divergence.

## `sources/gaming/vkd3d-proton/tests/shaders/vrs/headers/vrs_ps.h`
- **Purpose:** DXIL pixel shader for VRS semantics validation.
- **Important symbols/config:** `vrs_ps_code_dxil[]`, `vrs_ps_dxil`.
- **Observed shader interface:** Takes `SV_ShadingRate` as input and writes `SV_Target`.
- **Dependencies:** DXIL-capable D3D12 runtime/toolchain path; `BYTE` + `D3D12_SHADER_BYTECODE`.
- **Integration role:** Core fragment-stage validation that shading-rate semantic propagation reaches PS correctly.
- **Risks:** No DXBC fallback in this header; environments/tests expecting DXBC-only paths cannot use it directly.
- **Study notes:** Validate expected color/output mapping for each shading-rate enum to keep assertions readable.

## `sources/gaming/vkd3d-proton/tests/shaders/vrs/headers/vrs_vs.h`
- **Purpose:** DXIL vertex shader for VRS pipeline tests.
- **Important symbols/config:** `vrs_vs_code_dxil[]`, `vrs_vs_dxil`.
- **Observed shader interface:** Uses `SV_VertexID` input; outputs include `SV_Position` and `SV_ShadingRate`.
- **Dependencies:** DXIL support and D3D12 shader bytecode handling.
- **Integration role:** Produces per-primitive/per-vertex shading-rate data consumed downstream (paired with `vrs_ps.h`).
- **Risks:** Semantic-stage support for `SV_ShadingRate` can vary by driver/hardware tier; failures may be platform-specific.
- **Study notes:** Keep this paired with `vrs_ps` when tracing VRS semantic flow; mismatched VS/PS combinations can mask real issues.

