# Research: sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/update_tile_mappings_texture_array.h

Source group: `group-018402-d0ae774038ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/buffer_feedback_ld_raw.h`
- Purpose: precompiled sparse-buffer feedback shader variant for **raw** buffer load behavior tests.
- Important symbols/configuration: `buffer_feedback_ld_raw_code_dxbc`, `buffer_feedback_ld_raw_code_dxil`, plus `D3D12_SHADER_BYTECODE` wrappers `buffer_feedback_ld_raw_dxbc` and `buffer_feedback_ld_raw_dxil`; `UNUSED_ARRAY_ATTR` guards unused warnings.
- Dependencies/integration: depends on `DWORD`, `BYTE`, `D3D12_SHADER_BYTECODE`; included by sparse test harness to run identical logic on DXBC and DXIL paths.
- Risks/study notes: binary-only payload obscures bindings/ops; backend regressions can hide inside blob updates; disassemble for binding/register validation when debugging.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/buffer_feedback_ld_structured.h`
- Purpose: sparse-buffer feedback shader for **structured buffer load** path.
- Important symbols/configuration: paired arrays/wrappers `*_code_dxbc`, `*_code_dxil`, `buffer_feedback_ld_structured_dxbc`, `buffer_feedback_ld_structured_dxil`.
- Dependencies/integration: same D3D12 bytecode container pattern as other sparse headers; used to compare structured-load feedback behavior across compiler/runtime paths.
- Risks/study notes: structured stride assumptions are encoded in blob, not visible in C; keep source-of-truth shader and generated header synchronized.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/buffer_feedback_ld_typed.h`
- Purpose: sparse-buffer feedback shader for **typed buffer load** operations.
- Important symbols/configuration: `buffer_feedback_ld_typed_code_dxbc/dxil` and bytecode wrappers; filename indicates typed format-sensitive load path.
- Dependencies/integration: consumed by sparse tests that validate typed-load feedback semantics and backend translation.
- Risks/study notes: typed format mismatches are hard to spot in raw byte arrays; disassembly is needed to confirm declared resource formats and opcodes.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/buffer_feedback_ld_typed_uav.h`
- Purpose: typed-buffer feedback variant targeting **UAV-related typed load/store path**.
- Important symbols/configuration: `buffer_feedback_ld_typed_uav_code_dxbc/dxil` and wrappers; dual compiled forms for coverage parity.
- Dependencies/integration: used by sparse tests to exercise typed UAV-capable resource interactions under feedback.
- Risks/study notes: UAV access rules and hazards are opaque here; keep runtime barriers/state setup aligned with shader expectations.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/ds_sparse_ps.h`
- Purpose: sparse depth/stencil test **pixel shader** blob (DXBC only here).
- Important symbols/configuration: `ds_sparse_ps_code_dxbc`, wrapper `ds_sparse_ps_dxbc`; input/output signatures include SV semantics (from embedded signature chunks).
- Dependencies/integration: draw-path sparse tests pair this with `ds_sparse_vs` for raster pipeline validation.
- Risks/study notes: no DXIL companion in this header, so DXBC path is the effective contract; portability/debugging relies on DXBC disassembly tooling.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/ds_sparse_vs.h`
- Purpose: sparse depth/stencil test **vertex shader** blob (DXBC only).
- Important symbols/configuration: `ds_sparse_vs_code_dxbc`, wrapper `ds_sparse_vs_dxbc`; includes vertex/instance-related input signature metadata.
- Dependencies/integration: upstream stage feeding `ds_sparse_ps` in sparse render tests.
- Risks/study notes: vertex transform/math is hidden in bytecode; if coverage changes, regenerate from canonical HLSL to avoid manual drift.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/sparse_init_access.h`
- Purpose: initialization/access shader for sparse-resource setup path.
- Important symbols/configuration: DXIL-only payload `sparse_init_access_code_dxil`, wrapper `sparse_init_access_dxil`.
- Dependencies/integration: likely used early in sparse test flow to seed/access state before query/feedback checks.
- Risks/study notes: no DXBC fallback in this header; compatibility and debug depend on DXIL toolchain/runtime behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/sparse_query.h`
- Purpose: sparse-resource **query** shader to inspect/report residency-like state.
- Important symbols/configuration: both `sparse_query_code_dxbc` and `sparse_query_code_dxil` with wrappers; larger blob suggests multi-step query logic.
- Dependencies/integration: central verification piece in sparse tests, likely writing query outputs consumed by CPU assertions.
- Risks/study notes: query semantics are easy to regress when resource/register layouts shift; verify binding maps when updating related test code.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_gather.h`
- Purpose: texture feedback shader using **gather** operation.
- Important symbols/configuration: DXBC+DXIL arrays/wrappers `texture_feedback_gather_*`; includes VS-like UV/position signature data in blob metadata.
- Dependencies/integration: exercises gather-based sampler feedback path in sparse texture tests.
- Risks/study notes: gather channel/offset behavior is backend-sensitive; disassemble when investigating per-component mismatches.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_gather_po.h`
- Purpose: texture feedback gather with **programmable/explicit offset** variant (`po`).
- Important symbols/configuration: dual blobs `texture_feedback_gather_po_code_dxbc/dxil` and wrappers.
- Dependencies/integration: complementary case to plain gather, validating offset-aware feedback behavior.
- Risks/study notes: offset encoding is hidden in bytecode; small shader-source changes can invalidate expected sparse-tile footprints.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_ld.h`
- Purpose: texture feedback via **`ld` (explicit texel load)** path.
- Important symbols/configuration: `texture_feedback_ld_code_dxbc/dxil`, wrappers for both forms.
- Dependencies/integration: used where tests need deterministic coordinate-level feedback independent of sampler filtering.
- Risks/study notes: explicit-load coordinate conventions (integer/LOD interpretation) are not obvious from C arrays; confirm with disassembly/spec checks.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_ld_uav.h`
- Purpose: texture feedback `ld` variant involving **UAV-capable/resource-write context**.
- Important symbols/configuration: `texture_feedback_ld_uav_code_dxbc/dxil` plus wrappers.
- Dependencies/integration: covers sparse feedback behavior when UAV state/resources are part of the scenario.
- Risks/study notes: UAV state transitions/barriers are external to these blobs; test flakiness can come from host-side state setup, not shader bytes.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_sample.h`
- Purpose: texture feedback for regular **sample** operation.
- Important symbols/configuration: dual blobs/wrappers `texture_feedback_sample_*`; includes UV/target signature chunks.
- Dependencies/integration: baseline sampling feedback case in sparse texture test matrix.
- Risks/study notes: implicit LOD/filtering behavior can vary by backend; keep expected results tolerant only where spec allows.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_sample_bias.h`
- Purpose: texture feedback **sample with bias** variant.
- Important symbols/configuration: `texture_feedback_sample_bias_code_dxbc/dxil` and wrappers.
- Dependencies/integration: validates bias-influenced sampling footprint in sparse feedback logic.
- Risks/study notes: bias precision/rounding differences can trigger backend-specific deltas; useful to inspect generated instructions when failures are subtle.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_sample_grad.h`
- Purpose: texture feedback **sample with explicit gradients**.
- Important symbols/configuration: `texture_feedback_sample_grad_code_dxbc/dxil` and wrappers.
- Dependencies/integration: tests derivative-controlled footprint behavior, typically more sensitive than implicit derivatives.
- Risks/study notes: grad vector handling is hard to reason about from raw bytes; couple failures with disassembly + test input capture.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_sample_lod.h`
- Purpose: texture feedback **sample with explicit LOD**.
- Important symbols/configuration: dual blobs `texture_feedback_sample_lod_code_dxbc/dxil` and bytecode wrappers.
- Dependencies/integration: explicit-LOD case complements sample/bias/grad matrix for sparse sampling coverage.
- Risks/study notes: LOD clamping/rounding differences are common regression vectors; compare backend outputs at edge LOD values.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/texture_feedback_vs.h`
- Purpose: vertex shader companion for texture feedback draw tests.
- Important symbols/configuration: DXBC+DXIL payloads `texture_feedback_vs_code_dxbc/dxil`, wrappers; emits position/UV semantics consumed by feedback pixel shaders.
- Dependencies/integration: shared front-end stage for multiple texture-feedback PS variants, ensuring consistent geometry/UV generation.
- Risks/study notes: stage coupling means VS changes can invalidate many PS-side expectations; keep this shader stable and versioned with test baselines.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/update_tile_mappings.h`
- Purpose: shader blob for generic **tile mapping update** operation.
- Important symbols/configuration: DXBC-only `update_tile_mappings_code_dxbc`, wrapper `update_tile_mappings_dxbc`.
- Dependencies/integration: likely dispatch/draw utility step in sparse residency mapping tests.
- Risks/study notes: no DXIL counterpart here; debugging relies on DXBC decode and host-side mapping API trace correlation.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/update_tile_mappings_cs_clear.h`
- Purpose: compute-shader clear variant for tile mapping updates.
- Important symbols/configuration: `update_tile_mappings_cs_clear_code_dxbc`, wrapper; DXBC indicates compute declarations (thread-group metadata embedded).
- Dependencies/integration: used to clear/reset tile-mapped resources before subsequent sparse scenarios.
- Risks/study notes: thread-group dimensions and clear pattern are opaque in hex; confirm with disassembly when tuning performance or correctness.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/update_tile_mappings_smem.h`
- Purpose: specialized tile-mapping update path (`smem` variant).
- Important symbols/configuration: DXBC-only `update_tile_mappings_smem_code_dxbc`, wrapper.
- Dependencies/integration: alternate mapping mode within sparse tests (exact memory model must be inferred from originating shader source, not this header).
- Risks/study notes: filename intent is clearer than bytecode content; keep original HLSL/source references nearby for maintainability.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/update_tile_mappings_texture.h`
- Purpose: tile-mapping update shader targeting **texture resources**.
- Important symbols/configuration: large DXBC-only blob `update_tile_mappings_texture_code_dxbc` and wrapper; likely multi-step coordinate/tile math.
- Dependencies/integration: core mapping logic for sparse texture residency test cases.
- Risks/study notes: high complexity in packed bytecode increases regression risk; regenerate from source and diff disassembly for safe updates.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/update_tile_mappings_texture_3d.h`
- Purpose: tile-mapping update variant for **3D textures**.
- Important symbols/configuration: DXBC-only `update_tile_mappings_texture_3d_code_dxbc`, wrapper; larger than 2D variant, consistent with added Z handling.
- Dependencies/integration: used by sparse 3D residency/mapping tests.
- Risks/study notes: 3D tile addressing edge cases (slice transitions, bounds) are hard to validate from blob alone; pair with targeted test vectors.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/headers/update_tile_mappings_texture_array.h`
- Purpose: tile-mapping update variant for **texture arrays**.
- Important symbols/configuration: DXBC-only `update_tile_mappings_texture_array_code_dxbc`, wrapper.
- Dependencies/integration: array-layer aware mapping path in sparse texture tests.
- Risks/study notes: array index handling is encoded, not visible; verify layer math through disassembly and CPU-side expected mapping tables.



