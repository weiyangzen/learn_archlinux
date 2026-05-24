# Research: sources/gaming/vkd3d-proton/tests/shaders/descriptors/headers/undefined_descriptor_heap_mismatch_types_srv_tex.h

Source group: `group-018369-b910ce87861a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/headers/broken_table.h`
- **Purpose:** Encodes a deliberately broken descriptor-table shader payload to validate error handling paths.
- **Important symbols/config:** `broken_table_code_dxbc[]`, `broken_table_dxbc`; GCC-only `UNUSED_ARRAY_ATTR` wrapper avoids unused warnings.
- **Dependencies:** `DWORD`, `D3D12_SHADER_BYTECODE`, `sizeof`; compiler preprocessor branch for `__GNUC__`.
- **Integration role:** Included by descriptor tests that need a known-invalid shader binary without runtime compilation.
- **Risks:** Bytecode is opaque; accidental edits are hard to review and may invalidate the intended “broken” pattern.
- **Study notes:** Treat as generated artifact; verify behavior through test assertions, not manual opcode interpretation.

### `.../copy_descriptors.h`
- **Purpose:** Shader fixture for descriptor-copy behavior across multiple descriptor types/offsets.
- **Important symbols/config:** `copy_descriptors_code_dxbc[]`, `copy_descriptors_dxbc`; many immediate constants imply indexed copy/read/write checks.
- **Dependencies:** Same D3D12 bytecode container pattern as other headers.
- **Integration role:** Drives regression tests for descriptor copy correctness and layout translation in vkd3d-proton.
- **Risks:** Large blob increases merge-conflict and drift risk when regenerated from different toolchains.
- **Study notes:** Pair with test case names to map which constants correspond to each expected copied value.

### `.../copy_descriptors_range_sizes.h`
- **Purpose:** Validates descriptor copy behavior when source/destination ranges differ in size.
- **Important symbols/config:** `copy_descriptors_range_sizes_code_dxbc[]`, `copy_descriptors_range_sizes_dxbc`.
- **Dependencies:** D3D12 bytecode wrapper; fixed compiled DXBC payload.
- **Integration role:** Helps ensure range truncation/expansion rules are consistent with D3D12 semantics.
- **Risks:** Semantics are encoded in bytecode constants, not self-documenting source HLSL.
- **Study notes:** Compare against `copy_descriptors.h` to isolate “range-size” deltas.

### `.../custom_border_color.h`
- **Purpose:** Tests sampler custom border color sampling behavior.
- **Important symbols/config:** `custom_border_color_code_dxbc[]`, `custom_border_color_dxbc`; constants suggest explicit border-color sample path.
- **Dependencies:** D3D12 shader bytecode types/macros.
- **Integration role:** Verifies Vulkan sampler translation preserves D3D12 border-color semantics.
- **Risks:** Border-color edge behavior is driver-sensitive; failures may be backend-specific.
- **Study notes:** Read alongside swizzle variant to see channel-mapping expectations.

### `.../custom_border_color_swizzle.h`
- **Purpose:** Border-color test variant with channel swizzle interactions.
- **Important symbols/config:** `custom_border_color_swizzle_code_dxbc[]`, `custom_border_color_swizzle_dxbc`.
- **Dependencies:** Same static DXBC container pattern.
- **Integration role:** Catches errors where border color is correct but component remap/swizzle is wrong.
- **Risks:** Easy to regress when optimizing sampler format conversion paths.
- **Study notes:** Compare expected output channels against non-swizzled variant.

### `.../descriptors_visibility.h`
- **Purpose:** Vertex-stage descriptor visibility test fixture.
- **Important symbols/config:** `descriptors_visibility_code_dxbc[]`, `descriptors_visibility_dxbc`; contains control-flow blocks for visibility-dependent checks.
- **Dependencies:** DXBC container + D3D12 types.
- **Integration role:** Ensures root-signature visibility masking is enforced correctly in pipeline layout translation.
- **Risks:** Complex control flow in opaque bytecode makes intent hard to audit by inspection.
- **Study notes:** Use with corresponding PS fixture for full pipeline visibility coverage.

### `.../descriptors_visibility_ps.h`
- **Purpose:** Pixel-stage counterpart for descriptor visibility validation.
- **Important symbols/config:** `descriptors_visibility_ps_code_dxbc[]`, `descriptors_visibility_ps_dxbc`.
- **Dependencies:** Same D3D12 bytecode wrapper.
- **Integration role:** Combined with VS fixture to validate per-stage descriptor accessibility.
- **Risks:** Stage mismatch bugs can be subtle; test pass/fail is easier to trust than blob inspection.
- **Study notes:** Track this as a paired asset with `descriptors_visibility.h`.

### `.../large_buffer_descriptors.h`
- **Purpose:** Exercises descriptor handling for large buffer descriptors using DXIL path.
- **Important symbols/config:** `large_buffer_descriptors_code_dxil[]` (BYTE array), `large_buffer_descriptors_dxil`.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`; DXIL container chunks (`DXIL`, `PSV0`, etc.) embedded.
- **Integration role:** Validates SM6/DXIL compilation path and large-address/range descriptor behavior.
- **Risks:** Toolchain/version changes can regenerate different DXIL binaries and break golden comparisons.
- **Study notes:** Distinct from DXBC fixtures; useful for backend parity between legacy and modern shader models.

### `.../null_cbv.h`
- **Purpose:** Tests null constant-buffer view access semantics.
- **Important symbols/config:** `null_cbv_code_dxbc[]`, `null_cbv_dxbc`.
- **Dependencies:** Standard DXBC header pattern.
- **Integration role:** Confirms robust/null descriptor behavior for CBV reads.
- **Risks:** Null-resource semantics differ by API backend if translation is wrong.
- **Study notes:** Good baseline for other null-descriptor tests (SRV/UAV variants).

### `.../null_descriptor_resinfo.h`
- **Purpose:** Validates `resinfo` queries on null descriptors for both DXBC and DXIL paths.
- **Important symbols/config:** `null_descriptor_resinfo_code_dxbc[]`, `null_descriptor_resinfo_dxbc`, plus `null_descriptor_resinfo_code_dxil[]`, `..._dxil`.
- **Dependencies:** Dual-format bytecode support, shared `D3D12_SHADER_BYTECODE` wrapper.
- **Integration role:** Cross-checks legacy and modern shader frontends produce equivalent null-query behavior.
- **Risks:** Two binaries to keep in sync with one semantic intent; drift risk is high.
- **Study notes:** Important parity fixture when diagnosing DXBC-vs-DXIL regressions.

### `.../null_srv_buffer.h`
- **Purpose:** Tests null SRV buffer loads.
- **Important symbols/config:** `null_srv_buffer_code_dxbc[]`, `null_srv_buffer_dxbc`.
- **Dependencies:** DXBC static payload.
- **Integration role:** Ensures raw/typed SRV buffer null reads map to correct default values/behavior.
- **Risks:** Raw-buffer addressing/format handling bugs can mask null-behavior failures.
- **Study notes:** Compare with `null_srv_ld.h` and `null_srv_sample.h` for operation-specific differences.

### `.../null_srv_ld.h`
- **Purpose:** Tests `ld` instruction behavior on null SRV texture/resource.
- **Important symbols/config:** `null_srv_ld_code_dxbc[]`, `null_srv_ld_dxbc`.
- **Dependencies:** D3D12 DXBC wrapper.
- **Integration role:** Validates load-path null handling independent of sampler path.
- **Risks:** `ld` and sampled reads may diverge in backend translation if code paths differ.
- **Study notes:** Useful when sample-path tests pass but explicit load tests fail.

### `.../null_srv_sample.h`
- **Purpose:** Tests sampled reads from null SRV.
- **Important symbols/config:** `null_srv_sample_code_dxbc[]`, `null_srv_sample_dxbc`.
- **Dependencies:** DXBC blob container.
- **Integration role:** Covers sampler+SRV null interactions.
- **Risks:** Sampler state and null-resource behavior can couple unexpectedly.
- **Study notes:** Pair with non-null sampler tests to isolate null-specific behavior.

### `.../null_uav_ld_buffer.h`
- **Purpose:** Checks null UAV buffer load semantics.
- **Important symbols/config:** `null_uav_ld_buffer_code_dxbc[]`, `null_uav_ld_buffer_dxbc`.
- **Dependencies:** DXBC container types/macros.
- **Integration role:** Verifies UAV read path robustness for missing/unbound resources.
- **Risks:** UAV load/store translation differences can produce backend-specific anomalies.
- **Study notes:** Compare with texture UAV variant for dimension/format effects.

### `.../null_uav_ld_texture.h`
- **Purpose:** Tests null UAV texture load behavior.
- **Important symbols/config:** `null_uav_ld_texture_code_dxbc[]`, `null_uav_ld_texture_dxbc`.
- **Dependencies:** Static DXBC wrapper.
- **Integration role:** Extends null UAV coverage to texture coordinate path.
- **Risks:** Coordinate math and format conversion may obscure null handling bugs.
- **Study notes:** Useful regression target for UAV texture emulation changes.

### `.../overlapping_bindings.h`
- **Purpose:** Validates handling of overlapping descriptor bindings/root parameters.
- **Important symbols/config:** `overlapping_bindings_code_dxbc[]`, `overlapping_bindings_dxbc`.
- **Dependencies:** DXBC bytecode wrapper.
- **Integration role:** Catches pipeline layout translation bugs where overlapping ranges are resolved incorrectly.
- **Risks:** Overlap rules are nuanced; easy to regress when optimizing descriptor set allocation.
- **Study notes:** Correlate with root-signature construction in the owning test.

### `.../root_descriptor_offset_sign.h`
- **Purpose:** DXIL fixture for root-descriptor offset sign/interpretation (positive vs negative/typed handling).
- **Important symbols/config:** `root_descriptor_offset_sign_code_dxil[]`, `root_descriptor_offset_sign_dxil`.
- **Dependencies:** DXIL container; `BYTE` + `D3D12_SHADER_BYTECODE`.
- **Integration role:** Protects address arithmetic correctness for root descriptors.
- **Risks:** Sign-extension bugs are architecture/compiler sensitive.
- **Study notes:** High-value when debugging GPU VA offset mismatches.

### `.../rwtex1d_array_reinterpretation.h`
- **Purpose:** Tests UAV RWTexture1DArray reinterpretation behavior (DXBC + DXIL).
- **Important symbols/config:** `..._code_dxbc[]`/`..._dxbc`, and `..._code_dxil[]`/`..._dxil`.
- **Dependencies:** Dual shader-model binaries.
- **Integration role:** Ensures format/layer reinterpretation semantics match D3D12.
- **Risks:** Reinterpretation is error-prone in backend format mapping.
- **Study notes:** Compare results across DXBC and DXIL to spot frontend divergence.

### `.../rwtex2d_array_reinterpretation.h`
- **Purpose:** 2D-array RW texture reinterpretation test, dual DXBC/DXIL.
- **Important symbols/config:** `rwtex2d_array_reinterpretation_code_dxbc[]`, `..._dxil[]`, and corresponding bytecode wrappers.
- **Dependencies:** Same dual-format setup.
- **Integration role:** Extends reinterpretation validation to 2D coordinates and array layers.
- **Risks:** Layer/coord swizzle mistakes may only appear on specific formats.
- **Study notes:** Pair with 1D variant to separate dimensional vs reinterpretation bugs.

### `.../sampler_border_color.h`
- **Purpose:** Verifies sampler border-color behavior in sampled path.
- **Important symbols/config:** `sampler_border_color_code_dxbc[]`, `sampler_border_color_dxbc`.
- **Dependencies:** DXBC payload with explicit sample operation.
- **Integration role:** Guards sampler-state translation correctness.
- **Risks:** Border handling can differ across Vulkan sampler modes/extensions.
- **Study notes:** Baseline for custom/swizzled border-color fixtures.

### `.../sampler_non_normalized_coordinates.h`
- **Purpose:** Tests non-normalized coordinate sampling semantics.
- **Important symbols/config:** `sampler_non_normalized_coordinates_code_dxbc[]`, `..._dxbc`.
- **Dependencies:** DXBC blob container.
- **Integration role:** Validates coordinate-space translation and sampler flags.
- **Risks:** Off-by-scale errors are common when mapping normalized vs pixel-space coords.
- **Study notes:** Keep alongside sampler rounding tests for coordinate precision debugging.

### `.../sampler_rounding.h`
- **Purpose:** Checks sample-coordinate rounding behavior.
- **Important symbols/config:** `sampler_rounding_code_dxbc[]`, `sampler_rounding_dxbc`.
- **Dependencies:** DXBC + sampler/resource ops.
- **Integration role:** Detects precision/rounding regressions in sample path.
- **Risks:** Backend floating-point nuances can cause flaky edge-case outcomes.
- **Study notes:** Compare with gather variant to isolate instruction-specific rounding.

### `.../sampler_rounding_gather.h`
- **Purpose:** Rounding behavior test for `gather` sampling operations.
- **Important symbols/config:** `sampler_rounding_gather_code_dxbc[]`, `..._dxbc`.
- **Dependencies:** DXBC static blob.
- **Integration role:** Ensures gather-path uses correct coordinate rounding rules.
- **Risks:** Gather and sample may use different backend code paths.
- **Study notes:** If `sampler_rounding.h` passes but this fails, inspect gather lowering.

### `.../static_sampler_dynamic_index.h`
- **Purpose:** DXIL fixture for dynamic indexing of static samplers (likely problematic case).
- **Important symbols/config:** `static_sampler_dynamic_index_code_dxil[]`, `..._dxil`.
- **Dependencies:** DXIL-only asset.
- **Integration role:** Regression guard for static-sampler indexing translation.
- **Risks:** Static sampler indexing rules are strict; backend emulation may silently degrade.
- **Study notes:** Read with `_fixed` variant to understand expected corrected behavior.

### `.../static_sampler_dynamic_index_fixed.h`
- **Purpose:** “Fixed” companion to dynamic static-sampler indexing case.
- **Important symbols/config:** `static_sampler_dynamic_index_fixed_code_dxil[]`, `..._dxil`.
- **Dependencies:** DXIL container.
- **Integration role:** Confirms intended fix path and prevents regressions.
- **Risks:** Test intent can be unclear without matching harness expectations.
- **Study notes:** Diff expected outputs between this and non-fixed variant.

### `.../tex1d_array_reinterpretation.h`
- **Purpose:** SRV Texture1DArray reinterpretation behavior (DXBC + DXIL).
- **Important symbols/config:** `tex1d_array_reinterpretation_code_dxbc[]`, `..._code_dxil[]`, with both wrappers.
- **Dependencies:** Dual shader formats.
- **Integration role:** Validates read-only reinterpretation and array indexing semantics.
- **Risks:** Format reinterpretation bugs may pass on one shader model and fail on the other.
- **Study notes:** Compare with RW variants to distinguish SRV vs UAV handling.

### `.../tex2d_array_reinterpretation.h`
- **Purpose:** SRV Texture2DArray reinterpretation validation (DXBC + DXIL).
- **Important symbols/config:** `tex2d_array_reinterpretation_code_dxbc[]`, `..._code_dxil[]`.
- **Dependencies:** Dual-format static blobs.
- **Integration role:** Covers 2D array SRV reinterpretation correctness.
- **Risks:** Coordinate/layer addressing and format reinterpretation can interact badly.
- **Study notes:** Cross-check with `rwtex2d_array_reinterpretation.h` when narrowing failures.

### `.../typed_buffer_many_objects.h`
- **Purpose:** Stress fixture for many typed-buffer objects/descriptors, dual DXBC/DXIL.
- **Important symbols/config:** `typed_buffer_many_objects_code_dxbc[]`, `..._code_dxil[]`, with both bytecode wrappers.
- **Dependencies:** Very large bytecode arrays; standard wrapper macros.
- **Integration role:** Stress-tests descriptor indexing scale and typed-buffer object access patterns.
- **Risks:** Size/complexity makes regeneration and review difficult; higher risk of silent drift.
- **Study notes:** Good canary for large descriptor table regressions.

### `.../uav_3d_sliced_view_actual.h`
- **Purpose:** “Actual” behavior fixture for UAV 3D sliced views.
- **Important symbols/config:** `uav_3d_sliced_view_actual_code_dxbc[]`, `..._dxbc`.
- **Dependencies:** DXBC payload with UAV operations.
- **Integration role:** Defines baseline expected runtime behavior for sliced 3D UAV access.
- **Risks:** Slice addressing semantics are subtle and backend-dependent.
- **Study notes:** Compare directly against poison variant for validation logic.

### `.../uav_3d_sliced_view_poison.h`
- **Purpose:** Poison-pattern variant for 3D UAV sliced views.
- **Important symbols/config:** `uav_3d_sliced_view_poison_code_dxbc[]`, `..._dxbc`; includes `0x0deadca7` sentinel constants.
- **Dependencies:** Same wrapper pattern as actual variant.
- **Integration role:** Helps detect incorrect writes/reads by using recognizable poison value.
- **Risks:** Sentinel-based checks can hide partial-write bugs if only one component is asserted.
- **Study notes:** Useful for spotting unintended data propagation.

### `.../uav_counters_null_behavior.h`
- **Purpose:** Null-behavior tests for UAV counters, provided in DXBC and DXIL.
- **Important symbols/config:** `uav_counters_null_behavior_code_dxbc[]` + `..._dxil[]`, corresponding wrappers.
- **Dependencies:** Dual-format support.
- **Integration role:** Ensures append/consume/counter semantics with null descriptors are consistent.
- **Risks:** Counter side effects are stateful; failures may depend on prior dispatch state.
- **Study notes:** Run in isolation when debugging nondeterministic counter results.

### `.../uav_robustness_oob_structure_element.h`
- **Purpose:** Out-of-bounds structured UAV element robustness test (DXBC + DXIL).
- **Important symbols/config:** `uav_robustness_oob_structure_element_code_dxbc[]`, `..._code_dxil[]`.
- **Dependencies:** Both shader model binaries included.
- **Integration role:** Validates robust access rules for structured UAV element indexing.
- **Risks:** OOB behavior is frequently optimization-sensitive and easy to regress.
- **Study notes:** Key fixture when changing robustness/zeroing policies.

### `.../undefined_descriptor_heap_mismatch_types_cbv.h`
- **Purpose:** Undefined-behavior fixture where descriptor heap type mismatches expected CBV usage (DXIL).
- **Important symbols/config:** `undefined_descriptor_heap_mismatch_types_cbv_code_dxil[]`, wrapper object.
- **Dependencies:** DXIL-only.
- **Integration role:** Exercises defensive behavior for intentionally invalid descriptor typing.
- **Risks:** By definition UB; expected outcomes may be platform-policy dependent (must follow test harness contract).
- **Study notes:** Treat as negative test; avoid using as behavior precedent for valid code.

### `.../undefined_descriptor_heap_mismatch_types_srv_raw.h`
- **Purpose:** UB mismatch test for SRV-raw expectation vs descriptor heap type (DXIL).
- **Important symbols/config:** `..._srv_raw_code_dxil[]`, wrapper object.
- **Dependencies:** DXIL container.
- **Integration role:** Confirms implementation’s handling/reporting of invalid heap/type combinations.
- **Risks:** Can be brittle if error-policy changes (trap vs zero vs undefined read).
- **Study notes:** Analyze together with CBV and SRV-tex mismatch fixtures.

### `.../undefined_descriptor_heap_mismatch_types_srv_tex.h`
- **Purpose:** UB mismatch test for SRV-texture expectation vs descriptor heap type (DXIL).
- **Important symbols/config:** `..._srv_tex_code_dxil[]`, wrapper object.
- **Dependencies:** DXIL-only static bytecode.
- **Integration role:** Completes mismatch-type UB coverage for texture SRV path.
- **Risks:** UB tests can appear flaky across drivers if harness assertions are too strict.
- **Study notes:** Use as conformance guard for “graceful failure” policy, not functional rendering behavior.

