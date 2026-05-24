# Research: sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_prefer_16.h

Source group: `group-018396-b94fc3a96e0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_quad_vote.h`
- **Purpose:** Embeds precompiled DXIL for a compute shader test focused on quad vote behavior (inferred from filename).
- **Key symbols/config:** `cs_quad_vote_code_dxil[]` (DXBC/DXIL blob), `cs_quad_vote_dxil` (`D3D12_SHADER_BYTECODE` wrapper), `UNUSED_ARRAY_ATTR` guard for GCC.
- **Dependencies:** D3D12 types (`BYTE`, `D3D12_SHADER_BYTECODE`) and compiler attribute support.
- **Integration role:** Header-only shader asset consumed by test binaries without runtime compilation.
- **Risks:** Opaque bytecode is hard to review; semantic drift if source HLSL changes but blob is not regenerated.
- **Study notes:** Disassemble with DXIL tools to verify actual quad/vote intrinsics and expected wave/quad assumptions.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_raw_gather_16.h`
- **Purpose:** Precompiled compute shader for raw gather operations with 16-bit-oriented variant (inferred).
- **Key symbols/config:** `cs_raw_gather_16_code_dxil[]`, `cs_raw_gather_16_dxil`, local `UNUSED_ARRAY_ATTR`.
- **Dependencies:** Same D3D12 bytecode type dependencies; no local runtime logic.
- **Integration role:** One member of a precision/width test matrix (`16/32/64`) under SM advanced tests.
- **Risks:** Hardware/driver differences for typed/raw gather edge cases may be hidden inside blob behavior.
- **Study notes:** Compare disassembly against `*_32`/`*_64` variants to isolate data-width-specific ops.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_raw_gather_32.h`
- **Purpose:** 32-bit raw gather test shader bytecode (inferred from naming).
- **Key symbols/config:** `cs_raw_gather_32_code_dxil[]`, `cs_raw_gather_32_dxil`, GCC unused attribute macro.
- **Dependencies:** D3D12 bytecode container types and include context.
- **Integration role:** Baseline-width gather case in advanced shader conformance tests.
- **Risks:** Blob-only storage obscures instruction-level intent; easy to ship stale binaries.
- **Study notes:** Treat as generated artifact; verify via disassembly and cross-variant diffing.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_raw_gather_64.h`
- **Purpose:** 64-bit raw gather compute shader payload for advanced test coverage (inferred).
- **Key symbols/config:** `cs_raw_gather_64_code_dxil[]`, `cs_raw_gather_64_dxil`.
- **Dependencies:** Standard D3D12 shader bytecode typedefs/macros.
- **Integration role:** High-width gather stress case, likely targeting 64-bit data path correctness.
- **Risks:** 64-bit paths are more vendor-sensitive; failures can be hard to triage from raw bytes.
- **Study notes:** Prioritize this file when investigating 64-bit gather regressions.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_sample_cmp_level.h`
- **Purpose:** Precompiled compute shader testing sample-compare-at-level behavior (inferred).
- **Key symbols/config:** `cs_sample_cmp_level_code_dxil[]`, `cs_sample_cmp_level_dxil`.
- **Dependencies:** D3D12 bytecode wrapper, compiler attribute macro branch.
- **Integration role:** Covers comparison sampling semantics in compute context for SM advanced tests.
- **Risks:** Sampler/texture compare semantics are API-sensitive; bytecode-only form hides setup assumptions.
- **Study notes:** Confirm resource/sampler bindings and compare op usage via DXIL reflection/disassembly.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_unpack_s8_s16.h`
- **Purpose:** Signed unpack test from 8-bit source to 16-bit destination path (inferred).
- **Key symbols/config:** `cs_unpack_s8_s16_code_dxil[]`, `cs_unpack_s8_s16_dxil`.
- **Dependencies:** D3D12 shader bytecode types.
- **Integration role:** Part of signed unpack matrix (`s8->s16`, `s8->s32`) used for conversion correctness.
- **Risks:** Sign-extension bugs are subtle and may only appear on specific drivers.
- **Study notes:** Compare output expectations against `u8` variants to catch sign/zero extension mismatches.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_unpack_s8_s32.h`
- **Purpose:** Signed 8-bit to signed 32-bit unpack/conversion shader blob (inferred).
- **Key symbols/config:** `cs_unpack_s8_s32_code_dxil[]`, `cs_unpack_s8_s32_dxil`.
- **Dependencies:** D3D12 bytecode infrastructure.
- **Integration role:** Wider signed-conversion case in unpack validation suite.
- **Risks:** Potential stale artifact if regenerated shaders are not committed consistently.
- **Study notes:** Validate arithmetic conversion ops in disassembly, not just filename semantics.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_unpack_u8_u16.h`
- **Purpose:** Unsigned unpack path from 8-bit to 16-bit (inferred).
- **Key symbols/config:** `cs_unpack_u8_u16_code_dxil[]`, `cs_unpack_u8_u16_dxil`.
- **Dependencies:** D3D12 BYTE/bytecode types; GCC attribute compatibility macro.
- **Integration role:** Unsigned counterpart to signed unpack tests.
- **Risks:** Zero-extension handling can diverge from expected behavior on backend translation bugs.
- **Study notes:** Pair-review with `cs_unpack_s8_s16.h` for signedness-specific opcode differences.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_unpack_u8_u32.h`
- **Purpose:** Unsigned 8-bit to unsigned 32-bit unpack variant (inferred).
- **Key symbols/config:** `cs_unpack_u8_u32_code_dxil[]`, `cs_unpack_u8_u32_dxil`.
- **Dependencies:** Same shared shader bytecode conventions.
- **Integration role:** Completes unsigned unpack width matrix.
- **Risks:** Hardcoded blobs reduce readability and complicate quick correctness review.
- **Study notes:** Use shader reflection to confirm bindings and lane math when debugging unpack regressions.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_match.h`
- **Purpose:** Precompiled shader for wave match intrinsic behavior (inferred).
- **Key symbols/config:** `cs_wave_match_code_dxil[]`, `cs_wave_match_dxil`.
- **Dependencies:** SM advanced wave-op support expectations in runtime/device.
- **Integration role:** Validates subgroup/wave value matching semantics.
- **Risks:** Wave op behavior is hardware-dependent in width and scheduling; failures may be non-portable.
- **Study notes:** Check target shader model/wave-op capability negotiation in surrounding tests.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_multi_prefix.h`
- **Purpose:** DXIL blob for multi-prefix wave operations test (inferred).
- **Key symbols/config:** `cs_wave_multi_prefix_code_dxil[]`, `cs_wave_multi_prefix_dxil`.
- **Dependencies:** Requires wave-intrinsic-capable execution environment.
- **Integration role:** Exercises multiple prefix computations inside a wave for correctness/perf-sensitive semantics.
- **Risks:** Prefix ops can be sensitive to lane ordering assumptions.
- **Study notes:** Disassemble to verify whether inclusive/exclusive prefix forms match test intent.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_16.h`
- **Purpose:** Wave-size constrained shader variant targeting range 16 (inferred).
- **Key symbols/config:** `cs_wave_size_range_16_code_dxil[]`, `cs_wave_size_range_16_dxil`; PSV chunk indicates explicit wave-size metadata.
- **Dependencies:** Device/driver honoring wave-size control metadata.
- **Integration role:** Conformance test for fixed/min-max wave size policy.
- **Risks:** Unsupported wave-size constraints may cause compile/load/runtime mismatch across vendors.
- **Study notes:** Validate reported wave size at runtime against this blob’s expected range.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_16_32.h`
- **Purpose:** Wave-size range variant covering 16 to 32 lanes (inferred).
- **Key symbols/config:** `cs_wave_size_range_16_32_code_dxil[]`, wrapper bytecode symbol.
- **Dependencies:** Wave-size range feature support in driver/backend.
- **Integration role:** Mid-range constraint case between fixed 16 and fixed 32.
- **Risks:** Backend may clamp to native wave sizes, masking expected range behavior.
- **Study notes:** Compare observed lane count behavior with `_16`, `_32` and preferred variants.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_32.h`
- **Purpose:** Fixed/ranged wave size around 32-lane expectation (inferred).
- **Key symbols/config:** `cs_wave_size_range_32_code_dxil[]`, `cs_wave_size_range_32_dxil`.
- **Dependencies:** Same wave-size control path.
- **Integration role:** Common GPU-native case for many architectures.
- **Risks:** False confidence if runtime silently substitutes different wave size.
- **Study notes:** Ensure tests explicitly assert actual wave width, not only shader load success.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_64.h`
- **Purpose:** Wave-size range variant targeting 64 (inferred).
- **Key symbols/config:** `cs_wave_size_range_64_code_dxil[]`, bytecode wrapper symbol.
- **Dependencies:** 64-lane wave support and honoring of DXIL metadata.
- **Integration role:** High-lane-count coverage for subgroup behavior.
- **Risks:** Many platforms default to smaller waves; this can produce portability failures.
- **Study notes:** Useful for catching wave-op assumptions that only break at larger widths.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_64_128.h`
- **Purpose:** Large wave-size range variant (64–128 inferred from filename).
- **Key symbols/config:** `cs_wave_size_range_64_128_code_dxil[]`, `cs_wave_size_range_64_128_dxil`.
- **Dependencies:** Extended wave-size range support; likely niche hardware capability.
- **Integration role:** Stresses upper wave-size metadata handling in runtime translation layer.
- **Risks:** 128-lane support is uncommon; test may be skipped/fail depending on platform.
- **Study notes:** Confirm skip/xfail policy in harness for unsupported hardware.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_8_16.h`
- **Purpose:** Small wave-size range variant (8–16 inferred).
- **Key symbols/config:** `cs_wave_size_range_8_16_code_dxil[]`, bytecode wrapper.
- **Dependencies:** Ability to request low wave sizes.
- **Integration role:** Low-lane edge case for subgroup logic.
- **Risks:** Some backends may never realize wave size 8; semantics may be effectively tested at 16 only.
- **Study notes:** Distinguish “preferred” vs “required range” behavior in test assertions.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_prefer_16.h`
- **Purpose:** Wave-size preference hint toward 16 lanes (inferred).
- **Key symbols/config:** `cs_wave_size_range_prefer_16_code_dxil[]`, `cs_wave_size_range_prefer_16_dxil`.
- **Dependencies:** Runtime interpreting preference metadata versus strict range metadata.
- **Integration role:** Tests soft preference handling separately from hard constraints.
- **Risks:** Preference can be ignored by drivers; tests must account for non-binding behavior.
- **Study notes:** Review harness logic to ensure expected fallback wave sizes are accepted.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_prefer_32.h`
- **Purpose:** Wave-size preference hint toward 32 lanes (inferred).
- **Key symbols/config:** `cs_wave_size_range_prefer_32_code_dxil[]`, wrapper symbol.
- **Dependencies:** Same preference metadata path.
- **Integration role:** Midpoint preference case complementing prefer-16 and prefer-64.
- **Risks:** Ambiguity between requested and effective wave size can obscure regressions.
- **Study notes:** Pair with runtime wave-size query instrumentation during test runs.

## `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_wave_size_range_prefer_64.h`
- **Purpose:** Wave-size preference hint toward 64 lanes (inferred).
- **Key symbols/config:** `cs_wave_size_range_prefer_64_code_dxil[]`, `cs_wave_size_range_prefer_64_dxil`.
- **Dependencies:** Platform wave-op capability and preference interpretation.
- **Integration role:** High-lane preferred scenario for scheduler/subgroup behavior validation.
- **Risks:** On platforms without 64-lane waves, behavior may diverge while still being valid.
- **Study notes:** Use this file to test preference negotiation logic rather than strict conformance to 64.

