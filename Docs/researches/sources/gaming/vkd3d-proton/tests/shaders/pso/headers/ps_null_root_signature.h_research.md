# Research: sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_null_root_signature.h

Source group: `group-018378-d896b3543f56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_7.h`
- Purpose: embedded DXIL pixel shader blob for PSO input/output-signature mismatch case #7.
- Important symbols/config: `ps_mismatch_7_code_dxil[]`, `ps_mismatch_7_dxil`; semantics visible in blob include `SV_Position`, `SV_IsFrontFace`, `SV_Target`.
- Dependencies/integration: requires `BYTE`, `D3D12_SHADER_BYTECODE`; consumed by PSO test harness as precompiled shader bytecode.
- Risks/study notes: opaque generated data; any byte edits are high-risk. Keep source `.hlsl`/compiler command trace if regeneration is needed.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_8.h`
- Purpose: DXIL mismatch variant #8, likely changing signature arity/type versus reference.
- Important symbols/config: `ps_mismatch_8_code_dxil[]`, `ps_mismatch_8_dxil`; ISG/OSG chunks expose `SV_Position`, `ARG`, `SV_Target`.
- Dependencies/integration: same D3D12 shader-bytecode plumbing used by PSO validation tests.
- Risks/study notes: very similar to neighboring mismatch blobs; compare token-level diffs to isolate exactly what mismatch is being tested.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_9.h`
- Purpose: DXIL mismatch variant #9 for PSO signature compatibility coverage.
- Important symbols/config: `ps_mismatch_9_code_dxil[]`, `ps_mismatch_9_dxil`; includes `SV_Position`/`ARG`/`SV_Target` metadata.
- Dependencies/integration: static bytecode fixture wired into shader/PSO test cases.
- Risks/study notes: bytecode-only review is limited; rely on paired test names and expected failures for intent.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_float16.h`
- Purpose: mismatch test focused on 16-bit float path in DXIL.
- Important symbols/config: `ps_mismatch_float16_code_dxil[]`, `ps_mismatch_float16_dxil`; blob flags and signature records suggest mixed-precision usage.
- Dependencies/integration: requires runtime/toolchain support for 16-bit DXIL semantics in test environment.
- Risks/study notes: precision-feature gating can vary by driver/device; failures may be capability-related, not only logic-related.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_min16float.h`
- Purpose: mismatch coverage for `min16float`-style behavior with both DXBC and DXIL forms.
- Important symbols/config: `ps_mismatch_min16float_code_dxbc[]`, `ps_mismatch_min16float_dxbc`, `ps_mismatch_min16float_code_dxil[]`, `ps_mismatch_min16float_dxil`.
- Dependencies/integration: dual backend fixture lets tests compare legacy DXBC vs DXIL handling.
- Risks/study notes: cross-IR parity issues are possible; keep backend expectations explicit in tests.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_ref.h`
- Purpose: reference (“known-good”) shader for mismatch family comparisons.
- Important symbols/config: both DXBC and DXIL reference blobs (`ps_mismatch_ref_*`).
- Dependencies/integration: baseline used to assert that mismatch variants deviate in controlled ways.
- Risks/study notes: if reference is regenerated with different compiler/version, many mismatch assertions may need updates.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_so_1.h`
- Purpose: mismatch case targeting “so_1” variant (likely signature/order/state-output related).
- Important symbols/config: `ps_mismatch_so_1_code_dxil[]`, `ps_mismatch_so_1_dxil`.
- Dependencies/integration: standard D3D12 shader-bytecode fixture pattern.
- Risks/study notes: intent is encoded mostly by filename/test linkage, not self-describing bytecode.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_so_2.h`
- Purpose: second “so” mismatch variant with slightly different signature metadata.
- Important symbols/config: `ps_mismatch_so_2_code_dxil[]`, `ps_mismatch_so_2_dxil`.
- Dependencies/integration: used in PSO mismatch matrix alongside `so_1`.
- Risks/study notes: tiny metadata changes can drive behavior; diff against `so_1` when debugging regressions.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_sv_1.h`
- Purpose: mismatch test involving system-value semantics set #1.
- Important symbols/config: blob includes `SV_Barycentrics`, `SV_SampleIndex`, `SV_IsFrontFace`, `SV_Position`; symbol `ps_mismatch_sv_1_dxil`.
- Dependencies/integration: exercises SV-related PSO signature validation paths.
- Risks/study notes: SV packing/interpolation rules are subtle; failures may be spec-interpretation sensitive.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_sv_2.h`
- Purpose: SV mismatch variant #2 with reordered/altered input signature records.
- Important symbols/config: `ps_mismatch_sv_2_code_dxil[]`, `ps_mismatch_sv_2_dxil`; similar SV semantic set to `_sv_1`.
- Dependencies/integration: companion case to stress signature matching robustness.
- Risks/study notes: reordering vs typing mismatches should be distinguished in assertions.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_sv_3.h`
- Purpose: SV mismatch case with `SV_PrimitiveID` focus; includes DXBC and DXIL forms.
- Important symbols/config: `ps_mismatch_sv_3_dxbc`, `ps_mismatch_sv_3_dxil`.
- Dependencies/integration: checks primitive-ID handling consistency across IRs.
- Risks/study notes: primitive-ID availability rules differ by stage/topology context; test harness setup matters.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_sv_4.h`
- Purpose: another `SV_PrimitiveID`-centric mismatch variant, likely with reduced/altered IO.
- Important symbols/config: dual blobs `ps_mismatch_sv_4_dxbc` and `ps_mismatch_sv_4_dxil`.
- Dependencies/integration: extends SV mismatch coverage for edge-form signatures.
- Risks/study notes: minimal signatures can mask root cause; compare with `_sv_3` and `_sv_5`.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_sv_5.h`
- Purpose: broader SV mismatch variant with multiple inputs plus primitive-id path.
- Important symbols/config: both `ps_mismatch_sv_5_dxbc` and `ps_mismatch_sv_5_dxil`; includes `SV_Position`, `ARG`, `SV_PrimitiveID`.
- Dependencies/integration: mixed semantic/user-data mismatch stress case.
- Risks/study notes: combines multiple mismatch dimensions; isolate by bisecting against simpler variants.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_sv_6.h`
- Purpose: SV mismatch variant #6, similar family to `_sv_5` with changed channel/type metadata.
- Important symbols/config: `ps_mismatch_sv_6_dxbc`, `ps_mismatch_sv_6_dxil`.
- Dependencies/integration: used to verify stage-input canonicalization and matching logic.
- Risks/study notes: channel-mask differences are easy to miss; decode ISG rows when triaging.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_null_root_signature.h`
- Purpose: pixel shader fixture carrying explicit null/minimal root-signature chunk in DXBC.
- Important symbols/config: `ps_null_root_signature_code_dxbc[]`, `ps_null_root_signature_dxbc`; includes `RTS0` chunk.
- Dependencies/integration: validates PSO/root-signature interaction in null/minimal configuration.
- Risks/study notes: root-signature serialization versioning can break compatibility if regenerated with newer tools.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_sample_mask.h`
- Purpose: DXIL pixel shader for sample-mask behavior tests (uses sample-index input).
- Important symbols/config: `ps_sample_mask_code_dxil[]`, `ps_sample_mask_dxil`; semantics include `SV_SampleIndex` and `SV_Target`.
- Dependencies/integration: tied to multisample/sample-mask PSO test paths.
- Risks/study notes: MSAA state and sample count in harness are critical; shader alone is not sufficient to interpret failures.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_sample_mask66.h`
- Purpose: sample-mask test variant targeting newer shader model/toolchain behavior (name suggests 6.6).
- Important symbols/config: `ps_sample_mask66_code_dxil[]`, `ps_sample_mask66_dxil`; larger metadata/program body than base variant.
- Dependencies/integration: likely gated by DXIL/SM capability checks in test runner.
- Risks/study notes: can fail on older DXIL validators/drivers even if logic is correct.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_shader_io_1.h`
- Purpose: DXBC fixture for shader IO semantics/channels test #1.
- Important symbols/config: `ps_shader_io_1_code_dxbc[]`, `ps_shader_io_1_dxbc`; includes mixed semantics (`SV_Position`, custom `UINT/FLOAT` style entries) and sentinel immediate `0xdeadbeef`.
- Dependencies/integration: exercises IO conversion/packing rules in PS stage.
- Risks/study notes: unusual immediates/types suggest intentional edge-case probing.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_shader_io_2.h`
- Purpose: DXBC shader IO test #2 with multiple `TEXCOORD`-like inputs and dual targets.
- Important symbols/config: `ps_shader_io_2_code_dxbc[]`, `ps_shader_io_2_dxbc`; output semantics include `SV_Target` variants.
- Dependencies/integration: validates interpolation/channel extraction and output mapping.
- Risks/study notes: multi-input swizzle/mask logic is common regression area.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_shader_io_3.h`
- Purpose: DXBC shader IO test #3 variant with different component masks and write patterns.
- Important symbols/config: `ps_shader_io_3_code_dxbc[]`, `ps_shader_io_3_dxbc`.
- Dependencies/integration: complements `_io_2` to cover alternate mask/signature combinations.
- Risks/study notes: mask changes can alter undefined-lane behavior; verify expected outputs per lane.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_shader_io_4.h`
- Purpose: DXBC IO stress case with more arithmetic/mov instruction variety.
- Important symbols/config: `ps_shader_io_4_code_dxbc[]`, `ps_shader_io_4_dxbc`; includes immediate constants and temporary-register ops.
- Dependencies/integration: targets shader translator robustness for IO-heavy pixel shader paths.
- Risks/study notes: instruction-level complexity is higher than other IO fixtures; harder to reason from raw hex.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_shader_io_5.h`
- Purpose: DXBC IO case #5, smaller variant focused on position/color-style input to target output.
- Important symbols/config: `ps_shader_io_5_code_dxbc[]`, `ps_shader_io_5_dxbc`; semantics include `SV_Position`, `COLOR`, `SV_Target`.
- Dependencies/integration: baseline-ish IO test in same family.
- Risks/study notes: still opaque binary; maintain naming/test mapping documentation.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_triangle_fan.h`
- Purpose: tiny DXBC pixel shader for triangle-fan related path, outputs constant color.
- Important symbols/config: `ps_triangle_fan_code_dxbc[]`, `ps_triangle_fan_dxbc`; no inputs, single `SV_Target`.
- Dependencies/integration: simple fixture for topology/pipeline setup tests where PS should be trivial.
- Risks/study notes: minimal shader isolates fixed-function/topology behavior; good control case.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_view_id.h`
- Purpose: DXIL shader testing view-instance semantics propagation (`ViewID`-related path).
- Important symbols/config: `ps_view_id_code_dxil[]`, `ps_view_id_dxil`; visible semantic strings include `COOKIE`, `VID`, `IID`, plus `SV_Position`/`SV_Target`.
- Dependencies/integration: targets multiview/view-instancing PSO behavior and system-value routing.
- Risks/study notes: view-ID behavior is feature-dependent and pipeline-state dependent; ensure test preconditions are explicit.

