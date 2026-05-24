# Research: sources/gaming/vkd3d-proton/tests/shaders/render_target/headers/ps_multisample_resolve.h

Source group: `group-018381-ad05c1aede19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### ps_color.h
- Purpose: pass-through color PS to one RT.
- Important symbols/configuration: `ps_color_code_dxbc`, `ps_color_dxbc` (`D3D12_SHADER_BYTECODE` wrapper), one `SV_Target`.
- Dependencies: D3D12 test shader ABI (`DWORD`, `D3D12_SHADER_BYTECODE`).
- Integration role: baseline single-render-target write path in render_target tests.
- Risks/study notes: opaque precompiled DXBC; verify expected channel mapping via disassembly if debugging.

### ps_color_2.h
- Purpose: pass-through color PS to two RTs (MRT).
- Important symbols/configuration: `ps_color_2_code_dxbc`, `ps_color_2_dxbc`, two `SV_Target` outputs.
- Dependencies: same D3D12 shader ABI.
- Integration role: MRT export routing/attachment-count validation.
- Risks/study notes: PSO RT count/format must match shader outputs.

### ps_flat_color.h
- Purpose: constant flat-color output shader.
- Important symbols/configuration: `ps_flat_color_code_dxbc`, `ps_flat_color_dxbc`; immediate float constants in blob.
- Dependencies: D3D12 bytecode wrapper types.
- Integration role: deterministic constant-write checks independent of varying input.
- Risks/study notes: constants are raw hex, not self-describing.

### ps_gradient.h
- Purpose: gradient output from interpolated input.
- Important symbols/configuration: `ps_gradient_code_dxbc`, `ps_gradient_dxbc`; includes `TEXCOORD` input semantic.
- Dependencies: interpolation semantics + D3D12 bytecode ABI.
- Integration role: interpolation/plumbing correctness test.
- Risks/study notes: math path is opaque without DXBC disasm.

### ps_multisample_color.h
- Purpose: sample-frequency PS keyed by `SV_SampleIndex`.
- Important symbols/configuration: `ps_multisample_color_code_dxbc`, `ps_multisample_color_dxbc`; `SV_SampleIndex` in signature.
- Dependencies: MSAA sample semantics support.
- Integration role: per-sample execution/export behavior checks.
- Risks/study notes: sample-count assumptions can be backend-sensitive.

### ps_multisample_mask.h
- Purpose: MSAA PS with color plus mask/depth-related exports.
- Important symbols/configuration: `ps_multisample_mask_code_dxbc`, `ps_multisample_mask_dxbc`; includes `SV_Coverage` and `SV_Depth`.
- Dependencies: backend handling for coverage/depth exports.
- Integration role: coverage/depth interaction validation.
- Risks/study notes: sensitive to rasterization rule differences.

### ps_multisample_resolve.h
- Purpose: resolve-style MSAA PS path.
- Important symbols/configuration: `ps_multisample_resolve_code_dxbc`, `ps_multisample_resolve_dxbc`.
- Dependencies: DXBC sample/texture opcodes + PS position input.
- Integration role: render-target resolve behavior checks.
- Risks/study notes: numerical behavior hard to audit without source/disasm.

### ps_no_attachments.h
- Purpose: edge-case PS for atypical/no color attachment flows.
- Important symbols/configuration: `ps_no_attachments_code_dxbc`, `ps_no_attachments_dxbc`; references `SV_RenderTargetArrayIndex`.
- Dependencies: pipeline validation rules for attachment/state setup.
- Integration role: negative/edge-path robustness in render_target coverage.
- Risks/study notes: behavior may vary if state contracts are violated.

### ps_render_a8.h
- Purpose: A8 render-target path validation.
- Important symbols/configuration: both DXBC and DXIL blobs (`ps_render_a8_*_dxbc`, `ps_render_a8_*_dxil`) and wrapped bytecode structs.
- Dependencies: dual shader ingestion paths (legacy DXBC + DXIL).
- Integration role: parity checks between DXBC and DXIL backends for A8 output.
- Risks/study notes: DXBC/DXIL divergence is a maintenance hazard.

### ps_renderpass.h
- Purpose: renderpass-focused PS with multiple exports and depth/coverage semantics.
- Important symbols/configuration: `ps_renderpass_code_dxbc`, `ps_renderpass_dxbc`; multiple `SV_Target` plus `SV_Coverage`/`SV_Depth`.
- Dependencies: renderpass/subpass mapping + MRT semantic lowering.
- Integration role: advanced attachment export behavior tests.
- Risks/study notes: brittle under backend semantic mapping changes.

### ps_rt_mismatch.h
- Purpose: intentional RT mismatch test shader.
- Important symbols/configuration: `ps_rt_mismatch_code_dxbc`, `ps_rt_mismatch_dxbc`; two RT outputs.
- Dependencies: RTV count/format validation path.
- Integration role: negative testing of mismatch handling.
- Risks/study notes: expected-failure behavior must remain synchronized with harness assertions.

### ps_unbound_rtv.h
- Purpose: test writes with partially/unbound RTV setup.
- Important symbols/configuration: `ps_unbound_rtv_code_dxbc`, `ps_unbound_rtv_dxbc`.
- Dependencies: RTV binding/mask semantics.
- Integration role: robustness checks for missing/unbound RT slots.
- Risks/study notes: backend policy differences can affect observed behavior.

### ps_unknown_rtv.h
- Purpose: sparse/non-zero RT index writes.
- Important symbols/configuration: `ps_unknown_rtv_code_dxbc`, `ps_unknown_rtv_dxbc`; targets non-zero indices.
- Dependencies: MRT index routing logic.
- Integration role: attachment index mapping correctness.
- Risks/study notes: easy regression point in RT remap/validation code.

### rt_mask_0.h
- Purpose: RT mask shader for mask `0` (no enabled `SV_Target` writes).
- Important symbols/configuration: `rt_mask_0_code_dxbc`, `rt_mask_0_dxbc`, `UNUSED_ARRAY_ATTR` guard.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: base case for “no color export” mask behavior.
- Risks/study notes: state alignment with zero-write shader is key.

### rt_mask_1.h
- Purpose: RT mask shader for bitmask `1` (target index 0).
- Important symbols/configuration: `rt_mask_1_code_dxbc`, `rt_mask_1_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: verifies mask-driven write to RT0 only.
- Risks/study notes: filename mask ↔ output index consistency is the audit point.

### rt_mask_10.h
- Purpose: RT mask shader for bitmask `10` (target indices 1 and 3).
- Important symbols/configuration: `rt_mask_10_code_dxbc`, `rt_mask_10_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse MRT routing with two non-contiguous outputs.
- Risks/study notes: PSO attachment setup must match sparse targets.

### rt_mask_100.h
- Purpose: RT mask shader for bitmask `100` (target indices 2, 5, 6).
- Important symbols/configuration: `rt_mask_100_code_dxbc`, `rt_mask_100_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: higher-index sparse export mask coverage.
- Risks/study notes: attachment count/index handling must not assume dense outputs.

### rt_mask_101.h
- Purpose: RT mask shader for bitmask `101` (target indices 0, 2, 5, 6).
- Important symbols/configuration: `rt_mask_101_code_dxbc`, `rt_mask_101_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed low/high sparse MRT pattern.
- Risks/study notes: regression risk in output-slot remapping logic.

### rt_mask_102.h
- Purpose: RT mask shader for bitmask `102` (target indices 1, 2, 5, 6).
- Important symbols/configuration: `rt_mask_102_code_dxbc`, `rt_mask_102_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mask-matrix coverage for adjacent + high slots.
- Risks/study notes: ensure state validation allows sparse nonzero starts.

### rt_mask_103.h
- Purpose: RT mask shader for bitmask `103` (target indices 0, 1, 2, 5, 6).
- Important symbols/configuration: `rt_mask_103_code_dxbc`, `rt_mask_103_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: denser mixed mask case in matrix.
- Risks/study notes: mismatch between shader outputs and framebuffer setup is primary failure mode.

### rt_mask_104.h
- Purpose: RT mask shader for bitmask `104` (target indices 3, 5, 6).
- Important symbols/configuration: `rt_mask_104_code_dxbc`, `rt_mask_104_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse non-low-index export path.
- Risks/study notes: backend assumptions about contiguous indices can break this.

### rt_mask_105.h
- Purpose: RT mask shader for bitmask `105` (target indices 0, 3, 5, 6).
- Important symbols/configuration: `rt_mask_105_code_dxbc`, `rt_mask_105_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed far-index routing case.
- Risks/study notes: inspect output signature when troubleshooting drops.

### rt_mask_106.h
- Purpose: RT mask shader for bitmask `106` (target indices 1, 3, 5, 6).
- Important symbols/configuration: `rt_mask_106_code_dxbc`, `rt_mask_106_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse matrix permutation coverage.
- Risks/study notes: attachment indexing bugs surface here.

### rt_mask_107.h
- Purpose: RT mask shader for bitmask `107` (target indices 0, 1, 3, 5, 6).
- Important symbols/configuration: `rt_mask_107_code_dxbc`, `rt_mask_107_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broad mixed mask permutation.
- Risks/study notes: ensure test harness maps bitmask to expected targets exactly.

### rt_mask_108.h
- Purpose: RT mask shader for bitmask `108` (target indices 2, 3, 5, 6).
- Important symbols/configuration: `rt_mask_108_code_dxbc`, `rt_mask_108_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: higher-index dense subset.
- Risks/study notes: output-slot continuity assumptions are invalid.

### rt_mask_109.h
- Purpose: RT mask shader for bitmask `109` (target indices 0, 2, 3, 5, 6).
- Important symbols/configuration: `rt_mask_109_code_dxbc`, `rt_mask_109_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed sparse+dense export combination.
- Risks/study notes: key risk is shader/PSO mismatch, not shader source logic.

### rt_mask_11.h
- Purpose: RT mask shader for bitmask `11` (target indices 0, 1, 3).
- Important symbols/configuration: `rt_mask_11_code_dxbc`, `rt_mask_11_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: classic sparse MRT tri-output pattern.
- Risks/study notes: verify non-contiguous target binding order.

### rt_mask_110.h
- Purpose: RT mask shader for bitmask `110` (target indices 1, 2, 3, 5, 6).
- Important symbols/configuration: `rt_mask_110_code_dxbc`, `rt_mask_110_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-coverage permutation in mask matrix.
- Risks/study notes: stress case for MRT slot mapping.

### rt_mask_111.h
- Purpose: RT mask shader for bitmask `111` (target indices 0, 1, 2, 3, 5, 6).
- Important symbols/configuration: `rt_mask_111_code_dxbc`, `rt_mask_111_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: near-max mixed output set.
- Risks/study notes: output-count/state limits need consistent handling.

### rt_mask_112.h
- Purpose: RT mask shader for bitmask `112` (target indices 4, 5, 6).
- Important symbols/configuration: `rt_mask_112_code_dxbc`, `rt_mask_112_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-index contiguous triplet check.
- Risks/study notes: catches bugs that assume outputs start at RT0.

### rt_mask_113.h
- Purpose: RT mask shader for bitmask `113` (target indices 0, 4, 5, 6).
- Important symbols/configuration: `rt_mask_113_code_dxbc`, `rt_mask_113_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low+high mixed export routing.
- Risks/study notes: sparse slot enable masks must be applied correctly.

### rt_mask_114.h
- Purpose: RT mask shader for bitmask `114` (target indices 1, 4, 5, 6).
- Important symbols/configuration: `rt_mask_114_code_dxbc`, `rt_mask_114_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: non-zero-start mixed mask scenario.
- Risks/study notes: state derivation from mask is the likely regression area.

### rt_mask_115.h
- Purpose: RT mask shader for bitmask `115` (target indices 0, 1, 4, 5, 6).
- Important symbols/configuration: `rt_mask_115_code_dxbc`, `rt_mask_115_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: denser mixed high-index case.
- Risks/study notes: ensure correct per-target format association.

### rt_mask_116.h
- Purpose: RT mask shader for bitmask `116` (target indices 2, 4, 5, 6).
- Important symbols/configuration: `rt_mask_116_code_dxbc`, `rt_mask_116_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mid/high sparse output pattern.
- Risks/study notes: same opaque-bytecode caveat; inspect signatures when failures appear.

### rt_mask_117.h
- Purpose: RT mask shader for bitmask `117` (target indices 0, 2, 4, 5, 6).
- Important symbols/configuration: `rt_mask_117_code_dxbc`, `rt_mask_117_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: permutation in matrix coverage.
- Risks/study notes: mask-to-target decoding must remain deterministic.

### rt_mask_118.h
- Purpose: RT mask shader for bitmask `118` (target indices 1, 2, 4, 5, 6).
- Important symbols/configuration: `rt_mask_118_code_dxbc`, `rt_mask_118_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed lower+upper index write case.
- Risks/study notes: sparse binding correctness.

### rt_mask_119.h
- Purpose: RT mask shader for bitmask `119` (target indices 0, 1, 2, 4, 5, 6).
- Important symbols/configuration: `rt_mask_119_code_dxbc`, `rt_mask_119_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broad mixed export set.
- Risks/study notes: can expose backend limits/validation edge cases.

### rt_mask_12.h
- Purpose: RT mask shader for bitmask `12` (target indices 2, 3).
- Important symbols/configuration: `rt_mask_12_code_dxbc`, `rt_mask_12_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: contiguous non-zero RT pair write.
- Risks/study notes: verifies routing when RT0/1 are unused.

### rt_mask_120.h
- Purpose: RT mask shader for bitmask `120` (target indices 3, 4, 5, 6).
- Important symbols/configuration: `rt_mask_120_code_dxbc`, `rt_mask_120_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-index contiguous quad.
- Risks/study notes: assumption of low-index outputs would fail here.

### rt_mask_121.h
- Purpose: RT mask shader for bitmask `121` (target indices 0, 3, 4, 5, 6).
- Important symbols/configuration: `rt_mask_121_code_dxbc`, `rt_mask_121_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed far-index route + RT0.
- Risks/study notes: test harness must bind all referenced slots.

### rt_mask_122.h
- Purpose: RT mask shader for bitmask `122` (target indices 1, 3, 4, 5, 6).
- Important symbols/configuration: `rt_mask_122_code_dxbc`, `rt_mask_122_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-density high-index permutation.
- Risks/study notes: slot mapping consistency.

### rt_mask_123.h
- Purpose: RT mask shader for bitmask `123` (target indices 0, 1, 3, 4, 5, 6).
- Important symbols/configuration: `rt_mask_123_code_dxbc`, `rt_mask_123_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: near-full subset excluding index 2.
- Risks/study notes: catches off-by-one and remap bugs.

### rt_mask_124.h
- Purpose: RT mask shader for bitmask `124` (target indices 2, 3, 4, 5, 6).
- Important symbols/configuration: `rt_mask_124_code_dxbc`, `rt_mask_124_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense high-index set.
- Risks/study notes: ensure state supports many concurrent RT writes.

### rt_mask_125.h
- Purpose: RT mask shader for bitmask `125` (target indices 0, 2, 3, 4, 5, 6).
- Important symbols/configuration: `rt_mask_125_code_dxbc`, `rt_mask_125_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense mixed set for matrix coverage.
- Risks/study notes: key is filename-mask consistency with output signature.

### rt_mask_126.h
- Purpose: RT mask shader for bitmask `126` (target indices 1, 2, 3, 4, 5, 6).
- Important symbols/configuration: `rt_mask_126_code_dxbc`, `rt_mask_126_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: all except RT0.
- Risks/study notes: validates non-zero starting dense outputs.

### rt_mask_127.h
- Purpose: RT mask shader for bitmask `127` (target indices 0..6).
- Important symbols/configuration: `rt_mask_127_code_dxbc`, `rt_mask_127_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: maximal 7-target write case in this group.
- Risks/study notes: stresses attachment-count/format matching.

### rt_mask_128.h
- Purpose: RT mask shader for bitmask `128` (target index 7 only).
- Important symbols/configuration: `rt_mask_128_code_dxbc`, `rt_mask_128_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: highest-index single-target routing.
- Risks/study notes: catches hardcoded max-index assumptions.

### rt_mask_129.h
- Purpose: RT mask shader for bitmask `129` (target indices 0, 7).
- Important symbols/configuration: `rt_mask_129_code_dxbc`, `rt_mask_129_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low+highest sparse output pattern.
- Risks/study notes: sparse endpoint mapping validation.

### rt_mask_13.h
- Purpose: RT mask shader for bitmask `13` (target indices 0, 2, 3).
- Important symbols/configuration: `rt_mask_13_code_dxbc`, `rt_mask_13_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed contiguous and skipped outputs.
- Risks/study notes: indexing/remap correctness.

### rt_mask_130.h
- Purpose: RT mask shader for bitmask `130` (target indices 1, 7).
- Important symbols/configuration: `rt_mask_130_code_dxbc`, `rt_mask_130_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse two-target high endpoint case.
- Risks/study notes: non-contiguous binding setup required.

### rt_mask_131.h
- Purpose: RT mask shader for bitmask `131` (target indices 0, 1, 7).
- Important symbols/configuration: `rt_mask_131_code_dxbc`, `rt_mask_131_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: tri-output with highest slot.
- Risks/study notes: verify attachment map includes RT7.

### rt_mask_132.h
- Purpose: RT mask shader for bitmask `132` (target indices 2, 7).
- Important symbols/configuration: `rt_mask_132_code_dxbc`, `rt_mask_132_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse middle + highest index.
- Risks/study notes: can reveal errors in slot table bounds.

### rt_mask_133.h
- Purpose: RT mask shader for bitmask `133` (target indices 0, 2, 7).
- Important symbols/configuration: `rt_mask_133_code_dxbc`, `rt_mask_133_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: permutation coverage with RT7.
- Risks/study notes: remap bugs likely if dense assumption exists.

### rt_mask_134.h
- Purpose: RT mask shader for bitmask `134` (target indices 1, 2, 7).
- Important symbols/configuration: `rt_mask_134_code_dxbc`, `rt_mask_134_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse 3-output including RT7.
- Risks/study notes: state/attachment mask sync is key.

### rt_mask_135.h
- Purpose: RT mask shader for bitmask `135` (target indices 0, 1, 2, 7).
- Important symbols/configuration: `rt_mask_135_code_dxbc`, `rt_mask_135_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: quad-output + high endpoint.
- Risks/study notes: validates mixed dense low + sparse high path.

### rt_mask_136.h
- Purpose: RT mask shader for bitmask `136` (target indices 3, 7).
- Important symbols/configuration: `rt_mask_136_code_dxbc`, `rt_mask_136_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse high-mid pairing.
- Risks/study notes: failures often indicate target-index remap issues.

### rt_mask_137.h
- Purpose: RT mask shader for bitmask `137` (target indices 0, 3, 7).
- Important symbols/configuration: `rt_mask_137_code_dxbc`, `rt_mask_137_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed low/mid/high sparse case.
- Risks/study notes: non-contiguous attachment wiring needed.

### rt_mask_138.h
- Purpose: RT mask shader for bitmask `138` (target indices 1, 3, 7).
- Important symbols/configuration: `rt_mask_138_code_dxbc`, `rt_mask_138_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse tri-output matrix case.
- Risks/study notes: same opaque-bytecode caveat; inspect output signature when debugging.

### rt_mask_139.h
- Purpose: RT mask shader for bitmask `139` (target indices 0, 1, 3, 7).
- Important symbols/configuration: `rt_mask_139_code_dxbc`, `rt_mask_139_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: larger sparse mix with highest index.
- Risks/study notes: slot order mismatch between shader and RT bindings.

### rt_mask_14.h
- Purpose: RT mask shader for bitmask `14` (target indices 1, 2, 3).
- Important symbols/configuration: `rt_mask_14_code_dxbc`, `rt_mask_14_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: contiguous non-zero triplet.
- Risks/study notes: confirms correct behavior without RT0 output.

### rt_mask_140.h
- Purpose: RT mask shader for bitmask `140` (target indices 2, 3, 7).
- Important symbols/configuration: `rt_mask_140_code_dxbc`, `rt_mask_140_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mid-mid-high sparse combination.
- Risks/study notes: useful for catching index-translation errors.

### rt_mask_141.h
- Purpose: RT mask shader for bitmask `141` (target indices 0, 2, 3, 7).
- Important symbols/configuration: `rt_mask_141_code_dxbc`, `rt_mask_141_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: quad sparse permutation.
- Risks/study notes: ensure test expected mask and actual signature align.

### rt_mask_142.h
- Purpose: RT mask shader for bitmask `142` (target indices 1, 2, 3, 7).
- Important symbols/configuration: `rt_mask_142_code_dxbc`, `rt_mask_142_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: near-dense low-mid + high endpoint.
- Risks/study notes: RT7 support assumptions are validated.

### rt_mask_143.h
- Purpose: RT mask shader for bitmask `143` (target indices 0, 1, 2, 3, 7).
- Important symbols/configuration: `rt_mask_143_code_dxbc`, `rt_mask_143_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense low block + RT7.
- Risks/study notes: wide signature can expose backend target-count issues.

### rt_mask_144.h
- Purpose: RT mask shader for bitmask `144` (target indices 4, 7).
- Important symbols/configuration: `rt_mask_144_code_dxbc`, `rt_mask_144_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-only sparse pair.
- Risks/study notes: catches low-index-only assumptions.

### rt_mask_145.h
- Purpose: RT mask shader for bitmask `145` (target indices 0, 4, 7).
- Important symbols/configuration: `rt_mask_145_code_dxbc`, `rt_mask_145_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low + high-high sparse case.
- Risks/study notes: remap tables must include gaps correctly.

### rt_mask_146.h
- Purpose: RT mask shader for bitmask `146` (target indices 1, 4, 7).
- Important symbols/configuration: `rt_mask_146_code_dxbc`, `rt_mask_146_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse permutation with RT7.
- Risks/study notes: attachment setup likely failure point.

### rt_mask_147.h
- Purpose: RT mask shader for bitmask `147` (target indices 0, 1, 4, 7).
- Important symbols/configuration: `rt_mask_147_code_dxbc`, `rt_mask_147_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: 4-output sparse case.
- Risks/study notes: verify format list covers all referenced slots.

### rt_mask_148.h
- Purpose: RT mask shader for bitmask `148` (target indices 2, 4, 7).
- Important symbols/configuration: `rt_mask_148_code_dxbc`, `rt_mask_148_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse middle/high pattern.
- Risks/study notes: expected-output mask calculation should be explicit.

### rt_mask_149.h
- Purpose: RT mask shader for bitmask `149` (target indices 0, 2, 4, 7).
- Important symbols/configuration: `rt_mask_149_code_dxbc`, `rt_mask_149_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed sparse quartet.
- Risks/study notes: off-by-one in slot mapping is common here.

### rt_mask_15.h
- Purpose: RT mask shader for bitmask `15` (target indices 0, 1, 2, 3).
- Important symbols/configuration: `rt_mask_15_code_dxbc`, `rt_mask_15_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense 4-RT write base case.
- Risks/study notes: confirms normal dense MRT handling.

### rt_mask_150.h
- Purpose: RT mask shader for bitmask `150` (target indices 1, 2, 4, 7).
- Important symbols/configuration: `rt_mask_150_code_dxbc`, `rt_mask_150_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse matrix case with RT7.
- Risks/study notes: binding/state derivation from bitmask remains key risk.

### rt_mask_151.h
- Purpose: RT mask shader for bitmask `151` (target indices 0, 1, 2, 4, 7).
- Important symbols/configuration: `rt_mask_151_code_dxbc`, `rt_mask_151_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broader sparse combination.
- Risks/study notes: test oracle must match signature exactly.

### rt_mask_152.h
- Purpose: RT mask shader for bitmask `152` (target indices 3, 4, 7).
- Important symbols/configuration: `rt_mask_152_code_dxbc`, `rt_mask_152_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-mid/high-end sparse trio.
- Risks/study notes: backend handling of discontiguous high slots.

### rt_mask_153.h
- Purpose: RT mask shader for bitmask `153` (target indices 0, 3, 4, 7).
- Important symbols/configuration: `rt_mask_153_code_dxbc`, `rt_mask_153_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed low and high sparse outputs.
- Risks/study notes: ensure RT7 path is exercised in backend.

### rt_mask_154.h
- Purpose: RT mask shader for bitmask `154` (target indices 1, 3, 4, 7).
- Important symbols/configuration: `rt_mask_154_code_dxbc`, `rt_mask_154_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse permutation coverage.
- Risks/study notes: output signature inspection is useful during failures.

### rt_mask_155.h
- Purpose: RT mask shader for bitmask `155` (target indices 0, 1, 3, 4, 7).
- Important symbols/configuration: `rt_mask_155_code_dxbc`, `rt_mask_155_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-coverage sparse case.
- Risks/study notes: attachment list and formats must track all five outputs.

### rt_mask_156.h
- Purpose: RT mask shader for bitmask `156` (target indices 2, 3, 4, 7).
- Important symbols/configuration: `rt_mask_156_code_dxbc`, `rt_mask_156_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: contiguous mid/high + endpoint path.
- Risks/study notes: catches index mapping bugs around RT4+.

### rt_mask_157.h
- Purpose: RT mask shader for bitmask `157` (target indices 0, 2, 3, 4, 7).
- Important symbols/configuration: `rt_mask_157_code_dxbc`, `rt_mask_157_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense-ish sparse mix.
- Risks/study notes: consistency between mask value and active signatures is critical.

### rt_mask_158.h
- Purpose: RT mask shader for bitmask `158` (target indices 1, 2, 3, 4, 7).
- Important symbols/configuration: `rt_mask_158_code_dxbc`, `rt_mask_158_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: all low-mid except RT0 plus RT7.
- Risks/study notes: tests non-zero-start dense block with high endpoint.

### rt_mask_159.h
- Purpose: RT mask shader for bitmask `159` (target indices 0, 1, 2, 3, 4, 7).
- Important symbols/configuration: `rt_mask_159_code_dxbc`, `rt_mask_159_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: large output set excluding 5/6.
- Risks/study notes: can expose target-count limit assumptions.

### rt_mask_16.h
- Purpose: RT mask shader for bitmask `16` (target index 4 only).
- Important symbols/configuration: `rt_mask_16_code_dxbc`, `rt_mask_16_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: single high-index write case.
- Risks/study notes: confirms output index 4 is correctly routable.

### rt_mask_160.h
- Purpose: RT mask shader for bitmask `160` (target indices 5, 7).
- Important symbols/configuration: `rt_mask_160_code_dxbc`, `rt_mask_160_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse high-end pair.
- Risks/study notes: high-slot support path validation.

### rt_mask_161.h
- Purpose: RT mask shader for bitmask `161` (target indices 0, 5, 7).
- Important symbols/configuration: `rt_mask_161_code_dxbc`, `rt_mask_161_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low + high sparse triplet.
- Risks/study notes: binding gaps must be handled.

### rt_mask_162.h
- Purpose: RT mask shader for bitmask `162` (target indices 1, 5, 7).
- Important symbols/configuration: `rt_mask_162_code_dxbc`, `rt_mask_162_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse tri-output permutation.
- Risks/study notes: attachment index mapping remains core risk.

### rt_mask_163.h
- Purpose: RT mask shader for bitmask `163` (target indices 0, 1, 5, 7).
- Important symbols/configuration: `rt_mask_163_code_dxbc`, `rt_mask_163_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: 4-output sparse high-slot case.
- Risks/study notes: ensure RT5 and RT7 are both bound/valid in tests.

### rt_mask_164.h
- Purpose: RT mask shader for bitmask `164` (target indices 2, 5, 7).
- Important symbols/configuration: `rt_mask_164_code_dxbc`, `rt_mask_164_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high/mid sparse matrix case.
- Risks/study notes: catches bad assumptions about contiguous outputs.

### rt_mask_165.h
- Purpose: RT mask shader for bitmask `165` (target indices 0, 2, 5, 7).
- Important symbols/configuration: `rt_mask_165_code_dxbc`, `rt_mask_165_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse quartet with high endpoint.
- Risks/study notes: file-name mask should be treated as canonical oracle.

### rt_mask_166.h
- Purpose: RT mask shader for bitmask `166` (target indices 1, 2, 5, 7).
- Important symbols/configuration: `rt_mask_166_code_dxbc`, `rt_mask_166_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: non-zero-start sparse quartet.
- Risks/study notes: test-state derivation bugs likely source of failures.

### rt_mask_167.h
- Purpose: RT mask shader for bitmask `167` (target indices 0, 1, 2, 5, 7).
- Important symbols/configuration: `rt_mask_167_code_dxbc`, `rt_mask_167_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense low block + high sparse pair.
- Risks/study notes: helps detect partial RT array binding mistakes.

### rt_mask_168.h
- Purpose: RT mask shader for bitmask `168` (target indices 3, 5, 7).
- Important symbols/configuration: `rt_mask_168_code_dxbc`, `rt_mask_168_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse mid/high pattern.
- Risks/study notes: backend must handle discontiguous high outputs.

### rt_mask_169.h
- Purpose: RT mask shader for bitmask `169` (target indices 0, 3, 5, 7).
- Important symbols/configuration: `rt_mask_169_code_dxbc`, `rt_mask_169_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed sparse routing case.
- Risks/study notes: map consistency and bound-RT coverage.

### rt_mask_17.h
- Purpose: RT mask shader for bitmask `17` (target indices 0, 4).
- Important symbols/configuration: `rt_mask_17_code_dxbc`, `rt_mask_17_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low+high sparse pair.
- Risks/study notes: validates non-contiguous target index writes.

### rt_mask_170.h
- Purpose: RT mask shader for bitmask `170` (target indices 1, 3, 5, 7).
- Important symbols/configuration: `rt_mask_170_code_dxbc`, `rt_mask_170_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: alternating-bit sparse outputs.
- Risks/study notes: good detector for index remap bugs.

### rt_mask_171.h
- Purpose: RT mask shader for bitmask `171` (target indices 0, 1, 3, 5, 7).
- Important symbols/configuration: `rt_mask_171_code_dxbc`, `rt_mask_171_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: expanded alternating sparse set.
- Risks/study notes: PSO must include all five referenced slots.

### rt_mask_172.h
- Purpose: RT mask shader for bitmask `172` (target indices 2, 3, 5, 7).
- Important symbols/configuration: `rt_mask_172_code_dxbc`, `rt_mask_172_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse mid/high combination.
- Risks/study notes: catches wrong assumption of low-index density.

### rt_mask_173.h
- Purpose: RT mask shader for bitmask `173` (target indices 0, 2, 3, 5, 7).
- Important symbols/configuration: `rt_mask_173_code_dxbc`, `rt_mask_173_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: matrix permutation coverage.
- Risks/study notes: mask-to-signature consistency remains main study point.

### rt_mask_174.h
- Purpose: RT mask shader for bitmask `174` (target indices 1, 2, 3, 5, 7).
- Important symbols/configuration: `rt_mask_174_code_dxbc`, `rt_mask_174_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broad sparse set with RT7.
- Risks/study notes: stresses target binding table handling.

### rt_mask_175.h
- Purpose: RT mask shader for bitmask `175` (target indices 0, 1, 2, 3, 5, 7).
- Important symbols/configuration: `rt_mask_175_code_dxbc`, `rt_mask_175_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense low block plus sparse high.
- Risks/study notes: validates mixed dense/sparse export logic.

### rt_mask_176.h
- Purpose: RT mask shader for bitmask `176` (target indices 4, 5, 7).
- Important symbols/configuration: `rt_mask_176_code_dxbc`, `rt_mask_176_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-index triplet.
- Risks/study notes: useful for detecting truncated RT-array handling.

### rt_mask_177.h
- Purpose: RT mask shader for bitmask `177` (target indices 0, 4, 5, 7).
- Important symbols/configuration: `rt_mask_177_code_dxbc`, `rt_mask_177_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low + high triplet sparse.
- Risks/study notes: sparse attachment enabling correctness.

### rt_mask_178.h
- Purpose: RT mask shader for bitmask `178` (target indices 1, 4, 5, 7).
- Important symbols/configuration: `rt_mask_178_code_dxbc`, `rt_mask_178_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: permutation coverage with high slots.
- Risks/study notes: index-origin assumptions can fail this case.

### rt_mask_179.h
- Purpose: RT mask shader for bitmask `179` (target indices 0, 1, 4, 5, 7).
- Important symbols/configuration: `rt_mask_179_code_dxbc`, `rt_mask_179_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: larger sparse output set.
- Risks/study notes: output signature count must align with RTV bind list.

### rt_mask_18.h
- Purpose: RT mask shader for bitmask `18` (target indices 1, 4).
- Important symbols/configuration: `rt_mask_18_code_dxbc`, `rt_mask_18_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse two-output case.
- Risks/study notes: confirms routing when both targets are non-zero.

### rt_mask_180.h
- Purpose: RT mask shader for bitmask `180` (target indices 2, 4, 5, 7).
- Important symbols/configuration: `rt_mask_180_code_dxbc`, `rt_mask_180_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mid/high sparse quartet.
- Risks/study notes: slot mapping and format alignment are critical.

### rt_mask_181.h
- Purpose: RT mask shader for bitmask `181` (target indices 0, 2, 4, 5, 7).
- Important symbols/configuration: `rt_mask_181_code_dxbc`, `rt_mask_181_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output sparse matrix point.
- Risks/study notes: dense assumptions are invalid here.

### rt_mask_182.h
- Purpose: RT mask shader for bitmask `182` (target indices 1, 2, 4, 5, 7).
- Important symbols/configuration: `rt_mask_182_code_dxbc`, `rt_mask_182_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: non-zero-start five-output case.
- Risks/study notes: validates high-slot plus mixed lower indices.

### rt_mask_183.h
- Purpose: RT mask shader for bitmask `183` (target indices 0, 1, 2, 4, 5, 7).
- Important symbols/configuration: `rt_mask_183_code_dxbc`, `rt_mask_183_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broad sparse set excluding 3 and 6.
- Risks/study notes: catches slot omission/ordering errors.

### rt_mask_184.h
- Purpose: RT mask shader for bitmask `184` (target indices 3, 4, 5, 7).
- Important symbols/configuration: `rt_mask_184_code_dxbc`, `rt_mask_184_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: upper-mid/high set with endpoint.
- Risks/study notes: backend must support non-low contiguous block.

### rt_mask_185.h
- Purpose: RT mask shader for bitmask `185` (target indices 0, 3, 4, 5, 7).
- Important symbols/configuration: `rt_mask_185_code_dxbc`, `rt_mask_185_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed five-output path.
- Risks/study notes: attachment coverage and expected-mask sync.

### rt_mask_186.h
- Purpose: RT mask shader for bitmask `186` (target indices 1, 3, 4, 5, 7).
- Important symbols/configuration: `rt_mask_186_code_dxbc`, `rt_mask_186_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: permutation in high-index matrix region.
- Risks/study notes: good at exposing routing-table errors.

### rt_mask_187.h
- Purpose: RT mask shader for bitmask `187` (target indices 0, 1, 3, 4, 5, 7).
- Important symbols/configuration: `rt_mask_187_code_dxbc`, `rt_mask_187_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: large sparse set, six outputs.
- Risks/study notes: can hit backend output-limit/validation edge behavior.

### rt_mask_188.h
- Purpose: RT mask shader for bitmask `188` (target indices 2, 3, 4, 5, 7).
- Important symbols/configuration: `rt_mask_188_code_dxbc`, `rt_mask_188_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense upper block with RT7.
- Risks/study notes: verify no implicit RT0 assumptions.

### rt_mask_189.h
- Purpose: RT mask shader for bitmask `189` (target indices 0, 2, 3, 4, 5, 7).
- Important symbols/configuration: `rt_mask_189_code_dxbc`, `rt_mask_189_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output sparse case.
- Risks/study notes: test harness expected outputs must be explicit.

### rt_mask_19.h
- Purpose: RT mask shader for bitmask `19` (target indices 0, 1, 4).
- Important symbols/configuration: `rt_mask_19_code_dxbc`, `rt_mask_19_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed low + high triplet.
- Risks/study notes: non-contiguous target writes are central here.

### rt_mask_190.h
- Purpose: RT mask shader for bitmask `190` (target indices 1, 2, 3, 4, 5, 7).
- Important symbols/configuration: `rt_mask_190_code_dxbc`, `rt_mask_190_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output broad case.
- Risks/study notes: validates dense nonzero block + endpoint.

### rt_mask_191.h
- Purpose: RT mask shader for bitmask `191` (target indices 0, 1, 2, 3, 4, 5, 7).
- Important symbols/configuration: `rt_mask_191_code_dxbc`, `rt_mask_191_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: near-maximum outputs (all except index 6).
- Risks/study notes: high stress for attachment-table correctness.

### rt_mask_192.h
- Purpose: RT mask shader for bitmask `192` (target indices 6, 7).
- Important symbols/configuration: `rt_mask_192_code_dxbc`, `rt_mask_192_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: highest two-target pair.
- Risks/study notes: catches fixed-size/lower-index-only logic bugs.

### rt_mask_193.h
- Purpose: RT mask shader for bitmask `193` (target indices 0, 6, 7).
- Important symbols/configuration: `rt_mask_193_code_dxbc`, `rt_mask_193_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low + top-end pair.
- Risks/study notes: sparse endpoint mapping validation.

### rt_mask_194.h
- Purpose: RT mask shader for bitmask `194` (target indices 1, 6, 7).
- Important symbols/configuration: `rt_mask_194_code_dxbc`, `rt_mask_194_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-end pair with one low slot.
- Risks/study notes: routing accuracy for high indices.

### rt_mask_195.h
- Purpose: RT mask shader for bitmask `195` (target indices 0, 1, 6, 7).
- Important symbols/configuration: `rt_mask_195_code_dxbc`, `rt_mask_195_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: four-output sparse endpoint-heavy case.
- Risks/study notes: attachment ordering must be deterministic.

### rt_mask_196.h
- Purpose: RT mask shader for bitmask `196` (target indices 2, 6, 7).
- Important symbols/configuration: `rt_mask_196_code_dxbc`, `rt_mask_196_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: middle + top-end sparse combination.
- Risks/study notes: verifies high-index export path with gap.

### rt_mask_197.h
- Purpose: RT mask shader for bitmask `197` (target indices 0, 2, 6, 7).
- Important symbols/configuration: `rt_mask_197_code_dxbc`, `rt_mask_197_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse quartet including top slots.
- Risks/study notes: mask decoding correctness is key.

### rt_mask_198.h
- Purpose: RT mask shader for bitmask `198` (target indices 1, 2, 6, 7).
- Important symbols/configuration: `rt_mask_198_code_dxbc`, `rt_mask_198_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: nonzero-start sparse quartet.
- Risks/study notes: state derivation from mask must preserve exact slots.

### rt_mask_199.h
- Purpose: RT mask shader for bitmask `199` (target indices 0, 1, 2, 6, 7).
- Important symbols/configuration: `rt_mask_199_code_dxbc`, `rt_mask_199_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output high-end case.
- Risks/study notes: useful for detecting slot-range clipping errors.

### rt_mask_2.h
- Purpose: RT mask shader for bitmask `2` (target index 1).
- Important symbols/configuration: `rt_mask_2_code_dxbc`, `rt_mask_2_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: single non-zero RT write.
- Risks/study notes: confirms RT1 routing independent of RT0.

### rt_mask_20.h
- Purpose: RT mask shader for bitmask `20` (target indices 2, 4).
- Important symbols/configuration: `rt_mask_20_code_dxbc`, `rt_mask_20_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse two-target middle/high path.
- Risks/study notes: ensures non-adjacent outputs work.

### rt_mask_200.h
- Purpose: RT mask shader for bitmask `200` (target indices 3, 6, 7).
- Important symbols/configuration: `rt_mask_200_code_dxbc`, `rt_mask_200_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-end sparse triple with mid slot.
- Risks/study notes: catches backend assumptions around contiguous high slots.

### rt_mask_201.h
- Purpose: RT mask shader for bitmask `201` (target indices 0, 3, 6, 7).
- Important symbols/configuration: `rt_mask_201_code_dxbc`, `rt_mask_201_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: mixed sparse quartet.
- Risks/study notes: strict slot correspondence required.

### rt_mask_202.h
- Purpose: RT mask shader for bitmask `202` (target indices 1, 3, 6, 7).
- Important symbols/configuration: `rt_mask_202_code_dxbc`, `rt_mask_202_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: nonzero-start sparse quartet with top slots.
- Risks/study notes: robust index remapping needed.

### rt_mask_203.h
- Purpose: RT mask shader for bitmask `203` (target indices 0, 1, 3, 6, 7).
- Important symbols/configuration: `rt_mask_203_code_dxbc`, `rt_mask_203_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output sparse case.
- Risks/study notes: mask/signature mismatches are main failure source.

### rt_mask_204.h
- Purpose: RT mask shader for bitmask `204` (target indices 2, 3, 6, 7).
- Important symbols/configuration: `rt_mask_204_code_dxbc`, `rt_mask_204_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: contiguous mid pair + high pair.
- Risks/study notes: checks discontiguous group handling.

### rt_mask_205.h
- Purpose: RT mask shader for bitmask `205` (target indices 0, 2, 3, 6, 7).
- Important symbols/configuration: `rt_mask_205_code_dxbc`, `rt_mask_205_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output mixed case.
- Risks/study notes: attachment binding coverage must include all slots.

### rt_mask_206.h
- Purpose: RT mask shader for bitmask `206` (target indices 1, 2, 3, 6, 7).
- Important symbols/configuration: `rt_mask_206_code_dxbc`, `rt_mask_206_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broad sparse/dense mix.
- Risks/study notes: backend output-limit assumptions may surface.

### rt_mask_207.h
- Purpose: RT mask shader for bitmask `207` (target indices 0, 1, 2, 3, 6, 7).
- Important symbols/configuration: `rt_mask_207_code_dxbc`, `rt_mask_207_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output case excluding 4/5.
- Risks/study notes: high stress for target index translation.

### rt_mask_208.h
- Purpose: RT mask shader for bitmask `208` (target indices 4, 6, 7).
- Important symbols/configuration: `rt_mask_208_code_dxbc`, `rt_mask_208_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: high-index triplet with gap at 5.
- Risks/study notes: validates non-contiguous high slot handling.

### rt_mask_209.h
- Purpose: RT mask shader for bitmask `209` (target indices 0, 4, 6, 7).
- Important symbols/configuration: `rt_mask_209_code_dxbc`, `rt_mask_209_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low + high sparse quartet.
- Risks/study notes: check PSO includes RT4/6/7 formats as needed.

### rt_mask_21.h
- Purpose: RT mask shader for bitmask `21` (target indices 0, 2, 4).
- Important symbols/configuration: `rt_mask_21_code_dxbc`, `rt_mask_21_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: alternating low/mid outputs.
- Risks/study notes: sparse mapping correctness.

### rt_mask_210.h
- Purpose: RT mask shader for bitmask `210` (target indices 1, 4, 6, 7).
- Important symbols/configuration: `rt_mask_210_code_dxbc`, `rt_mask_210_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: nonzero-start sparse quartet.
- Risks/study notes: catches index-origin bugs.

### rt_mask_211.h
- Purpose: RT mask shader for bitmask `211` (target indices 0, 1, 4, 6, 7).
- Important symbols/configuration: `rt_mask_211_code_dxbc`, `rt_mask_211_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output mixed sparse case.
- Risks/study notes: robust slot-to-attachment mapping needed.

### rt_mask_212.h
- Purpose: RT mask shader for bitmask `212` (target indices 2, 4, 6, 7).
- Important symbols/configuration: `rt_mask_212_code_dxbc`, `rt_mask_212_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: sparse quartet in upper slots.
- Risks/study notes: potential failure from truncated RT arrays.

### rt_mask_213.h
- Purpose: RT mask shader for bitmask `213` (target indices 0, 2, 4, 6, 7).
- Important symbols/configuration: `rt_mask_213_code_dxbc`, `rt_mask_213_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output sparse matrix entry.
- Risks/study notes: expected-output mask should be explicit in tests.

### rt_mask_214.h
- Purpose: RT mask shader for bitmask `214` (target indices 1, 2, 4, 6, 7).
- Important symbols/configuration: `rt_mask_214_code_dxbc`, `rt_mask_214_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broad sparse case with high endpoints.
- Risks/study notes: attachment/state mismatch is primary risk.

### rt_mask_215.h
- Purpose: RT mask shader for bitmask `215` (target indices 0, 1, 2, 4, 6, 7).
- Important symbols/configuration: `rt_mask_215_code_dxbc`, `rt_mask_215_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output mixed set.
- Risks/study notes: stresses remap logic and RT count handling.

### rt_mask_216.h
- Purpose: RT mask shader for bitmask `216` (target indices 3, 4, 6, 7).
- Important symbols/configuration: `rt_mask_216_code_dxbc`, `rt_mask_216_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: upper-mid + upper-high contiguous-pairs case.
- Risks/study notes: useful for detecting slot clustering assumptions.

### rt_mask_217.h
- Purpose: RT mask shader for bitmask `217` (target indices 0, 3, 4, 6, 7).
- Important symbols/configuration: `rt_mask_217_code_dxbc`, `rt_mask_217_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output mixed case.
- Risks/study notes: verify every referenced slot has bound attachment.

### rt_mask_218.h
- Purpose: RT mask shader for bitmask `218` (target indices 1, 3, 4, 6, 7).
- Important symbols/configuration: `rt_mask_218_code_dxbc`, `rt_mask_218_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: nonzero-start high-density sparse case.
- Risks/study notes: remap and binding-table correctness.

### rt_mask_219.h
- Purpose: RT mask shader for bitmask `219` (target indices 0, 1, 3, 4, 6, 7).
- Important symbols/configuration: `rt_mask_219_code_dxbc`, `rt_mask_219_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output sparse configuration.
- Risks/study notes: backend handling of many non-contiguous outputs.

### rt_mask_22.h
- Purpose: RT mask shader for bitmask `22` (target indices 1, 2, 4).
- Important symbols/configuration: `rt_mask_22_code_dxbc`, `rt_mask_22_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: tri-output sparse low/mid/high.
- Risks/study notes: check sparse output routing correctness.

### rt_mask_220.h
- Purpose: RT mask shader for bitmask `220` (target indices 2, 3, 4, 6, 7).
- Important symbols/configuration: `rt_mask_220_code_dxbc`, `rt_mask_220_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output upper-heavy case.
- Risks/study notes: catches index-range and mask-application bugs.

### rt_mask_221.h
- Purpose: RT mask shader for bitmask `221` (target indices 0, 2, 3, 4, 6, 7).
- Important symbols/configuration: `rt_mask_221_code_dxbc`, `rt_mask_221_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output mixed dense/sparse case.
- Risks/study notes: ensure expected results account for all active slots.

### rt_mask_222.h
- Purpose: RT mask shader for bitmask `222` (target indices 1, 2, 3, 4, 6, 7).
- Important symbols/configuration: `rt_mask_222_code_dxbc`, `rt_mask_222_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broad nonzero-start six-output set.
- Risks/study notes: backend target-limit/validation behavior can surface.

### rt_mask_223.h
- Purpose: RT mask shader for bitmask `223` (target indices 0, 1, 2, 3, 4, 6, 7).
- Important symbols/configuration: `rt_mask_223_code_dxbc`, `rt_mask_223_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: near-full set excluding index 5.
- Risks/study notes: high-risk for remap/table completeness issues.

### rt_mask_224.h
- Purpose: RT mask shader for bitmask `224` (target indices 5, 6, 7).
- Important symbols/configuration: `rt_mask_224_code_dxbc`, `rt_mask_224_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: top-three contiguous outputs.
- Risks/study notes: validates highest RT index block behavior.

### rt_mask_225.h
- Purpose: RT mask shader for bitmask `225` (target indices 0, 5, 6, 7).
- Important symbols/configuration: `rt_mask_225_code_dxbc`, `rt_mask_225_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: low + top contiguous block.
- Risks/study notes: sparse + dense mixed mapping.

### rt_mask_226.h
- Purpose: RT mask shader for bitmask `226` (target indices 1, 5, 6, 7).
- Important symbols/configuration: `rt_mask_226_code_dxbc`, `rt_mask_226_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: nonzero-start top-block case.
- Risks/study notes: verifies binding and routing for top block.

### rt_mask_227.h
- Purpose: RT mask shader for bitmask `227` (target indices 0, 1, 5, 6, 7).
- Important symbols/configuration: `rt_mask_227_code_dxbc`, `rt_mask_227_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output case including top contiguous block.
- Risks/study notes: slot omissions in test setup are common failure cause.

### rt_mask_228.h
- Purpose: RT mask shader for bitmask `228` (target indices 2, 5, 6, 7).
- Important symbols/configuration: `rt_mask_228_code_dxbc`, `rt_mask_228_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: upper-block + single mid slot case.
- Risks/study notes: checks high-slot path with sparse lower slot.

### rt_mask_229.h
- Purpose: RT mask shader for bitmask `229` (target indices 0, 2, 5, 6, 7).
- Important symbols/configuration: `rt_mask_229_code_dxbc`, `rt_mask_229_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output sparse set.
- Risks/study notes: deterministic mask decoding is essential.

### rt_mask_23.h
- Purpose: RT mask shader for bitmask `23` (target indices 0, 1, 2, 4).
- Important symbols/configuration: `rt_mask_23_code_dxbc`, `rt_mask_23_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: dense low triplet + one high slot.
- Risks/study notes: validate non-contiguous export mask application.

### rt_mask_230.h
- Purpose: RT mask shader for bitmask `230` (target indices 1, 2, 5, 6, 7).
- Important symbols/configuration: `rt_mask_230_code_dxbc`, `rt_mask_230_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output with top contiguous block.
- Risks/study notes: format/binding table consistency across slots.

### rt_mask_231.h
- Purpose: RT mask shader for bitmask `231` (target indices 0, 1, 2, 5, 6, 7).
- Important symbols/configuration: `rt_mask_231_code_dxbc`, `rt_mask_231_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output dense+high set.
- Risks/study notes: high stress for attachment setup correctness.

### rt_mask_232.h
- Purpose: RT mask shader for bitmask `232` (target indices 3, 5, 6, 7).
- Important symbols/configuration: `rt_mask_232_code_dxbc`, `rt_mask_232_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: top-block plus mid slot.
- Risks/study notes: ensures backend handles high-output concentration.

### rt_mask_233.h
- Purpose: RT mask shader for bitmask `233` (target indices 0, 3, 5, 6, 7).
- Important symbols/configuration: `rt_mask_233_code_dxbc`, `rt_mask_233_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output sparse high-end case.
- Risks/study notes: output signature vs expected-mask sync.

### rt_mask_234.h
- Purpose: RT mask shader for bitmask `234` (target indices 1, 3, 5, 6, 7).
- Important symbols/configuration: `rt_mask_234_code_dxbc`, `rt_mask_234_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: nonzero-start five-output high-end case.
- Risks/study notes: catches remap issues around alternating slots.

### rt_mask_235.h
- Purpose: RT mask shader for bitmask `235` (target indices 0, 1, 3, 5, 6, 7).
- Important symbols/configuration: `rt_mask_235_code_dxbc`, `rt_mask_235_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output alternating/high case.
- Risks/study notes: attachment coverage and ordering are critical.

### rt_mask_236.h
- Purpose: RT mask shader for bitmask `236` (target indices 2, 3, 5, 6, 7).
- Important symbols/configuration: `rt_mask_236_code_dxbc`, `rt_mask_236_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: five-output mid+high dense subset.
- Risks/study notes: backend should not assume low-slot presence.

### rt_mask_237.h
- Purpose: RT mask shader for bitmask `237` (target indices 0, 2, 3, 5, 6, 7).
- Important symbols/configuration: `rt_mask_237_code_dxbc`, `rt_mask_237_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: six-output sparse matrix point.
- Risks/study notes: mask ↔ signature alignment remains main study point.

### rt_mask_238.h
- Purpose: RT mask shader for bitmask `238` (target indices 1, 2, 3, 5, 6, 7).
- Important symbols/configuration: `rt_mask_238_code_dxbc`, `rt_mask_238_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: broad nonzero-start six-output set.
- Risks/study notes: high-index write paths heavily exercised.

### rt_mask_239.h
- Purpose: RT mask shader for bitmask `239` (target indices 0, 1, 2, 3, 5, 6, 7).
- Important symbols/configuration: `rt_mask_239_code_dxbc`, `rt_mask_239_dxbc`.
- Dependencies: D3D12 shader ABI declarations.
- Integration role: near-maximum case in this chunk (all except index 4).
- Risks/study notes: strongest stress for attachment mapping and state consistency across many active targets.

