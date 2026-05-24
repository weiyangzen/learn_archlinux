# Research: sources/gaming/vkd3d-proton/tests/shaders/shaders/headers/ps_immediate_constant_buffer.h

Source group: `group-018392-af598eed33fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/shaders/headers/cs_msad.h`
- **Purpose:** Embedded compute-shader fixture for an `msad`-style test path (DXBC + DXIL variants).
- **Important symbols/configuration:** `cs_msad_code_dxbc`, `cs_msad_code_dxil`, and wrappers `cs_msad_dxbc` / `cs_msad_dxil`; `UNUSED_ARRAY_ATTR` guards unused warnings.
- **Dependencies:** Requires `DWORD`, `BYTE`, `D3D12_SHADER_BYTECODE` type definitions from surrounding D3D12 test harness headers.
- **Integration role:** Lets tests bind precompiled shader bytes directly, avoiding runtime compilation and enabling backend parity checks (DXBC vs DXIL).
- **Risks:** Opaque blob maintenance; behavior drift if source HLSL changes but header is not regenerated; hard to audit instruction-level intent.
- **Study notes:** Disassemble both blobs to confirm thread-group/resource declarations and validate the expected `msad` instruction path.

### `sources/gaming/vkd3d-proton/tests/shaders/shaders/headers/cs_root_constant_indexing.h`
- **Purpose:** Compute-shader fixture focused on root-constant indexing behavior.
- **Important symbols/configuration:** `cs_root_constant_indexing_code_dxbc`, `cs_root_constant_indexing_code_dxil`, wrappers `cs_root_constant_indexing_dxbc` / `_dxil`.
- **Dependencies:** Same D3D12 bytecode container types; relies on test-side root-signature setup matching the shader’s constant access pattern.
- **Integration role:** Validates that root constants are indexed/loaded correctly across shader models and container formats.
- **Risks:** Tight coupling to root-signature layout; invalid results if register/offset contract changes in tests.
- **Study notes:** Confirm constant range size/index math from disassembly and compare DXBC vs DXIL metadata consistency.

### `sources/gaming/vkd3d-proton/tests/shaders/shaders/headers/ps_derivative_hoisting.h`
- **Purpose:** Pixel-shader fixture for derivative-hoisting-sensitive behavior (`ddx`/`ddy`-class ops under control flow).
- **Important symbols/configuration:** `ps_derivative_hoisting_code_dxbc`, `_dxil`, and bytecode wrappers; input signature includes `SV_Position` plus `UV` semantic; output is `SV_Target`.
- **Dependencies:** Must be paired with compatible VS output semantics and rasterization setup to make derivatives meaningful.
- **Integration role:** Catches optimizer/regression issues where derivative instructions are incorrectly hoisted or reordered.
- **Risks:** Derivative semantics are sensitive to control-flow and quad formation; false negatives if pipeline setup differs from intended fixture.
- **Study notes:** Check branch structure and derivative op placement in disassembly, then verify expected output stability across backends.

### `sources/gaming/vkd3d-proton/tests/shaders/shaders/headers/ps_immediate_constant_buffer.h`
- **Purpose:** Pixel-shader fixture that exercises immediate constant-buffer encoding/consumption.
- **Important symbols/configuration:** `ps_immediate_constant_buffer_code_dxbc`, `_dxil`, wrappers; DXBC stream includes inline immediate constant data (with special float bit-patterns visible).
- **Dependencies:** No dynamic resource binding needed for constants, but output target format/state must match test expectations.
- **Integration role:** Verifies driver/runtime handling of embedded constants and literal edge values in shader bytecode.
- **Risks:** Special constants (`inf`/`-inf`/`NaN` patterns) can produce backend-specific edge behavior if not handled identically.
- **Study notes:** Decode immediate constant table and track how each channel write uses it.

### `sources/gaming/vkd3d-proton/tests/shaders/shaders/headers/ps_varying_mixed.h`
- **Purpose:** Pixel-shader fixture consuming mixed varyings (user semantics + system semantic).
- **Important symbols/configuration:** `ps_varying_mixed_code_dxbc`, `_dxil`, wrappers; input signature includes `A`, `B`, and `SV_Position`; output `SV_Target`.
- **Dependencies:** Requires matching VS that emits `A`/`B` with compatible component masks/interpolation expectations.
- **Integration role:** Tests semantic linkage and interpolation/component mapping correctness between VS and PS.
- **Risks:** Easy to break via semantic name/index/type mismatch even when shaders compile.
- **Study notes:** Verify signature tables and channel masks (`A/B` component usage) in disassembly.

### `sources/gaming/vkd3d-proton/tests/shaders/shaders/headers/vs_derivative_hoisting.h`
- **Purpose:** Vertex-shader fixture paired with derivative-hoisting pixel tests; generates required varyings.
- **Important symbols/configuration:** `vs_derivative_hoisting_code_dxbc`, `_dxil`, wrappers; input is `SV_VertexID`; outputs include `UV` and `SV_Position`.
- **Dependencies:** Must be linked with PS expecting the same output semantics (`UV`, position).
- **Integration role:** Provides deterministic geometry/varying generation for derivative-sensitive PS behavior.
- **Risks:** Any change in emitted UV/position math can invalidate PS-side derivative assumptions.
- **Study notes:** Confirm full-screen primitive generation pattern and UV mapping from `SV_VertexID`.

### `sources/gaming/vkd3d-proton/tests/shaders/shaders/headers/vs_varying_mixed.h`
- **Purpose:** Vertex-shader fixture for mixed-varying pipeline tests.
- **Important symbols/configuration:** `vs_varying_mixed_code_dxbc`, `_dxil`, wrappers; input `SV_VertexID`; outputs `A`, `B`, and `SV_Position`.
- **Dependencies:** Paired PS must consume identical semantic names/indices and compatible component layouts.
- **Integration role:** Producer side of VS/PS interface validation for mixed custom varyings.
- **Risks:** Binary blobs obscure intent; semantic drift between VS and PS headers can silently break expected outputs.
- **Study notes:** Inspect signature chunks first (ISG1/OSG1/PSV0) before instruction stream to validate linkage contracts quickly.

