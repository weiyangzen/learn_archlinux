# Research: sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_ps_space0_naked.h

Source group: `group-018388-dd40fb2b8f1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_gs_space0.h`
- **Purpose:** Embedded Geometry Shader DXBC fixture with an in-container root signature (non-`naked` variant).
- **Important symbols/config:** `embedded_rs_gs_space0_code_dxbc[]`, `embedded_rs_gs_space0_dxbc`; includes `SFI0` and `RSTR` chunks, and appears to target register space `0`.
- **Dependencies:** `DWORD`, `D3D12_SHADER_BYTECODE`, and compiler-specific `__GNUC__` for `unused` attribute.
- **Integration role:** Used by root-signature tests to validate GS bytecode that carries its own root-signature payload.
- **Risks:** Manual edits are unsafe; any compiler/regeneration change can alter blob bytes and break strict fixture expectations.
- **Study notes:** Treat as generated artifact; verify differences with `*_naked` mainly around root-signature chunk presence.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_gs_space0_naked.h`
- **Purpose:** GS DXBC fixture without embedded root signature.
- **Important symbols/config:** `embedded_rs_gs_space0_naked_code_dxbc[]`, `embedded_rs_gs_space0_naked_dxbc`; `RSTR` chunk is absent.
- **Dependencies:** Same D3D12 base types and GNUC attribute guard.
- **Integration role:** Baseline for “no embedded RS” behavior in the same stage/space scenario.
- **Risks:** Easy to mismatch with non-naked counterpart in test wiring due to near-identical blobs.
- **Study notes:** Compare chunk table/count versus non-naked file to isolate embedded-RS effects.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_gs_space1.h`
- **Purpose:** GS fixture with embedded RS for register space `1`.
- **Important symbols/config:** `embedded_rs_gs_space1_code_dxbc[]`, `embedded_rs_gs_space1_dxbc`; includes `SFI0` + `RSTR`, with space-selection bytes differing from `space0`.
- **Dependencies:** Same D3D12/C compiler primitives.
- **Integration role:** Validates that embedded RS parsing respects non-zero register space in GS path.
- **Risks:** Space0/space1 fixtures are visually similar; copy/paste mistakes can invalidate intended coverage.
- **Study notes:** Confirm expected space-specific behavior in test assertions, not just successful shader load.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_gs_space1_naked.h`
- **Purpose:** GS space1 fixture without embedded RS.
- **Important symbols/config:** `embedded_rs_gs_space1_naked_code_dxbc[]`, `embedded_rs_gs_space1_naked_dxbc`; no `RSTR`.
- **Dependencies:** `DWORD`, `D3D12_SHADER_BYTECODE`, GNUC attribute guard.
- **Integration role:** Control case for GS/space1 when root signature must come externally.
- **Risks:** If tests only check creation success, subtle space routing regressions may be missed.
- **Study notes:** Pair this directly with `embedded_rs_gs_space1.h` in differential test logic.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_ps_space0.h`
- **Purpose:** Pixel Shader fixture with embedded RS for space0.
- **Important symbols/config:** `embedded_rs_ps_space0_code_dxbc[]`, `embedded_rs_ps_space0_dxbc`; contains `RSTR` chunk (no visible `SFI0` in this PS blob).
- **Dependencies:** D3D12 shader bytecode types and GNUC unused-attribute macro.
- **Integration role:** Exercises PS-stage root-signature extraction when RS is embedded.
- **Risks:** PS blobs have fewer chunks than VS/GS; tooling assumptions about uniform chunk layout can fail.
- **Study notes:** Use with naked variant to validate RS-source precedence rules in PS pipeline setup.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_ps_space0_naked.h`
- **Purpose:** PS space0 fixture without embedded RS metadata.
- **Important symbols/config:** `embedded_rs_ps_space0_naked_code_dxbc[]`, `embedded_rs_ps_space0_naked_dxbc`; chunk table lacks `RSTR`.
- **Dependencies:** Same as other headers.
- **Integration role:** Negative/control case for embedded-RS handling in PS stage.
- **Risks:** Stage-specific differences can be masked if test harness reuses generic expected values.
- **Study notes:** Good candidate for asserting fallback to externally provided root signatures.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_ps_space1.h`
- **Purpose:** PS fixture with embedded RS targeting space1.
- **Important symbols/config:** `embedded_rs_ps_space1_code_dxbc[]`, `embedded_rs_ps_space1_dxbc`; includes `RSTR`, with space-specific encoding differences from `space0`.
- **Dependencies:** `DWORD` + `D3D12_SHADER_BYTECODE`, GNUC guard.
- **Integration role:** Covers non-default register space behavior for embedded RS in PS stage.
- **Risks:** High similarity to space0 increases risk of accidentally testing wrong fixture.
- **Study notes:** Validate both RS presence and correct space mapping in root-parameter binding checks.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_ps_space1_naked.h`
- **Purpose:** PS space1 control fixture without embedded RS.
- **Important symbols/config:** `embedded_rs_ps_space1_naked_code_dxbc[]`, `embedded_rs_ps_space1_naked_dxbc`; no `RSTR`.
- **Dependencies:** Same common D3D12 and compiler macro dependencies.
- **Integration role:** Ensures PS space1 behavior is testable independently of embedded RS.
- **Risks:** Incomplete assertions may only prove bytecode loadability, not correct descriptor-space semantics.
- **Study notes:** Pair with non-naked file to isolate embedded-RS contribution.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_vs_space0.h`
- **Purpose:** Vertex Shader fixture with embedded RS for space0.
- **Important symbols/config:** `embedded_rs_vs_space0_code_dxbc[]`, `embedded_rs_vs_space0_dxbc`; includes `OSGN` with `SV_Position`, `SFI0`, and `RSTR`.
- **Dependencies:** D3D12 shader bytecode struct/types and GNUC `unused` attribute.
- **Integration role:** Tests VS-stage embedded RS plus standard VS output signature handling.
- **Risks:** VS blob embeds functional shader ops (including constant output writes); accidental recompilation can shift behavior and byte layout.
- **Study notes:** Useful to inspect with DXBC disassembler when debugging stage-specific pipeline or semantic issues.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_vs_space0_naked.h`
- **Purpose:** VS space0 fixture without embedded RS.
- **Important symbols/config:** `embedded_rs_vs_space0_naked_code_dxbc[]`, `embedded_rs_vs_space0_naked_dxbc`; retains `SFI0` but omits `RSTR`.
- **Dependencies:** Same foundational D3D12/C compiler elements.
- **Integration role:** Baseline for VS behavior when root signature is provided outside shader blob.
- **Risks:** Because shader logic matches non-naked closely, tests must explicitly verify RS source to avoid false confidence.
- **Study notes:** Differential byte-level comparison should mostly localize to container/chunk metadata.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_vs_space1.h`
- **Purpose:** VS fixture with embedded RS for register space1.
- **Important symbols/config:** `embedded_rs_vs_space1_code_dxbc[]`, `embedded_rs_vs_space1_dxbc`; has `SV_Position` output signature plus `SFI0` and `RSTR`.
- **Dependencies:** D3D12 shader types and GNUC macro guard.
- **Integration role:** Covers non-zero descriptor space in embedded-RS VS path.
- **Risks:** Space-specific regressions can slip through if tests do not assert descriptor table/register-space identity.
- **Study notes:** Compare against `vs_space0.h` and assert semantic equivalence of shader logic, with only binding-space differences.

### `sources/gaming/vkd3d-proton/tests/shaders/root_signature/headers/embedded_rs_vs_space1_naked.h`
- **Purpose:** VS space1 control fixture without embedded RS.
- **Important symbols/config:** `embedded_rs_vs_space1_naked_code_dxbc[]`, `embedded_rs_vs_space1_naked_dxbc`; no `RSTR`, keeps shader/signature chunks.
- **Dependencies:** Same as sibling fixtures.
- **Integration role:** Final control variant for VS+space1 in root-signature source-selection tests.
- **Risks:** Generated-blob fixtures are opaque; without generator traceability, maintenance/debugging cost is high.
- **Study notes:** Track provenance (compiler flags/tool version/script) outside these headers to keep fixture updates reproducible.

