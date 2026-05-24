# Research: sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/ps_divergent_buffer_index_varying.h

Source group: `group-018359-9fa636a236cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_bufinfo.h`
- **Purpose:** Embedded bindless buffer-info shader fixture for tests.
- **Important symbols/config:** `bindless_bufinfo_code_dxbc`, `bindless_bufinfo_code_dxil`, and wrapped `D3D12_SHADER_BYTECODE` objects (`bindless_bufinfo_dxbc`, `bindless_bufinfo_dxil`); `UNUSED_ARRAY_ATTR` avoids unused warnings.
- **Dependencies:** `DWORD`, `BYTE`, `D3D12_SHADER_BYTECODE` (D3D12/Windows headers), plus bindless test harness that consumes bytecode blobs.
- **Integration role:** Lets tests run the same logical shader through DXBC and DXIL paths without runtime compilation.
- **Risks:** Opaque binary payloads are hard to audit; DXBC/DXIL parity can drift silently if one blob is regenerated and the other is not.
- **Study notes:** Treat as generated artifact; inspect behavior via surrounding test code and shader-disassembly tools, not by hand-editing this header.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_cbv.h`
- **Purpose:** Embedded bindless CBV-focused shader fixture.
- **Important symbols/config:** `bindless_cbv_code_dxbc`, `bindless_cbv_code_dxil`, `bindless_cbv_dxbc`, `bindless_cbv_dxil`.
- **Dependencies:** Same D3D12 bytecode typing and bindless test plumbing.
- **Integration role:** Exercises constant-buffer bindless descriptor access in both legacy and DXIL code paths.
- **Risks:** Generated binaries are not self-describing at source level; subtle compiler-version differences can alter test behavior.
- **Study notes:** Cross-check with test cases naming CBV expectations; keep DXBC/DXIL fixtures synchronized.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_full_root_parameters.h`
- **Purpose:** Stress fixture for very large/full root-parameter bindless scenarios.
- **Important symbols/config:** Large `bindless_full_root_parameters_code_dxbc` plus `bindless_full_root_parameters_dxbc` wrapper; many repeated bindings visible in token stream.
- **Dependencies:** D3D12 bytecode types; root-signature/bindless test setup.
- **Integration role:** Likely validates handling of high root-parameter pressure / descriptor indexing limits.
- **Risks:** Very large shader blob increases compile/link time and binary size; high chance of hardware/driver edge-case exposure.
- **Study notes:** In provided content only DXBC is present, so DXIL-path coverage may be elsewhere.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_heap_sm66.h`
- **Purpose:** Shader Model 6.6 bindless heap fixture.
- **Important symbols/config:** `bindless_heap_sm66_code_dxil` and `bindless_heap_sm66_dxil`; no DXBC variant.
- **Dependencies:** DXIL-capable runtime/tooling and SM6.6 feature support.
- **Integration role:** Validates modern descriptor-heap/bindless behavior unavailable in DXBC-era paths.
- **Risks:** Feature-gated by SM6.6; failures may be environment capability issues rather than logic regressions.
- **Study notes:** Use capability checks in tests before asserting behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_heap_sm66_uav_counter.h`
- **Purpose:** SM6.6 bindless heap fixture with UAV-counter usage.
- **Important symbols/config:** `bindless_heap_sm66_uav_counter_code_dxil`, `bindless_heap_sm66_uav_counter_dxil`.
- **Dependencies:** DXIL + UAV counter support + SM6.6 path in backend.
- **Integration role:** Targets atomic/counter semantics under bindless heap indexing.
- **Risks:** Counter behavior is synchronization-sensitive; backend differences can cause flaky/driver-specific outcomes.
- **Study notes:** Pair analysis with tests that validate ordering/counter increments explicitly.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_samplers.h`
- **Purpose:** Bindless sampler access fixture.
- **Important symbols/config:** `bindless_samplers_code_dxbc`, `bindless_samplers_code_dxil`, plus wrapped bytecode handles.
- **Dependencies:** Sampler descriptor binding support in test runtime.
- **Integration role:** Verifies bindless sampler indexing and sampling path correctness across DXBC and DXIL.
- **Risks:** Sampler-state mismatches can be subtle and data-dependent; hard to reason from raw bytecode alone.
- **Study notes:** Validate together with texture/SRV fixtures since sampler behavior is coupled to sampled resources.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_srv.h`
- **Purpose:** Bindless SRV-heavy fixture.
- **Important symbols/config:** `bindless_srv_code_dxbc`, `bindless_srv_code_dxil`, corresponding `D3D12_SHADER_BYTECODE` wrappers.
- **Dependencies:** SRV descriptor indexing and shader resource load/sample support.
- **Integration role:** Core coverage for bindless SRV indexing ranges and mixed-access patterns.
- **Risks:** Large/complex resource declarations increase chance of descriptor-range off-by-one regressions.
- **Study notes:** This is one of the denser bindless fixtures; prioritize it when tracing SRV-indexing bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_uav.h`
- **Purpose:** Bindless UAV access fixture.
- **Important symbols/config:** `bindless_uav_code_dxbc`, `bindless_uav_code_dxil`, wrappers `bindless_uav_dxbc/dxil`.
- **Dependencies:** UAV write path and descriptor indexing support.
- **Integration role:** Exercises unordered-access writes in bindless mode across both bytecode formats.
- **Risks:** UAV writes can expose ordering hazards and backend memory-model differences.
- **Study notes:** Compare with UAV-counter variants to isolate pure write-path vs counter semantics issues.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/bindless_uav_counter.h`
- **Purpose:** Bindless UAV fixture specifically including counter operations.
- **Important symbols/config:** `bindless_uav_counter_code_dxbc`, `bindless_uav_counter_code_dxil`, wrapped bytecode objects.
- **Dependencies:** UAV counter support in both DXBC and DXIL execution paths.
- **Integration role:** Validates append/consume/counter-like behavior under bindless indexing.
- **Risks:** Counter edge cases are often backend-specific and timing-sensitive.
- **Study notes:** If failures occur, check descriptor type/flags and synchronization assumptions first.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/ps_divergent_buffer_index_varying.h`
- **Purpose:** Pixel shader fixture for divergent (per-lane varying) buffer index access.
- **Important symbols/config:** DXIL-only blob `ps_divergent_buffer_index_varying_code_dxil`; wrapper `ps_divergent_buffer_index_varying_dxil`; semantics in metadata include `SV_Position` input and `SV_Target` output.
- **Dependencies:** DXIL runtime, wave/lane-divergent indexing handling.
- **Integration role:** Probes correctness when different pixels in a wave use different buffer indices.
- **Risks:** Divergent indexing can trigger optimizer/backend corner cases not seen in uniform indexing.
- **Study notes:** Analyze with corresponding VS fixture and draw setup to understand how divergence is generated.

### `sources/gaming/vkd3d-proton/tests/shaders/bindless/headers/vs_divergent_buffer_index_varying.h`
- **Purpose:** Vertex shader counterpart for divergent buffer-index-varying test flow.
- **Important symbols/config:** DXIL-only `vs_divergent_buffer_index_varying_code_dxil`; wrapper `vs_divergent_buffer_index_varying_dxil`; metadata shows `SV_VertexID` input and `SV_Position` output.
- **Dependencies:** DXIL vertex pipeline support; matching PS/test harness pipeline state.
- **Integration role:** Produces geometry/data pattern used to drive divergent index behavior through later stages.
- **Risks:** Cross-stage mismatch (VS/PS expectations) can look like bindless failure but be pipeline wiring error.
- **Study notes:** Treat this and the PS file as a paired fixture set; debug them together, not independently.

